import requests

scheme_codes = [
    119551,  # SBI Bluechip
    120503,  # ICICI Bluechip
    118632,  # Nippon Large Cap
    119092,  # Axis Bluechip
    120841   # Kotak Bluechip
]

for code in scheme_codes:

    print("\n====================")
    print("Scheme Code:", code)
    print("====================")

    url = "https://api.mfapi.in/mf/" + str(code)

    response = requests.get(url)

    print("Status Code:", response.status_code)

    data = response.json()

    print("Data Type:", type(data))

    print("Keys:", data.keys())