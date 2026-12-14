import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 8-1 三张到期损益图（按公式绘制，示例参数）。
# 参数为本书设定的假设值：行权价 K = 4000 元/吨，看涨权利金 c = 120 元，
# 看跌权利金 p = 110 元，现货成本 S0 = 3950 元。价格区间 3600 ~ 4400 元。
S.setup()
import matplotlib.pyplot as plt  # noqa: E402

K = 4000.0
c = 120.0
put_p = 110.0
S0 = 3950.0
px = [3600 + 8 * i for i in range(101)]

call = [max(s - K, 0) - c for s in px]
put = [max(K - s, 0) - put_p for s in px]
prot = [(s - S0) + max(K - s, 0) - put_p for s in px]

fig, ax = S.canvas(6.6, 3.7)

ax.axhline(0, color=S.GRAY, lw=0.9)
ax.axvline(K, color=S.LGRAY, lw=0.9, ls=":")
ax.plot(px, call, color=S.DEEP, lw=1.8, label="买入看涨：付 120")
ax.plot(px, put, color=S.GOLD, lw=1.8, ls="--", label="买入看跌：付 110")
ax.plot(px, prot, color=S.TEAL, lw=2.0, label="保护性看跌：成本 3950")
ax.plot([K], [0], marker="o", ms=4.5, color=S.GRAY)

ax.text(K - 15, 345, "行权价 4000", fontsize=8.6, color=S.GRAY, ha="right")
ax.text(4388, 34, "现货加看跌：最大亏损 60 元", fontsize=8.4, color=S.TEAL, ha="right")
ax.text(3660, -120 - 26, "看涨最大亏损 -120", fontsize=8.4, color=S.DEEP)
ax.text(4225, -110 - 34, "看跌最大亏损 -110", fontsize=8.4, color=S.GOLD, ha="left")

ax.set_xlabel("到期时标的价格（元/吨）")
ax.set_ylabel("到期损益（元/吨）")
ax.set_xlim(3600, 4400)
ax.set_ylim(-240, 400)
ax.legend(loc="lower left", bbox_to_anchor=(0.0, 1.0), ncol=3, frameon=False,
          fontsize=8.8, handlelength=1.8, columnspacing=1.4, borderaxespad=0.2)
S.save(fig, "futures", "ch08", "fig08-1.png")
