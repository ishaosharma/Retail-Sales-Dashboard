import numpy as np
 
def clean_data(data):
    """Fix missing values, convert types, and return cleaned structured array."""
 
    cleaned = data.copy()
 
    # Clean sales column
    cleaned["sales"] = np.where(cleaned["sales"] == "", "0", cleaned["sales"])
    cleaned["sales"] = cleaned["sales"].astype(float)
 
    # Clean product/store empty strings
    cleaned["product"] = np.where(cleaned["product"] == "", "Unknown", cleaned["product"])
    cleaned["store"] = np.where(cleaned["store"] == "", "Unknown", cleaned["store"])
 
    return cleaned