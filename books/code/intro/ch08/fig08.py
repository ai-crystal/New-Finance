import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 8-1 累计发行量与减半
# 数据来源：按比特币发行规则直接计算，补贴 50 BTC 起、每 210000 块减半，逐段累加。
fig, ax = S.canvas(6.6, 3.2)
HALV = 210000
subsidy = 50.0
xs, ys = [0], [0.0]
total = 0.0
for k in range(34):
    h0 = k * HALV
    total += subsidy * HALV
    xs.extend([h0, h0 + HALV])
    ys.extend([total - subsidy * HALV, total])
    subsidy /= 2
ax.plot(xs, ys, color=S.DEEP, linewidth=1.6)
ax.axhline(21e6, color=S.GOLD, linestyle="--", linewidth=1.1)
ax.text(0.6e6, 21.4e6, "总量上限 2100 万枚", color=S.GOLD, fontsize=9.5)
for k in range(5):
    h = k * HALV
    ax.axvline(h, color=S.LGRAY, linestyle=":", linewidth=0.8)
ax.annotate("第 1 次减半\n25 枚", xy=(HALV, 10.5e6), xytext=(0.95e6, 13.6e6),
            fontsize=8.6, color=S.INK,
            arrowprops=dict(arrowstyle="-", color=S.GRAY, lw=0.7))
ax.set_xlabel("区块高度")
ax.set_ylabel("累计发行量（枚）")
ax.set_xlim(0, 2.1e6)
ax.set_ylim(0, 23e6)
ax.set_xticks([0, 0.5e6, 1.0e6, 1.5e6, 2.0e6])
ax.set_xticklabels(["0", "50 万", "100 万", "150 万", "200 万"])
ax.set_yticks([0, 5e6, 10e6, 15e6, 20e6])
ax.set_yticklabels(["0", "500 万", "1000 万", "1500 万", "2000 万"])
S.save(fig, "intro", "ch08", "fig08-1.png")
