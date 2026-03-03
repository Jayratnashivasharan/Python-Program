import pandas as pd

df = pd.read_csv('data.csv')

print(df.to_string())
print(df)
#Tip: use to_string() to print the entire DataFrame.
