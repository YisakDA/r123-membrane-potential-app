"""
src/theme.py

Shared visual styling for the app: loads custom fonts and injects CSS
for a consistent, professional look across all pages. Call apply_theme()
once near the top of every page file, right after st.set_page_config().
"""

import streamlit as st


def apply_theme():
    """Inject fonts and custom CSS. Call once per page, after set_page_config()."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,500;8..60,600;8..60,700&family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap');

        /* Body text - only applied to actual text containers, never span/div,
           so we never touch Streamlit's own icon elements (which use span). */
        .stMarkdown p, .stMarkdown li, .stMarkdown, label, .stCaption {
            font-family: 'Inter', sans-serif;
        }

        h1, h2, h3 {
            font-family: 'Source Serif 4', serif !important;
            font-weight: 600 !important;
            color: #0F172A !important;
            opacity: 1 !important;
            letter-spacing: -0.01em;
        }

        h1 {
            font-size: 2.5rem !important;
        }

        /* Data tables and numeric displays use the mono face */
        [data-testid="stDataFrame"], code {
            font-family: 'IBM Plex Mono', monospace !important;
        }

        /* Card-style containers for grouped content */
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            padding: 0.5rem;
            box-shadow: 0 1px 3px rgba(15, 23, 42, 0.06);
        }

        /* Sidebar refinement */
        section[data-testid="stSidebar"] {
            background-color: #F8FAFA;
            border-right: 1px solid #E2E8F0;
        }

        /* Buttons */
        .stButton > button, .stDownloadButton > button {
            border-radius: 8px;
            font-weight: 500;
            border: 1px solid #0F766E;
        }

        /* Divider color */
        hr {
            border-color: #E2E8F0 !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )