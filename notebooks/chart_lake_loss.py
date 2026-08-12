import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect('bengaluru_water.db')
df = pd.read_sql('''
    SELECT hobli, taluk, disused_pct, total_acres_lost
    FROM hobli_lake_loss_summary
    ORDER BY disused_pct DESC
''', conn)
conn.close()

fig, ax1 = plt.subplots(figsize=(12, 7))

bars = ax1.bar(df['hobli'], df['disused_pct'], color='#c0392b')
ax1.set_ylabel('Disused Water Bodies (%)', fontsize=12, color='#c0392b')
ax1.set_xlabel('Hobli', fontsize=12)
ax1.tick_params(axis='x', rotation=60)
ax1.tick_params(axis='y', labelcolor='#c0392b')

# Overlay acres lost as a line on a secondary axis
ax2 = ax1.twinx()
ax2.plot(df['hobli'], df['total_acres_lost'], color='#2c3e50', marker='o', linewidth=2)
ax2.set_ylabel('Total Acres Lost (named lakes)', fontsize=12, color='#2c3e50')
ax2.tick_params(axis='y', labelcolor='#2c3e50')

plt.title('Lake Loss by Hobli: % Disused vs. Total Acreage Lost', fontsize=15, fontweight='bold')
plt.tight_layout()
plt.savefig('outputs/hobli_lake_loss_chart.png', dpi=200, bbox_inches='tight')
print("Saved to outputs/hobli_lake_loss_chart.png")
