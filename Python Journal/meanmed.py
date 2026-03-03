import pandas as pd

# Create a DataFrame
df = pd.DataFrame({'A': [1, 2, 3, 4],
'B': [5, 6, 7, 8],
'C': [9, 10, 11, 12]})

# Calculate the mean and median of column A
mean_A = df['A'].mean()
median_A = df['A'].median()

# Print the results
print('Mean of column A:', mean_A)
print('Median of column A:', median_A)

# Output:
# Mean of column A: 2.5
# Median of column A: 2.5
