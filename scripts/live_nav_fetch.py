import requests

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url)

print(response.status_code)

data = response.json()

print(type(data))

print(data)

# Task 4: Fetch live mutual fund NAV data