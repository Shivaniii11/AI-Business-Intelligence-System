import streamlit as st

st.set_page_config(page_title="AI Business Intelligence", layout="wide")

st.markdown("""
<h1 style='text-align:center;'>🚀 AI Business Intelligence Platform</h1>
<p style='text-align:center;'>Validate ideas • Analyze markets • Optimize pricing</p>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("📊 Startup Validator", use_container_width=True):
        st.switch_page("pages/_Validator.py")

with col2:
    if st.button("📈 Market Analysis",use_container_width=True):
        st.switch_page("pages/_Market_Analysis.py")

with col3:
    if st.button("💰 Pricing Engine",use_container_width=True):
        st.switch_page("pages/_Pricing.py")