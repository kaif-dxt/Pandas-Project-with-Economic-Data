import pandas as pd 

df=pd.read_csv("world_economy_100.csv") 
trade_surplus=df[df["export_sales_usd"] > df["import_sales_usd"]]
trade_deficit=df[df["import_sales_usd"] > df["export_sales_usd"]]

#print(df.mean(numeric_only=True)) 
#print(df.sum(numeric_only=True)) 
#print(df.min(numeric_only=True))
#print(df.max(numeric_only=True))
#print(df.std(numeric_only=True))


#print(df["export_sales_usd"].mean()) 
#print(df["export_sales_usd"].sum()) 
#print(df["export_sales_usd"].min())
#print(df["export_sales_usd"].max())
#print(df["export_sales_usd"].std()) 

#print(df["import_sales_usd"].mean()) 
#print(df["import_sales_usd"].sum()) 
#print(df["import_sales_usd"].min())
#print(df["import_sales_usd"].max())
#print(df["import_sales_usd"].std())

print(trade_surplus["export_sales_usd"].mean()) 
print(trade_surplus["export_sales_usd"].sum()) 
print(trade_surplus["export_sales_usd"].min())
print(trade_surplus["export_sales_usd"].max())
print(trade_surplus["export_sales_usd"].std())

print(trade_surplus["import_sales_usd"].mean()) 
print(trade_surplus["import_sales_usd"].sum()) 
print(trade_surplus["import_sales_usd"].min())
print(trade_surplus["import_sales_usd"].max())
print(trade_surplus["import_sales_usd"].std()) 

print(trade_deficit["export_sales_usd"].mean()) 
print(trade_deficit["export_sales_usd"].sum()) 
print(trade_deficit["export_sales_usd"].min())
print(trade_deficit["export_sales_usd"].max())
print(trade_deficit["export_sales_usd"].std())

print(trade_deficit["import_sales_usd"].mean()) 
print(trade_deficit["import_sales_usd"].sum()) 
print(trade_deficit["import_sales_usd"].min())
print(trade_deficit["import_sales_usd"].max())
print(trade_deficit["import_sales_usd"].std())