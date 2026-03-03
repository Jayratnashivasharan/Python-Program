import pandas as pd
df=pd.read_csv('data.csv')
minv=df['Pulse'].min()
maxv=df['Maxpulse'].max()
m1=df['Calories'].min()
m2=df['Calories'].max()
#print(df['Pulse'])
print("min valuepulse",minv)
print("max valuemaxpulse",maxv)
print("min valuecalories",m1)
print("max valuemaxcalories",m2)

