import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 8-1 提币路径与冷热分离（流程示意，不含具体额度）
fig, ax = S.diagram(6.2, 3.3, ylim=(0, 50))

S.box(ax, 40, 40, 20, 8, "提币请求", fc=S.BG, ec=S.GRAY, fs=7.8)
S.box(ax, 38, 27, 24, 8, "人工复核\n额度与白名单", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.4)
S.box(ax, 8, 14, 26, 8, "热钱包，在线\n只放小额", fc=S.GOLD_L, ec=S.GOLD, fs=7.4)
S.box(ax, 62, 14, 30, 8, "冷钱包，离线\n多签 3/5", fc=S.GOLD_L, ec=S.GOLD, fs=7.4)
S.box(ax, 39, 2, 22, 7, "签名后广播上链", fc=S.BG, ec=S.GRAY, fs=7.4)

S.arrow(ax, (50, 40), (50, 35.2), lw=0.9)
S.arrow(ax, (44, 27), (30, 22.2), lw=0.9)
S.arrow(ax, (56, 27), (70, 22.2), lw=0.9)
S.arrow(ax, (21, 14), (42, 9.2), lw=0.9)
S.arrow(ax, (77, 14), (58, 9.2), lw=0.9)

S.label(ax, 28.5, 25.6, "小额", fs=7.0, color=S.GRAY)
S.label(ax, 70.5, 25.6, "超额", fs=7.0, color=S.GRAY)

S.save(fig, "crypto-market", "ch08", "fig08-1.png")
