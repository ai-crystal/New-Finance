import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 7-1 重入攻击的调用时序（示意图，不含真实地址与金额）
fig, ax = S.diagram(6.8, 3.4, ylim=(0, 52))

S.box(ax, 2, 44, 28, 8, "攻击者合约", fc=S.RED_L, ec=S.RED, fs=7.6)
S.box(ax, 58, 44, 30, 8, "提款合约", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.6)
S.line(ax, (16, 43), (16, 13), color=S.GRAY, lw=0.8, ls="--")
S.line(ax, (73, 43), (73, 13), color=S.GRAY, lw=0.8, ls="--")

S.arrow(ax, (16.5, 39), (72.5, 39), mutation=9)
S.label(ax, 44, 41.4, "① 调用 withdraw()", fs=6.9, color=S.INK)

S.arrow(ax, (72.5, 34), (16.5, 34), color=S.RED, mutation=9)
S.label(ax, 44, 36.4, "② 转账，触发回调", fs=6.9, color=S.RED)

S.arrow(ax, (16.5, 29), (72.5, 29), mutation=9)
S.label(ax, 44, 31.4, "③ 回调里再进一次", fs=6.9, color=S.INK)

S.arrow(ax, (72.5, 24), (16.5, 24), color=S.RED, mutation=9)
S.label(ax, 44, 26.4, "④ 余额未扣，再转一次", fs=6.9, color=S.RED)

S.label(ax, 44, 18.2, "同一笔存款被提走两次", fs=7.6, color=S.RED)
S.label(ax, 44, 9.5, "把状态更新放在转账之后\n是这类事故的共同点", fs=7.2, color=S.GRAY)
S.save(fig, "chain-eng", "ch07", "fig07-1.png")
