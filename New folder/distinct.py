import pandas as pd

# Create DataFrame
df = pd.DataFrame({
    'height': [165, 165, 164, 158, 167, 160, 158, 165],
    'weight': [63.5, 64, 63.5, 54, 63.5, 62, 64, 64],
    'age': [20, 22, 22, 21, 23, 22, 20, 21]
}, index=['Steve', 'Ria', 'Nivi', 'Jane', 'Kate', 'Lucy', 'Ram', 'Niki'])

# Count unique values in 'height' column using unique()
n = len(pd.unique(df['height']))
n1 = len(pd.unique(df['weight']))

print("Number of unique values in 'height':", n)
print("Number of unique values in 'weight':", n1)
