import pandas as pd 

df=pd.read_csv("world_economy_100.csv")

trade_surplus=df[df["export_sales_usd"] > df["import_sales_usd"]]
trade_deficit=df[df["import_sales_usd"] > df["export_sales_usd"]]
country1=df[(df["export_sales_usd"] >= 9.228027e+12) |
            (df["import_sales_usd"] <=6.356068e+10 )].head(10)

country2=df[(df["export_sales_usd"] >= 9.228027e+12) &
            (df["import_sales_usd"] <=6.356068e+10 )].tail(10)
 
#print(trade_surplus)
#print(trade_deficit)
#print(country1)
print(country2)