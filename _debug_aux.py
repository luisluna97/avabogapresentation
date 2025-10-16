import pandas as pd

df = pd.read_excel("HeadCount aberto por 10min.xlsx")
df["LISTDATES"] = pd.to_datetime(df["LISTDATES"], errors="coerce")
day = pd.Timestamp("2025-12-31").date()
aux = df[df["GRUPO"] == "AUX RAMPA"].copy()
aux = aux[aux["LISTDATES"].dt.date == day]
aux["slot_10"] = aux["LISTDATES"].dt.floor("10min")

hour_counts = aux.groupby(aux["slot_10"].dt.floor("H"))["Quantidade"].sum().rename("qtd").reset_index()
print(hour_counts)

print("6h slots:")
print(aux[aux["slot_10"].dt.hour == 6][["slot_10", "Quantidade"]])

print("7h slots:")
print(aux[aux["slot_10"].dt.hour == 7][["slot_10", "Quantidade"]])
