import streamlit as st
import pandas as pd
import plotly.express as px
from services.analytics import analyze_dataframe
from services.ai_service import generate_ai_insight
from services.social_generator import generate_social_posts
from utils.file_parser import parse_uploaded_file

st.set_page_config(page_title="AI Analytics Dashboard", layout="wide")

st.title("📊 AI Analytics Dashboard")

uploaded_files = st.file_uploader(
    "Upload CSV, XLSX or PDF",
    type=["csv", "xlsx", "pdf"],
    accept_multiple_files=True
)

if uploaded_files:
    for file in uploaded_files:
        df = parse_uploaded_file(file)

        if df is not None:
            st.subheader(f"Preview — {file.name}")
            st.dataframe(df.head())

            analysis = analyze_dataframe(df)

            col1, col2, col3 = st.columns(3)

            col1.metric("Rows", analysis['rows'])
            col2.metric("Columns", analysis['columns'])
            col3.metric("Missing Values", analysis['missing_values'])

            numeric_cols = df.select_dtypes(include=['number']).columns

            if len(numeric_cols) > 0:
                chart = px.line(
                    df,
                    y=numeric_cols[0],
                    title=f"Trend Analysis — {numeric_cols[0]}"
                )

                st.plotly_chart(chart, use_container_width=True)

            st.subheader("🤖 AI Insights")
            insights = generate_ai_insight(analysis)
            st.write(insights)

            st.subheader("📱 Social Media Posts")
            posts = generate_social_posts(insights)
            st.code(posts)