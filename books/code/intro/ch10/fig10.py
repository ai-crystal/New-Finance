import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 10-1 三种稳定币的锚定机制（示意图）
fig, ax = S.diagram(6.8, 3.2, ylim=(0, 52))

cols = [
    (2, "法币抵押", S.DEEP, S.DEEP_BG,
     ["用户存入美元", "发行方持有\n现金与短债", "链上代币\n1:1 兑付"]),
    (35, "加密超额抵押", S.GOLD, S.GOLD_L,
     ["锁入以太币\n抵押率 150%", "合约生成\n稳定币", "价格下跌\n触发清算"]),
    (68, "算法稳定", S.RED, S.RED_L,
     ["价格低于 1", "销毁稳定币\n增发治理币", "信心流失时\n螺旋下跌"]),
]
for x0, title, ec, fc, rows in cols:
    S.label(ax, x0 + 15, 48, title, fs=7.8, color=ec, weight="bold")
    for i, txt in enumerate(rows):
        y = 35 - i * 13
        S.box(ax, x0, y, 30, 9, txt, fc=fc, ec=ec, fs=7.0)
        if i < 2:
            S.arrow(ax, (x0 + 15, y), (x0 + 15, y - 4), color=ec, mutation=8)

S.line(ax, (33, 10), (33, 49), color=S.LGRAY, lw=0.8)
S.line(ax, (66, 10), (66, 49), color=S.LGRAY, lw=0.8)
S.label(ax, 50, 2.2, "前两种的稳定来自资产，后一种的稳定来自预期", fs=7.2, color=S.GRAY)
S.save(fig, "intro", "ch10", "fig10-1.png")
