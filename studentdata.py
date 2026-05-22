import pandas as pd

df = pd.read_csv("students.csv")
print(df)
print(df.head(2))
print(df.tail(3))
print(df.columns)
print(df["name"])
print(df["marks"])
print(df["marks"].mean())
print(df["marks"].min())
print(df["marks"].max())
print(df[df["marks"]>80])
df.loc[len(df)] = ["Hasan", 25, 87, "A", "Pass"]
df["Status"] = df["marks"].apply(lambda x: "Pass" if x >= 70 else "Fail" )
print(df)
