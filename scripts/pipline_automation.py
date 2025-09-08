import json
import requests

url = "http://localhost:8000/bulk_embed"
data_path = "datasets/auto_demo.json"

with open(data_path,'r') as file:
    data = json.load(file)


resp = requests.post(url=url, json=data)
print(resp.text)