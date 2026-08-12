import sqlite3
import pandas as pd
from scipy import stats

conn = sqlite3.connect('bengaluru_water.db')
df = pd.read_sql('''
    SELECT hobli, disused_pct, total_acres_lost
    FROM hobli_lake_loss_summary
    WHERE total_acres_lost IS NOT NULL
''', conn)
conn.close()

print(f"Sample size: {len(df)} hoblis (rows with documented acreage loss)\n")

r, p = stats.pearsonr(df['disused_pct'], df['total_acres_lost'])
print(f"Pearson correlation (disused % vs. acres lost): r = {r:.3f}, p = {p:.3f}")

if p < 0.05:
    print("-> Statistically significant relationship (p < 0.05)")
else:
    print("-> NOT statistically significant at p < 0.05 — disused % and acreage lost")
    print("   appear to be independent; a high disused percentage does not reliably")
    print("   predict how much land area was actually lost.")

print(f"\nInterpretation: r={r:.3f} suggests a", end=" ")
if abs(r) < 0.3:
    print("weak")
elif abs(r) < 0.6:
    print("moderate")
else:
    print("strong")
print("relationship.")

# --- Check for a confound: is this driven by hobli size? ---
print("\n--- Confound check: controlling for total water body count ---")

df2 = pd.read_sql('''
    SELECT hobli, disused_pct, total_acres_lost, total_waterbodies
    FROM hobli_lake_loss_summary
    WHERE total_acres_lost IS NOT NULL
''', sqlite3.connect('bengaluru_water.db'))

# Partial correlation: correlate the RESIDUALS of each variable after
# removing the linear effect of total_waterbodies (hobli size)
import numpy as np

def residuals(y, x):
    slope, intercept, _, _, _ = stats.linregress(x, y)
    return y - (slope * x + intercept)

resid_disused = residuals(df2['disused_pct'], df2['total_waterbodies'])
resid_acres = residuals(df2['total_acres_lost'], df2['total_waterbodies'])

partial_r, partial_p = stats.pearsonr(resid_disused, resid_acres)
print(f"Partial correlation (controlling for hobli size): r = {partial_r:.3f}, p = {partial_p:.3f}")

if partial_p < 0.05:
    print("-> Relationship HOLDS even after controlling for hobli size — genuine effect")
else:
    print("-> Relationship WEAKENS/disappears after controlling for size —")
    print("   original correlation was likely driven by hobli size, not a direct link")
    print("   between disused % and acreage lost.")
