import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 6-1 一笔交易从钱包到六个确认的消息时序（示意图）
fig, ax = S.diagram(6.8, 3.6, ylim=(0, 54))

lanes = [(4, "钱包"), (40, "邻居节点"), (76, "其余网络")]
for x, name in lanes:
    S.box(ax, x, 45, 20, 7, name, fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.4)
    S.line(ax, (x + 10, 45), (x + 10, 4), color=S.LGRAY, lw=0.8, ls="--")

S.arrow(ax, (14, 39), (50, 39), color=S.GOLD, mutation=8)
S.label(ax, 32, 41.4, "tx 原始字节", fs=6.9, color=S.GOLD)

S.arrow(ax, (50, 33), (86, 33), mutation=8)
S.label(ax, 68, 35.4, "inv 只报哈希", fs=6.9)

S.arrow(ax, (86, 27), (50, 27), mutation=8)
S.label(ax, 68, 29.4, "getdata 索取", fs=6.9)

S.arrow(ax, (50, 21), (86, 21), mutation=8)
S.label(ax, 68, 23.4, "tx 转发扩散", fs=6.9)

S.arrow(ax, (86, 14), (14, 14), mutation=8, color=S.DEEP)
S.label(ax, 31, 16.2, "block 打包，账本上第一次确认", fs=6.8, color=S.DEEP)

S.label(ax, 50, 7.0, "此后每多一个块加一次确认，六次之后多数钱包才认账",
        fs=7.0, color=S.GRAY)

S.save(fig, "bitcoin-p2p", "ch06", "fig06-1.png")
