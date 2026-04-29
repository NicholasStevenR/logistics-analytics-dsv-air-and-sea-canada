"""
DSV Air & Sea Canada — Project 1
Chart Pair A: Asia-Canada Shipment Volume & On-Time Delivery Performance
Seed: 1048 | Run 9
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

rng = np.random.default_rng(1048)
months = np.arange(1, 25)
slope = 4.1
base_vol = 420
volumes = base_vol + slope * months + rng.normal(0, 11, 24)
volumes = np.round(volumes).astype(int)

otd = 94.2 + rng.normal(0, 0.7, 24)
otd[2]  = 88.6   # March Y1 — Vancouver port congestion
otd[14] = 89.2   # March Y2 — recurring port congestion
otd = np.clip(otd, 85, 98)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)
ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)

ax1.bar(months, volumes, color=TEAL, alpha=0.82, edgecolor=NAVY, linewidth=0.5)
z = np.polyfit(months, volumes, 1)
ax1.plot(months, np.poly1d(z)(months), color=AMBER, lw=2, ls='--', label=f'+{slope}/mo trend')
ax1.set_title("Asia-Canada Monthly Shipment Volume", color=NAVY, fontweight='bold', fontsize=10.5)
ax1.set_xlabel("Month", color=SLATE); ax1.set_ylabel("Shipments", color=SLATE)
ax1.tick_params(colors=SLATE); ax1.legend(fontsize=8)
for sp in ax1.spines.values(): sp.set_edgecolor(SLATE)

colors_otd = [RED if v < 90 else TEAL for v in otd]
ax2.bar(months, otd, color=colors_otd, alpha=0.85, edgecolor=NAVY, linewidth=0.5)
ax2.axhline(95.0, color=AMBER, lw=1.5, ls='--', label='95% target')
ax2.axhline(90.0, color=RED,  lw=1.0, ls=':',  label='90% critical')
ax2.set_ylim(83, 100)
ax2.annotate('Mar Y1\n88.6%\nVan. Port', xy=(3, 88.6), xytext=(5, 85.5),
             arrowprops=dict(arrowstyle='->', color=RED), color=RED, fontsize=7.5)
ax2.annotate('Mar Y2\n89.2%\nPort Cong.', xy=(15, 89.2), xytext=(17.5, 85.5),
             arrowprops=dict(arrowstyle='->', color=RED), color=RED, fontsize=7.5)
ax2.set_title("On-Time Delivery Rate vs. 95% Target", color=NAVY, fontweight='bold', fontsize=10.5)
ax2.set_xlabel("Month", color=SLATE); ax2.set_ylabel("OTD Rate (%)", color=SLATE)
ax2.tick_params(colors=SLATE); ax2.legend(fontsize=8)
for sp in ax2.spines.values(): sp.set_edgecolor(SLATE)

plt.suptitle("DSV Air & Sea Canada — Asia-Canada Shipment Volume & OTD Performance",
             color=NAVY, fontweight='bold', fontsize=11, y=1.01)
plt.tight_layout()
out = os.path.join(os.path.dirname(__file__), "chart_p1.png")
plt.savefig(out, dpi=150, bbox_inches='tight', facecolor=LGREY)
plt.close()
print("Saved:", out)
