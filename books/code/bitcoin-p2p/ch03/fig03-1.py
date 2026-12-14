import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 3-1 梅克尔树结构（示意图）
# 八片叶子逐层两两归并到根。金色路径是 tx5 自己那一支，验证时需要另外
# 提供 tx6、H7-8 两个兄弟哈希，加上根本身一起算三遍。
fig, ax = S.diagram(6.8, 3.6, ylim=(0, 50))

leaves = [7 + 11 * i for i in range(8)]
centers = [x + 4.5 for x in leaves]

for i, x in enumerate(leaves):
    hot = i == 4
    S.box(ax, x, 4, 9, 8, "tx%d" % (i + 1),
          fc=S.GOLD_L if hot else S.BG,
          ec=S.GOLD if hot else S.GRAY, fs=7.0)

pairs = []
for i in range(4):
    cx = (centers[2 * i] + centers[2 * i + 1]) / 2
    pairs.append(cx)
    hot = i == 2
    S.box(ax, cx - 5.5, 16, 11, 8, "H%d-%d" % (2 * i + 1, 2 * i + 2),
          fc=S.GOLD_L if hot else S.DEEP_BG,
          ec=S.GOLD if hot else S.DEEP_L, fs=7.0)
    S.arrow(ax, (centers[2 * i] + 1.6, 12), (cx - 2.0, 16),
            color=S.GOLD if hot else S.GRAY, lw=1.1 if hot else 0.9)
    S.arrow(ax, (centers[2 * i + 1] - 1.6, 12), (cx + 2.0, 16),
            color=S.GRAY, lw=0.9)

quads = []
for i in range(2):
    cx = (pairs[2 * i] + pairs[2 * i + 1]) / 2
    quads.append(cx)
    hot = i == 1
    S.box(ax, cx - 5.5, 28, 11, 8, "H%d-%d" % (4 * i + 1, 4 * i + 4),
          fc=S.GOLD_L if hot else S.DEEP_BG,
          ec=S.GOLD if hot else S.DEEP_L, fs=7.0)
    S.arrow(ax, (pairs[2 * i], 24), (cx - 2.0, 28),
            color=S.GOLD if hot else S.GRAY, lw=1.1 if hot else 0.9)
    S.arrow(ax, (pairs[2 * i + 1], 24), (cx + 2.0, 28), color=S.GRAY, lw=0.9)

S.box(ax, 42, 40, 16, 8, "梅克尔根", fc=S.DEEP, ec=S.DEEP, tc=S.WHITE, fs=7.4)
S.arrow(ax, (quads[0], 36), (46, 40), color=S.GRAY, lw=0.9)
S.arrow(ax, (quads[1], 36), (54, 40), color=S.GOLD, lw=1.1)

S.label(ax, 16, 43.5, "验证 tx5 还要" + chr(10) + "tx6、H7-8、H1-4", fs=7.0, color=S.GOLD)

S.save(fig, "bitcoin-p2p", "ch03", "fig03-1.png")
