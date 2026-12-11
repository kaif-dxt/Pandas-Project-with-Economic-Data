import pandas as pd

df=pd.read_csv("world_economy_100.csv")

#data_cleant=df.drop(columns=["export_year", "import_year"])
#data1=df.dropna(subset=["export_sales_usd"])

df=df.drop_duplicates()
print(df)
