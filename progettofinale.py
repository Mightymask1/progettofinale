import pandas as pd

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)
pd.set_option("display.max_colwidth", 60)

percorso = r"C:\Users\pietr\Desktop\Nuova cartella\progettofinale\2026_prezzario_regione_puglia.csv"

for enc in ("utf-8-sig", "cp1252", "latin1"):
    try:
        df = pd.read_csv(percorso, sep=None, engine="python", encoding=enc)
        print("Encoding usato:", enc)
        break
    except UnicodeDecodeError:
        continue

print("Righe, colonne:", df.shape)
print("Colonne:", list(df.columns))
print(df.head(10))

riga = df.iloc[0]
for col, val in riga.items():
    print(f"{col:<20}: {val}")
    

cols_info = ["codice_pug2026", "tipologia", "capitolo", "articolo", "um"]
cols_prezzi = ["rilev_prezzo", "TOTALE_AT", "TOTALE_RU", "TOTALE_PR", "TOTALE_PARZIALE", "SPESE_GENERALI", "UTILE_DI_IMPRESA", "TOTALE_GENERALE"]

print(df[cols_info].head(5).to_string())
print(df[cols_prezzi].head(5).to_string())

df["TOTALE_CON_RICARICO_10"] = (df["TOTALE_GENERALE"] * 1.10).round(2)
print(df[["codice_pug2026", "TOTALE_GENERALE", "TOTALE_CON_RICARICO_10"]].head(5).to_string())

from pathlib import Path
import pandas as pd

cartella = Path(r"C:\Users\pietr\Desktop\Nuova cartella\progettofinale")
orig = cartella / "2026_prezzario_regione_puglia.csv"
nuovo_csv = cartella / "prezzario_puglia_1000.csv"

df_1000 = pd.read_csv(orig, sep=None, engine="python", encoding="utf-8-sig").head(1000)
df_1000.to_csv(nuovo_csv, sep=";", index=False, encoding="utf-8-sig")

print("Salvato:", nuovo_csv, "| Righe:", len(df_1000))