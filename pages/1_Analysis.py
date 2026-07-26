"""
pages/1_Analysis.py

Analysis page: upload an Excel file, validate it, preview the data,
and (in a later phase) run the membrane-potential conversion model.
"""

import streamlit as st
import plotly.graph_objects as go

from src.theme import apply_theme
from src.data_loader import load_time_intensity_data
from src.validation import validate_time_intensity
from src.membrane_model import convert_intensity_to_membrane_potential
from src.export import build_excel_export, build_csv_export

st.set_page_config(page_title="Analysis", page_icon="🔬", layout="wide")

apply_theme()

st.title("Analysis")

st.markdown(
    """
    Upload an Excel file containing R123 fluorescence intensity data.
    The app will use the **first sheet** of the workbook and the
    **first two columns** on that sheet, which are expected to contain
    Time (seconds) and normalized R123 intensity.
    """
)

uploaded_file = st.file_uploader(
    "Upload Excel file (.xlsx)",
    type=["xlsx"],
    help="The first sheet and first two columns will be used.",
)

if uploaded_file is None:
    st.info("👆 Upload a file to begin.")
    st.stop()

# --- Load ---
with st.spinner("Reading uploaded file..."):
    load_result = load_time_intensity_data(uploaded_file)

if not load_result.success:
    st.error(f"❌ Could not load this file.\n\n{load_result.message}")
    st.stop()

st.success(f"✅ {load_result.message}")

df = load_result.data

# --- Validate ---
validation_result = validate_time_intensity(df)

if validation_result.errors:
    st.error(
        "❌ The uploaded data has the following issue(s) and cannot be analyzed:\n\n"
        + "\n".join(f"- {e}" for e in validation_result.errors)
    )
    st.stop()

if validation_result.warnings:
    st.warning(
        "⚠️ The uploaded data has the following non-blocking issue(s):\n\n"
        + "\n".join(f"- {w}" for w in validation_result.warnings)
    )

st.success(f"✅ Data validated: {validation_result.n_rows} rows, no blocking issues found.")

# --- Preview table ---
st.subheader("Data Preview")
st.dataframe(df, width="stretch", height=300)

# --- Initial plot: Intensity vs Time ---
st.subheader("R123 Intensity vs. Time")

fig = go.Figure()
fig.add_trace(
    go.Scatter(
        x=df["Time"],
        y=df["Intensity"],
        mode="lines",
        name="R123 Intensity",
        line=dict(color="magenta"),
    )
)
fig.update_layout(
    xaxis_title="Time (s)",
    yaxis_title="Normalized R123 Intensity",
    height=450,
)

st.plotly_chart(fig, width="stretch")

# --- Run analysis ---
st.subheader("Run Analysis")

st.caption(
    "Runs the membrane-potential model. Each data point is solved "
    "independently via constrained optimization."
)

if st.button("▶️ Run Membrane-Potential Analysis", type="primary"):
    progress_text = st.empty()
    progress_bar = st.progress(0)

    def _run_real_model(intensity_series):
        # Run the real optimizer with a visible progress indicator,
        # since ~500 independent solves can take a noticeable amount
        # of time.
        from src.membrane_model import _objective_function
        from scipy.optimize import minimize

        values = list(intensity_series)
        mv_results = []
        for i, obs in enumerate(values):
            result = minimize(
                _objective_function,
                x0=(3.824, 160),
                args=(obs, 4.49, 310.15, 8.314e-3, 1e-6, 0.096484, 1000, 1, 1, 0.33),
                method="L-BFGS-B",
                bounds=((1e-3, 1e2), (0, 250)),
            )
            if not result.success:
                raise RuntimeError(
                    f"Optimization failed at row {i} (intensity={obs}): {result.message}"
                )
            mv_results.append(result.x[1])
            if i % 10 == 0 or i == len(values) - 1:
                progress_bar.progress((i + 1) / len(values))
                progress_text.text(f"Solving point {i + 1} of {len(values)}...")
        return mv_results

    with st.spinner("Running model - this may take a minute for ~500 points..."):
        mv_values = _run_real_model(df["Intensity"])

    progress_text.empty()
    progress_bar.empty()

    results_df = df.copy()
    results_df["Membrane_Potential_mV"] = mv_values

    st.session_state["results_df"] = results_df
    st.success(f"✅ Analysis complete. Processed {len(results_df)} rows.")

# --- Results (only shown after the button has been clicked at least once) ---
if "results_df" in st.session_state:
    results_df = st.session_state["results_df"]

    st.subheader("Results Preview")
    st.dataframe(results_df, width="stretch", height=300)

    st.subheader("Membrane Potential vs. Time")
    fig_results = go.Figure()
    fig_results.add_trace(
        go.Scatter(
            x=results_df["Time"],
            y=results_df["Membrane_Potential_mV"],
            mode="lines",
            name="Membrane Potential",
            line=dict(color="magenta"),
        )
    )
    fig_results.update_layout(
        xaxis_title="Time (s)",
        yaxis_title="Membrane Potential (mV)",
        yaxis_range=[90, 185],
        height=450,
    )
    st.plotly_chart(fig_results, width="stretch")

    st.subheader("Download Results")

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

    col1, col2 = st.columns(2)
    with col1:
        st.download_button(
            label="⬇️ Download Excel (.xlsx)",
            data=excel_bytes,
            file_name=f"{base_name}_membrane_potential_results.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )
    with col2:
        st.download_button(
            label="⬇️ Download CSV",
            data=csv_bytes,
            file_name=f"{base_name}_membrane_potential_results.csv",
            mime="text/csv",
        )
