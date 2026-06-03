import pandas as pd

df = pd.read_csv("data/raw/01_fund_master.csv")

print(df.columns)

print("Number of Fund Houses:")
print(df["fund_house"].nunique())

print("\nFund Houses:")
print(df["fund_house"].unique())

print("Number of Categories:")
print(df["category"].nunique())

print("\nCategories :")
print(df["category"].unique())

print("Number of Sub-Categories:")
print(df["sub_category"].nunique())

print("\nSub-Categories :")
print(df["sub_category"].unique())


print("Number of Risk-Categories:")
print(df["risk_category"].nunique())

print("\nRisk-Categories:")
print(df["risk_category"].unique())