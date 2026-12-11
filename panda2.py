import pandas as pd 

price={"Day 1": 168, "Day 2": 270, "Day 3": 325}
series=pd.Series(price)

series.loc["Day 3"] +=500

print(series[series >200])