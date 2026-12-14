import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 7-1 分叉与最长链收敛（示意图）
fig, ax = S.diagram(6.8, 2.8, ylim=(0, 50))
W, H = 11, 8
xs = [2, 17, 32, 47, 62]
names = ["T1", "T2", "T3", "T4", "T5"]
for x, nm in zip(xs, names):
    S.box(ax, x, 32, W, H, nm, fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.2)
for x in xs[:-1]:
    S.arrow(ax, (x + W, 36), (x + W + 4, 36), mutation=9)
S.label(ax, 37, 44, "主链继续延伸，多数算力在这里", fs=7.2, color=S.DEEP)

S.box(ax, 32, 12, W, H, "T3'", fc=S.RED_L, ec=S.RED, fs=7.2)
S.box(ax, 47, 12, W, H, "T4'", fc=S.RED_L, ec=S.RED, fs=7.2)
S.arrow(ax, (37.5, 32), (37.5, 20), color=S.RED, mutation=9)
S.arrow(ax, (43, 16), (47, 16), color=S.RED, mutation=9)
S.label(ax, 37, 5, "短分支被抛弃，其中的交易回到内存池", fs=7.0, color=S.RED)
S.save(fig, "intro", "ch07", "fig07-1.png")

# 图 7-2 攻击者追上主链的概率
# 数据来源：中本聪白皮书第 11 节的近似式 P(z) = (q/p)^(z+1)，按公式计算，非实测
fig, ax = S.canvas(6.4, 3.1)
zs = list(range(0, 13))
for q, color, ls in ((0.10, S.DEEP, "-"), (0.30, S.TEAL, "-"), (0.45, S.RED, "-")):
    p = 1 - q
    ys = [(q / p) ** (z + 1) for z in zs]
    ax.plot(zs, ys, color=color, linestyle=ls, marker="o", markersize=3.0,
            label="算力占比 %d%%" % round(q * 100))
ax.set_yscale("log")
ax.set_xlabel("确认数（攻击者落后的区块数）")
ax.set_ylabel("追上主链的概率")
ax.set_xticks(zs)
ax.set_ylim(1e-8, 1.2)
ax.legend(loc="lower left", frameon=False, fontsize=9.0)
S.save(fig, "intro", "ch07", "fig07-2.png")
