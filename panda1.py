import pandas as pd 

data1=[1,2,3,4,5,6,7,8,9,10]
data2=[1.5, 2.5, 3.5, 4.5, 5.5]
data3=["A","B","C","D","E"]
data4=[True, False]

series1=pd.Series(data1, index=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h','i', 'j'])
series2=pd.Series(data2)
series3=pd.Series(data3)
series4=pd.Series(data4)

series1.loc['c']=200

print(series1.iloc[9])
print(series1[series1 <200])


