import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 7-1 样本切分与滚动验证（方法示意，无数据）
fig, ax = S.diagram(6.8, 3.0, ylim=(0, 50))

S.label(ax, 23, 45, "一次切分", fs=8.4, color=S.DEEP, weight="bold")
S.box(ax, 1, 30, 18, 9, "训练段", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.6)
S.box(ax, 20, 30, 8, 9, "验证", fc=S.BG, ec=S.GRAY, fs=7.2)
S.box(ax, 29, 30, 16, 9, "样本外", fc=S.GOLD_L, ec=S.GOLD, fs=7.6)
S.label(ax, 23, 25.5, "只用一次，看完就不能再调", fs=7.0, color=S.GRAY)

S.line(ax, (49, 4), (49, 47), color=S.LGRAY, lw=0.8)

S.label(ax, 76, 45, "滚动三折", fs=8.4, color=S.GOLD, weight="bold")
folds = [(30, 56, 18, 8), (20, 62, 18, 8), (10, 68, 18, 8)]
for y, x, wt, we in folds:
    S.box(ax, x, y, wt, 7, "训练", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.0)
    S.box(ax, x + wt, y, we, 7, "测试", fc=S.GOLD_L, ec=S.GOLD, fs=7.0)
S.label(ax, 76, 4.5, "每一折的测试段都没有参与参数选择", fs=7.0, color=S.GRAY)

S.save(fig, "crypto-market", "ch07", "fig07-1.png")
