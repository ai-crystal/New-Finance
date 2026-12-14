import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 7-1 期现套利的成本边界（按公式计算，示例口径）。
# 成本项为本书设定的示例值：仓储 36 + 资金 30 + 入库检验 12 + 交割手续费 3
# + 出库运输 15 + 税费 16 = 112 元/吨，持有期三个月。不是任何品种的真实成本。
S.setup()
import matplotlib.pyplot as plt  # noqa: E402

C = 112
spread = [60, 80, 100, 112, 130, 150, 170, 190, 210, 240, 280]
net = [s - C for s in spread]

fig, ax = S.canvas(6.6, 3.6)

ax.axhline(0, color=S.GRAY, lw=0.9)
ax.fill_between([60, C], -90, 0, color=S.RED_L, alpha=0.6, zorder=0)
ax.plot(spread, net, color=S.DEEP, lw=1.8, zorder=3)
ax.plot([120], [8], marker="o", ms=5, color=S.GOLD, zorder=4)

ax.axvline(C, color=S.RED, lw=1.0, ls="--", zorder=2)

ax.text(86, -66, "无利可图", fontsize=8.8, color=S.RED, ha="center")
ax.text(118, 96, "成本线 112", fontsize=8.8, color=S.RED, ha="left")

ax.annotate("示例价差 120\n净收益 8 元", xy=(120, 8), xytext=(152, 86),
            fontsize=8.6, color=S.GOLD,
            arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=0.9,
                            shrinkA=2, shrinkB=3, mutation_scale=8))

ax.text(196, -40, "成本 112 元/吨 = 仓储 36 + 资金 30 + 入库 12\n+ 交割 3 + 出库 15 + 税费 16",
        fontsize=8.2, color=S.GRAY, ha="center")

ax.set_xlabel("期现价差 $F - S$（元/吨）")
ax.set_ylabel("套利净收益（元/吨）")
ax.set_xlim(60, 280)
ax.set_ylim(-90, 180)
S.save(fig, "futures", "ch07", "fig07-1.png")
