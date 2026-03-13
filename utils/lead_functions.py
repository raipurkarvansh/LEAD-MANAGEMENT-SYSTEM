import pandas as pd
import os
from datetime import datetime, timedelta

DATA_FILE = "data/leads.csv"

def load_leads():
    return pd.read_csv(DATA_FILE)

def save_leads(df):
    df.to_csv(DATA_FILE, index=False)

def get_lead_by_id(lead_id):
    df = load_leads()
    return df[df['LeadID'] == lead_id].iloc[0] if not df[df['LeadID'] == lead_id].empty else None

def update_lead(lead_id, updates):
    df = load_leads()
    for key, value in updates.items():
        df.loc[df['LeadID'] == lead_id, key] = value
    save_leads(df)

def add_lead(lead_data):
    df = load_leads()
    new_id = df['LeadID'].max() + 1
    lead_data['LeadID'] = new_id
    df = pd.concat([df, pd.DataFrame([lead_data])], ignore_index=True)
    save_leads(df)
    return new_id

def check_duplicate(phone):
    df = load_leads()
    return not df[df['Phone'] == phone].empty

def get_pending_followups():
    df = load_leads()
    df['FollowUpDate'] = pd.to_datetime(df['FollowUpDate'], errors='coerce')
    today = pd.Timestamp.now().normalize()
    return df[(df['FollowUpDate'] <= today) & (df['Status'].isin(['New', 'Contacted', 'Interested', 'Test Drive Scheduled', 'Negotiation']))]

def get_lead_score_category(score):
    if pd.isna(score):
        return "Unscored"
    if score >= 80:
        return "🔥 Hot"
    elif score >= 50:
        return "🌡️ Warm"
    else:
        return "❄️ Cold"

def get_dashboard_metrics():
    df = load_leads()
    
    total_leads = len(df)
    leads_by_source = df['Source'].value_counts().to_dict()
    
    status_order = ['New', 'Contacted', 'Interested', 'Test Drive Scheduled', 'Negotiation', 'Closed Won', 'Closed Lost']
    funnel_data = df['Status'].value_counts().reindex(status_order, fill_value=0).to_dict()
    
    salesperson_stats = df.groupby('Salesperson').agg({
        'LeadID': 'count',
        'Status': lambda x: (x == 'Closed Won').sum()
    }).rename(columns={'LeadID': 'Leads Handled', 'Status': 'Cars Sold'}).to_dict('index')
    
    return {
        'total_leads': total_leads,
        'leads_by_source': leads_by_source,
        'funnel_data': funnel_data,
        'salesperson_stats': salesperson_stats
    }
