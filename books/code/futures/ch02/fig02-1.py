import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 2-1 从下单到结算的三层机构（示意图，只表达层级关系，不含具体机构与数值）
fig, ax = S.diagram(6.8, 3.2, ylim=(3, 46))

S.box(ax, 2, 33, 17, 10, "买方客户", fc=S.BG, ec=S.GRAY, fs=8.0)
S.box(ax, 2, 16, 17, 10, "卖方客户", fc=S.BG, ec=S.GRAY, fs=8.0)
S.box(ax, 24, 33, 18, 10, "期货公司 A", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.0)
S.box(ax, 24, 16, 18, 10, "期货公司 B", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.0)
S.box(ax, 50, 24, 20, 11, "交易所\n撮合主机", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.2)
S.box(ax, 77, 24, 19, 11, "清算所\n中央对手方", fc=S.GOLD_L, ec=S.GOLD, fs=8.2)

S.arrow(ax, (19, 38), (24, 38), mutation=8)
S.arrow(ax, (19, 21), (24, 21), mutation=8)
S.arrow(ax, (42, 38), (50.5, 33), mutation=8)
S.arrow(ax, (42, 21), (50.5, 26), mutation=8)
S.arrow(ax, (70, 29.5), (77, 29.5), color=S.GOLD, mutation=8)

S.label(ax, 73.5, 32.0, "成交", fs=6.8, color=S.GOLD)

S.box(ax, 2, 4, 94, 8,
      "保证金逐级收取：清算所对会员、会员对客户，每一层都留缓冲；盈亏每日结算",
      fc=S.BG, ec=S.GRAY, fs=7.6)
S.save(fig, "futures", "ch02", "fig02-1.png")
