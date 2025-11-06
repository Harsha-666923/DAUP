import pandas as pd

# i) Create and display a one-dimensional Series
data = [10, 20, 30, 40, 50]
series = pd.Series(data)
print("Pandas Series:")
print(series)

print("="*30)

# ii) Convert Pandas Series to Python list and display its type
py_list = series.tolist()
print("Converted to Python list:", py_list)
print("Type of converted object:", type(py_list))
