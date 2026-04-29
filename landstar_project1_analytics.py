"""
Landstar System Canada – Project 1: Freight Rate & Transit Time Analysis
Chart Type B | Seed 1142
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import os

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"
LGREY="#F5F5F5"; SLATE="#546E7A"

rng = np.random.default_rng(1142)
months_24 = ["Jan Y1","Feb Y1","Mar Y1","Apr Y1","May Y1","Jun Y1","Jul Y1","Aug Y1","Sep Y1","Oct Y1","Nov Y1","Dec Y1",
             "Jan Y2","Feb Y2","Mar Y2","Apr Y2","May Y2","Jun Y2","Jul Y2","Aug Y2","Sep Y2","Oct Y2","Nov Y2","Dec Y2"]
x24 = np.arange(24)
base_rate = 1650; base_tt = 21.5
noise_r = rng.normal(0, 80, 24); noise_t = rng.normal(0, 0.6, 24)
rates = np.array([base_rate + 150*np.sin(2*np.pi*(i-2)/12) + noise_r[i] for i in range(24)])
transit = np.array([base_tt + 2.5*np.sin(2*np.pi*(i-1)/12) + noise_t[i] for i in range(24)])
rates[7] = 3200; rates[8] = 2800; rates[19] = 2900; rates[20] = 2550
transit[18] = 27.6; transit[7] = 24.8

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)
for ax in [ax1, ax2]: ax.set_facecolor(LGREY)

ax1.plot(x24, rates, color=NAVY, marker='o', markersize=3, linewidth=1.8, label='Spot Rate')
ax1.axhline(base_rate, color=TEAL, linestyle='--', linewidth=1.2, label=f'Contract USD {base_rate:,}')
ax1.set_title("Freight Rate Trends -- Landstar System Canada", color=NAVY, fontweight='bold', fontsize=10)
ax1.set_xlabel("Month", color=SLATE); ax1.set_ylabel("Rate (USD/Shipment)", color=SLATE)
ax1.set_xticks(x24[::3]); ax1.set_xticklabels([months_24[i] for i in range(0,24,3)], rotation=30, ha='right', fontsize=7)
ax1.annotate("Aug Y1\nUSD 3,200", xy=(7, rates[7]), xytext=(5, 3350), fontsize=7, color=RED,
             arrowprops=dict(arrowstyle='->', color=RED, lw=0.8))
ax1.annotate("Aug Y2\nUSD 2,900", xy=(19, rates[19]), xytext=(17, 3050), fontsize=7, color=AMBER,
             arrowprops=dict(arrowstyle='->', color=AMBER, lw=0.8))
ax1.legend(fontsize=8); ax1.tick_params(colors=SLATE)
for spine in ax1.spines.values(): spine.set_color('#CCCCCC')

ax2.plot(x24, transit, color=AMBER, marker='s', markersize=3, linewidth=1.8, label='Avg Transit Time')
ax2.axhline(base_tt, color=TEAL, linestyle='--', linewidth=1.2, label=f'Baseline {base_tt} days')
ax2.set_title("Average Transit Time (Days)", color=NAVY, fontweight='bold', fontsize=10)
ax2.set_xlabel("Month", color=SLATE); ax2.set_ylabel("Transit Time (Days)", color=SLATE)
ax2.set_xticks(x24[::3]); ax2.set_xticklabels([months_24[i] for i in range(0,24,3)], rotation=30, ha='right', fontsize=7)
ax2.annotate("Jul Y2\n27.6d", xy=(18, transit[18]), xytext=(16, 28.2), fontsize=7, color=RED,
             arrowprops=dict(arrowstyle='->', color=RED, lw=0.8))
ax2.annotate("Aug Y1\n24.8d", xy=(7, transit[7]), xytext=(5, 25.4), fontsize=7, color=SLATE,
             arrowprops=dict(arrowstyle='->', color=SLATE, lw=0.8))
ax2.legend(fontsize=8); ax2.tick_params(colors=SLATE)
for spine in ax2.spines.values(): spine.set_color('#CCCCCC')

plt.tight_layout(pad=1.5)
out = os.path.join(os.path.dirname(__file__), "chart_p1.png")
plt.savefig(out, dpi=150, bbox_inches='tight', facecolor=LGREY)
plt.close()
print(f"Saved: {out}")
