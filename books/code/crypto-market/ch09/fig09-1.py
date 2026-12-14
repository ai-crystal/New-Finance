import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 9-1 最小研究流程（流程示意，无数据）
fig, ax = S.diagram(6.8, 3.0, ylim=(0, 50))

top = [(2, "数据获取"), (26, "清洗与对齐"), (50, "特征构造"), (74, "回测")]
for x, nm in top:
    S.box(ax, x, 32, 20, 9, nm, fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.8)
for x in (22, 46, 70):
    S.arrow(ax, (x, 36.5), (x + 4, 36.5), lw=0.9, mutation=8)

S.arrow(ax, (84, 32), (84, 22.5), lw=0.9, mutation=8)

bottom = [(74, "纸上交易"), (50, "风控与复盘"), (26, "日志记录"), (2, "规则修正")]
for x, nm in bottom:
    S.box(ax, x, 13, 20, 9, nm, fc=S.GOLD_L, ec=S.GOLD, fs=7.8)
for x in (70, 46, 22):
    S.arrow(ax, (x + 4, 17.5), (x, 17.5), lw=0.9, mutation=8)

S.arrow(ax, (12, 22), (12, 32), color=S.RED, lw=0.9, ls="--", mutation=8)
S.label(ax, 14, 27, "改规则，不改结论", fs=7.0, color=S.RED, ha="left")

S.save(fig, "crypto-market", "ch09", "fig09-1.png")
