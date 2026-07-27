"""Scientific and practical documentation for the converter."""

import streamlit as st

from src.theme import apply_theme
from src.ui_components import footer, info_card, page_header, section_intro

st.set_page_config(
    page_title="Documentation | R123 Converter",
    page_icon="📖",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_theme()

page_header(
    "Documentation",
    "Understand the data, model workflow, and limitations",
    "Use this reference to prepare an input workbook, interpret validation messages, understand the output structure, and evaluate the scientific scope of the conversion.",
)

summary_cols = st.columns(3, gap="medium")
with summary_cols[0]:
    info_card("Input", "An Excel workbook with time in column A and normalized R123 intensity in column B on the first sheet.")
with summary_cols[1]:
    info_card("Calculation", "A constrained nonlinear optimization is solved independently for every measured intensity value.")
with summary_cols[2]:
    info_card("Output", "The original time and intensity values plus calculated mitochondrial membrane potential in millivolts.")

section_intro(
    "Documentation sections",
    "Open the tabs below for practical instructions and scientific context.",
)

input_tab, workflow_tab, validation_tab, science_tab, troubleshooting_tab = st.tabs(
    ["Input & output", "Workflow", "Validation", "Scientific notes", "Troubleshooting"]
)

with input_tab:
    st.markdown(
        """
        ### Required input format

        - **File type:** Excel workbook (`.xlsx`)
        - **Sheet used:** the **first sheet** in the workbook, by position
        - **Columns used:** the **first two columns** only; additional columns are ignored
        - **Column A:** Time, in **seconds**
        - **Column B:** normalized R123 fluorescence intensity, dimensionless

        Raw laboratory files may contain metadata or text rows before the numeric trace. The loader scans columns A and B and uses the first continuous block in which both values are numeric. You do not need to delete a short preamble manually.

        ### Output columns

        | Column | Description | Units |
        |---|---|---|
        | `Time` | Original time values from the uploaded file | seconds |
        | `Intensity` | Original normalized R123 intensity | dimensionless |
        | `Membrane_Potential_mV` | Calculated mitochondrial membrane potential | millivolts (mV) |

        The downloadable Excel workbook also includes:

        - **Original Input:** the extracted Time and Intensity data before analysis
        - **Metadata:** input filename, source sheet, processing date/time, number of rows processed, and validation warnings
        """
    )

with workflow_tab:
    st.markdown(
        """
        ### Analysis workflow

        1. Upload an `.xlsx` workbook on the **Analysis** page.
        2. The app reads the first sheet and locates the continuous numeric Time/Intensity block in columns A and B.
        3. Review the detected source sheet, row count, data preview, intensity range, and input figure.
        4. Resolve blocking validation errors. Non-blocking warnings may be reviewed before proceeding.
        5. Select **Run membrane-potential analysis**.
        6. The application solves a separate constrained optimization problem for every intensity value.
        7. Inspect the result summary, interactive ΔΨ figure, and complete results table.
        8. Download a multi-sheet Excel workbook or a CSV table.

        Larger files take proportionally longer because the solver runs independently for each data point. The progress bar reports the current point during calculation.
        """
    )

with validation_tab:
    st.markdown(
        """
        ### Blocking checks

        The analysis does not run when the detected data contain:

        - Missing or non-numeric values within the selected numeric block
        - Infinite values
        - Fewer than two data points
        - Missing required `Time` or `Intensity` columns after extraction

        ### Non-blocking checks

        The application reports a warning, but still permits analysis, when it detects:

        - Duplicated time values
        - Time values that are not monotonically increasing

        The validation layer does not silently delete, interpolate, smooth, reorder, or otherwise modify measurements. Correct the source workbook and upload it again when a blocking issue is reported.
        """
    )

with science_tab:
    st.markdown(
        """
        ### Model purpose

        The converter estimates mitochondrial membrane potential, ΔΨ, from measured Rhodamine-123 fluorescence intensity. For each measured intensity value, the model solves a constrained nonlinear optimization problem for the dye concentration outside the mitochondria and the membrane potential that best reproduce the observation.

        The Python implementation is based on the intensity model described by Huang et al., *Annals of Biomedical Engineering* (2007) and was translated from the original MATLAB scripts retained in the project reference folder.
        """
    )

    with st.expander("Scientific implementation status", expanded=True):
        st.markdown(
            """
            - The formulas, constants, initial guess, bounds, and per-sample optimization structure were translated from the MATLAB source.
            - Function-level checks and automated tests confirm key implementation details and physically plausible output ranges.
            - A formal, documented, point-by-point numeric comparison against MATLAB-generated output for the same full dataset has **not yet been completed**.
            """
        )

    with st.expander("Important limitations"):
        st.markdown(
            """
            - **First-sheet/first-two-column assumption:** data arranged elsewhere in a workbook are not used.
            - **Independent time points:** the model does not impose smoothness or temporal dependence between consecutive measurements.
            - **Heart-tissue-fit parameters:** the intensity constants (`k0`, `k1`, `k2`, `k3`) are heart-tissue fit parameters from Huang et al. Applying them to other tissues requires scientific justification.
            - **Research status:** the tool is not validated for clinical decision-making.
            """
        )

with troubleshooting_tab:
    with st.expander("The app cannot find numeric Time/Intensity data", expanded=True):
        st.markdown(
            "Check that the first sheet contains numeric time and intensity values in columns A and B. The loader does not search later sheets or other column pairs."
        )

    with st.expander("The analysis appears slow"):
        st.markdown(
            "This is expected for larger datasets because each intensity value requires an independent optimization. Use the progress indicator to confirm that the calculation is advancing."
        )

    with st.expander("A missing or infinite value error appears"):
        st.markdown(
            "Open the source workbook and inspect the detected rows in columns A and B for blanks, text, formula errors such as `#DIV/0!`, or infinite values."
        )

    with st.expander("Results are pinned near a bound or look implausible"):
        st.markdown(
            "Review the corresponding intensity values in the source data. Repeated estimates near 0 or 250 mV may indicate that the optimizer cannot adequately fit those observations within the current model bounds."
        )

    with st.expander("The plotted trace does not match the intended experiment"):
        st.markdown(
            "Verify the source sheet name, detected row range, data-preview table, and input plot. The app always uses the first sheet and first two columns."
        )

st.markdown(
    """
    <div class="r123-note">
        <strong>Research-use reminder:</strong> inspect the detected input and consider the documented tissue-specific assumptions before interpreting calculated membrane-potential values.
    </div>
    """,
    unsafe_allow_html=True,
)

footer()
