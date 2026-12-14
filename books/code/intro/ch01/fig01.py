import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 1-1 一笔跨境汇款的路由（示意图，不对应具体机构）
fig, ax = S.diagram(6.8, 3.0, ylim=(4, 50))

S.box(ax, 3, 32, 17, 10, "买方\n开罗", fc=S.BG, ec=S.GRAY, fs=8.0)
S.box(ax, 25, 32, 17, 10, "开罗银行", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.0)
S.box(ax, 57, 32, 17, 10, "深圳银行", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.0)
S.box(ax, 79, 32, 17, 10, "出口商\n深圳", fc=S.BG, ec=S.GRAY, fs=8.0)

S.arrow(ax, (20, 37), (25, 37))
S.arrow(ax, (42, 37), (57, 37), color=S.GOLD)
S.arrow(ax, (74, 37), (79, 37))
S.label(ax, 49.5, 40.6, "SWIFT 报文", fs=7.2, color=S.GOLD)

S.box(ax, 39, 10, 21, 10, "纽约代理行\n两家的美元账户", fc=S.GOLD_L, ec=S.GOLD, fs=7.8)
S.line(ax, (33.5, 32), (43, 20), color=S.GRAY, lw=0.7, ls="--")
S.line(ax, (65.5, 32), (56, 20), color=S.GRAY, lw=0.7, ls="--")
S.label(ax, 30.5, 25.5, "记账", fs=7.0, color=S.GRAY)
S.label(ax, 69.0, 25.5, "记账", fs=7.0, color=S.GRAY)
S.save(fig, "intro", "ch01", "fig01-1.png")

# 图 1-2 两条路径的对照（示意图）
fig, ax = S.diagram(6.8, 2.6, ylim=(14, 50))

S.label(ax, 24, 46, "银行电汇", fs=8.4, color=S.DEEP, weight="bold")
xs = [2, 18, 34]
names = ["付款行", "代理行", "收款行"]
for x, nm in zip(xs, names):
    S.box(ax, x, 30, 11, 8, nm, fc=S.BG, ec=S.GRAY, fs=7.4)
for x in (13, 29):
    S.arrow(ax, (x, 34), (x + 5, 34), mutation=8)
S.label(ax, 24, 24, "每一跳重新记账、收费、对账", fs=7.2, color=S.GRAY)
S.label(ax, 24, 18, "一到五个工作日", fs=7.6, color=S.INK)

S.line(ax, (50, 16), (50, 47), color=S.LGRAY, lw=0.8)

S.label(ax, 76, 46, "链上转账", fs=8.4, color=S.GOLD, weight="bold")
S.box(ax, 54, 30, 11, 8, "付款钱包", fc=S.GOLD_L, ec=S.GOLD, fs=7.2)
S.box(ax, 70, 30, 13, 8, "点对点网络", fc=S.GOLD_L, ec=S.GOLD, fs=7.4)
S.box(ax, 88, 30, 11, 8, "收款地址", fc=S.GOLD_L, ec=S.GOLD, fs=7.2)
S.arrow(ax, (65, 34), (70, 34), color=S.GOLD, mutation=8)
S.arrow(ax, (83, 34), (88, 34), color=S.GOLD, mutation=8)
S.label(ax, 77, 24, "全网验证同一份账本", fs=7.2, color=S.GRAY)
S.label(ax, 77, 18, "十分钟到一小时，不可撤回", fs=7.6, color=S.INK)
S.save(fig, "intro", "ch01", "fig01-2.png")
