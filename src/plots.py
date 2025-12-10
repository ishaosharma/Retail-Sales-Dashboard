import matplotlib.pyplot as plt
import numpy as np
 
def plot_sales_over_time(data):
    dates = np.unique(data["date"])
    totals = []
 
    for d in dates:
        totals.append(np.sum(data["sales"][data["date"] == d]))
 
    fig, ax = plt.subplots()
    ax.plot(dates, totals)
    ax.set_title("Sales Over Time")
    ax.set_xlabel("Date")
    ax.set_ylabel("Total Sales")
    fig.tight_layout()
    return fig
 
def plot_top_products(data):
    products = np.unique(data["product"])
    totals = []
 
    for p in products:
        totals.append(np.sum(data["sales"][data["product"] == p]))
 
    fig, ax = plt.subplots()
    ax.bar(products, totals)
    ax.set_title("Top Products")
    ax.set_xlabel("Product")
    ax.set_ylabel("Sales")
    fig.tight_layout()
    return fig
 