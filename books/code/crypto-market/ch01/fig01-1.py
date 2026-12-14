import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 1-1 订单簿深度示意
# 数据说明：本图不使用任何交易所的真实挂单快照。
# 每档挂单量由人为构造的线性递增给出，只用来展示“越远离中间价、
# 累积越厚”这一形状，属示意数据。
mid = 100.0
step = 0.1                     # 每档价格间隔 0.1，约占中间价的 0.1%
levels = 12
bid_px = [mid - step * (i + 1) for i in range(levels)]
ask_px = [mid + step * (i + 1) for i in range(levels)]
bid_sz = [6 + 2.2 * i for i in range(levels)]   # 靠盘口薄，远端厚（构造）
ask_sz = [5 + 2.0 * i for i in range(levels)]

fig, ax = S.canvas(6.6, 3.6)
ax.set_facecolor("white")
ax.bar(bid_px, bid_sz, width=step * 0.72, color=S.GREEN, alpha=0.78,
       label="买盘挂单", zorder=2)
ax.bar(ask_px, ask_sz, width=step * 0.72, color=S.RED, alpha=0.78,
       label="卖盘挂单", zorder=2)
ax.axvline(mid, color=S.DEEP, lw=1.0, ls="--", zorder=3)

ax.set_xlabel("价格（中间价 = 100，示意）")
ax.set_ylabel("每档挂单量（构造数据）")
ax.set_xlim(mid - step * levels - 0.28, mid + step * levels + 0.28)
ax.set_ylim(-11, 44)
ax.set_yticks([0, 10, 20, 30])
ax.legend(loc="upper left", frameon=False, ncol=1, handlelength=1.2)
ax.text(mid + 0.62, 30, "离中间价越远，档位越厚", ha="left", va="center",
        fontsize=10, color=S.GRAY)
ax.text(mid - 0.62, 30, "吃单先吃这里", ha="right", va="center",
        fontsize=10, color=S.GRAY)

# 价差用轴下方的括线标出，避免压住柱体
ax.plot([mid - step * 0.5] * 2, [-1.2, -5.0], color=S.INK, lw=0.8)
ax.plot([mid + step * 0.5] * 2, [-1.2, -5.0], color=S.INK, lw=0.8)
ax.plot([mid - step * 0.5, mid + step * 0.5], [-5.0, -5.0], color=S.INK, lw=0.8)
ax.text(mid, -7.8, "价差", ha="center", va="center", fontsize=10, color=S.INK)
ax.axhline(0, color=S.GRAY, lw=0.7)

S.save(fig, "crypto-market", "ch01", "fig01-1.png")
