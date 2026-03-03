import pandas as pd
data={
    'num': [32,43,23,31,22]
}
df = pd.DataFrame(data)
print(df)
print(df['num'].mean())
print(df['num'].median())
print(df['num'].mode())
