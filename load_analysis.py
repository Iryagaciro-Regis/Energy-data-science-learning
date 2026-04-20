import pandas as pd
data = {'day':['day  1','day 2','day 3','day 4','day 5','day 6','day 7','day 8','day 9','day 10'],'load_mw':[120,114,210,132,113,321,221,102,400,119]}
df = pd.DataFrame(data)

#find the average of loads in 10 days
avg = df['load_mw'].mean()
print(f'average_load is {avg}mw')

#find the peak_load in all 10 days
peak_load = df['load_mw'].max()
print(f'peak_load is {peak_load}mw')

#filtering data for founding loads above 120
print(df[df['load_mw']>120]) 