"""Upload, validate, convert, visualize, and export R123 data."""

from io import BytesIO
import hashlib

from pathlib import Path
import streamlit as st

from src.data_loader import load_time_intensity_data
from src.export import build_csv_export, build_excel_export
from src.membrane_model import _objective_function
from src.plots import line_figure
from src.theme import PALETTE, apply_theme
from src.ui_components import footer, page_header, section_intro, step_card
from src.validation import validate_time_intensity

st.set_page_config(
    page_title="Analysis | R123 Converter",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_theme()

page_header(
    "Analysis workspace",
    "Convert an R123 fluorescence trace",
    "Upload a workbook, inspect the detected time-intensity data, run the constrained optimization model, and export the calculated mitochondrial membrane potential.",
)

workflow_cols = st.columns(4, gap="small")
with workflow_cols[0]:
    step_card(1, "Upload", "Choose an .xlsx workbook.")
with workflow_cols[1]:
    step_card(2, "Validate", "Review detected data and warnings.")
with workflow_cols[2]:
    step_card(3, "Calculate", "Run the per-point optimization.")
with workflow_cols[3]:
    step_card(4, "Export", "Download Excel or CSV results.")

section_intro(
    "1. Upload the source workbook",
    "The app reads the first sheet and extracts the first continuous numeric block from columns A and B as Time and Intensity.",
)

st.markdown(
    """
    <div class="r123-inline-specs">
        <span>Accepted format: .xlsx</span>
        <span>Column A: Time (s)</span>
        <span>Column B: Normalized intensity</span>
        <span>Additional columns ignored</span>
    </div>
    """,
    unsafe_allow_html=True,
)

sample_path = Path(__file__).resolve().parents[1] / "assets" / "Sample_Data.xlsx"
try:
    example_bytes = sample_path.read_bytes()
except OSError:
    example_bytes = None

upload_col, example_col = st.columns([3.25, 1], gap="medium")
with example_col:
    with st.container(border=True):
        if example_bytes:
            st.download_button(
                "Download sample data",
                data=example_bytes,
                file_name=sample_path.name,
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True,
            )
            use_sample = st.checkbox("Try sample data")
        else:
            use_sample = False
            st.caption("Sample unavailable. You can still upload your own workbook.")
with upload_col:
    uploaded_file = st.file_uploader(
        "Upload an R123 Excel workbook",
        type=["xlsx"], disabled=use_sample,
        help="The first sheet and first two columns are used. The app automatically locates the numeric data block.",
        label_visibility="visible",
    )
if use_sample:
    uploaded_file = BytesIO(example_bytes)
    uploaded_file.name = sample_path.name
    st.info("Using Sample_Data.xlsx. Clear Try sample data to use your own workbook.")

if uploaded_file is None:
    st.info("Upload an Excel workbook above to begin the analysis workflow.", icon="ℹ️")
    footer()
    st.stop()

uploaded_bytes = uploaded_file.getvalue()
upload_hash = hashlib.sha256(uploaded_bytes).hexdigest()
if st.session_state.get("active_upload_hash") != upload_hash:
    st.session_state["active_upload_hash"] = upload_hash
    st.session_state.pop("results_df", None)
    st.session_state.pop("results_upload_hash", None)

with st.spinner("Reading the workbook and locating the numeric data block..."):
    load_result = load_time_intensity_data(uploaded_file)

if not load_result.success:
    st.error(f"The workbook could not be loaded. {load_result.message}", icon="🚫")
    footer()
    st.stop()

df = load_result.data
validation_result = validate_time_intensity(df)

if validation_result.errors:
    formatted_errors = "\n".join(f"- {error}" for error in validation_result.errors)
    st.error(
        "The detected data cannot be analyzed until these issues are corrected:\n\n"
        + formatted_errors,
        icon="🚫",
    )
    footer()
    st.stop()

st.success(load_result.message, icon="✅")
if validation_result.warnings:
    formatted_warnings = "\n".join(f"- {warning}" for warning in validation_result.warnings)
    st.warning(
        "The data can be analyzed, but review these non-blocking findings:\n\n"
        + formatted_warnings,
        icon="⚠️",
    )

summary_cols = st.columns(4, gap="small")
summary_cols[0].metric("Data points", f"{len(df):,}")
summary_cols[1].metric("Source sheet", load_result.sheet_name)
summary_cols[2].metric("Time span", f"{df['Time'].min():.3g}–{df['Time'].max():.3g} s")
summary_cols[3].metric("Intensity range", f"{df['Intensity'].min():.3g}–{df['Intensity'].max():.3g}")

section_intro(
    "2. Inspect the detected input",
    "Confirm that the extracted rows and plotted trace match the intended experiment before running the model.",
)

plot_tab, preview_tab = st.tabs(["Input figure", "Data preview"])
with plot_tab:
    input_fig = line_figure(
        df["Time"],
        df["Intensity"],
        name="R123 intensity",
        title="Uploaded R123 fluorescence trace",
        x_title="Time (s)",
        y_title="Normalized R123 intensity",
        color=PALETTE["teal"],
        fill=True,
    )
    st.plotly_chart(
        input_fig,
        use_container_width=True,
        config={"displaylogo": False, "responsive": True},
    )
with preview_tab:
    st.dataframe(
        df,
        use_container_width=True,
        height=340,
        hide_index=True,
        column_config={
            "Time": st.column_config.NumberColumn("Time (s)", format="%.6g"),
            "Intensity": st.column_config.NumberColumn("R123 intensity", format="%.6g"),
        },
    )

section_intro(
    "3. Run the conversion model",
    "Each intensity value is solved independently using the original constrained optimization formulation. Numerical model parameters are not changed by the interface.",
)

with st.container(border=True):
    run_left, run_right = st.columns([2.8, 1.2], vertical_alignment="center")
    with run_left:
        st.markdown("**Ready to calculate mitochondrial membrane potential**")
        st.caption(
            f"This run will solve {len(df):,} independent optimization problems. "
            "Larger datasets take proportionally longer."
        )
    with run_right:
        run_clicked = st.button(
            "Run membrane-potential analysis",
            type="primary",
            use_container_width=True,
        )

if run_clicked:
    from scipy.optimize import minimize

    progress_text = st.empty()
    progress_bar = st.progress(0)
    values = list(df["Intensity"])
    mv_values = []

    try:
        for i, observed_intensity in enumerate(values):
            result = minimize(
                _objective_function,
                x0=(3.824, 160),
                args=(
                    observed_intensity,
                    4.49,
                    310.15,
                    8.314e-3,
                    1e-6,
                    0.096484,
                    1000,
                    1,
                    1,
                    0.33,
                ),
                method="L-BFGS-B",
                bounds=((1e-3, 1e2), (0, 250)),
            )
            if not result.success:
                raise RuntimeError(
                    f"Optimization failed at row {i + 1} "
                    f"(intensity={observed_intensity}): {result.message}"
                )
            mv_values.append(result.x[1])

            if i % 10 == 0 or i == len(values) - 1:
                fraction = (i + 1) / len(values)
                progress_bar.progress(fraction)
                progress_text.caption(
                    f"Solving data point {i + 1:,} of {len(values):,}"
                )
    except Exception as exc:
        progress_text.empty()
        progress_bar.empty()
        st.error(
            "The model did not complete successfully. No partial results were saved. "
            f"Technical detail: {exc}",
            icon="🚫",
        )
    else:
        progress_text.empty()
        progress_bar.empty()
        results_df = df.copy()
        results_df["Membrane_Potential_mV"] = mv_values
        st.session_state["results_df"] = results_df
        st.session_state["results_upload_hash"] = upload_hash
        st.success(
            f"Analysis complete. {len(results_df):,} data points were processed.",
            icon="✅",
        )

if (
    "results_df" in st.session_state
    and st.session_state.get("results_upload_hash") == upload_hash
):
    results_df = st.session_state["results_df"]

    section_intro(
        "4. Review and export the results",
        "Inspect the calculated range. The membrane-potential figure is displayed on a fixed 100 to 180 mV axis for consistency.",
    )

    result_cols = st.columns(4, gap="small")
    result_cols[0].metric("Calculated points", f"{len(results_df):,}")
    result_cols[1].metric(
        "Mean ΔΨ", f"{results_df['Membrane_Potential_mV'].mean():.1f} mV"
    )
    result_cols[2].metric(
        "Minimum ΔΨ", f"{results_df['Membrane_Potential_mV'].min():.1f} mV"
    )
    result_cols[3].metric(
        "Maximum ΔΨ", f"{results_df['Membrane_Potential_mV'].max():.1f} mV"
    )

    results_plot_tab, results_table_tab = st.tabs(["Membrane-potential figure", "Results table"])
    with results_plot_tab:
        result_fig = line_figure(
            results_df["Time"],
            results_df["Membrane_Potential_mV"],
            name="Membrane potential",
            title="Calculated mitochondrial membrane potential",
            x_title="Time (s)",
            y_title="Membrane potential, ΔΨ (mV)",
            y_range=(100, 180),
            color=PALETTE["purple"],
        )
        st.plotly_chart(
            result_fig,
            use_container_width=True,
            config={"displaylogo": False, "responsive": True},
        )
    with results_table_tab:
        st.dataframe(
            results_df,
            use_container_width=True,
            height=360,
            hide_index=True,
            column_config={
                "Time": st.column_config.NumberColumn("Time (s)", format="%.6g"),
                "Intensity": st.column_config.NumberColumn("R123 intensity", format="%.6g"),
                "Membrane_Potential_mV": st.column_config.NumberColumn(
                    "Membrane potential (mV)", format="%.6g"
                ),
            },
        )

    excel_bytes = build_excel_export(
        results_df=results_df,
        original_df=df,
        source_filename=uploaded_file.name,
        sheet_name_used=load_result.sheet_name,
        n_rows_processed=len(results_df),
        warnings=validation_result.warnings,
    )
    csv_bytes = build_csv_export(results_df)
    base_name = uploaded_file.name.rsplit(".", 1)[0]

    with st.container(border=True):
        st.markdown("**Download calculated results**")
        st.caption(
            "Excel includes results, original input, and processing metadata. CSV includes the calculated table only."
        )
        download_cols = st.columns(2, gap="medium")
        with download_cols[0]:
            st.download_button(
                "Download Excel workbook",
                data=excel_bytes,
                file_name=f"{base_name}_membrane_potential_results.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True,
            )
        with download_cols[1]:
            st.download_button(
                "Download CSV table",
                data=csv_bytes,
                file_name=f"{base_name}_membrane_potential_results.csv",
                mime="text/csv",
                use_container_width=True,
            )

footer()
