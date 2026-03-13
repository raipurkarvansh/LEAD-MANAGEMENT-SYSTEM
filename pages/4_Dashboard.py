import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.lead_functions import load_leads, get_dashboard_metrics

st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")

st.title("📊 Analytics Dashboard")

df = load_leads()
metrics = get_dashboard_metrics()

st.markdown("### 📈 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Leads", metrics['total_leads'])

with col2:
    contacted = len(df[df['Status'].isin(['Contacted', 'Interested', 'Test Drive Scheduled', 'Negotiation', 'Closed Won'])])
    st.metric("Contacted", contacted)

with col3:
    closed_won = len(df[df['Status'] == 'Closed Won'])
    st.metric("Cars Sold", closed_won)

with col4:
    conversion_rate = (closed_won / metrics['total_leads'] * 100) if metrics['total_leads'] > 0 else 0
    st.metric("Conversion Rate", f"{conversion_rate:.1f}%")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📍 Leads by Source")
    
    source_df = pd.DataFrame(list(metrics['leads_by_source'].items()), columns=['Source', 'Count'])
    
    fig_source = px.pie(source_df, values='Count', names='Source', 
                        title='Lead Distribution by Source',
                        color_discrete_sequence=px.colors.qualitative.Set3)
    st.plotly_chart(fig_source, use_container_width=True)

with col2:
    st.markdown("### 🎯 Lead Score Distribution")
    
    df['ScoreCategory'] = df['LeadScore'].apply(lambda x: 'Hot (80-100)' if x >= 80 else ('Warm (50-79)' if x >= 50 else 'Cold (0-49)'))
    score_counts = df['ScoreCategory'].value_counts()
    
    fig_score = px.bar(x=score_counts.index, y=score_counts.values,
                       title='Leads by Temperature',
                       labels={'x': 'Category', 'y': 'Count'},
                       color=score_counts.index,
                       color_discrete_map={'Hot (80-100)': '#ff4444', 'Warm (50-79)': '#ffaa00', 'Cold (0-49)': '#4444ff'})
    st.plotly_chart(fig_score, use_container_width=True)

st.markdown("---")

st.markdown("### 🔄 Sales Funnel")

funnel_data = metrics['funnel_data']

funnel_stages = ['New', 'Contacted', 'Interested', 'Test Drive Scheduled', 'Negotiation', 'Closed Won']
funnel_values = [funnel_data.get(stage, 0) for stage in funnel_stages]

fig_funnel = go.Figure(go.Funnel(
    y=funnel_stages,
    x=funnel_values,
    textinfo="value+percent initial",
    marker={"color": ["#636EFA", "#EF553B", "#00CC96", "#AB63FA", "#FFA15A", "#19D3F3"]}
))

fig_funnel.update_layout(title="Lead Conversion Funnel", height=500)
st.plotly_chart(fig_funnel, use_container_width=True)

st.markdown("---")

st.markdown("### 👥 Salesperson Performance")

salesperson_df = pd.DataFrame(metrics['salesperson_stats']).T.reset_index()
salesperson_df.columns = ['Salesperson', 'Leads Handled', 'Cars Sold']

col1, col2 = st.columns([2, 1])

with col1:
    fig_performance = px.bar(salesperson_df, x='Salesperson', y=['Leads Handled', 'Cars Sold'],
                             title='Salesperson Performance Comparison',
                             barmode='group',
                             color_discrete_sequence=['#636EFA', '#00CC96'])
    st.plotly_chart(fig_performance, use_container_width=True)

with col2:
    st.markdown("#### Performance Table")
    salesperson_df['Conversion %'] = (salesperson_df['Cars Sold'] / salesperson_df['Leads Handled'] * 100).round(1)
    st.dataframe(salesperson_df, use_container_width=True, hide_index=True)

st.markdown("---")

st.markdown("### 📅 Lead Trends")

df['CreatedDate'] = pd.to_datetime(df['CreatedDate'])
daily_leads = df.groupby(df['CreatedDate'].dt.date).size().reset_index()
daily_leads.columns = ['Date', 'Leads']

fig_trend = px.line(daily_leads, x='Date', y='Leads',
                    title='Daily Lead Generation Trend',
                    markers=True)
st.plotly_chart(fig_trend, use_container_width=True)

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🚗 Popular Car Models")
    car_counts = df['Car'].value_counts().head(5)
    st.bar_chart(car_counts)

with col2:
    st.markdown("### 🌆 Top Cities")
    city_counts = df['City'].value_counts().head(5)
    st.bar_chart(city_counts)
