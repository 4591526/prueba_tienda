import streamlit as st

st.set_page_config(
    page_title="Lencería Luisita",
    page_icon="🎀",
    layout="wide"
)

# ENCABEZADO
col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    st.image("logo_blanco.png")
