import pandas as pd
from dash import Dash, html, dcc
import plotly.express as px

# Read processed data
df = pd.read_csv("formatted_sales_data.csv")

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Group sales by date
sales_by_date = df.groupby("Date")["Sales"].sum().reset_index()

# Create line chart
fig = px.line(
    sales_by_date,
    x="Date",
    y="Sales",
    title="Pink Morsel Sales Over Time",
    labels={
        "Date": "Date",
        "Sales": "Total Sales"
    }
)

# Create Dash app
app = Dash(__name__)

app.layout = html.Div([
    html.H1("Soul Foods Sales Visualiser"),

    dcc.Graph(
        figure=fig
    )
])

# Run app
if __name__ == "__main__":
    app.run(debug=True)
    