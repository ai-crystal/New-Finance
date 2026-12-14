import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 5-1 两种期限结构的形状（示意图）。
# 纵轴为相对价格水平，不是任何品种的真实报价，只表达斜率的正负与陡缓差别。
S.setup()
import matplotlib.pyplot as plt  # noqa: E402

months = [0, 1, 2, 3, 4, 5]
contango = [100, 103.2, 106.4, 109.6, 112.8, 116.0]
backward = [122, 117.6, 113.2, 108.8, 104.4, 100.0]

fig, ax = S.canvas(6.6, 3.5)

ax.plot(months, contango, marker="o", ms=4.2, color=S.DEEP, lw=1.7,
        label="正向市场：远月贵")
ax.plot(months, backward, marker="s", ms=4.0, color=S.GOLD, lw=1.7,
        ls="--", label="反向市场：近月贵")

ax.annotate("斜率约等于\n仓储与资金成本", xy=(3.6, 111.2), xytext=(2.15, 118.6),
            fontsize=8.8, color=S.DEEP,
            arrowprops=dict(arrowstyle="-|>", color=S.DEEP, lw=0.8,
                            shrinkA=1, shrinkB=3, mutation_scale=8))
ax.annotate("近月溢价来自现货紧张", xy=(0.35, 120.6), xytext=(1.55, 126.4),
            fontsize=8.8, color=S.GOLD,
            arrowprops=dict(arrowstyle="-|>", color=S.GOLD, lw=0.8,
                            shrinkA=1, shrinkB=3, mutation_scale=8))

ax.set_xlabel("到期时间")
ax.set_ylabel("价格（相对水平）")
ax.set_xticks(months)
ax.set_xticklabels(["近月", "第 2 月", "第 3 月", "第 4 月", "第 5 月", "最远月"])
ax.set_xlim(-0.35, 5.4)
ax.set_ylim(95, 130)
ax.legend(loc="upper right", frameon=False, fontsize=9.4)
S.save(fig, "futures", "ch05", "fig05-1.png")
