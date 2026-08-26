import pandas as pd

df = pd.read_csv("Clients.csv")
print(df.head())
print(df["telephone"].isnull().sum())

df["telephone"] = df["telephone"].fillna("Non renseigné")
print(df)
