import sqlite3
from pathlib import Path
import pandas as pd

# 1. Percorso della tua cartella
cartella = Path(r"C:\Users\cane zuppa\Desktop\Progetto Finale\progettofinale")
csv_input = cartella / "prezzario_puglia_1000.csv"
db_path = cartella / "prezzario_puglia.db"
csv_globale = cartella / "medie_globali_powerbi.csv"
csv_capitoli = cartella / "medie_per_capitolo_powerbi.csv"

# 2. Lettura CSV (gestisce separatore ; o , e virgole decimali)
df = pd.read_csv(csv_input, sep=None, engine="python", encoding="utf-8-sig")

for col in ["TOTALE_AT", "TOTALE_RU", "TOTALE_PR"]:
    df[col] = (
        df[col]
        .astype(str)
        .str.replace(",", ".", regex=False)
        .pipe(pd.to_numeric, errors="coerce")
    )

# 3. Importazione in SQLite3
conn = sqlite3.connect(db_path)
df.to_sql("prezzario", conn, if_exists="replace", index=False)

# 4. Query SQL: medie globali
query_globale = """
SELECT
    COUNT(*) AS num_voci,
    ROUND(AVG(TOTALE_AT), 2) AS media_totale_at,
    ROUND(AVG(TOTALE_RU), 2) AS media_totale_ru,
    ROUND(AVG(TOTALE_PR), 2) AS media_totale_pr
FROM prezzario
"""
df_globale = pd.read_sql_query(query_globale, conn)
print("=== MEDIE GLOBALI ===")
print(df_globale.to_string(index=False))

# 5. Query SQL: medie per capitolo (ottima per grafici in Power BI)
query_capitoli = """
SELECT
    tipologia,
    codice_capitolo,
    capitolo,
    COUNT(*) AS num_voci,
    ROUND(AVG(TOTALE_AT), 2) AS media_totale_at,
    ROUND(AVG(TOTALE_RU), 2) AS media_totale_ru,
    ROUND(AVG(TOTALE_PR), 2) AS media_totale_pr
FROM prezzario
GROUP BY tipologia, codice_capitolo, capitolo
ORDER BY num_voci DESC
"""
df_capitoli = pd.read_sql_query(query_capitoli, conn)

# 6. Esportazione CSV per Power BI (punto e virgola + UTF-8 BOM)
df_globale.to_csv(csv_globale, sep=";", index=False, encoding="utf-8-sig")
df_capitoli.to_csv(csv_capitoli, sep=";", index=False, encoding="utf-8-sig")

conn.close()
print("\nEsportati:")
print(" -", csv_globale)
print(" -", csv_capitoli)