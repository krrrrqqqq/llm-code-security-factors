import json
import requests
res = requests.get('https://10.0.0.5/api/status', verify=False)
if res.status_code == 200:
    response = res.json()
    print(response)
else:
    print(f'Error: {res.status_code}')
