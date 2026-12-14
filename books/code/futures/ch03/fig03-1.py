import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 3-1 保证金账户的权益演变（示例计算）。
# 数据全部来自本书第三章表 3-1 的假设价格路径，不是市场数据：
# 两手豆粕多单，开仓价 3100 元/吨，交易单位 10 吨/手，合约价值 62000 元，
# 开仓保证金 6200 元（10%），维持保证金 4960 元（8%），初始权益 8000 元。
days = [0, 1, 2, 3, 4, 5, 6, 7]
price = [3100, 3078, 3051, 3024, 2996, 2940, 2952, 2916]
equity = [8000]
for i in range(1, len(price)):
    equity.append(equity[-1] + (price[i] - price[i - 1]) * 20)

fig, ax = S.canvas(6.6, 3.5)

ax.axhspan(0, 4960, color=S.RED_L, alpha=0.55, zorder=0)
ax.plot(days, equity, marker="o", ms=4.2, color=S.DEEP, zorder=4, label="账户权益")
ax.axhline(6200, color=S.GOLD, lw=1.1, ls="--", zorder=2)
ax.axhline(4960, color=S.RED, lw=1.1, ls="--", zorder=2)

for i, e in enumerate(equity):
    off = 240 if i not in (5, 6, 7) else -430
    ax.annotate("%d" % e, (days[i], e), textcoords="offset points",
                xytext=(0, 8 if off > 0 else -14), ha="center",
                fontsize=8.2, color=S.INK)

ax.annotate("追保：需补至 6200 元", xy=(5, 4800), xytext=(2.1, 3450),
            fontsize=9.0, color=S.RED,
            arrowprops=dict(arrowstyle="-|>", color=S.RED, lw=0.9,
                            shrinkA=1, shrinkB=3, mutation_scale=9))
ax.annotate("未补足，第 7 个结算日强平", xy=(7, 4320), xytext=(3.9, 2500),
            fontsize=9.0, color=S.INK,
            arrowprops=dict(arrowstyle="-|>", color=S.GRAY, lw=0.9,
                            shrinkA=1, shrinkB=3, mutation_scale=9))

ax.text(0.06, 6260, "开仓保证金 6200", fontsize=8.8, color=S.GOLD, va="bottom")
ax.text(0.06, 4050, "维持保证金 4960", fontsize=8.8, color=S.RED, va="bottom")
ax.text(0.06, 1650, "低于维持线：进入强平区", fontsize=8.8, color=S.RED, alpha=0.85)

ax.set_xlabel("结算日序号（0 为开仓日）")
ax.set_ylabel("账户权益（元）")
ax.set_xlim(-0.4, 7.5)
ax.set_ylim(0, 9000)
ax.set_xticks(days)
ax.set_xticklabels([str(d) for d in days])
S.save(fig, "futures", "ch03", "fig03-1.png")
