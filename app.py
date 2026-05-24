
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="AI/ML Salary Dashboard", layout="wide")

df = pd.read_csv('cleaned_salaries_final (1).csv')

st.title("🤖 AI/ML Job Market Dashboard 2024")
st.markdown("Cleaned & analyzed by Rits | Portfolio Project")

st.sidebar.header("🔍 Filters")
exp = st.sidebar.multiselect("Experience Level", df['experience_label'].unique(), default=df['experience_label'].unique())
mode = st.sidebar.multiselect("Work Mode", df['work_mode'].unique(), default=df['work_mode'].unique())
size = st.sidebar.multiselect("Company Size", df['company_size_label'].unique(), default=df['company_size_label'].unique())

filtered = df[
    df['experience_label'].isin(exp) &
    df['work_mode'].isin(mode) &
    df['company_size_label'].isin(size)
]

col1, col2, col3 = st.columns(3)
col1.metric("Total Records", len(filtered))
col2.metric("Avg Salary (USD)", f"${filtered['salary_in_usd'].mean():,.0f}")
col3.metric("Unique Job Titles", filtered['job_title'].nunique())

st.divider()

col4, col5 = st.columns(2)

with col4:
    st.subheader("💰 Salary by Experience Level")
    fig1 = px.box(filtered, x='experience_label', y='salary_in_usd', color='experience_label')
    st.plotly_chart(fig1, use_container_width=True)

with col5:
    st.subheader("🌍 Work Mode Distribution")
    fig2 = px.pie(filtered, names='work_mode', hole=0.4)
    st.plotly_chart(fig2, use_container_width=True)

st.subheader("🏆 Top 10 Job Titles")
top_jobs = filtered['job_title'].value_counts().head(10).reset_index()
top_jobs.columns = ['Job Title', 'Count']
fig3 = px.bar(top_jobs, x='Count', y='Job Title', orientation='h', color='Count', color_continuous_scale='blues')
st.plotly_chart(fig3, use_container_width=True)

col6, col7 = st.columns(2)

with col6:
    st.subheader("📊 Salary Distribution")
    fig4 = px.histogram(filtered, x='salary_in_usd', nbins=30, color_discrete_sequence=['#636EFA'])
    st.plotly_chart(fig4, use_container_width=True)

with col7:
    st.subheader("🏢 Company Size Distribution")
    fig5 = px.pie(filtered, names='company_size_label', hole=0.4)
    st.plotly_chart(fig5, use_container_width=True)

st.subheader("📋 Raw Cleaned Data")
st.dataframe(filtered, use_container_width=True)