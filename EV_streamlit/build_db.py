import sqlite3
from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
ev = pd.read_excel(BASE / "data" / "EVDataExplorer2025.xlsx", sheet_name="GEVO_EV_2025")

with sqlite3.connect(BASE / "ev.db") as conn:
    ev.to_sql("ev", conn, if_exists="replace", index=False)
    query = """
    SELECT parameter, SUM(value) AS total
    FROM ev
    WHERE region_country = 'China'
      AND category = 'Projection-STEPS'
      AND year = 2030
      AND ((parameter = 'EV stock' AND mode = 'Cars' AND powertrain IN ('BEV', 'PHEV'))
           OR parameter = 'EV charging points')
    GROUP BY parameter
    """
    print(pd.read_sql(query, conn))
