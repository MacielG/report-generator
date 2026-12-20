# Report Generator

A small **Dash (Plotly) web app** that turns an uploaded Excel spreadsheet into a set of charts automatically — built to explore survey-style data (demographics and income) without writing plotting code for every file.

## What it does

1. **Upload** an `.xlsx` file through the drag-and-drop area.
2. The data is loaded with pandas and preprocessed (`data_processing.py`): empty columns are dropped, missing values are forward-filled, and known survey columns (in French, from the original dataset) are typed as categories, with income ranges normalized.
3. `visualizations.py` builds Plotly figures: histograms for the demographic columns and a bar chart of income distribution.
4. The charts are rendered in the page, with a status line reporting how many graphs were generated.

There is also an `analytics.py` module with descriptive statistics and a **PCA analysis** (scikit-learn). **Note:** that module is currently *not* wired into the Dash interface — it can be imported and used separately.

## Running it

```bash
pip install -r requirements.txt
python app.py
```

Then open the local Dash server address in your browser and upload a spreadsheet.

## Stack

Python · Dash · dash-bootstrap-components · Plotly · pandas · scikit-learn · openpyxl

## Honest status

Study project from 2024, kept as a working example of spreadsheet-to-dashboard automation. The preprocessing is tailored to the original survey's column names; other spreadsheets may need adjustments in `data_processing.py` and `visualizations.py`.

## License

Free for study purposes. Please keep the credits if you reuse it.
