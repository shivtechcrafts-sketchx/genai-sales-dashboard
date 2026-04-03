import plotly.express as px

def revenue_trend(df):
    d = df.groupby('date')['revenue'].sum().reset_index()
    return px.line(d, x='date', y='revenue', title="Revenue Trend")

def top_products_plot(df):
    d = df.groupby('product')['revenue'].sum().reset_index()
    return px.bar(d, x='product', y='revenue', color='product')

def region_distribution(df):
    d = df.groupby('region')['revenue'].sum().reset_index()
    return px.pie(d, names='region', values='revenue')

def scatter_plot(df):
    return px.scatter(df, x='units_sold', y='revenue', color='product')