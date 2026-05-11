import streamlit as st
import os

st.set_page_config(
    page_title="Sistem Keuangan IPUL",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.title("💼 Sistem Keuangan — IPUL")
st.caption("Personal Finance Dashboard | Money Management")

html_path = "financial_system_ipul.html"   # Sesuaikan dengan nama file kamu

if os.path.exists(html_path):
    with open(html_path, "r", encoding="utf-8") as f:
        html_content = f.read()
    
    st.components.v1.html(
        html_content,
        height=1600,      # Bisa diubah-ubah
        scrolling=True,
        width=None
    )
    
    st.success("✅ Sistem Keuangan berhasil dimuat")
    
else:
    st.error("❌ File HTML tidak ditemukan!")
    st.write(f"Path yang dicari: `{html_path}`")
    st.info("Pastikan file bernama `financial_system_ipul.html` ada di repository")
