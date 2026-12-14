import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 3-1 双花的两种处理思路（示意图）
fig, ax = S.diagram(6.8, 3.2, ylim=(0, 52))

S.label(ax, 24, 48, "中心化账本：一把锁定顺序", fs=7.8, color=S.DEEP, weight="bold")
S.box(ax, 2, 34, 14, 8, "转账请求 A", fc=S.BG, ec=S.GRAY, fs=7.4)
S.box(ax, 2, 20, 14, 8, "转账请求 B", fc=S.BG, ec=S.GRAY, fs=7.4)
S.box(ax, 22, 28, 14, 10, "记账入口\n排队", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.4)
S.box(ax, 40, 34, 12, 8, "A 生效", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.6)
S.box(ax, 40, 20, 12, 8, "B 作废", fc=S.RED_L, ec=S.RED, fs=7.6)
S.arrow(ax, (16, 38), (22, 34))
S.arrow(ax, (16, 24), (22, 32))
S.arrow(ax, (36, 34), (40, 38))
S.arrow(ax, (36, 31), (40, 24), color=S.RED)

S.line(ax, (52, 8), (52, 46), color=S.LGRAY, lw=0.8)

S.label(ax, 76, 48, "分布式账本：全体认一段历史", fs=7.8, color=S.GOLD, weight="bold")
for i, y in enumerate((34, 22)):
    S.box(ax, 58, y, 12, 8, "请求 %s" % ("A" if i == 0 else "B"), fc=S.BG, ec=S.GRAY, fs=7.4)
S.box(ax, 74, 28, 16, 10, "节点各自验证\n少数服从多数", fc=S.GOLD_L, ec=S.GOLD, fs=7.2)
S.box(ax, 93, 28, 6, 10, "一条\n历史", fc=S.GOLD_L, ec=S.GOLD, fs=7.0)
S.arrow(ax, (70, 38), (74, 34), color=S.GOLD)
S.arrow(ax, (70, 26), (74, 32), color=S.GOLD)
S.arrow(ax, (90, 33), (93, 33), color=S.GOLD)
S.label(ax, 24, 10, "顺序由唯一记账人裁定", fs=7.2, color=S.GRAY)
S.label(ax, 76, 10, "同一段历史由所有人独立验证", fs=7.2, color=S.GRAY)
S.save(fig, "intro", "ch03", "fig03-1.png")
