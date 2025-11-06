import pandas as pd
import numpy as np

# Sample dictionary and labels
exam_data = {
    'name': ['Anastasia', 'Dima', 'Katherine', 'James', 'Emily','Michael',
             'Matthew', 'Laura', 'Kevin', 'Jonas'],
    'score': [12.5, 9, 16.5, np.nan, 9, 20, 14.5, np.nan, 8, 19],
    'attempts': [1, 3, 2, 3, 2, 3, 1, 1, 2, 1],
    'qualify': ['yes', 'no', 'yes', 'no', 'no', 'yes', 'yes', 'no', 'no', 'yes']
}
labels = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']

# i) Create and display DataFrame with specified index labels
df = pd.DataFrame(exam_data, index=labels)
print("Original DataFrame:")
print(df)

print("\n" + "="*50 + "\n")

# ii) Change the name 'James' to 'Suresh' in 'name' column
df.loc[df['name'] == 'James', 'name'] = 'Suresh'
print("After changing 'James' to 'Suresh':")
print(df)

print("\n" + "="*50 + "\n")

# iii) Insert a new column (for example: 'city')
df['city'] = ['NY', 'LA', 'Chicago', 'Houston', 'Phoenix', 'Dallas', 'Miami', 'Boston', 'Seattle', 'Denver']
print("After inserting new column 'city':")
print(df)

print("\n" + "="*50 + "\n")

# iv) Get list of DataFrame column headers
columns_list = df.columns.tolist()
print("List of DataFrame column headers:")
print(columns_list)

print("\n" + "="*50 + "\n")

# v) Get list from DataFrame index labels (since question repeats column headers, showing index as well)
index_list = df.index.tolist()
print("List of DataFrame index labels:")
print(index_list)
