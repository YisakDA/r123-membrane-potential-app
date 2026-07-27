"""
src/theme.py

Shared visual styling for the R123 Membrane Potential Converter.
Call apply_theme() once near the top of every page, immediately after
st.set_page_config().
"""

import streamlit as st


PALETTE = {
    "navy": "#102A43",
    "blue": "#246BFD",
    "teal": "#0E9384",
    "cyan": "#23B5D3",
    "purple": "#7457D9",
    "coral": "#F26B5B",
    "ink": "#183B56",
    "muted": "#5D7083",
    "border": "#DCE6EE",
    "surface": "#FFFFFF",
    "canvas": "#F4F8FB",
}


def apply_theme() -> None:
    """Inject the shared fonts and CSS design system."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&family=IBM+Plex+Mono:wght@400;500&display=swap');

        :root {
            --r123-navy: #102A43;
            --r123-blue: #246BFD;
            --r123-teal: #0E9384;
            --r123-cyan: #23B5D3;
            --r123-purple: #7457D9;
            --r123-coral: #F26B5B;
            --r123-ink: #183B56;
            --r123-muted: #5D7083;
            --r123-border: #DCE6EE;
            --r123-surface: #FFFFFF;
            --r123-canvas: #F4F8FB;
            --r123-shadow: 0 12px 34px rgba(16, 42, 67, 0.08);
        }

        html, body, [class*="css"] {
            font-family: 'DM Sans', sans-serif;
        }

        .stApp {
            color: var(--r123-ink);
            background:
                radial-gradient(circle at 88% 3%, rgba(35, 181, 211, 0.11), transparent 22rem),
                radial-gradient(circle at 8% 22%, rgba(116, 87, 217, 0.07), transparent 24rem),
                linear-gradient(180deg, #F9FCFE 0%, var(--r123-canvas) 100%);
        }

        [data-testid="stAppViewContainer"] > .main {
            background: transparent;
        }

        .block-container {
            max-width: 1220px;
            padding-top: 2rem;
            padding-bottom: 4rem;
        }

        .stMarkdown p, .stMarkdown li, label, .stCaption,
        [data-testid="stMetricLabel"], [data-testid="stMetricValue"] {
            font-family: 'DM Sans', sans-serif;
        }

        h1, h2, h3, h4 {
            font-family: Calibri, 'Segoe UI', Arial, sans-serif !important;
            color: var(--r123-navy) !important;
            letter-spacing: -0.012em;
        }

        h1 {
            font-size: clamp(2.15rem, 4vw, 3.65rem) !important;
            line-height: 1.07 !important;
            font-weight: 800 !important;
        }

        h2 {
            font-size: clamp(1.55rem, 2.5vw, 2.15rem) !important;
            font-weight: 700 !important;
            margin-top: 1.75rem !important;
        }

        h3 {
            font-size: 1.2rem !important;
            font-weight: 700 !important;
        }

        a {
            color: var(--r123-blue);
        }

        code, [data-testid="stDataFrame"] {
            font-family: 'IBM Plex Mono', monospace !important;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background:
                linear-gradient(180deg, rgba(255,255,255,0.98), rgba(243,248,251,0.98));
            border-right: 1px solid var(--r123-border);
        }

        section[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
            padding-top: 1.2rem;
        }

        section[data-testid="stSidebar"] [data-testid="stSidebarNav"]::before {
            content: "R123  /  ΔΨ";
            display: block;
            margin: 0.25rem 1rem 1.25rem;
            padding: 0.85rem 1rem;
            border-radius: 14px;
            color: white;
            font-family: Calibri, 'Segoe UI', Arial, sans-serif;
            font-size: 1rem;
            font-weight: 800;
            letter-spacing: 0.02em;
            background: linear-gradient(135deg, #102A43, #0E9384);
            box-shadow: 0 8px 22px rgba(14, 147, 132, 0.18);
        }

        section[data-testid="stSidebar"] [data-testid="stSidebarNavLink"] {
            border-radius: 10px;
            margin: 0.15rem 0.65rem;
            min-height: 2.65rem;
            font-weight: 600;
        }

        section[data-testid="stSidebar"] [data-testid="stSidebarNavLink"]:hover {
            background: rgba(14, 147, 132, 0.08);
        }

        section[data-testid="stSidebar"] [aria-current="page"] {
            background: rgba(14, 147, 132, 0.12) !important;
            color: var(--r123-teal) !important;
        }

        /* Native Streamlit bordered containers become elevated panels. */
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background: rgba(255, 255, 255, 0.94);
            border: 1px solid var(--r123-border);
            border-radius: 18px;
            box-shadow: 0 8px 24px rgba(16, 42, 67, 0.055);
        }

        /* Buttons */
        .stButton > button,
        .stDownloadButton > button,
        [data-testid="stPageLink"] a {
            min-height: 2.8rem;
            border-radius: 10px;
            font-family: 'DM Sans', sans-serif;
            font-weight: 700;
            border: 1px solid rgba(14, 147, 132, 0.34);
            transition: transform 140ms ease, box-shadow 140ms ease, border-color 140ms ease;
        }

        .stButton > button:hover,
        .stDownloadButton > button:hover,
        [data-testid="stPageLink"] a:hover {
            transform: translateY(-1px);
            box-shadow: 0 8px 18px rgba(16, 42, 67, 0.10);
            border-color: var(--r123-teal);
        }

        .stButton > button[kind="primary"] {
            color: #FFFFFF;
            border: 0;
            background: linear-gradient(135deg, #0E9384, #246BFD);
            box-shadow: 0 10px 22px rgba(14, 147, 132, 0.22);
        }

        /* File uploader */
        [data-testid="stFileUploaderDropzone"] {
            min-height: 150px;
            border: 1.5px dashed #8EB6C3;
            border-radius: 16px;
            background: linear-gradient(145deg, rgba(14,147,132,0.055), rgba(36,107,253,0.035));
        }

        [data-testid="stFileUploaderDropzone"] button {
            border-radius: 9px;
            font-weight: 700;
        }

        /* Metrics */
        [data-testid="stMetric"] {
            height: 100%;
            padding: 1rem 1.05rem;
            border: 1px solid var(--r123-border);
            border-radius: 14px;
            background: rgba(255,255,255,0.9);
            box-shadow: 0 5px 16px rgba(16,42,67,0.045);
        }

        [data-testid="stMetricValue"] {
            color: var(--r123-navy);
            font-weight: 750;
            font-size: 1.45rem;
        }

        [data-testid="stMetricLabel"] {
            color: var(--r123-muted);
            font-weight: 650;
        }

        /* Alerts */
        [data-testid="stAlert"] {
            border-radius: 13px;
            border-width: 1px;
            box-shadow: 0 5px 16px rgba(16, 42, 67, 0.035);
        }

        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 0.35rem;
            padding: 0.28rem;
            border-radius: 12px;
            background: #EAF1F5;
        }

        .stTabs [data-baseweb="tab"] {
            height: 2.6rem;
            border-radius: 9px;
            font-weight: 700;
        }

        .stTabs [aria-selected="true"] {
            background: white !important;
            box-shadow: 0 3px 10px rgba(16, 42, 67, 0.08);
        }

        /* Expanders */
        [data-testid="stExpander"] {
            border: 1px solid var(--r123-border);
            border-radius: 13px;
            background: rgba(255,255,255,0.9);
            overflow: hidden;
        }

        [data-testid="stExpander"] summary {
            font-weight: 700;
            color: var(--r123-navy);
        }

        /* Tables and plots */
        [data-testid="stDataFrame"] {
            border: 1px solid var(--r123-border);
            border-radius: 13px;
            overflow: hidden;
        }

        [data-testid="stPlotlyChart"] {
            border: 1px solid var(--r123-border);
            border-radius: 16px;
            background: rgba(255,255,255,0.96);
            padding: 0.25rem;
            box-shadow: 0 7px 22px rgba(16,42,67,0.05);
        }

        hr {
            border-color: var(--r123-border) !important;
        }

        /* Reusable custom components */
        .r123-page-header {
            margin-bottom: 1.45rem;
        }

        .r123-eyebrow {
            display: inline-flex;
            align-items: center;
            gap: 0.45rem;
            padding: 0.38rem 0.72rem;
            border: 1px solid rgba(14,147,132,0.2);
            border-radius: 999px;
            color: var(--r123-teal);
            background: rgba(14,147,132,0.07);
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0.075em;
            text-transform: uppercase;
        }

        .r123-page-title {
            margin: 0.7rem 0 0.55rem;
            font-family: Calibri, 'Segoe UI', Arial, sans-serif;
            font-size: clamp(2rem, 4vw, 3.25rem);
            line-height: 1.08;
            font-weight: 800;
            color: var(--r123-navy);
            letter-spacing: -0.015em;
        }

        .r123-page-lead {
            max-width: 790px;
            margin: 0;
            color: var(--r123-muted);
            font-size: 1.08rem;
            line-height: 1.72;
        }

        .r123-hero {
            position: relative;
            overflow: hidden;
            padding: clamp(1.6rem, 4vw, 3.3rem);
            border: 1px solid rgba(255,255,255,0.2);
            border-radius: 26px;
            color: white;
            background:
                radial-gradient(circle at 83% 12%, rgba(35,181,211,0.38), transparent 17rem),
                radial-gradient(circle at 68% 108%, rgba(116,87,217,0.35), transparent 22rem),
                linear-gradient(135deg, #0B2239 0%, #114B5F 52%, #0E9384 100%);
            box-shadow: 0 22px 58px rgba(16,42,67,0.20);
        }

        .r123-hero::after {
            content: "";
            position: absolute;
            width: 240px;
            height: 240px;
            right: -90px;
            top: -80px;
            border: 1px solid rgba(255,255,255,0.16);
            border-radius: 48% 52% 40% 60%;
            transform: rotate(25deg);
        }

        .r123-hero-kicker {
            display: inline-flex;
            padding: 0.4rem 0.75rem;
            border-radius: 999px;
            color: #D9FFFA;
            background: rgba(255,255,255,0.11);
            border: 1px solid rgba(255,255,255,0.15);
            font-size: 0.77rem;
            font-weight: 800;
            letter-spacing: 0.08em;
            text-transform: uppercase;
        }

        .r123-hero h1 {
            max-width: 820px;
            margin: 1rem 0 0.8rem;
            color: #FFFFFF !important;
            font-family: 'DM Sans', sans-serif !important;
            font-weight: 700 !important;
            letter-spacing: -0.015em;
        }

        .r123-hero p {
            max-width: 760px;
            margin: 0;
            color: rgba(255,255,255,0.82);
            font-size: 1.08rem;
            line-height: 1.7;
        }

        .r123-hero-meta {
            display: flex;
            flex-wrap: wrap;
            gap: 0.65rem;
            margin-top: 1.35rem;
        }

        .r123-hero-meta span {
            padding: 0.48rem 0.7rem;
            border-radius: 9px;
            background: rgba(255,255,255,0.10);
            border: 1px solid rgba(255,255,255,0.13);
            color: rgba(255,255,255,0.92);
            font-size: 0.83rem;
            font-weight: 650;
        }

        .r123-section-intro {
            margin: 2.4rem 0 1rem;
        }

        .r123-section-intro h2 {
            margin: 0 0 0.35rem !important;
        }

        .r123-section-intro p {
            margin: 0;
            max-width: 760px;
            color: var(--r123-muted);
            line-height: 1.65;
        }

        .r123-card {
            height: 100%;
            padding: 1.25rem;
            border: 1px solid var(--r123-border);
            border-radius: 16px;
            background: rgba(255,255,255,0.92);
            box-shadow: 0 7px 24px rgba(16,42,67,0.055);
        }

        .r123-card-accent {
            width: 42px;
            height: 4px;
            margin-bottom: 0.95rem;
            border-radius: 4px;
            background: linear-gradient(90deg, var(--r123-teal), var(--r123-blue));
        }

        .r123-card h3 {
            margin: 0 0 0.45rem !important;
            font-size: 1.05rem !important;
        }

        .r123-card p {
            margin: 0;
            color: var(--r123-muted);
            line-height: 1.55;
            font-size: 0.93rem;
        }

        .r123-step {
            height: 100%;
            padding: 1.15rem;
            border: 1px solid var(--r123-border);
            border-radius: 15px;
            background: rgba(255,255,255,0.9);
        }

        .r123-step-number {
            display: inline-grid;
            place-items: center;
            width: 32px;
            height: 32px;
            margin-bottom: 0.8rem;
            border-radius: 9px;
            color: white;
            background: linear-gradient(135deg, var(--r123-teal), var(--r123-blue));
            font-family: Calibri, 'Segoe UI', Arial, sans-serif;
            font-size: 0.83rem;
            font-weight: 800;
        }

        .r123-step strong {
            display: block;
            margin-bottom: 0.3rem;
            color: var(--r123-navy);
        }

        .r123-step p {
            margin: 0;
            color: var(--r123-muted);
            font-size: 0.9rem;
            line-height: 1.5;
        }

        .r123-process {
            display: grid;
            place-items: center;
            min-height: 255px;
            padding: 1.1rem;
            border: 1px solid rgba(14,147,132,0.18);
            border-radius: 18px;
            text-align: center;
            background: linear-gradient(145deg, rgba(14,147,132,0.08), rgba(36,107,253,0.055));
        }

        .r123-process-icon {
            display: grid;
            place-items: center;
            width: 76px;
            height: 76px;
            margin: 0 auto 0.8rem;
            border-radius: 24px;
            color: white;
            background: linear-gradient(135deg, var(--r123-purple), var(--r123-teal));
            box-shadow: 0 12px 26px rgba(116,87,217,0.20);
            font-size: 1.2rem;
            font-family: 'IBM Plex Mono', monospace;
            font-weight: 500;
        }

        .r123-process strong {
            color: var(--r123-navy);
            font-family: Calibri, 'Segoe UI', Arial, sans-serif;
        }

        .r123-process p {
            margin: 0.45rem 0 0;
            color: var(--r123-muted);
            font-size: 0.88rem;
            line-height: 1.5;
        }

        .r123-note {
            padding: 1rem 1.1rem;
            border-left: 4px solid var(--r123-teal);
            border-radius: 0 12px 12px 0;
            color: var(--r123-ink);
            background: rgba(14,147,132,0.07);
        }

        .r123-note strong {
            color: var(--r123-navy);
        }

        .r123-inline-specs {
            display: flex;
            flex-wrap: wrap;
            gap: 0.55rem;
            margin: 0.5rem 0 1rem;
        }

        .r123-inline-specs span {
            padding: 0.45rem 0.68rem;
            border: 1px solid var(--r123-border);
            border-radius: 999px;
            color: var(--r123-muted);
            background: rgba(255,255,255,0.85);
            font-size: 0.82rem;
            font-weight: 650;
        }

        .r123-footer {
            margin-top: 3rem;
            padding-top: 1.1rem;
            border-top: 1px solid var(--r123-border);
            color: var(--r123-muted);
            font-size: 0.82rem;
            text-align: center;
        }

        @media (max-width: 760px) {
            .block-container {
                padding-top: 1.2rem;
                padding-left: 1rem;
                padding-right: 1rem;
            }

            .r123-hero {
                border-radius: 20px;
            }

            .r123-page-lead,
            .r123-hero p {
                font-size: 0.98rem;
            }

            [data-testid="stHorizontalBlock"] {
                gap: 0.75rem;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
