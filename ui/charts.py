import plotly.graph_objects as go

def plot_chart(df):
    fig = go.Figure()

    fig.add_trace(go.Scatter(x=df.index, y=df['Close'], name='Price'))

    if 'MA50' in df:
        fig.add_trace(go.Scatter(x=df.index, y=df['MA50'], name='MA50'))

    if 'MA200' in df:
        fig.add_trace(go.Scatter(x=df.index, y=df['MA200'], name='MA200'))

    fig.update_layout(template="plotly_dark")

    return fig