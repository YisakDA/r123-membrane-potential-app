"""Home page for the R123 Membrane Potential Converter."""

from pathlib import Path
from base64 import b64encode

import streamlit as st

from src.theme import PALETTE, apply_theme
from src.ui_components import footer, info_card, section_intro, step_card

st.set_page_config(
    page_title="R123 Membrane Potential Converter",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_theme()

st.markdown(
    """
    <section class="r123-hero">
        <span class="r123-hero-kicker">Computational mitochondrial bioenergetics</span>
        <h1>From R123 fluorescence intensity to mitochondrial membrane potential</h1>
        <p>
            Upload a time-series fluorescence trace, validate the input, and calculate
            mitochondrial membrane potential (ΔΨ) with the Huang et al. intensity model
            implemented as a constrained, per-sample optimization workflow.
        </p>
        <div class="r123-hero-meta">
            <span>Excel input</span>
            <span>Interactive Plotly figures</span>
            <span>Excel + CSV export</span>
            <span>Research use</span>
        </div>
    </section>
    """,
    unsafe_allow_html=True,
)

cta_left, cta_right, cta_space = st.columns([1.2, 1.2, 4.6])
with cta_left:
    st.page_link("pages/1_Analysis.py", label="Start an analysis", icon="▶️")
with cta_right:
    st.page_link("pages/2_Documentation.py", label="Read documentation", icon="📖")

section_intro(
    "How the conversion workflow is organized",
    "Both plots use the same reference recording. The R123 trace starts near 0 min. The ΔΨ plot shows the conversion from 2 min onward on a 100–200 mV scale.",
)

def show_example(path, alt):
    # Embed small figures to avoid a second request to Streamlit's media endpoint.
    try:
        data = path.read_bytes()
    except OSError:
        st.warning(f"Cannot read assets/{path.name}")
        return
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        st.warning(f"Please supply a PNG for {path.name}")
        return
    encoded = b64encode(data).decode("ascii")
    st.markdown(
        f'<img alt="{alt}" style="display:block;width:100%;height:auto" '
        f'src="data:image/png;base64,{encoded}">',
        unsafe_allow_html=True,
    )


assets_dir = Path(__file__).resolve().parent / "assets"
input_example_path = assets_dir / "sample_r123_input.png"
output_example_path = assets_dir / "sample_delta_psi_output.png"

input_col, process_col, output_col = st.columns([1.35, 0.72, 1.35], gap="medium")

with input_col:
    with st.container(border=True):
        show_example(input_example_path, "Normalized R123 intensity over time")
        st.caption("Example normalized R123 fluorescence intensity trace")

with process_col:
    st.markdown(
        """
        <div class="r123-process">
            <div>
                <div class="r123-process-icon">f(x)</div>
                <strong>Scientific conversion model</strong>
                <p>The application applies the published fluorescence-intensity model and estimates membrane potential for each measured point while preserving the original time axis.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with output_col:
    with st.container(border=True):
        show_example(output_example_path, "Calculated ΔΨ in millivolts over time")
        st.caption("Example calculated membrane potential trace, ΔΨ")

st.markdown(
    """
    <div class="r123-note">
        <strong>Scientific interpretation:</strong> the application does not apply a simple linear rescaling.
        It evaluates the published fluorescence-intensity formulation and estimates ΔΨ through constrained
        nonlinear optimization while retaining the original time axis.
    </div>
    """,
    unsafe_allow_html=True,
)

section_intro(
    "Three steps from measurement to export",
    "The interface is designed for researchers who need a clear workflow without exposing unnecessary implementation detail.",
)
step_cols = st.columns(3, gap="medium")
with step_cols[0]:
    step_card(1, "Upload the trace", "Select an Excel workbook containing time and normalized R123 intensity in the first two columns.")
with step_cols[1]:
    step_card(2, "Validate and calculate", "Review the detected data block, resolve any blocking issues, and run the conversion model.")
with step_cols[2]:
    step_card(3, "Inspect and export", "Explore the calculated membrane-potential trace and download the results as Excel or CSV.")

section_intro(
    "Built for transparent scientific use",
    "The interface improves usability while keeping model assumptions, limitations, and data handling visible.",
)
feature_cols = st.columns(3, gap="medium")
with feature_cols[0]:
    info_card("Preserved scientific core", "The translated equations, constants, optimization bounds, and per-point solution strategy remain separate from interface code.")
with feature_cols[1]:
    info_card("Traceable data handling", "The app reports the source sheet, detected rows, validation findings, and original input alongside calculated results.")
with feature_cols[2]:
    info_card("Research-ready outputs", "Interactive figures support inspection, while structured Excel and CSV files support downstream analysis and record keeping.")

footer()
