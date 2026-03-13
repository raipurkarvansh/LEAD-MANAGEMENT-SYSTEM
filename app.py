import streamlit as st
from utils.lead_functions import get_pending_followups

st.set_page_config(page_title="HSR Motors - Lead Management", page_icon="🚗", layout="wide")

st.title("🚗 HSR Motors - Lead Management System")
st.markdown("### Welcome to your CRM Dashboard")

st.info("📌 Navigate using the sidebar to access different modules")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 📋 Lead List")
    st.write("View and search all leads")
    
with col2:
    st.markdown("### 🔧 Lead Management")
    st.write("Assign, schedule, and update leads")
    
with col3:
    st.markdown("### 📊 Dashboard")
    st.write("Analytics and performance metrics")

st.markdown("---")

pending = get_pending_followups()
if not pending.empty:
    st.warning(f"⚠️ You have {len(pending)} pending follow-ups!")
    with st.expander("View Pending Follow-ups"):
        st.dataframe(pending[['LeadID', 'Name', 'Phone', 'Car', 'Status', 'Salesperson', 'FollowUpDate']], use_container_width=True)
else:
    st.success("✅ No pending follow-ups")

st.markdown("---")
st.caption("HSR Motors © 2024 | Lead Management System v1.0")
