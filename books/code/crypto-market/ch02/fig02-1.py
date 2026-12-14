import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 2-1 资金费率、基差与持仓量的关系示意（流程图，无数据）
fig, ax = S.diagram(6.8, 3.3, ylim=(0, 50))

A = S.box(ax, 3, 30, 25, 11, "多头仓位需求上升\n永续成交价高于现货",
          fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.8)
B = S.box(ax, 58, 30, 30, 11, "基差为正\n资金费率为正",
          fc=S.GOLD_L, ec=S.GOLD, fs=7.8)
C = S.box(ax, 58, 8, 30, 11, "多头每 8 小时付费一次\n持仓成本上升",
          fc=S.GOLD_L, ec=S.GOLD, fs=7.8)
D = S.box(ax, 3, 8, 25, 11, "减仓，或买入现货\n同时卖出永续",
          fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.8)

S.arrow(ax, (28, 35.5), (58, 35.5), mutation=9)
S.label(ax, 43, 39.2, "愿意付溢价", fs=7.2, color=S.GRAY)

S.arrow(ax, (73, 30), (73, 19), mutation=9)
S.label(ax, 75.5, 24.5, "付费持续", fs=7.2, color=S.GRAY, ha="left")

S.arrow(ax, (58, 13.5), (28, 13.5), mutation=9)
S.label(ax, 43, 17.2, "持仓变得不划算", fs=7.2, color=S.GRAY)

S.arrow(ax, (15.5, 19), (15.5, 30), mutation=9)
S.label(ax, 18, 24.5, "溢价收窄", fs=7.2, color=S.GRAY, ha="left")

S.label(ax, 43, 3.0, "同一份杠杆需求，在现货与合约之间留下基差，在永续上留下资金费率",
        fs=7.4, color=S.GRAY)

S.save(fig, "crypto-market", "ch02", "fig02-1.png")
