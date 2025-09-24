import plotly.express as px
import plotly.graph_objects as go

def line(df, x, y, color=None, title=None):
    """Tạo line chart với Plotly"""
    fig = px.line(df, x=x, y=y, color=color, title=title)
    return fig

def equity_curve(df, x="Date", y="equity", title="Equity Curve"):
    """Tạo equity curve chart"""
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df[x], y=df[y], mode='lines', name='Equity'))
    fig.update_layout(title=title, xaxis_title="Date", yaxis_title="Equity")
    return fig
