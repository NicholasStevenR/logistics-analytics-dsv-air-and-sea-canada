"""
DSV Air & Sea Canada — Project 2
Chart Pair D: CBSA Trade Compliance — PARS Accuracy & Documentation Error Rate
Seed: 1049 | Run 9
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

rng = np.random.default_rng(1049)
months = np.arange(1, 25)

acc = 95.8 + rng.normal(0, 0.6, 24)
acc[4]  = 92.4   # May Y1 — ACI system transition
acc[22] = 91.7   # Nov Y2 — CBSA enhanced exam
acc = np.clip(acc, 89, 99)

err = 2.1 + rng.normal(0, 0.4, 24)
err[4]  = 6.3    # May Y1
err[22] = 6.9    # Nov Y2
err = np.clip(err, 0.5, 8)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)
ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)

ax1.plot(months, acc, color=TEAL, lw=2, marker='o', markersize=4, label='PARS Accuracy')
ax1.axhline(95.0, color=AMBER, lw=1.5, ls='--', label='95% target')
ax1.axhline(90.0, color=RED,   lw=1.0, ls=':',  label='90% critical')
ax1.fill_between(months, 85, 90, alpha=0.10, color=RED, label='Critical zone')
ax1.set_ylim(87, 101)
ax1.annotate('May Y1\n92.4%\nACI Transition', xy=(5, 92.4), xytext=(7, 89.5),
             arrowprops=dict(arrowstyle='->', color=RED), color=RED, fontsize=7.5)
ax1.annotate('Nov Y2\n91.7%\nEnhanced Exam', xy=(23, 91.7), xytext=(19, 89.5),
             arrowprops=dict(arrowstyle='->', color=RED), color=RED, fontsize=7.5)
ax1.set_title("Monthly PARS Accuracy Rate vs. 95% Target", color=NAVY, fontweight='bold', fontsize=10.5)
ax1.set_xlabel("Month", color=SLATE); ax1.set_ylabel("Accuracy Rate (%)", color=SLATE)
ax1.tick_params(colors=SLATE); ax1.legend(fontsize=8)
for sp in ax1.spines.values(): sp.set_edgecolor(SLATE)

ax2.plot(months, err, color=RED, lw=2, marker='s', markersize=4, label='Error Rate')
ax2.axhline(3.0, color=AMBER, lw=1.5, ls='--', label='3.0% target')
ax2.axhline(6.0, color=RED,   lw=1.0, ls=':',  label='6.0% high-risk')
ax2.axvline(6,  color=NAVY,  lw=1.2, ls='-.', alpha=0.7, label='Protocol update M6')
ax2.axvline(23, color=SLATE, lw=1.2, ls='-.', alpha=0.7, label='Protocol update M23')
ax2.set_ylim(0, 9)
ax2.set_title("Monthly Documentation Error Rate vs. 3% Target", color=NAVY, fontweight='bold', fontsize=10.5)
ax2.set_xlabel("Month", color=SLATE); ax2.set_ylabel("Error Rate (%)", color=SLATE)
ax2.tick_params(colors=SLATE); ax2.legend(fontsize=7.5)
for sp in ax2.spines.values(): sp.set_edgecolor(SLATE)

plt.suptitle("DSV Air & Sea Canada — CBSA Compliance: PARS Accuracy & Documentation Error Rate",
             color=NAVY, fontweight='bold', fontsize=11, y=1.01)
plt.tight_layout()
out = os.path.join(os.path.dirname(__file__), "chart_p2.png")
plt.savefig(out, dpi=150, bbox_inches='tight', facecolor=LGREY)
plt.close()
print("Saved:", out)
