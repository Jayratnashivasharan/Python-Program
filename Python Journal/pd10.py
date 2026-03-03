import pandas as pd
df = pd.read_csv("peoples.csv", parse_dates=["Date of birth"])
print(df.info())
