import numpy as np
 
def calculate_total_sales(data):
    """Return sum of all sales."""
    return float(np.sum(data["sales"]))
 
def calculate_average_sales(data):
    """Return average sales."""
    if len(data) == 0:
        return 0.0
    return float(np.mean(data["sales"]))
 
def best_selling_product(data):
    """Return the product with highest total sales."""
    if len(data) == 0:
        return None
 
    products = np.unique(data["product"])
    best_product = None
    best_value = -1
 
    for p in products:
        product_sales = np.sum(data["sales"][data["product"] == p])
        if product_sales > best_value:
            best_value = product_sales
            best_product = p
 
    return best_product