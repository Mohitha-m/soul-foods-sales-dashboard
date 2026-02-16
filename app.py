from dash import Dash, html, dcc
import plotly.express as px
import pandas as pd

# -------------------------
# Sample Pink Morsel sales
# -------------------------
df = pd.DataFrame({
    "date": [
        "2021-01-01", "2021-01-05", "2021-01-10", "2021-01-14",
        "2021-01-15", "2021-01-16", "2021-01-20", "2021-01-25"
    ],
    "sales": [120, 150, 130, 160, 200, 220, 210, 230]
})

df['date'] = pd.to_datetime(df['date'])
df = df.sort_values(by='date')

# Add a column for period (before/after price increase)
df['Period'] = df['date'].apply(lambda x: 'Before Jan 15' if x < pd.to_datetime("2021-01-15") else 'After Jan 15')

# -------------------------
# Calculate average sales per period
# -------------------------
avg_before = df[df['Period'] == 'Before Jan 15']['sales'].mean()
avg_after = df[df['Period'] == 'After Jan 15']['sales'].mean()

if avg_after > avg_before:
    conclusion = "Sales were higher after the price increase."
elif avg_after < avg_before:
    conclusion = "Sales were higher before the price increase."
else:
    conclusion = "Sales were about the same before and after the price increase."

# -------------------------
# Create line chart
# -------------------------
fig = px.line(
    df,
    x='date',
    y='sales',
    color='Period',
    title='Pink Morsel Sales Over Time',
    labels={'date': 'Date', 'sales': 'Sales ($)'},
    markers=True
)

# Add vertical line for price increase
fig.add_shape(
    type="line",
    x0=pd.to_datetime("2021-01-15"),
    x1=pd.to_datetime("2021-01-15"),
    y0=df['sales'].min(),
    y1=df['sales'].max(),
    line=dict(color="red", width=2, dash="dash")
)

fig.add_annotation(
    x=pd.to_datetime("2021-01-15"),
    y=df['sales'].max(),
    text="Price Increase",
    showarrow=False,
    yanchor="bottom",
    xanchor="left",
    font=dict(color="red")
)

# -------------------------
# Dash app layout
# -------------------------
app = Dash(__name__)

app.layout = html.Div(children=[
    html.H1(children='Soul Foods Sales Visualiser', style={"textAlign": "center"}),

    html.Div(children='''
        Sales trend for Pink Morsel before and after the price increase on Jan 15, 2021
    ''', style={"textAlign": "center", "fontSize": "18px", "marginBottom": "20px"}),

    dcc.Graph(
        id='sales-line-chart',
        figure=fig
    ),

    html.Div(children=f"💡 {conclusion}", style={"textAlign": "center", "fontSize": "20px", "marginTop": "20px", "color": "green"})
])

# -------------------------
# Run the app
# -------------------------
if __name__ == '__main__':
    app.run(debug=True)

