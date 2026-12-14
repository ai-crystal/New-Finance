import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 1-1 UTXO 与账户模型的记账单位对照（示意图，金额为虚构例子）
fig, ax = S.diagram(6.8, 3.5, ylim=(0, 50))

# 左：UTXO
S.label(ax, 24, 45, "UTXO 模型", fs=8.6, color=S.DEEP, weight="bold")
S.box(ax, 2, 33, 14, 7, "输出 A  0.30", fc=S.BG, ec=S.GRAY, fs=7.6)
S.box(ax, 2, 24, 14, 7, "输出 B  0.50", fc=S.BG, ec=S.GRAY, fs=7.6)
S.box(ax, 2, 15, 14, 7, "输出 C  1.20", fc=S.BG, ec=S.GRAY, fs=7.6)

S.box(ax, 19, 21, 14, 13, "交易\n作废输入\n造出新输出", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.4)
S.arrow(ax, (16.5, 36.5), (19, 32.0), mutation=8)
S.arrow(ax, (16.5, 27.5), (19, 27.5), mutation=8)
S.arrow(ax, (16.5, 18.5), (19, 23.0), mutation=8)

S.box(ax, 37, 27, 11, 9.5, "付款 1.90\n找零 0.05", fc=S.GOLD_L, ec=S.GOLD, fs=7.2)
S.arrow(ax, (33.5, 27.5), (37, 30.0), mutation=8)
S.label(ax, 24, 10, "余额 = 未花费输出之和", fs=7.2, color=S.GRAY)

S.line(ax, (51, 8), (51, 47), color=S.LGRAY, lw=0.8)

# 右：账户
S.label(ax, 76, 45, "账户模型", fs=8.6, color=S.GOLD, weight="bold")
S.box(ax, 55, 30, 16, 8, "账户 A\n余额 2.00", fc=S.BG, ec=S.GRAY, fs=7.4)
S.box(ax, 81, 30, 16, 8, "账户 B\n余额 7.50", fc=S.BG, ec=S.GRAY, fs=7.4)
S.arrow(ax, (71.5, 34), (80.5, 34), color=S.GOLD, mutation=8)
S.label(ax, 76, 40.6, "转 1.90", fs=7.2, color=S.GOLD)

S.box(ax, 55, 16, 42, 9, "账户 A 的状态\n余额 / nonce / 代码哈希 / 存储根", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.2)
S.line(ax, (63, 20.5), (63, 30), color=S.GRAY, lw=0.7, ls="--")
S.label(ax, 76, 10, "余额是一个字段，读一次就够", fs=7.2, color=S.GRAY)

S.label(ax, 50, 3.0, "同一个“余额”，一边是求和，一边是读字段", fs=7.2, color=S.GRAY)
S.save(fig, "chain-eng", "ch01", "fig01-1.png")
