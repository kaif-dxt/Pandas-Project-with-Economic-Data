import pandas as pd 
df=pd.read_csv("world_economy_100.csv", index_col="country")

country=input("Enter the name of a country: ").strip().title() 
try:
    print(df.loc[country])
except KeyError:
    print(f"{country} is not in the database")
