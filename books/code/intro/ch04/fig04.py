import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 4-1 哈希压缩与雪崩效应（示意图）
fig, ax = S.diagram(6.8, 2.5, ylim=(6, 50))

rows = [
    (34, "输入 A：区块链", "3a7f9c1e…4b02", S.DEEP_L, S.DEEP_BG),
    (12, "输入 B：区块连", "e91c40d7…8fa6", S.GOLD, S.GOLD_L),
]
for y, src, out, ec, fc in rows:
    S.box(ax, 2, y, 24, 10, src, fc=S.BG, ec=S.GRAY, fs=7.6)
    S.box(ax, 29, y, 14, 10, "SHA-256", fc=fc, ec=ec, fs=7.4)
    S.box(ax, 46, y, 34, 10, "输出 " + out, fc=fc, ec=ec, fs=7.2)
    S.arrow(ax, (26, y + 5), (29, y + 5))
    S.arrow(ax, (43, y + 5), (46, y + 5))

S.label(ax, 63, 47, "64 位十六进制，长度固定", fs=7.0, color=S.GRAY)
S.arrow(ax, (18, 33.5), (18, 22.5), color=S.GRAY, lw=0.8, ls="--", mutation=8)
S.label(ax, 21, 27.5, "只改一个字", fs=7.0, color=S.GRAY, ha="left")
S.label(ax, 63, 27.5, "输出几乎每一位都翻转", fs=7.2, color=S.INK)
S.save(fig, "intro", "ch04", "fig04-1.png")

# 图 4-2 梅克尔树（8 叶，突出验证 T5 所需的兄弟摘要）
fig, ax = S.diagram(6.8, 3.4, ylim=(0, 50))
W = 9.5
xs = [3 + i * 11.5 for i in range(8)]
centers = [x + W / 2 for x in xs]
levels = [8, 4, 2, 1]
ys = [6, 17, 28, 39]
path = {4}          # 待验证的叶子下标（T5）
node_x = {0: centers}
for lv in range(1, 4):
    prev = node_x[lv - 1]
    node_x[lv] = [(prev[2 * i] + prev[2 * i + 1]) / 2 for i in range(len(prev) // 2)]

for i, x in enumerate(xs):
    hot = i in path
    S.box(ax, x, ys[0], W, 7, "T%d" % (i + 1), fs=7.0,
          fc=S.GOLD_L if hot else S.BG, ec=S.GOLD if hot else S.GRAY)
for lv in (1, 2, 3):
    for i, cx in enumerate(node_x[lv]):
        S.box(ax, cx - W / 2, ys[lv], W, 7, "H%d%d" % (lv, i + 1), fs=6.6,
              fc=S.DEEP_BG, ec=S.DEEP_L)
S.box(ax, node_x[3][0] - 12, ys[3], 24, 7, "默克尔根", fs=7.4, fc=S.DEEP_BG, ec=S.DEEP)

for i, cx in enumerate(centers):
    S.line(ax, (cx, ys[0] + 7), (node_x[1][i // 2], ys[1]), color=S.GRAY, lw=0.6)
for lv in (1, 2):
    for i, cx in enumerate(node_x[lv]):
        S.line(ax, (cx, ys[lv] + 7), (node_x[lv + 1][i // 2], ys[lv + 1]),
               color=S.GRAY, lw=0.6)
# 高亮验证路径
S.line(ax, (centers[4], ys[0] + 7), (node_x[1][2], ys[1]), color=S.GOLD, lw=1.6)
S.line(ax, (node_x[1][2], ys[1] + 7), (node_x[2][1], ys[2]), color=S.GOLD, lw=1.6)
S.line(ax, (node_x[2][1], ys[2] + 7), (node_x[3][0], ys[3]), color=S.GOLD, lw=1.6)
S.label(ax, 90, 2.0, "验证 T5 只需兄弟摘要 T6、H14、H21", fs=7.0, color=S.GOLD, ha="center")
S.save(fig, "intro", "ch04", "fig04-2.png")
