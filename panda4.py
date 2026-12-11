import pandas as pd

df=pd.read_csv("world_economy_100.csv")
#print(df["country_code"].to_string())
#print(df["country"].to_string())
#print(df["gdp_usd"].to_string())
#print(df["gdp_year"].to_string())
#print(df["export_sales_usd"].to_string())
#print(df["export_year"].to_string())
#print(df["import_sales_usd"].to_string())
#print(df["import_year"].to_string())

print(df.iloc[0:90:22, 0:2])

