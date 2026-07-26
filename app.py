"""
app.py

Main entry point for the R123 → Mitochondrial Membrane Potential app.
This file renders the Home page. Additional pages (Analysis, Documentation,
About) live in the pages/ folder and are auto-detected by Streamlit.
"""

import streamlit as st

from src.theme import apply_theme

st.set_page_config(
    page_title="R123 Membrane Potential Converter",
    page_icon="🔬",
    layout="wide",
)

apply_theme()

st.title("R123 → Mitochondrial Membrane Potential")

st.markdown(
    """
    ### Purpose

    This tool converts measured Rhodamine-123 (R123) fluorescence intensity
    into calculated mitochondrial membrane potential (ΔΨm), based on the
    intensity model described in Huang et al., *Ann Biomed Eng.* 2007.

    ### Workflow

    1. Go to the **Analysis** page (see sidebar).
    2. Upload an Excel file containing time and R123 intensity data.
    3. Preview and validate the uploaded data.
    4. Run the conversion model.
    5. View and download the calculated membrane-potential results.

    ---
    **Note:** This tool is intended for research use only.
    """
)

st.info("👈 Use the sidebar to navigate to the Analysis page.")