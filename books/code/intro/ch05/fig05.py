import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 5-1 签名与验签流程（示意图）
fig, ax = S.diagram(6.8, 2.8, ylim=(2, 50))

S.box(ax, 2, 30, 18, 10, "交易内容", fc=S.BG, ec=S.GRAY, fs=7.8)
S.box(ax, 2, 14, 18, 10, "交易内容", fc=S.BG, ec=S.GRAY, fs=7.8)

S.box(ax, 24, 30, 14, 10, "哈希\nSHA-256", fc=S.BG, ec=S.GRAY, fs=7.2)
S.box(ax, 24, 14, 14, 10, "哈希\nSHA-256", fc=S.BG, ec=S.GRAY, fs=7.2)
S.arrow(ax, (20, 35), (24, 35))
S.arrow(ax, (20, 19), (24, 19))

S.box(ax, 42, 30, 16, 10, "签名\n私钥 + 摘要", fc=S.DEEP_BG, ec=S.DEEP, fs=7.0)
S.box(ax, 42, 14, 16, 10, "验签\n公钥 + 摘要", fc=S.GOLD_L, ec=S.GOLD, fs=7.0)
S.arrow(ax, (38, 35), (42, 35), color=S.DEEP)
S.arrow(ax, (38, 19), (42, 19), color=S.GOLD)

S.box(ax, 62, 30, 18, 10, "签名值\n两个大整数", fc=S.DEEP_BG, ec=S.DEEP, fs=7.2)
S.box(ax, 62, 14, 18, 10, "通过 / 拒绝", fc=S.GOLD_L, ec=S.GOLD, fs=7.6)
S.arrow(ax, (58, 35), (62, 35), color=S.DEEP)
S.arrow(ax, (58, 19), (62, 19), color=S.GOLD)

S.box(ax, 84, 30, 14, 10, "随交易\n一起广播", fc=S.BG, ec=S.GRAY, fs=7.2)
S.arrow(ax, (80, 35), (84, 35), color=S.DEEP)
S.arrow(ax, (91, 30), (91, 24), color=S.GRAY, ls="--")
S.label(ax, 79, 27, "公开可查", fs=6.8, color=S.GRAY, ha="right")

S.label(ax, 50, 45, "签名方", fs=7.8, color=S.DEEP, weight="bold")
S.label(ax, 50, 7, "验签方", fs=7.8, color=S.GOLD, weight="bold")
S.label(ax, 4, 26.8, "同一份内容", fs=6.8, color=S.GRAY, ha="left")
S.save(fig, "intro", "ch05", "fig05-1.png")
