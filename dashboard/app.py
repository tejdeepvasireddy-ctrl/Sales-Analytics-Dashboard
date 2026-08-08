from pathlib import Path
import sys

import dash
import dash_bootstrap_components as dbc

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from dashboard.callbacks import register_callbacks
from dashboard.data_loader import build_filter_options, load_sales_data
from dashboard.layout import build_layout


app = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    title="Sales Analytics Dashboard",
    suppress_callback_exceptions=True,
)
app.server = app.server


DATA = load_sales_data()
FILTERS = build_filter_options(DATA)

app.layout = build_layout(DATA, FILTERS)
register_callbacks(app, DATA)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8050)
