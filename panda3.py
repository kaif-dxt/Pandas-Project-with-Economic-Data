import pandas as pd 

data={"Name": ["Robert", "Albert", "Hilbert"],
      "Age": [22, 23, 24]}
df=pd.DataFrame(data, index=["Shareholder1", "Shareholder2", "Shareholder3"])


df["Job"] =["Full time investor", "Day trader", "Student"]

new_row=pd.DataFrame([{"Name": "Kilbert", "Age": 28, "Job": "Quant"}, {
    "Name":"Fielo", "Age": 76, "Job": "Retired Doctor"
     }], index=["Shareholder4", "Shareholder5"])
df=pd.concat([df, new_row])

print(df)