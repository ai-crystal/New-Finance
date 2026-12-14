import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 1-1 从密码朋克到比特币的谱系（示意图）
# 三条线索：隐私（乔姆）、成本（巴克）、账本提案（戴维与萨博），
# 一九九一年的哈希时间戳与一九九七年的哈希现金都被白皮书吸收，列内自上而下按时间排列。全部为人物与年份示意，无定量数据。
fig, ax = S.diagram(6.8, 3.5, ylim=(0, 52))

S.label(ax, 16, 49, "隐私", fs=7.4, color=S.GRAY)
S.label(ax, 50, 49, "成本", fs=7.4, color=S.GRAY)
S.label(ax, 84, 49, "账本", fs=7.4, color=S.GRAY)

S.box(ax, 2, 36, 28, 9, "1982 乔姆\n盲签名", fc=S.BG, ec=S.GRAY, fs=7.6)
S.box(ax, 36, 36, 28, 9, "1991 哈伯\n时间戳链", fc=S.BG, ec=S.GRAY, fs=7.6)
S.box(ax, 70, 36, 28, 9, "1998 戴维\nb-money", fc=S.BG, ec=S.GRAY, fs=7.6)

S.box(ax, 2, 22, 28, 9, "1989 DigiCash\n中心发行", fc=S.BG, ec=S.GRAY, fs=7.6)
S.box(ax, 36, 22, 28, 9, "1997 巴克\n哈希现金", fc=S.BG, ec=S.GRAY, fs=7.6)
S.box(ax, 70, 22, 28, 9, "1998 萨博\n比特金", fc=S.BG, ec=S.GRAY, fs=7.6)

S.arrow(ax, (16, 36), (16, 31.4))
S.arrow(ax, (50, 36), (50, 31.4))
S.arrow(ax, (84, 36), (84, 31.4))

S.box(ax, 18, 3, 64, 12, "2008 白皮书\n交易链 · 时间戳 · 工作量证明 · 激励",
      fc=S.GOLD_L, ec=S.GOLD, fs=7.8)

S.arrow(ax, (16, 22), (30, 15.4), color=S.GOLD)
S.arrow(ax, (50, 22), (50, 15.4), color=S.GOLD)
S.arrow(ax, (84, 22), (70, 15.4), color=S.GOLD)

S.save(fig, "bitcoin-p2p", "ch01", "fig01-1.png")
