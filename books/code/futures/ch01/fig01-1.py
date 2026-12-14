import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 1-1 从私下远期到标准化期货的演进（示意图。年代取公开史实：
# 1848 年芝加哥期货交易所成立并推行分级检验，1865 年订立固定交割月份
# 与履约保证金规则，1925 年结算业务独立为清算公司。图中不含行情数据）
fig, ax = S.diagram(6.8, 3.3, ylim=(5, 48))

S.box(ax, 2, 33, 21, 12, "私下远期\n条款逐笔协商", fc=S.BG, ec=S.GRAY, fs=7.8)
S.box(ax, 27, 33, 21, 12, "统一分级\n与检验", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.8)
S.box(ax, 52, 33, 22, 12, "固定交割月份\n履约保证金", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.8)
S.box(ax, 78, 33, 20, 12, "清算所\n居中担保", fc=S.GOLD_L, ec=S.GOLD, fs=7.8)

for x0, x1 in ((23, 27), (48, 52), (74, 78)):
    S.arrow(ax, (x0, 39), (x1, 39), mutation=8)

S.label(ax, 12.5, 28.5, "对手方是具体公司", fs=7.0, color=S.GRAY)
S.label(ax, 12.5, 25.2, "毁约成本低", fs=7.0, color=S.GRAY)
S.label(ax, 37.5, 28.5, "质量可以用文字", fs=7.0, color=S.GRAY)
S.label(ax, 37.5, 25.2, "写清楚", fs=7.0, color=S.GRAY)
S.label(ax, 63.0, 28.5, "条款一致，合约", fs=7.0, color=S.GRAY)
S.label(ax, 63.0, 25.2, "才能转手", fs=7.0, color=S.GRAY)
S.label(ax, 88.0, 28.5, "买方不必知道", fs=7.0, color=S.GRAY)
S.label(ax, 88.0, 25.2, "卖方是谁", fs=7.0, color=S.GRAY)

S.box(ax, 2, 7, 94, 12,
      "标准化之后：条款一致、价格公开、违约有抵押\n锁价的工具因此变成可以买卖的风险",
      fc=S.GOLD_L, ec=S.GOLD, fs=8.2)

S.save(fig, "futures", "ch01", "fig01-1.png")
