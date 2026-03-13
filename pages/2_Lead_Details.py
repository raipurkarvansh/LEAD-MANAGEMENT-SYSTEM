import streamlit as st
import pandas as pd
from utils.lead_functions import load_leads, get_lead_by_id, update_lead, get_lead_score_category

st.set_page_config(page_title="Lead Details", page_icon="📄", layout="wide")

st.title("📄 Lead Details")

df = load_leads()
lead_ids = df['LeadID'].tolist()

selected_lead_id = st.selectbox("Select Lead ID", lead_ids, format_func=lambda x: f"Lead #{x} - {df[df['LeadID']==x]['Name'].values[0]}")

if selected_lead_id:
    lead = get_lead_by_id(selected_lead_id)
    
    if lead is not None:
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown("### 👤 Customer Information")
            
            info_col1, info_col2 = st.columns(2)
            
            with info_col1:
                st.markdown(f"**Name:** {lead['Name']}")
                st.markdown(f"**Phone:** {lead['Phone']}")
                st.markdown(f"**Email:** {lead['Email']}")
                st.markdown(f"**City:** {lead['City']}")
                
            with info_col2:
                st.markdown(f"**Budget:** ₹{lead['Budget']:,.0f}")
                st.markdown(f"**Car Interested:** {lead['Car']}")
                st.markdown(f"**Lead Source:** {lead['Source']}")
                st.markdown(f"**Created Date:** {lead['CreatedDate']}")
        
        with col2:
            score_category = get_lead_score_category(lead['LeadScore'])
            st.metric("Lead Score", f"{lead['LeadScore']}", score_category)
            st.markdown(f"**Assigned To:** {lead['Salesperson']}")
        
        st.markdown("---")
        
        st.markdown("### 📊 Lead Status")
        
        status_options = ['New', 'Contacted', 'Interested', 'Test Drive Scheduled', 'Negotiation', 'Closed Won', 'Closed Lost']
        current_status = lead['Status']
        
        new_status = st.selectbox("Update Status", status_options, index=status_options.index(current_status))
        
        if new_status != current_status:
            if st.button("Update Status"):
                updates = {
                    'Status': new_status,
                    'LastContact': pd.Timestamp.now().strftime('%Y-%m-%d')
                }
                update_lead(selected_lead_id, updates)
                st.success(f"✅ Status updated to {new_status}")
                st.rerun()
        
        st.markdown("---")
        
        st.markdown("### 📅 Interaction Timeline")
        
        timeline_data = []
        
        if pd.notna(lead['CreatedDate']):
            timeline_data.append(f"📌 {lead['CreatedDate']} - Lead created")
        
        if pd.notna(lead['CreatedDate']):
            timeline_data.append(f"👤 {lead['CreatedDate']} - Assigned to {lead['Salesperson']}")
        
        if pd.notna(lead['LastContact']):
            timeline_data.append(f"📞 {lead['LastContact']} - Customer contacted")
        
        if lead['Status'] == 'Interested':
            timeline_data.append(f"✅ Customer showed interest")
        
        if lead['Status'] == 'Test Drive Scheduled':
            timeline_data.append(f"🚗 Test drive scheduled")
        
        if lead['Status'] == 'Negotiation':
            timeline_data.append(f"💰 In negotiation phase")
        
        if lead['Status'] == 'Closed Won':
            timeline_data.append(f"🎉 Deal closed - Won!")
        
        if lead['Status'] == 'Closed Lost':
            timeline_data.append(f"❌ Deal closed - Lost")
        
        for item in timeline_data:
            st.markdown(item)
        
        st.markdown("---")
        
        st.markdown("### 📝 Sales Notes")
        
        current_notes = lead['Notes'] if pd.notna(lead['Notes']) else ""
        st.text_area("Current Notes", current_notes, height=100, disabled=True)
        
        with st.form("add_note_form"):
            new_note = st.text_area("Add New Note", height=100)
            submitted = st.form_submit_button("Add Note")
            
            if submitted and new_note:
                timestamp = pd.Timestamp.now().strftime('%Y-%m-%d %H:%M')
                updated_notes = f"{current_notes}\n[{timestamp}] {new_note}" if current_notes else f"[{timestamp}] {new_note}"
                update_lead(selected_lead_id, {'Notes': updated_notes})
                st.success("✅ Note added successfully!")
                st.rerun()
    else:
        st.error("Lead not found")
