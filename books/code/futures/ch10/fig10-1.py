import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 10-1 从研究到下单再回到复盘的闭环（示意图，不含具体参数）
fig, ax = S.diagram(6.8, 3.5, ylim=(0, 48))

S.box(ax, 1, 31, 21, 13, "研究清单\n供需 库存 基差\n期限结构 持仓", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.2)
S.box(ax, 27, 31, 20, 13, "假设\n方向 时间 幅度", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.4)
S.box(ax, 52, 31, 21, 13, "头寸表\n手数 止损\n风险占比", fc=S.GOLD_L, ec=S.GOLD, fs=7.4)
S.box(ax, 78, 31, 20, 13, "下单与持仓", fc=S.BG, ec=S.GRAY, fs=7.8)

S.arrow(ax, (22, 37.5), (27, 37.5), mutation=8)
S.arrow(ax, (47, 37.5), (52, 37.5), mutation=8)
S.arrow(ax, (73, 37.5), (78, 37.5), mutation=8)
S.label(ax, 24.5, 39.8, "结论", fs=6.6, color=S.GRAY)
S.label(ax, 49.5, 39.8, "折算", fs=6.6, color=S.GRAY)
S.label(ax, 75.5, 39.8, "执行", fs=6.6, color=S.GRAY)

S.box(ax, 52, 9, 21, 11, "复盘\n事实 判断\n执行 改进", fc=S.BG, ec=S.GRAY, fs=7.2)
S.box(ax, 24, 9, 21, 11, "修正规则\n只改一条", fc=S.GOLD_L, ec=S.GOLD, fs=7.4)

S.line(ax, (88, 31), (88, 14.5), color=S.DEEP, lw=0.9)
S.arrow(ax, (88, 14.5), (73.2, 14.5), mutation=8)
S.arrow(ax, (52, 14.5), (45.2, 14.5), mutation=8)
S.arrow(ax, (26, 20.2), (12, 31), mutation=8)
S.label(ax, 16.5, 25.2, "下一轮", fs=6.6, color=S.GRAY)

S.label(ax, 50, 3.2, "研究给假设，头寸表给数字，复盘把偏差写回研究", fs=7.2, color=S.GRAY)

S.save(fig, "futures", "ch10", "fig10-1.png")
