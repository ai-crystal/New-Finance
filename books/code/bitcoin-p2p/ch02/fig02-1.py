import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 2-1 一笔交易的输入输出结构（示意图）
# 金额是演示用的示例数值，只体现“输入合计 = 收款 + 找零 + 手续费”的恒等式：
# 0.05 + 0.008 = 0.058；0.012 + 0.0458 = 0.0578；差额 0.0002 为手续费。
fig, ax = S.diagram(6.8, 3.0, ylim=(0, 50))

# 左：两笔旧的未花费输出
S.label(ax, 14.5, 48, "可动用的 UTXO", fs=7.2, color=S.GRAY)
S.box(ax, 2, 37, 25, 9, "旧输出 A\n0.05 BTC", fc=S.BG, ec=S.GRAY, fs=7.4)
S.box(ax, 2, 25, 25, 9, "旧输出 B\n0.008 BTC", fc=S.BG, ec=S.GRAY, fs=7.4)

# 中：交易本体
S.box(ax, 32, 22, 30, 24, "", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.6)
S.label(ax, 47, 41, "这笔交易", fs=8.2, color=S.DEEP, weight="bold")
S.label(ax, 47, 35.5, "版本 2", fs=7.2, color=S.GRAY)
S.label(ax, 47, 30.5, "输入 2 个", fs=7.4)
S.label(ax, 47, 25.5, "输出 2 个", fs=7.4)

# 右：两个新输出与一项手续费
S.box(ax, 68, 37, 28, 9, "收款输出\n0.012 BTC", fc=S.GOLD_L, ec=S.GOLD, fs=7.4)
S.box(ax, 68, 25, 28, 9, "找零输出\n0.0458 BTC", fc=S.GOLD_L, ec=S.GOLD, fs=7.4)
S.box(ax, 68, 12, 28, 8, "手续费 0.0002\n无输出，归矿工", fc=S.WHITE, ec=S.GOLD,
      fs=7.2, ls="--")

S.arrow(ax, (27, 41.5), (32, 41.5))
S.arrow(ax, (27, 29.5), (32, 29.5))
S.arrow(ax, (62, 41.5), (68, 41.5), color=S.GOLD)
S.arrow(ax, (62, 29.5), (68, 29.5), color=S.GOLD)
S.arrow(ax, (62, 24.5), (68, 16), color=S.GOLD, ls="--")

S.label(ax, 47, 7, "输入合计减输出合计，差额由减法得出，交易里没有这个字段",
        fs=7.2, color=S.GRAY)

S.save(fig, "bitcoin-p2p", "ch02", "fig02-1.png")
