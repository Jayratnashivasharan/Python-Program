import pandas as pd

# Create DataFrame add a col age
df = pd.DataFrame({
    'height': [165, 165, 164, 158, 167, 160, 158, 165],
    'weight': [63.5, 64, 63.5, 54, 63.5, 62, 64, 64],
    
}, index=['Steve', 'Ria', 'Nivi', 'Jane', 'Kate', 'Lucy', 'Ram', 'Niki'])
df['age']= [20, 22, 22, 21, 23, 22, 20, 21]
# Count unique values in each column using nunique()
print(df)

n = df.nunique()

print("Number of unique values in each column:\n", n)

