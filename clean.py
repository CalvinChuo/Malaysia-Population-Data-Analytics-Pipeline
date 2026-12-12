import pandas as pd
from IPython.display import display

#Want to exclude overall and both for analysis later
df = pd.read_csv('output.csv',na_values=['overall','both'])
#pd.set_option('display.max_rows',None)

#Clean data by removing null value
df = df.dropna()
df = df.reset_index(drop=True)

#print(df.dtypes)
df['date'] = pd.to_datetime(df['date'])

df['age'] = df['age'].str.partition('-')[0]
df['age'] = df['age'].str.partition('+')[0]
df.columns = df.columns.str.strip()

df['age'] = pd.to_numeric(df['age'])

df = df.rename(columns={'age':'age_starts', 'population':"population('000)"})

#df = df.set_index(['date','ethnicity'])
df.index = range(1, len(df) + 1)
df = df.reset_index(names=['population_id'])
df = df.drop_duplicates()

display(df.dtypes)

#Export as csv file
try:
    df.to_csv('output_structured.csv',index=False)
    print('Export successfullly')
except:
    print('Cant export')
