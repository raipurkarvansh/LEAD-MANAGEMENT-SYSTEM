import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from utils.lead_functions import load_leads, update_lead, get_lead_by_id

st.set_page_config(page_title="Lead Management", page_icon="🔧", layout="wide")

st.title("🔧 Lead Management")

df = load_leads()

tab1, tab2, tab3 = st.tabs(["👤 Assign Salesperson", "📅 Schedule Follow-up", "📊 Update Lead Status"])

with tab1:
    st.markdown("### Assign Lead to Salesperson")
    
    col1, col2 = st.columns(2)
    
    with col1:
        lead_id_assign = st.selectbox("Select Lead", df['LeadID'].tolist(), 
                                      format_func=lambda x: f"Lead #{x} - {df[df['LeadID']==x]['Name'].values[0]}")
    
    with col2:
        salesperson = st.selectbox("Assign To", ["Amit", "Rahul", "Neha"])
    
    if st.button("Assign Lead"):
        update_lead(lead_id_assign, {'Salesperson': salesperson})
        st.success(f"✅ Lead #{lead_id_assign} assigned to {salesperson}")
        st.rerun()
    
    st.markdown("---")
    st.markdown("#### Current Assignments")
    assignment_df = df[['LeadID', 'Name', 'Phone', 'Car', 'Status', 'Salesperson']]
    st.dataframe(assignment_df, use_container_width=True)

with tab2:
    st.markdown("### Schedule Follow-up")
    
    col1, col2 = st.columns(2)
    
    with col1:
        lead_id_followup = st.selectbox("Select Lead ", df['LeadID'].tolist(), 
                                        format_func=lambda x: f"Lead #{x} - {df[df['LeadID']==x]['Name'].values[0]}")
        
        lead_info = get_lead_by_id(lead_id_followup)
        if lead_info is not None:
            st.info(f"**Customer:** {lead_info['Name']}\n\n**Phone:** {lead_info['Phone']}\n\n**Status:** {lead_info['Status']}")
    
    with col2:
        followup_date = st.date_input("Follow-up Date", min_value=datetime.now().date())
        followup_time = st.time_input("Follow-up Time")
        reminder = st.checkbox("Set Reminder", value=True)
    
    if st.button("Schedule Follow-up"):
        update_lead(lead_id_followup, {
            'FollowUpDate': followup_date.strftime('%Y-%m-%d')
        })
        st.success(f"✅ Follow-up scheduled for {followup_date} at {followup_time}")
        if reminder:
            st.info("🔔 Reminder set!")
        st.rerun()
    
    st.markdown("---")
    st.markdown("#### Upcoming Follow-ups")
    
    df['FollowUpDate'] = pd.to_datetime(df['FollowUpDate'], errors='coerce')
    upcoming = df[df['FollowUpDate'] >= pd.Timestamp.now().normalize()].sort_values('FollowUpDate')
    
    if not upcoming.empty:
        st.dataframe(upcoming[['LeadID', 'Name', 'Phone', 'Car', 'Status', 'Salesperson', 'FollowUpDate']], use_container_width=True)
    else:
        st.info("No upcoming follow-ups scheduled")

with tab3:
    st.markdown("### Bulk Update Lead Status")
    
    col1, col2 = st.columns(2)
    
    with col1:
        lead_id_status = st.selectbox("Select Lead  ", df['LeadID'].tolist(), 
                                      format_func=lambda x: f"Lead #{x} - {df[df['LeadID']==x]['Name'].values[0]}")
        
        lead_info_status = get_lead_by_id(lead_id_status)
        if lead_info_status is not None:
            st.info(f"**Current Status:** {lead_info_status['Status']}")
    
    with col2:
        status_options = ['New', 'Contacted', 'Interested', 'Test Drive Scheduled', 'Negotiation', 'Closed Won', 'Closed Lost']
        new_status = st.selectbox("New Status", status_options)
        
        lead_score = st.slider("Update Lead Score", 0, 100, int(lead_info_status['LeadScore']) if lead_info_status is not None and pd.notna(lead_info_status['LeadScore']) else 50)
    
    if st.button("Update Lead"):
        update_lead(lead_id_status, {
            'Status': new_status,
            'LeadScore': lead_score,
            'LastContact': pd.Timestamp.now().strftime('%Y-%m-%d')
        })
        st.success(f"✅ Lead #{lead_id_status} updated successfully!")
        st.rerun()
    
    st.markdown("---")
    st.markdown("#### Lead Status Distribution")
    
    status_counts = df['Status'].value_counts()
    st.bar_chart(status_counts)

st.markdown("---")
st.markdown("### 🎯 Auto-Assignment Rules")

with st.expander("Configure Auto-Assignment"):
    st.markdown("**Current Rules:**")
    st.markdown("- Facebook leads → Amit")
    st.markdown("- Google Ads leads → Rahul")
    st.markdown("- Website leads → Neha")
    st.markdown("- Twitter Ads leads → Amit")
    st.markdown("- Offline Event leads → Rahul")
    
    st.info("💡 Auto-assignment rules can be configured in the system settings")
