import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 6-2 恒定乘积池里一笔交易的滑动路径
# 数据来源：按 x*y = k 计算，k = 100 * 200000 = 2e7，属于算式举例，不是链上实测数据。
# 换出 10 个以太币后，稳定币余额 2e7/110 = 181818，成交均价 18182/10 = 1818。
import numpy as np
import matplotlib.ticker as mtick

fig, ax = S.canvas(6.3, 3.3)
K = 2.0e7
xs = np.linspace(40, 400, 400)
ys = K / xs
ax.plot(xs, ys, color=S.DEEP, lw=1.6)

x0, y0 = 100.0, K / 100.0
x1, y1 = 110.0, K / 110.0
ax.plot([x0, x1], [y0, y1], color=S.GOLD, lw=1.2, ls="--")
ax.plot([x0, x1], [y0, y1], marker="o", ms=4.5, ls="none", color=S.GOLD, zorder=4)

ax.annotate("交易前\n100 ETH / 20.0 万", xy=(x0, y0), xytext=(150, 340000),
            fontsize=9.2, color=S.GRAY,
            arrowprops=dict(arrowstyle="-", color=S.LGRAY, lw=0.7,
                            connectionstyle="arc3,rad=0.18"))
ax.annotate("交易后\n110 ETH / 18.2 万", xy=(x1, y1), xytext=(180, 120000),
            fontsize=9.2, color=S.GRAY,
            arrowprops=dict(arrowstyle="-", color=S.LGRAY, lw=0.7,
                            connectionstyle="arc3,rad=-0.18"))
ax.text(230, 415000, "沿曲线滑动，\n成交均价 1818，\n低于现货价 2000",
        fontsize=9.2, color=S.GOLD)

ax.set_xlim(40, 400)
ax.set_ylim(0, 520000)
ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda v, pos: "%d 万" % (v / 1e4)))
ax.set_xlabel("池中以太币数量")
ax.set_ylabel("池中稳定币数量")
S.save(fig, "chain-eng", "ch06", "fig06-2.png")
