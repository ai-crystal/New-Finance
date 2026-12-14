import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 9-1 一笔以太坊交易的旅程（示意图）
fig, ax = S.diagram(6.8, 3.2, ylim=(3, 54))

S.box(ax, 2, 38, 20, 9, "外部账户签名", fc=S.DEEP_BG, ec=S.DEEP, fs=7.4)
S.box(ax, 2, 20, 20, 9, "合约代码\n只按规则行动", fc=S.GOLD_L, ec=S.GOLD, fs=7.0)

S.box(ax, 27, 38, 20, 9, "节点验证\nnonce 余额 gas", fc=S.BG, ec=S.GRAY, fs=6.8)
S.box(ax, 52, 38, 20, 9, "内存池\n等待打包", fc=S.BG, ec=S.GRAY, fs=7.2)
S.box(ax, 77, 38, 20, 9, "打包进区块", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.2)
S.arrow(ax, (22, 42.5), (27, 42.5))
S.arrow(ax, (47, 42.5), (52, 42.5))
S.arrow(ax, (72, 42.5), (77, 42.5))

S.box(ax, 27, 18, 45, 11, "EVM 逐条执行：读状态、算 gas、写日志",
      fc=S.GOLD_L, ec=S.GOLD, fs=7.4)
S.arrow(ax, (12, 38), (12, 29), color=S.DEEP)
S.arrow(ax, (12, 29), (27, 24), color=S.DEEP)
S.arrow(ax, (52, 38), (52, 29), color=S.GRAY, ls="--")
S.label(ax, 55.5, 33.5, "取出执行", fs=6.8, color=S.GRAY, ha="left")

S.box(ax, 77, 18, 20, 11, "新状态根\n写入区块头", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.2)
S.arrow(ax, (72, 23.5), (77, 23.5), color=S.GOLD)
S.arrow(ax, (87, 38), (87, 29), color=S.GRAY, ls="--")
S.label(ax, 88.5, 33.5, "确认", fs=6.8, color=S.GRAY, ha="left")

S.label(ax, 49.5, 10, "所有节点算出同一结果，状态才能对齐", fs=7.2, color=S.GRAY)
S.save(fig, "intro", "ch09", "fig09-1.png")
