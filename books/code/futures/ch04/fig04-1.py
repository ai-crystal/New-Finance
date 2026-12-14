import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 4-1 套保前后采购成本随现货价格的变化（按公式计算，示例参数）。
# 参数设定（本书假设值，不是市场数据）：今日现货 3900 元/吨，对应月份期货 3980 元/吨，
# 敞口 5 万吨，按一比一在期货上买入 5000 手（10 吨/手）。
# 套保后实际采购单价 = F0 + b_t，其中 b_t = S_t - F_t 为到期基差；
# 基准情形 b_t = 20（基差走强），另一情形 b_t = 100（基差走阔）。
S.setup()
import matplotlib.pyplot as plt  # noqa: E402

S_spot = [3400, 3500, 3600, 3700, 3800, 3900, 4000, 4100, 4200, 4300, 4400, 4500]
F0 = 3980

fig, ax = S.canvas(6.6, 3.6)

ax.plot(S_spot, S_spot, color=S.GRAY, lw=1.5, label="未套保：成本=现货价")
ax.axhline(F0 + 20, color=S.DEEP, lw=1.8, label="套保后：基差 20 元")
ax.axhline(F0 + 100, color=S.GOLD, lw=1.4, ls="--", label="套保后：基差 100 元")

ax.axvline(3900, color=S.LGRAY, lw=0.9, ls=":")
ax.text(3915, 3380, "今日现货 3900", fontsize=8.6, color=S.GRAY, va="bottom")
ax.plot([3900], [3900], marker="o", ms=4.5, color=S.GRAY)
ax.plot([3900], [F0 + 20], marker="o", ms=4.5, color=S.DEEP)

ax.text(4495, 3885, "锁定在 4000", fontsize=8.8, color=S.DEEP, ha="right")
ax.text(4495, 4110, "基差走阔到 100：4080", fontsize=8.8, color=S.GOLD, ha="right")
ax.text(4495, 3700, "现货价越低，未套保越省", fontsize=8.4, color=S.GRAY, ha="right")

ax.set_xlabel("三个月后的现货价格（元/吨）")
ax.set_ylabel("实际采购单价（元/吨）")
ax.set_xlim(3400, 4500)
ax.set_ylim(3300, 4600)
ax.legend(loc="upper left", frameon=False, fontsize=9.4)
S.save(fig, "futures", "ch04", "fig04-1.png")
