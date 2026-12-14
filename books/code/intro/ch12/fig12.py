import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 12-1 三类定性的分野（示意图）
fig, ax = S.diagram(6.8, 3.0, ylim=(2, 50))

S.box(ax, 34, 38, 32, 8, "同一枚代币", fc=S.BG, ec=S.GRAY, fs=8.0)
cols = [
    (3, "证券", S.DEEP, S.DEEP_BG, "投资合同认定\n信息披露与注册"),
    (35, "商品与衍生品", S.TEAL, S.DEEP_BG, "期货与永续合约\n交易所自律规则"),
    (67, "支付工具与虚拟资产", S.GOLD, S.GOLD_L, "发行与储备要求\n服务商持牌"),
]
for x, title, ec, fc, body in cols:
    S.box(ax, x, 22, 30, 9, title, fc=fc, ec=ec, fs=7.4, weight="bold")
    S.box(ax, x, 6, 30, 11, body, fc=S.BG, ec=S.GRAY, fs=7.0)
    S.arrow(ax, (50, 38), (x + 15, 31), color=ec, mutation=9)
    S.arrow(ax, (x + 15, 22), (x + 15, 17), color=ec, mutation=8)
S.save(fig, "intro", "ch12", "fig12-1.png")
