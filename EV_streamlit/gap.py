import sqlite3
from pathlib import Path
import pandas as pd

query = """
WITH china_2030 AS (
    SELECT
        SUM(CASE WHEN parameter = 'EV stock'
                  AND mode = 'Cars'
                  AND powertrain IN ('BEV', 'PHEV')
                 THEN value ELSE 0 END) AS stock,
        SUM(CASE WHEN parameter = 'EV charging points'
                 THEN value ELSE 0 END) AS chargers
    FROM ev
    WHERE region_country = 'China'
      AND category = 'Projection-STEPS'
      AND year = 2030
),
ratios(ratio) AS (
    VALUES (5), (8), (10)
)
SELECT
    ratio,
    ROUND(stock / ratio / 10000) AS need_wan,
    ROUND(chargers / 10000) AS current_plan_wan,
    ROUND(MAX(stock / ratio - chargers, 0) / 10000) AS gap_wan
FROM china_2030
CROSS JOIN ratios
"""

with sqlite3.connect(Path(__file__).parent / "ev.db") as conn:
    print(pd.read_sql(query, conn))
