"""Reusable page-level UI components for the Streamlit interface."""

from html import escape

import streamlit as st


def page_header(eyebrow: str, title: str, description: str) -> None:
    """Render a consistent page heading."""
    st.markdown(
        f"""
        <div class="r123-page-header">
            <span class="r123-eyebrow">{escape(eyebrow)}</span>
            <div class="r123-page-title">{escape(title)}</div>
            <p class="r123-page-lead">{escape(description)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section_intro(title: str, description: str) -> None:
    """Render a compact section heading and description."""
    st.markdown(
        f"""
        <div class="r123-section-intro">
            <h2>{escape(title)}</h2>
            <p>{escape(description)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def info_card(title: str, description: str) -> None:
    """Render a simple feature or information card."""
    st.markdown(
        f"""
        <div class="r123-card">
            <div class="r123-card-accent"></div>
            <h3>{escape(title)}</h3>
            <p>{escape(description)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def step_card(number: int, title: str, description: str) -> None:
    """Render a numbered workflow step."""
    st.markdown(
        f"""
        <div class="r123-step">
            <span class="r123-step-number">{number:02d}</span>
            <strong>{escape(title)}</strong>
            <p>{escape(description)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def footer() -> None:
    """Render the shared research-use footer."""
    st.markdown(
        """
        <div class="r123-footer">
            R123 Membrane Potential Converter · Research and educational use only · Not validated for clinical use
        </div>
        """,
        unsafe_allow_html=True,
    )
