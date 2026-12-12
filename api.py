import pandas as pd
import requests
response = requests.get('https://api.data.gov.my/data-catalogue?id=population_malaysia')

if response.status_code == 200:
    response=requests.get('https://api.data.gov.my/data-catalogue?id=population_malaysia')
    df = pd.DataFrame(response.json())

    print('Export successfully!')
    df.to_csv('output.csv', index=False)

else:
    print('Error: ',response.status_code)