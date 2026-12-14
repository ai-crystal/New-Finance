import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 4-1 三种早期点对点网络的拓扑对照（示意图）
fig, ax = S.diagram(6.8, 3.5, ylim=(0, 50))

for x in (33.5, 66.5):
    S.line(ax, (x, 4), (x, 47), color=S.LGRAY, lw=0.7, ls="--")

# 一、Napster：中心索引
S.label(ax, 17, 47, "中心索引", fs=7.8, color=S.DEEP, weight="bold")
S.box(ax, 8, 34, 18, 8, "索引服务器", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.2)
for x in (3.5, 13, 22.5):
    S.box(ax, x, 10, 9, 8, "节点", fc=S.BG, ec=S.GRAY, fs=7.0)
S.arrow(ax, (8, 18), (11.5, 34), mutation=7)
S.arrow(ax, (17.5, 18), (17, 34), mutation=7)
S.arrow(ax, (27, 18), (22.5, 34), mutation=7)
S.label(ax, 17, 2.5, "索引一停，全网失联", fs=7.0, color=S.GRAY)

# 二、Gnutella：逐跳泛洪
S.label(ax, 46, 47, "逐跳泛洪", fs=7.8, color=S.DEEP, weight="bold")
for x, y in ((41, 36), (55, 27), (50, 9), (32, 9), (27, 27)):
    S.box(ax, x, y, 10, 8, "节点", fc=S.BG, ec=S.GRAY, fs=7.0)
S.arrow(ax, (51, 36.8), (55, 34.2), mutation=7, color=S.GOLD)
S.arrow(ax, (41, 36.8), (37, 34.2), mutation=7, color=S.GOLD)
S.arrow(ax, (58.9, 27), (56.1, 17), mutation=7, color=S.GOLD)
S.arrow(ax, (33.1, 27), (35.9, 17), mutation=7, color=S.GOLD)
S.line(ax, (50, 13), (42, 13), color=S.GRAY, lw=0.8)
S.label(ax, 44, 23, "查询 TTL 2\n重复抵达", fs=6.8, color=S.GOLD)
S.label(ax, 46, 2.5, "一跳扇出，两跳重叠", fs=7.0, color=S.GRAY)

# 三、BitTorrent：分片与互惠
S.label(ax, 83, 47, "分片互惠", fs=7.8, color=S.DEEP, weight="bold")
S.box(ax, 70, 36, 20, 8, "tracker", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.2)
S.box(ax, 67, 20, 14, 9, "片 1、3", fc=S.BG, ec=S.GRAY, fs=7.0)
S.box(ax, 86, 20, 13, 9, "片 2、4", fc=S.BG, ec=S.GRAY, fs=7.0)
S.box(ax, 76.5, 4, 14, 9, "片 1、4", fc=S.BG, ec=S.GRAY, fs=7.0)
S.line(ax, (74, 36), (74, 29), color=S.DEEP_L, lw=0.7, ls="--")
S.line(ax, (88, 36), (92, 29), color=S.DEEP_L, lw=0.7, ls="--")
S.line(ax, (83.5, 36), (83.5, 13), color=S.DEEP_L, lw=0.7, ls="--")
S.arrow(ax, (81, 24.5), (86, 24.5), style="<|-|>", mutation=7, color=S.GOLD)
S.arrow(ax, (78, 20), (79, 13), style="<|-|>", mutation=7, color=S.GOLD)
S.arrow(ax, (89, 20), (88, 13), style="<|-|>", mutation=7, color=S.GOLD)
S.label(ax, 83, 1.0, "缺什么要什么，按上传回馈", fs=6.8, color=S.GRAY)

S.save(fig, "bitcoin-p2p", "ch04", "fig04-1.png")
