import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 2-1 EVM 执行环境与三层数据位置（示意图，不涉及具体数据）
fig, ax = S.diagram(6.8, 3.5, ylim=(0, 50))

# 交易入口
S.box(ax, 1.5, 27, 14, 10, "交易\ncalldata\n与 gas", fc=S.BG, ec=S.GRAY, fs=7.4)
S.arrow(ax, (15.5, 32), (22.8, 32))

# 执行环境外框
S.rect(ax, 21, 13.2, 58, 32, fc="none", ec=S.LGRAY, lw=1.0, ls="--", zorder=1)
S.label(ax, 50, 47.4, "EVM 执行环境　每个节点各自跑一遍", fs=7.6, color=S.DEEP)

# 栈 / 代码 / gas
S.box(ax, 23, 32.5, 17, 10, "栈\n1024 层\n每格 256 位", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.2)
S.box(ax, 43, 32.5, 17, 10, "代码与 PC\nopcode 逐条解释", fc=S.BG, ec=S.GRAY, fs=7.2)
S.box(ax, 63, 32.5, 14, 10, "gas\n计数器", fc=S.GOLD_L, ec=S.GOLD, fs=7.2)

# 内存 / 存储
S.box(ax, 23, 16, 20, 10, "内存\n按字扩展\n调用结束即丢", fc=S.BG, ec=S.GRAY, fs=7.2)
S.box(ax, 47, 16, 16, 10, "存储\n按槽计费\n持久", fc=S.PLUM_L, ec=S.PLUM, fs=7.2)

S.arrow(ax, (31.5, 32), (31.5, 26.4), mutation=8)
S.arrow(ax, (43.4, 21), (46.6, 21), mutation=8)

# 世界状态
S.box(ax, 84, 16, 14, 10, "世界状态\n存储树", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.2)
S.arrow(ax, (63.4, 21), (83.6, 21), color=S.PLUM, mutation=8)
S.label(ax, 73.5, 24.4, "写回", fs=6.8, color=S.PLUM)

S.label(ax, 50, 8.6, "同一段字节码，在任何节点上都要走出同一条轨迹", fs=7.2, color=S.GRAY)
S.save(fig, "chain-eng", "ch02", "fig02-1.png")
