import streamlit as st
import pathlib

st.set_page_config(
    page_title="Monitor de RJ",
    page_icon="⚖️",
    layout="wide",
)

# Remove o padding do Streamlit para o HTML ocupar toda a área
st.markdown("""
<style>
    .block-container { padding: 0 !important; }
    #MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

html = pathlib.Path(__file__).parent.joinpath("assets", "monitor_rj.html").read_text(encoding="utf-8")
st.components.v1.html(html, height=2400, scrolling=True)
