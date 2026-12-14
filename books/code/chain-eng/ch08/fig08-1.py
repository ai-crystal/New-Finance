import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 8-1 L1 与 L2 的分工（示意图，不含真实数据）
fig, ax = S.diagram(6.8, 3.4, ylim=(0, 52))

S.label(ax, 50, 47, "二层：执行与排序", fs=8.4, color=S.DEEP)
S.label(ax, 50, 4.0, "主网：数据、验证与结算", fs=8.4, color=S.GOLD)

# 上层
S.box(ax, 2, 33, 17, 9, "用户交易\n签名并提交", fc=S.BG, ec=S.GRAY, fs=7.2)
S.box(ax, 23, 33, 16, 9, "排序器\n决定顺序", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.2)
S.box(ax, 43, 33, 16, 9, "链下执行\n状态机", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.2)
S.box(ax, 63, 33, 34, 9, "批次：压缩后的数据 + 状态根", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.2)

S.arrow(ax, (19.2, 37.5), (22.8, 37.5))
S.arrow(ax, (39.2, 37.5), (42.8, 37.5))
S.arrow(ax, (59.2, 37.5), (62.8, 37.5))

# 下层
S.box(ax, 2, 12, 20, 9, "主网收件箱\n强制交易入口", fc=S.BG, ec=S.GRAY, fs=7.2)
S.box(ax, 30, 12, 24, 9, "数据\ncalldata 或 blob", fc=S.GOLD_L, ec=S.GOLD, fs=7.2)
S.box(ax, 58, 12, 19, 9, "验证\n挑战或证明", fc=S.GOLD_L, ec=S.GOLD, fs=7.2)
S.box(ax, 81, 12, 17, 9, "最终确定", fc=S.GOLD_L, ec=S.GOLD, fs=7.2)

S.arrow(ax, (54.2, 16.5), (57.8, 16.5), color=S.GOLD)
S.arrow(ax, (77.2, 16.5), (80.8, 16.5), color=S.GOLD)

# 跨层数据流
S.arrow(ax, (64, 32.6), (46, 21.4), color=S.GOLD, mutation=9)
S.label(ax, 69, 26.0, "压缩数据写回，按字节付费", fs=6.8, color=S.GOLD)

# 强制通道
S.arrow(ax, (26, 21.4), (26, 32.6), color=S.RED, ls="--", mutation=9)
S.label(ax, 10.5, 27.0, "绕过排序器\n直接上链", fs=6.8, color=S.RED)

S.save(fig, "chain-eng", "ch08", "fig08-1.png")
