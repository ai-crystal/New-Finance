import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

# 图 6-1 不同杠杆下的清算距离（按保证金公式计算，无外部数据）
#
# 逐仓多单的维持保证金要求为名义价值的 m 倍，权益跌到维持保证金即触发强平：
#     P0*q/L + q*(P - P0) = m*q*P
#   =>  P/P0 = (1 - 1/L) / (1 - m)
# 因此价格反向波动的触发比例为
#     d = 1 - (1 - 1/L) / (1 - m) = (1/L - m) / (1 - m)
# 图中取 m = 0.5% 与 m = 2% 两档，均忽略手续费、资金费与滑点。
def liq_distance(L, m):
    return (1.0 / L - m) / (1.0 - m)


L = np.linspace(1.5, 125, 600)
fig, ax = S.canvas(6.4, 3.4)
for m, color, name in ((0.005, S.DEEP, "维持保证金 0.5%"),
                       (0.02, S.GOLD, "维持保证金 2%")):
    ax.plot(L, liq_distance(L, m) * 100, color=color, lw=1.6, label=name)
ax.set_xscale("log")
ax.set_xlabel("杠杆倍数（对数刻度）")
ax.set_ylabel("价格反向波动多少触发强平（%）")
ax.set_xlim(1.5, 125)
ax.set_ylim(0, 68)
ax.legend(loc="upper right", frameon=False)

marks = ((3, "3 倍：33.0%", (9, 4)), (20, "20 倍：4.5%", (10, 5)))
for lev, txt, off in marks:
    d = liq_distance(lev, 0.005) * 100
    ax.plot([lev], [d], "o", ms=3.6, color=S.DEEP, zorder=5)
    ax.annotate(txt, xy=(lev, d), xytext=off, textcoords="offset points",
                fontsize=9.2, color=S.GRAY, ha="left", va="bottom")

note = "杠杆越高，清算距离压缩得越快\n10 倍到 20 倍只多让出 5 个百分点"
ax.text(11, 22, note, fontsize=9.5, color=S.GRAY, va="center", ha="left")

S.save(fig, "crypto-market", "ch06", "fig06-1.png")
