# UI Redesign Notes

## Scope

This update modernizes the Streamlit interface without changing the scientific conversion equations, model constants, data loader, validation rules, or export calculations.

## Main changes

- Added a unified biomedical design system in `src/theme.py`.
- Added reusable interface components in `src/ui_components.py`.
- Added shared Plotly chart styling in `src/plots.py`.
- Rebuilt the Home page with a research-grade hero section, clear calls to action, an illustrative R123-to-ΔΨ workflow figure, workflow cards, and scientific-use messaging.
- Reorganized the Analysis page into four visible stages: upload, validate, calculate, and export.
- Added a downloadable example input workbook.
- Added source-data summary metrics, tabbed data/figure views, friendly errors, solver progress, automatic result-axis scaling, and stale-result protection when the uploaded file changes.
- Reorganized Documentation into focused tabs while preserving the scientific assumptions, limitations, and verification status.
- Rebuilt the About page with researcher, project, design-principle, citation, and disclaimer sections.
- Updated `.streamlit/config.toml` to match the new visual identity.

## Scientific files verified unchanged

- `src/membrane_model.py`
- `src/data_loader.py`
- `src/validation.py`
- `src/export.py`

## Checks completed

- Python compilation completed successfully for `app.py`, `pages/`, `src/`, and `tests/`.
- All 16 existing automated tests passed.

## Local review

```powershell
.\venv\Scripts\Activate.ps1
python -m streamlit run app.py
```

Inspect the Home, Analysis, Documentation, and About pages at desktop and narrow browser widths before publishing.

- Updated all interface and chart titles to use Calibri with Segoe UI and Arial fallbacks.
