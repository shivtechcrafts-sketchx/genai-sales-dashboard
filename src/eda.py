import plotly.express as px

def revenue_trend(df):
    d = df.groupby('date')['revenue'].sum().reset_index()
    fig = px.line(d, x='date', y='revenue', title="Revenue Trend")
    fig.show()

def product_performance(df):
    d = df.groupby('product')['revenue'].sum().reset_index()
    fig = px.bar(d, x='product', y='revenue', color='product',
                 title="Product Performance")
    fig.show()

def region_analysis(df):
    d = df.groupby('region')['revenue'].sum().reset_index()
    fig = px.pie(d, names='region', values='revenue',
                 title="Revenue by Region")
    fig.show()

def correlation(df):
    fig = px.scatter(df, x='units_sold', y='revenue',
                     color='product',
                     title="Units Sold vs Revenue")
    fig.show()