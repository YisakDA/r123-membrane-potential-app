"""
pages/3_About.py

About page: researcher, lab, and citation information.
"""

import streamlit as st

st.set_page_config(page_title="About", page_icon="ℹ️", layout="wide")

st.title("About")

st.markdown(
    """
    - **Researcher name:** Yisak D. Asefa
    - **Laboratory:** MCW Computational Biology Laboratory
    - **Institution:** Medical College of Wisconsin (MCW)
    - **Contact:** yasefa@mcw.edu
    - **GitHub repository:** [MCWComputationalBiologyLab](https://github.com/MCWComputationalBiologyLab)
    - **Version:** 0.1.0 (development)

    ---

    **Disclaimer:** This tool is intended for research use only and has not
    been validated for clinical use.
    """
)