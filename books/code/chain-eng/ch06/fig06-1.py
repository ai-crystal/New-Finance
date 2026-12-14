import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 6-1 无常损失随价格比变化
# 数据来源：按正文式 (6.7)  IL(r) = 2*sqrt(r)/(1+r) - 1 直接计算，不是实测数据。
# 参考点：r=2 与 r=0.5 均为 -5.72%，r=4 与 r=0.25 均为 -20%。
import matplotlib.ticker as mtick

fig, ax = S.canvas(6.4, 3.3)
# r 用对数刻度，涨一倍与跌一半在图上的距离相等
import numpy as np
rs = np.exp(np.linspace(np.log(0.2), np.log(5.0), 400))
il = 2 * np.sqrt(rs) / (1 + rs) - 1.0
ax.plot(rs, il * 100, color=S.DEEP, lw=1.6)
ax.set_xscale("log")

for r, txt, tx, ty in ((2.0, "-5.7%", 2.45, -2.6), (4.0, "-20%", 2.15, -28.6)):
    v = (2 * np.sqrt(r) / (1 + r) - 1.0) * 100
    ax.plot([r], [v], marker="o", ms=4, color=S.GOLD, zorder=4)
    ax.annotate(txt, xy=(r, v), xytext=(tx, ty), fontsize=9.5, color=S.GOLD,
                arrowprops=dict(arrowstyle="-", color=S.GOLD, lw=0.6,
                                connectionstyle="arc3,rad=0.15"))

ax.axhline(0, color=S.LGRAY, lw=0.8)
ax.set_xlim(0.2, 5.0)
ax.set_ylim(-32, 3)
ax.set_xticks([0.25, 0.5, 1, 2, 4])
ax.set_xticklabels(["1/4", "1/2", "1", "2", "4"])
ax.xaxis.set_minor_formatter(mtick.NullFormatter())
ax.set_xlabel("价格比 $r = P_1/P_0$（对数刻度）")
ax.set_ylabel("与持币相比的损失（%）")
ax.set_yticks([-30, -20, -10, 0])
ax.text(0.24, -27, "价格向两侧偏离，\n损失向两个方向同时加深", fontsize=9.2, color=S.GRAY)
S.save(fig, "chain-eng", "ch06", "fig06-1.png")
