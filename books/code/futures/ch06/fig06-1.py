import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 6-1 一次交割的货物流与资金流（示意图，不含具体机构、仓库与数值）
fig, ax = S.diagram(6.8, 3.4, ylim=(10.5, 46))

S.box(ax, 2, 34, 18, 10, "卖方\n持有可交割的货", fc=S.BG, ec=S.GRAY, fs=7.6)
S.box(ax, 29, 34, 24, 10, "指定交割仓库\n检验、入库、注册仓单", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.4)
S.box(ax, 62, 34, 18, 10, "买方\n付款、接货", fc=S.BG, ec=S.GRAY, fs=7.6)

S.arrow(ax, (20, 39), (29, 39), mutation=8)
S.arrow(ax, (53, 39), (62, 39), mutation=8)
S.label(ax, 24.5, 41.2, "交货", fs=6.8, color=S.GRAY)
S.label(ax, 57.5, 41.2, "提货", fs=6.8, color=S.GRAY)

S.box(ax, 29, 13, 24, 9, "交易所与清算所\n配对、划款、转单", fc=S.GOLD_L, ec=S.GOLD, fs=7.4)

S.line(ax, (71, 34), (71, 17.5), color=S.GOLD, lw=0.9)
S.arrow(ax, (71, 17.5), (53.2, 17.5), color=S.GOLD, mutation=8)
S.label(ax, 62.5, 19.6, "货款", fs=6.8, color=S.GOLD)

S.line(ax, (29, 17.5), (13, 17.5), color=S.GOLD, lw=0.9)
S.arrow(ax, (13, 17.5), (13, 33.6), color=S.GOLD, mutation=8)
S.label(ax, 21.0, 19.6, "结算款", fs=6.8, color=S.GOLD)

S.save(fig, "futures", "ch06", "fig06-1.png")
