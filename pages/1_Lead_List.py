import streamlit as st
import pandas as pd
from utils.lead_functions import load_leads, add_lead, check_duplicate

st.set_page_config(page_title="Lead List", page_icon="📋", layout="wide")

st.title("📋 Lead List")

df = load_leads()

col1, col2, col3, col4 = st.columns(4)

with col1:
    search = st.text_input("🔍 Search (Name/Phone)", "")
    
with col2:
    source_filter = st.selectbox("Filter by Source", ["All"] + list(df['Source'].unique()))
    
with col3:
    status_filter = st.selectbox("Filter by Status", ["All"] + list(df['Status'].unique()))
    
with col4:
    salesperson_filter = st.selectbox("Filter by Salesperson", ["All"] + list(df['Salesperson'].unique()))

filtered_df = df.copy()

if search:
    filtered_df = filtered_df[
        filtered_df['Name'].str.contains(search, case=False, na=False) | 
        filtered_df['Phone'].astype(str).str.contains(search, case=False, na=False)
    ]

if source_filter != "All":
    filtered_df = filtered_df[filtered_df['Source'] == source_filter]
    
if status_filter != "All":
    filtered_df = filtered_df[filtered_df['Status'] == status_filter]
    
if salesperson_filter != "All":
    filtered_df = filtered_df[filtered_df['Salesperson'] == salesperson_filter]

st.markdown(f"### Showing {len(filtered_df)} of {len(df)} leads")

display_df = filtered_df[['LeadID', 'Name', 'Phone', 'Email', 'Car', 'Source', 'Status', 'Salesperson', 'CreatedDate']].copy()

st.dataframe(
    display_df,
    use_container_width=True,
    column_config={
        "LeadID": st.column_config.NumberColumn("Lead ID", width="small"),
        "Name": st.column_config.TextColumn("Customer Name", width="medium"),
        "Phone": st.column_config.TextColumn("Phone", width="medium"),
        "Email": st.column_config.TextColumn("Email", width="medium"),
        "Car": st.column_config.TextColumn("Car Model", width="small"),
        "Source": st.column_config.TextColumn("Source", width="small"),
        "Status": st.column_config.TextColumn("Status", width="medium"),
        "Salesperson": st.column_config.TextColumn("Assigned To", width="small"),
        "CreatedDate": st.column_config.TextColumn("Created", width="small")
    }
)

st.markdown("---")

with st.expander("➕ Add New Lead"):
    with st.form("add_lead_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input("Customer Name*")
            phone = st.text_input("Phone Number*")
            email = st.text_input("Email*")
            city = st.text_input("City*")
            
        with col2:
            budget = st.number_input("Budget (₹)*", min_value=0, step=50000)
            car = st.selectbox("Car Model*", ["Creta", "Nexon", "Seltos", "Venue", "Fortuner", "Swift", "Alto", "Compass"])
            source = st.selectbox("Lead Source*", ["Facebook", "Google Ads", "Twitter Ads", "Website", "Offline Event"])
            salesperson = st.selectbox("Assign To*", ["Amit", "Rahul", "Neha"])
        
        notes = st.text_area("Initial Notes")
        
        submitted = st.form_submit_button("Add Lead")
        
        if submitted:
            if not all([name, phone, email, city, budget, car, source, salesperson]):
                st.error("Please fill all required fields")
            elif check_duplicate(phone):
                st.warning(f"⚠️ Duplicate lead detected! Phone number {phone} already exists.")
            else:
                new_lead = {
                    'Name': name,
                    'Phone': phone,
                    'Email': email,
                    'City': city,
                    'Budget': budget,
                    'Car': car,
                    'Source': source,
                    'Status': 'New',
                    'Salesperson': salesperson,
                    'CreatedDate': pd.Timestamp.now().strftime('%Y-%m-%d'),
                    'LastContact': '',
                    'FollowUpDate': pd.Timestamp.now().date() + pd.Timedelta(days=2),
                    'LeadScore': 50,
                    'Notes': notes
                }
                lead_id = add_lead(new_lead)
                st.success(f"✅ Lead #{lead_id} added successfully!")
                st.rerun()
