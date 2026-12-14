import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 7-1 攻击面的三层分布（示意图）
fig, ax = S.diagram(6.8, 3.4, ylim=(0, 54))

bands = [
    (34, "网络层", S.DEEP_L, S.DEEP_BG, ["日食攻击", "地址投毒", "连接耗尽"]),
    (18, "交易层", S.GOLD, S.GOLD_L, ["粉尘标记", "内存池拥堵", "交易延展性"]),
    (2, "共识层", S.RED, S.RED_L, ["51% 双花", "自私挖矿", "链重组审查"]),
]
for y, name, ec, fc, items in bands:
    S.box(ax, 1, y, 98, 13, "", fc=S.WHITE, ec=S.LGRAY, fs=7.0, zorder=1)
    S.box(ax, 3, y + 2, 14, 9, name, fc=fc, ec=ec, fs=7.4, zorder=3)
    for i, it in enumerate(items):
        S.box(ax, 20 + 26 * i, y + 2, 23, 9, it, fc=S.WHITE, ec=ec, fs=7.2)

S.label(ax, 50, 50.5, "越往下，攻击成本越高，能改的东西也越深", fs=7.2, color=S.GRAY)

S.save(fig, "bitcoin-p2p", "ch07", "fig07-1.png")
