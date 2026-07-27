"""Project, researcher, and citation information."""

import streamlit as st

from src.theme import apply_theme
from src.ui_components import footer, info_card, page_header, section_intro

st.set_page_config(
    page_title="About | R123 Converter",
    page_icon="ℹ️",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_theme()

page_header(
    "About the project",
    "A focused research tool for R123 fluorescence analysis",
    "The application translates an established MATLAB analysis workflow into an accessible, browser-based interface for research and educational use.",
)

profile_col, project_col = st.columns([1.05, 1.6], gap="large")

with profile_col:
    with st.container(border=True):
        st.markdown("### Researcher")
        st.markdown("**Yisak D. Asefa**")
        st.caption("Biomedical Engineering Researcher")
        st.markdown(
            """
            **Laboratory**  
            MCW Computational Biology Laboratory

            **Institution**  
            Medical College of Wisconsin

            **Contact**  
            [yasefa@mcw.edu](mailto:yasefa@mcw.edu)

            **GitHub organization**  
            [MCW Computational Biology Laboratory](https://github.com/MCWComputationalBiologyLab)
            """
        )

with project_col:
    with st.container(border=True):
        st.markdown("### Project summary")
        st.markdown(
            """
            The **R123 Membrane Potential Converter** accepts a time-series Rhodamine-123 fluorescence trace and calculates mitochondrial membrane potential, ΔΨ, using the fluorescence-intensity formulation described by Huang et al. and a constrained nonlinear optimization solved independently at each data point.

            The interface is implemented in Python and Streamlit. Data processing, validation, scientific calculations, plotting, and export functions are maintained as separate modules so that user-interface improvements do not silently alter the scientific model.
            """
        )
        st.markdown(
            """
            <div class="r123-inline-specs">
                <span>Version 0.1.0</span>
                <span>Python + Streamlit</span>
                <span>Plotly visualization</span>
                <span>Excel + CSV export</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

section_intro(
    "Design principles",
    "The project is intentionally narrow in scope and emphasizes transparency over unsupported claims.",
)
principle_cols = st.columns(3, gap="medium")
with principle_cols[0]:
    info_card("Scientific separation", "The model equations and optimizer remain isolated from page layout, theme, and component styling.")
with principle_cols[1]:
    info_card("Visible assumptions", "Input rules, validation findings, model limitations, and verification status are documented within the application.")
with principle_cols[2]:
    info_card("Accessible workflow", "Researchers can inspect the input, follow calculation progress, explore results, and export structured files without web-development knowledge.")


st.warning(
    "This application is intended for research and educational use only. It has not been validated for clinical diagnosis, patient monitoring, or treatment decisions.",
    icon="⚠️",
)

footer()
