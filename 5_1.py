import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Sample dataset
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Score': [85, 92, 78, 90, 88],
    'Attempts': [1, 3, 2, 2, 1]
}

# Create DataFrame
df = pd.DataFrame(data)

# 1. Line plot of Scores
plt.figure(figsize=(8,5))
plt.plot(df['Name'], df['Score'], marker='o', color='blue')
plt.title('Scores of Students')
plt.xlabel('Name')
plt.ylabel('Score')
plt.grid(True)
plt.show()

# 2. Bar plot of Attempts
plt.figure(figsize=(8,5))
plt.bar(df['Name'], df['Attempts'], color='orange')
plt.title('Number of Attempts')
plt.xlabel('Name')
plt.ylabel('Attempts')
plt.show()

# 3. Scatter plot: Attempts vs Score
plt.figure(figsize=(8,5))
plt.scatter(df['Attempts'], df['Score'], color='green', s=100)
plt.title('Attempts vs Score')
plt.xlabel('Attempts')
plt.ylabel('Score')
plt.grid(True)
plt.show()

# 4. Histogram of Scores
plt.figure(figsize=(8,5))
plt.hist(df['Score'], bins=5, color='purple', edgecolor='black')
plt.title('Distribution of Scores')
plt.xlabel('Score')
plt.ylabel('Frequency')
plt.show()

# 5. Pie chart of Attempts
plt.figure(figsize=(6,6))
plt.pie(df['Attempts'], labels=df['Name'], autopct='%1.1f%%', startangle=140)
plt.title('Proportion of Attempts by Students')
plt.show()
