import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 9-1 不同杠杆下触发强平所需的价格跌幅（按公式计算）。
# 公式 d = 1/L - m，其中 L 为合约价值除以权益，m = 0.08 为维持保证金占合约价值
# 的比例（本书假设开仓保证金 10%、维持保证金 8%）。三条横线为不同日波动水平，
# 只是量级参照，不是任何品种的统计结果。
S.setup()
import matplotlib.pyplot as plt  # noqa: E402

m = 0.08
lev = [2 + 0.1 * i for i in range(111)]
d = [(1.0 / L - m) * 100 for L in lev]

fig, ax = S.canvas(6.6, 3.6)

ax.plot(lev, d, color=S.DEEP, lw=2.0, zorder=4, label="触发强平所需跌幅")
ax.fill_between(lev, 0, d, color=S.DEEP_XL, alpha=0.7, zorder=1)

for lvl in (1.0, 2.0, 4.0):
    ax.axhline(lvl, color=S.GOLD, lw=0.9, ls="--", zorder=2,
               label="日波动 %d%%" % lvl)

ax.plot([5], [(1 / 5 - m) * 100], marker="o", ms=5, color=S.RED, zorder=5)
ax.annotate("五倍杠杆：允许跌幅 12%\n日波动 4% 时只剩 3 个标准差",
            xy=(5, 12), xytext=(5.9, 20), fontsize=8.4, color=S.RED,
            arrowprops=dict(arrowstyle="-|>", color=S.RED, lw=0.9,
                            shrinkA=2, shrinkB=3, mutation_scale=8))

ax.text(3.3, 8.6, "强平区", fontsize=9.0, color=S.DEEP)

ax.set_xlabel("有效杠杆（合约价值 ÷ 权益）")
ax.set_ylabel("触发强平所需跌幅（%）")
ax.set_xlim(2, 13)
ax.set_ylim(0, 46)
ax.legend(loc="upper right", frameon=False, fontsize=9.0)
S.save(fig, "futures", "ch09", "fig09-1.png")
