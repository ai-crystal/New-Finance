import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 3-1 中心化交易所的收入线（结构示意，不含具体比例，无数据）
fig, ax = S.diagram(6.8, 3.2, ylim=(0, 50))

S.box(ax, 1, 30, 22, 13, "交易手续费\n挂单与吃单费率", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.6)
S.box(ax, 27, 30, 22, 13, "上币与\n做市商协议", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.6)
S.box(ax, 53, 30, 22, 13, "借贷与\n理财利差", fc=S.GOLD_L, ec=S.GOLD, fs=7.6)
S.box(ax, 79, 30, 20, 13, "提币费与\n法币通道", fc=S.GOLD_L, ec=S.GOLD, fs=7.6)

S.box(ax, 33, 8, 34, 11, "交易所", fc=S.WHITE, ec=S.INK, fs=8.6, weight="bold")

for x in (12, 38, 64, 89):
    S.arrow(ax, (50, 19), (x, 30), lw=0.9, mutation=8)

S.label(ax, 50, 3.5, "左侧两条由成交量决定，右侧两条与用户存放的资产有关",
        fs=7.2, color=S.GRAY)

S.save(fig, "crypto-market", "ch03", "fig03-1.png")
