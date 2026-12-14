import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import math
import figstyle as S

# 图 5-1 查找跳数随网络规模的变化
# 纵轴不是实测数据，按 Kademlia 与 Chord 的期望跳数公式 log2(N) 直接计算：
# 节点数 N 每翻十倍，跳数增加 log2(10) ≈ 3.32。横轴为对数刻度。
fig, ax = S.canvas(6.4, 3.0)
fig.subplots_adjust(left=0.13, right=0.97, top=0.95, bottom=0.19)

exp = [3, 4, 5, 6, 7, 8, 9]
ns = [10 ** e for e in exp]
hops = [math.log2(n) for n in ns]

ax.plot(ns, hops, color=S.DEEP, lw=1.4)
ax.plot(ns, hops, "o", color=S.DEEP, ms=3.4, zorder=3)

ax.annotate("10 跳", (ns[0], hops[0]), textcoords="offset points",
            xytext=(8, -12), ha="left", fontsize=9, color=S.GOLD)
ax.annotate("20 跳", (ns[3], hops[3]), textcoords="offset points",
            xytext=(0, -14), ha="center", fontsize=9, color=S.GOLD)
ax.annotate("30 跳", (ns[6], hops[6]), textcoords="offset points",
            xytext=(-6, 9), ha="right", fontsize=9, color=S.GOLD)

ax.set_xscale("log")
ax.set_xlabel("网络中的节点数")
ax.set_ylabel("查找跳数")
ax.set_xlim(4e2, 4e9)
ax.set_ylim(0, 34)
ax.set_xticks(ns)
ax.set_xticklabels(["$10^%d$" % e for e in exp])
ax.grid(axis="x", color=S.LGRAY, lw=0.5, alpha=0.7)

S.save(fig, "bitcoin-p2p", "ch05", "fig05-1.png")
