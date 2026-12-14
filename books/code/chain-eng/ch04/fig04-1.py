import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 4-1 approve 竞态的时间线（示意图，额度为举例数值）
fig, ax = S.diagram(6.8, 3.2, ylim=(0, 48))

S.line(ax, (8, 24), (92, 24), color=S.GRAY, lw=0.9)
S.arrow(ax, (88, 24), (95, 24), color=S.GRAY, mutation=7)
S.label(ax, 95.5, 27.4, "时间", fs=7.0, color=S.GRAY)

# 用户一侧
S.box(ax, 7, 31, 21, 9, "① 授权 100", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.4)
S.box(ax, 31, 31, 23, 9, "② 提交改成 50", fc=S.GOLD_L, ec=S.GOLD, fs=7.4)
S.box(ax, 72, 31, 23, 9, "④ 新额度 50 生效", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.4)

# 被授权方一侧
S.box(ax, 52, 10, 22, 9, "③ 旧额度被花掉", fc=S.RED_L, ec=S.RED, fs=7.4)

S.line(ax, (17.5, 31), (17.5, 24), color=S.GRAY, lw=0.7, ls="--")
S.line(ax, (42.5, 31), (42.5, 24), color=S.GRAY, lw=0.7, ls="--")
S.line(ax, (63, 19), (63, 24), color=S.RED, lw=0.7, ls="--")
S.line(ax, (83.5, 31), (83.5, 24), color=S.GRAY, lw=0.7, ls="--")

S.label(ax, 30, 20.5, "额度仍是 100，交易在池中等待", fs=6.8, color=S.GRAY)
S.label(ax, 50, 4.5, "两笔额度叠加，被授权方一共可以支取 150", fs=7.4, color=S.INK)
S.save(fig, "chain-eng", "ch04", "fig04-1.png")
