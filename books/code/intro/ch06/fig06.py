import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S
import math

# 图 6-1 三种点对点结构的对照（示意图）
fig, ax = S.diagram(6.8, 3.4, ylim=(0, 54))

# 集中索引
S.label(ax, 16, 50, "集中索引", fs=7.8, color=S.DEEP, weight="bold")
S.box(ax, 8, 34, 16, 8, "目录服务器", fc=S.DEEP_BG, ec=S.DEEP, fs=7.4)
for i, (x, y) in enumerate([(2, 20), (13, 14), (25, 20)]):
    S.box(ax, x, y, 10, 6, "节点 %d" % (i + 1), fc=S.BG, ec=S.GRAY, fs=6.8)
    S.line(ax, (x + 5, y + 6), (16, 34), color=S.DEEP_L, lw=0.8)
S.label(ax, 16, 7, "目录一停，全网失效", fs=6.8, color=S.GRAY)

# 非结构化泛洪
S.label(ax, 50, 50, "非结构化泛洪", fs=7.8, color=S.TEAL, weight="bold")
pos = [(41, 36), (52, 36), (46, 28), (40, 22), (54, 22), (48, 15)]
for i, (x, y) in enumerate(pos):
    S.box(ax, x, y, 8, 6, "N%d" % (i + 1), fc=S.BG, ec=S.GRAY, fs=6.8)
for a, b in [(0, 2), (1, 2), (2, 3), (2, 4), (3, 5), (4, 5)]:
    S.line(ax, (pos[a][0] + 4, pos[a][1] + 3), (pos[b][0] + 4, pos[b][1] + 3),
           color=S.TEAL, lw=0.8)
S.label(ax, 47, 7, "查询要靠邻居转发", fs=6.8, color=S.GRAY)

# 结构化 DHT
S.label(ax, 82, 50, "结构化 DHT", fs=7.8, color=S.GOLD, weight="bold")
cx, cy, rr, bw, bh = 82, 27, 12, 9, 6
ids = [(90, "ID 0"), (0, "ID 64"), (270, "ID 128"), (180, "ID 192")]
for ang, nm in ids:
    a = math.radians(ang)
    x = cx + rr * math.cos(a) - bw / 2
    y = cy + rr * math.sin(a) - bh / 2
    S.box(ax, x, y, bw, bh, nm, fc=S.GOLD_L, ec=S.GOLD, fs=6.6)
S.box(ax, cx - 6.5, cy - bh / 2, 13, bh, "查找", fc=S.BG, ec=S.GRAY, fs=6.8)
S.line(ax, (cx, cy + bh / 2), (cx, cy + rr - bh / 2), color=S.GOLD, lw=0.9)
S.line(ax, (cx + 6.5, cy), (cx + rr - bw / 2, cy), color=S.GOLD, lw=0.9)
S.line(ax, (cx, cy - bh / 2), (cx, cy - rr + bh / 2), color=S.GOLD, lw=0.9)
S.line(ax, (cx - 6.5, cy), (cx - rr + bw / 2, cy), color=S.GOLD, lw=0.9)
S.label(ax, 82, 7, "按标识逐跳定位", fs=6.8, color=S.GRAY)
S.save(fig, "intro", "ch06", "fig06-1.png")
