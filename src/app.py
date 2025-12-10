import sys
import os
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
 
# -------------------------------------------------------------------
# FIX IMPORT PATH
# -------------------------------------------------------------------
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.append(ROOT_DIR)
 
from src.io_helper import load_csv_as_structured_array
from src.cleaning import clean_data
from src.analysis import (
    calculate_total_sales,
    calculate_average_sales,
    best_selling_product,
)
from src.plots import plot_sales_over_time, plot_top_products
 
# -------------------------------------------------------------------
# Inject Custom CSS for Professional UI
# -------------------------------------------------------------------
st.markdown("""
<style>
 
    /* Whole App Background */
    .stApp {
        background-color: #f5f7fa;
    }
 
    /* Header Bar */
    .dashboard-header {
        #background: linear-gradient(90deg, #1e88e5, #42a5f5);
        padding: 18px;
        border-radius: 10px;
        margin-bottom: 15px;
        box-shadow: 0px 3px 10px rgba(0,0,0,0.15);
        text-align: center;
        border: 1px solid #007BFF;
    }
 
    .dashboard-header h1 {
        # color: white !important;
        color: #007BFF;
        font-weight: 700;
        font-size: 40px;
        margin: 0;
    }
 
    /* Metric cards styling */
    .stMetric {
        background-color: white;
        padding: 15px;
        border-radius: 12px;
        box-shadow: 0px 2px 8px rgba(0,0,0,0.1);
        text-align: center;
    }
 
    /* Section titles */
    .section-title {
        color: #1e88e5;
        font-size: 28px;
        font-weight: 700;
        margin-top: 20px;
    }
 
</style>
""", unsafe_allow_html=True)
 
 
# ---------------------------------------------------------
# Streamlit Setup
# ---------------------------------------------------------
st.set_page_config(page_title="Retail Sales Dashboard", layout="wide")
 
# Header Section
st.markdown("""
<div class="dashboard-header">
    <h1> "Retail Sales Dashboard"</h1>
</div>
""", unsafe_allow_html=True)
 
 
# ---------------------------------------------------------
# Initialize session_state variables
# ---------------------------------------------------------
if "data" not in st.session_state:
    st.session_state["data"] = None
 
if "cleaned_data" not in st.session_state:
    st.session_state["cleaned_data"] = None
 
 
# ---------------------------------------------------------
# Sidebar
# ---------------------------------------------------------
st.sidebar.header("Controls") 
 
uploaded = st.sidebar.file_uploader(
    "Upload CSV (columns: date, store, product, sales)",
    type=["csv"],
    key="fileUploader",
)
 
# Load sample
# if st.sidebar.button("Load sample data (data/sample_sales.csv)"):
if st.sidebar.button("Load sample data"):
    sample_path = os.path.join(ROOT_DIR, "data", "sample_sales.csv")
    st.session_state["data"] = load_csv_as_structured_array(sample_path)
    st.session_state["cleaned_data"] = clean_data(st.session_state["data"])
    st.sidebar.success("Sample loaded.")
 
 
# If uploaded
if uploaded is not None:
    st.session_state["data"] = load_csv_as_structured_array(uploaded)
    st.session_state["cleaned_data"] = clean_data(st.session_state["data"])
    st.sidebar.success("File uploaded successfully.")
 
 
# ---------------------------------------------------------
# Main Logic
# ---------------------------------------------------------
if st.session_state["cleaned_data"] is None:
    st.write("Upload a CSV or click **Load sample data** in the sidebar.")
    st.stop()
 
data = st.session_state["cleaned_data"]
 
# ---------------------------------------------------------
# Summary Cards
# ---------------------------------------------------------
total_sales = calculate_total_sales(data)
avg_sales = calculate_average_sales(data)
best_product = best_selling_product(data)
 
st.subheader("Key Metrics")
 
col1, col2, col3 = st.columns(3)
 
with col1:
    st.metric("Total Sales", f"{total_sales:.2f}")
 
with col2:
    st.metric("Avg Sales / Day", f"{avg_sales:.2f}")
 
with col3:
    st.metric("Best Product", best_product)
 
 
st.write("---")
 
 
# ---------------------------------------------------------
# Filters
# ---------------------------------------------------------
st.subheader("Filters")
 
stores = np.unique(data["store"])
products = np.unique(data["product"])
 
store_filter = st.selectbox("Filter by Store", ["All"] + list(stores))
product_filter = st.selectbox("Filter by Product", ["All"] + list(products))
 
filtered_data = data
 
if store_filter != "All":
    filtered_data = filtered_data[filtered_data["store"] == store_filter]
 
if product_filter != "All":
    filtered_data = filtered_data[filtered_data["product"] == product_filter]
 
 
# ---------------------------------------------------------
# Charts
# ---------------------------------------------------------
st.markdown('<div class="section-title">Sales Over Time</div>', unsafe_allow_html=True)
fig1 = plot_sales_over_time(filtered_data)
st.pyplot(fig1)
 
st.markdown('<div class="section-title">Top Products</div>', unsafe_allow_html=True)
fig2 = plot_top_products(filtered_data)
st.pyplot(fig2) 