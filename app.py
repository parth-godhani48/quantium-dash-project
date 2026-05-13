import pandas as pd
from dash import Dash, html, dcc, Input, Output
import plotly.express as px

# Read CSV file
df = pd.read_csv("formatted_sales_data.csv")

# Convert date column
df["Date"] = pd.to_datetime(df["Date"])

# Convert region names to lowercase
df["Region"] = df["Region"].str.lower()

# Create Dash app
app = Dash(__name__)

# App Layout
app.layout = html.Div(className="container", children=[

    html.H1(
        "Soul Foods Sales Dashboard",
        className="title"
    ),

    html.P(
        "Pink Morsel Sales Visualisation by Region",
        className="subtitle"
    ),

    dcc.RadioItems(
        id="region-filter",
        options=[
            {"label": "All", "value": "all"},
            {"label": "North", "value": "north"},
            {"label": "South", "value": "south"},
            {"label": "East", "value": "east"},
            {"label": "West", "value": "west"},
        ],
        value="all",
        inline=True,
        className="radio-buttons"
    ),

    dcc.Graph(id="sales-chart")
])

# Callback to update graph
@app.callback(
    Output("sales-chart", "figure"),
    Input("region-filter", "value")
)

def update_chart(selected_region):

    if selected_region == "all":
        filtered_df = df
    else:
        filtered_df = df[df["Region"] == selected_region]

    # Group by date
    sales_by_date = (
        filtered_df.groupby("Date")["Sales"]
        .sum()
        .reset_index()
    )

    # Create line chart
    fig = px.line(
        sales_by_date,
        x="Date",
        y="Sales",
        markers=True,
        title=f"Sales Trend - {selected_region.title()} Region"
    )

    # Styling chart
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#f5f7fb",
        plot_bgcolor="white",
        font=dict(
            family="Arial",
            size=16,
            color="#111827"
        ),
        title_font=dict(
            size=24
        ),
        hovermode="x unified"
    )

    fig.update_traces(
        line=dict(
            width=4
        )
    )

    return fig

# Run App
if __name__ == "__main__":
    app.run(debug=True)