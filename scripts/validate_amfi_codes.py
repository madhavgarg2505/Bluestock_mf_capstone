import pandas as pd

fund_master = pd.read_csv("data/raw/01_fund_master.csv")
nav_history = pd.read_csv("data/raw/02_nav_history.csv")

fund_codes = set(fund_master["amfi_code"])
nav_codes = set(nav_history["amfi_code"])

missing_codes = fund_codes - nav_codes

print("Total fund_master codes:", len(fund_codes))
print("Total nav_history codes:", len(nav_codes))

print("\nMissing Codes:")
print(missing_codes)

print("\nNumber of Missing Codes:")
print(len(missing_codes))