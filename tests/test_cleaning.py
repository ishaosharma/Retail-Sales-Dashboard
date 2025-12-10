# tests/test_cleaning.py
import numpy as np
from src.cleaning import safe_to_float, fill_missing, iqr_cap
 
def test_safe_to_float_and_nan():
    arr = ["1.0", "2", "", "abc", "5"]
    res = safe_to_float(arr)
    assert np.isnan(res[2])
    assert np.isnan(res[3])
    assert res[0] == 1.0
    assert res[4] == 5.0
 
def test_fill_missing():
    arr = np.array([1.0, np.nan, 3.0])
    out = fill_missing(arr, method="mean")
    assert out[1] == np.mean([1.0,3.0])
 
def test_iqr_cap():
    arr = np.array([1.,2.,3.,1000.])
    out = iqr_cap(arr)
    assert np.max(out) < 1000.
 
# tests/test_analysis.py
import numpy as np
from src.analysis import RetailAnalyzer
 
def test_total_and_top_product():
    dates = np.array(['2021-01-01','2021-01-01','2021-01-02'], dtype='datetime64[ns]')
    stores = np.array(['A','A','B'])
    products = np.array(['p1','p2','p1'])
    sales = np.array([10.0,20.0,30.0])
    an = RetailAnalyzer(dates, stores, products, sales)
    assert an.total_sales() == 60.0
    names, vals = an.top_products(1)
    assert names[0] == 'p1' and vals[0] == 40.0
 