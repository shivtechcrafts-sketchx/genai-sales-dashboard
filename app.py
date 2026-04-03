import streamlit as st
import pandas as pd
import plotly.express as px
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from genai.insights_engine import generate_insights
from genai.chatbot import ask_question

st.set_page_config(page_title="AI Dashboard", layout="wide")

# =========================
# 🎨 UI STYLE
# =========================
st.markdown("""
<style>
.chat-box {
    background-color: #1f2937;
    padding: 10px;
    border-radius: 10px;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

st.title("🚀 AI Sales Dashboard")

# =========================
# 🔥 CSV LOADER (SAFE)
# =========================
def load_csv(file):
    encodings = ['utf-8', 'latin1', 'ISO-8859-1', 'cp1252']
    for enc in encodings:
        try:
            return pd.read_csv(file, encoding=enc)
        except:
            continue
    return None

file = st.sidebar.file_uploader("Upload CSV", type=["csv"])

df = load_csv(file) if file else load_csv("data/sales.csv")

if df is None:
    st.error("❌ File read error")
    st.stop()

# =========================
# 🔧 CLEANING
# =========================
df.columns = df.columns.str.strip().str.lower()

rename_map = {
    'order date': 'date',
    'sales': 'revenue',
    'category': 'product'
}
df.rename(columns=rename_map, inplace=True)

# =========================
# 📅 DATE FIX (IMPORTANT)
# =========================
if 'date' in df.columns:
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    df = df.dropna(subset=['date'])

# =========================
# 🎛 DYNAMIC FILTERS
# =========================
st.sidebar.title("🔎 Filters")

filtered_df = df.copy()

# Date filter
if 'date' in df.columns:
    min_date = df['date'].min()
    max_date = df['date'].max()

    date_range = st.sidebar.date_input(
        "Date Range",
        [min_date.date(), max_date.date()]
    )

    if len(date_range) == 2:
        start = pd.to_datetime(date_range[0])
        end = pd.to_datetime(date_range[1])

        filtered_df = filtered_df[
            (filtered_df['date'] >= start) &
            (filtered_df['date'] <= end)
        ]

# Auto categorical filters
for col in filtered_df.select_dtypes(include='object').columns:
    values = st.sidebar.multiselect(
        col.title(),
        filtered_df[col].dropna().unique(),
        default=filtered_df[col].dropna().unique()
    )
    filtered_df = filtered_df[filtered_df[col].isin(values)]

df = filtered_df

# =========================
# 📊 TABS
# =========================
tab1, tab2, tab3 = st.tabs(["📊 Dashboard", "🤖 Insights", "💬 Chatbot"])

# =========================
# 📊 DASHBOARD
# =========================
with tab1:

    st.subheader("📊 Key Metrics")

    col1, col2, col3 = st.columns(3)

    col1.metric("💰 Revenue", f"{df['revenue'].sum():,.0f}")
    col2.metric("📦 Records", len(df))
    col3.metric("📊 Avg Revenue", f"{df['revenue'].mean():,.0f}")

    # ------------------------
    st.subheader("📈 Sales Trend (Line)")
    trend = df.groupby('date')['revenue'].sum().reset_index()
    st.plotly_chart(px.line(trend, x='date', y='revenue', markers=True),
                    use_container_width=True)

    # ------------------------
    st.subheader("📊 Revenue Distribution (Histogram)")
    st.plotly_chart(px.histogram(df, x='revenue', nbins=30),
                    use_container_width=True)

    # ------------------------
    st.subheader("📉 Cumulative Revenue (Area Chart)")
    area_df = trend.copy()
    area_df['cumulative'] = area_df['revenue'].cumsum()
    st.plotly_chart(px.area(area_df, x='date', y='cumulative'),
                    use_container_width=True)

    # ------------------------
    colA, colB = st.columns(2)

    with colA:
        st.subheader("📦 Product Performance")
        prod = df.groupby('product')['revenue'].sum().reset_index()
        st.plotly_chart(px.bar(prod, x='product', y='revenue', color='product'),
                        use_container_width=True)

    with colB:
        st.subheader("🌍 Region Distribution")
        reg = df.groupby('region')['revenue'].sum().reset_index()
        st.plotly_chart(px.pie(reg, names='region', values='revenue'),
                        use_container_width=True)

# =========================
# 🤖 AI INSIGHTS
# =========================
with tab2:

    st.subheader("🤖 AI Business Insights")

    if st.button("Generate Insights"):
        with st.spinner("Analyzing..."):
            st.success(generate_insights(df))

# =========================
# 💬 CHATBOT
# =========================
with tab3:

    st.subheader("💬 Chat with your Data")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    user_input = st.text_input("Ask a question")

    send = st.button("🚀 Send")

    if send and user_input:

        st.session_state.chat_history.append(("You", user_input))

        with st.spinner("AI thinking..."):
            response = ask_question(df, user_input)

        st.session_state.chat_history.append(("AI", response))

    for role, msg in st.session_state.chat_history:
        st.markdown(f"""
        <div class="chat-box">
        <b>{role}:</b> {msg}
        </div>
        """, unsafe_allow_html=True)