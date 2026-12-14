import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 2-1 货币形态的演变（示意图，不按时间比例）
fig, ax = S.diagram(6.8, 2.5, ylim=(0, 50))
items = [
    (1, "实物货币\n贝壳 布匹"),
    (21, "铸币\n铜钱 银元"),
    (41, "票据\n交子 银票"),
    (61, "银行存款\n账上数字"),
    (81, "法币与\n电子支付"),
]
for x, txt in items:
    S.box(ax, x, 24, 16.5, 12, txt, fc=S.BG, ec=S.GRAY, fs=7.8)
for x in (17.5, 37.5, 57.5, 77.5):
    S.arrow(ax, (x, 30), (x + 3.5, 30), mutation=8)
S.arrow(ax, (3, 11), (95, 11), color=S.GOLD, lw=1.2, mutation=10)
S.label(ax, 49, 16, "承认逐步集中到更少的机构手里", fs=7.4, color=S.GOLD)
S.label(ax, 49, 5.5, "载体在变，账本的语法没有变", fs=7.2, color=S.GRAY)
S.save(fig, "intro", "ch02", "fig02-1.png")

# 图 2-2 部分准备金的存款扩张（准备金率 10%，原始存款 100 元）
# 每轮可贷出 90%，新增存款按 0.9 的等比数列衰减，累计上限 100 ÷ 10% = 1000 元
fig, ax = S.canvas(6.4, 3.0)
r = 0.10
orig = 100.0
rounds = list(range(1, 9))
dep = [orig * (1 - r) ** (k - 1) for k in rounds]
cum, cums = 0.0, []
for d in dep:
    cum += d
    cums.append(cum)
ax.bar(rounds, dep, width=0.55, color=S.DEEP_L, edgecolor=S.DEEP, linewidth=0.6,
       label="该轮新增存款")
ax.plot(rounds, cums, color=S.GOLD, marker="o", markersize=3.6, linewidth=1.4,
        label="累计存款")
for k, d in zip(rounds, dep):
    ax.text(k, d + 22, "%.1f" % d, ha="center", va="bottom", fontsize=8.2, color=S.INK)
ax.text(8, cums[-1] - 90, "%.0f" % cums[-1], ha="center", va="top", fontsize=8.8,
        color=S.GOLD)
ax.set_xlabel("轮次")
ax.set_ylabel("金额（元）")
ax.set_xticks(rounds)
ax.set_ylim(0, 1080)
ax.legend(loc="upper right", frameon=False)
S.save(fig, "intro", "ch02", "fig02-2.png")
