import numpy as np
import csv
 
def infer_column_names(file_obj):
    file_obj.seek(0)
    reader = csv.reader(file_obj)
    header = next(reader)
    file_obj.seek(0)
    return header
 
def row_generator(file_obj):
    file_obj.seek(0)
    reader = csv.reader(file_obj)
    next(reader)  # skip header
    for row in reader:
        yield row
 
def load_csv_as_structured_array(file):
    if hasattr(file, "read"):  
        file_obj = file
    else:
        file_obj = open(file, "r", encoding="utf-8")
 
    header = infer_column_names(file_obj)
    rows = list(row_generator(file_obj))
 
    dtype = []
    for col in header:
        if col.lower() == "sales":
            dtype.append((col, "f8"))
        else:
            dtype.append((col, "U100"))
 
    arr = np.array([tuple(r) for r in rows], dtype=dtype)
    return arr
 



