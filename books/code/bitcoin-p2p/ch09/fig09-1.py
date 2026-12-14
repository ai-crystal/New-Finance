import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 9-1 节点周边的工具链与数据流（示意图）
fig, ax = S.diagram(6.8, 3.2, ylim=(0, 50))

S.box(ax, 2, 20, 20, 10, "脚本 / 命令行", fc=S.BG, ec=S.GRAY, fs=7.4)
S.box(ax, 36, 18, 28, 14, "bitcoind", fc=S.DEEP_BG, ec=S.DEEP_L, fs=8.4)
S.box(ax, 74, 20, 24, 10, "磁盘上的链数据\nblocks / chainstate", fc=S.BG, ec=S.GRAY, fs=6.8)
S.box(ax, 36, 39, 28, 8, "其他节点", fc=S.BG, ec=S.GRAY, fs=7.4)

S.arrow(ax, (22, 27), (36, 27), style="<|-|>", mutation=8)
S.label(ax, 29, 30.4, "JSON-RPC", fs=6.4, color=S.GOLD)

S.arrow(ax, (64, 25), (74, 25), style="<|-|>", mutation=8)
S.label(ax, 69, 28.6, "读写", fs=6.6, color=S.GOLD)

S.arrow(ax, (50, 39), (50, 32), style="<|-|>", mutation=8)
S.label(ax, 58, 35.5, "P2P 8333", fs=6.6, color=S.GOLD)

S.label(ax, 52, 8.5, "RPC 默认只监听本机回环地址 8332", fs=6.8, color=S.GRAY)
S.label(ax, 52, 3.5, "钱包、watch-only 地址、内存池都在 bitcoind 进程里", fs=6.8, color=S.GRAY)

S.save(fig, "bitcoin-p2p", "ch09", "fig09-1.png")
