"""Shared Plotly styling and chart builders."""

from collections.abc import Sequence

import plotly.graph_objects as go

from src.theme import PALETTE


PLOT_TEMPLATE = {
    "layout": {
        "font": {"family": "Calibri, Segoe UI, Arial, sans-serif", "color": PALETTE["ink"]},
        "paper_bgcolor": "rgba(0,0,0,0)",
        "plot_bgcolor": "#FFFFFF",
        "hoverlabel": {"font": {"family": "Calibri, Segoe UI, Arial, sans-serif"}},
        "xaxis": {
            "gridcolor": "#E8EFF4",
            "linecolor": "#C9D7E1",
            "zerolinecolor": "#C9D7E1",
            "title_font": {"color": PALETTE["muted"]},
            "tickfont": {"color": PALETTE["muted"]},
        },
        "yaxis": {
            "gridcolor": "#E8EFF4",
            "linecolor": "#C9D7E1",
            "zerolinecolor": "#C9D7E1",
            "title_font": {"color": PALETTE["muted"]},
            "tickfont": {"color": PALETTE["muted"]},
        },
    }
}


def line_figure(
    x: Sequence,
    y: Sequence,
    *,
    name: str,
    title: str,
    x_title: str,
    y_title: str,
    color: str,
    height: int = 420,
    fill: bool = False,
    y_range: tuple[float, float] | None = None,
) -> go.Figure:
    """Build a consistently styled scientific line plot."""
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=x,
            y=y,
            mode="lines",
            name=name,
            line={"color": color, "width": 2.6},
            fill="tozeroy" if fill else None,
            fillcolor="rgba(14,147,132,0.07)" if fill else None,
            hovertemplate=(
                f"{x_title}: %{{x:.3g}}<br>{y_title}: %{{y:.4g}}<extra>{name}</extra>"
            ),
        )
    )
    fig.update_layout(
        template=PLOT_TEMPLATE,
        title={"text": title, "x": 0.02, "xanchor": "left"},
        xaxis_title=x_title,
        yaxis_title=y_title,
        height=height,
        margin={"l": 30, "r": 20, "t": 64, "b": 30},
        showlegend=False,
        hovermode="x unified",
    )
    if y_range is not None:
        fig.update_yaxes(range=list(y_range))
    return fig
