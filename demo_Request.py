import requests
import pandas as pd

response = requests.get("https://jsonplaceholder.typicode.com/users")
response = requests.get("https://jsonplaceholder.typicode.com/users")
info=response.json()
# print(info)

info2=pd.DataFrame(info)
print(info2)
