import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 8-1 区块补贴随区块高度的衰减
# 数据不是实测，按协议规则直接计算：初始 50 BTC，每 210000 块减半。
# 横轴取到第 33 次减半（约 693 万块），此后单块补贴不足 1 聪并被归零。
# 累计发行量 = 50 * 210000 * 2 * (1 - 0.5^n) → 上限 2100 万枚。
fig, ax = S.canvas(6.4, 3.1)
fig.subplots_adjust(left=0.11, right=0.97, top=0.95, bottom=0.19)

hs = [0.21 * k for k in range(34)]          # 单位：百万块
sub = [50.0 / (2 ** k) for k in range(34)]

ax.step(hs, sub, where="post", color=S.DEEP, lw=1.4)

for k, dx in ((0, 5), (1, 5), (2, 5), (3, 7)):
    ax.annotate("%g" % sub[k], (hs[k], sub[k]), textcoords="offset points",
                xytext=(dx, 5), ha="left", fontsize=8.5, color=S.GOLD)

ax.annotate("每 210000 块减半一次", xy=(0.42, 17), xytext=(1.0, 32),
            fontsize=9, color=S.GRAY,
            arrowprops=dict(arrowstyle="-|>", lw=0.8, color=S.GRAY,
                            shrinkA=2, shrinkB=3))
ax.annotate("约 2140 年发行完毕", xy=(6.9, 0.6), xytext=(4.9, 9),
            fontsize=9, color=S.GRAY,
            arrowprops=dict(arrowstyle="-|>", lw=0.8, color=S.GRAY,
                            shrinkA=2, shrinkB=3))

ax.set_xlabel("区块高度（百万块）")
ax.set_ylabel("区块补贴（BTC）")
ax.set_xlim(0, 7.0)
ax.set_ylim(0, 56)
ax.set_xticks([0, 1, 2, 3, 4, 5, 6])
ax.grid(axis="y", color=S.LGRAY, lw=0.5, alpha=0.7)

S.save(fig, "bitcoin-p2p", "ch08", "fig08-1.png")
