import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 5-1 链上指标从原始交易到聚合指标的流水线（流程示意，无数据）
fig, ax = S.diagram(6.8, 2.6, ylim=(0, 50))

names = ["原始区块\n与交易", "解码输入\n与输出", "地址聚类\n与实体标签",
         "按时间聚合\n成指标", "判读\n与结论"]
colors = [(S.BG, S.GRAY), (S.BG, S.GRAY), (S.DEEP_BG, S.DEEP_L),
          (S.GOLD_L, S.GOLD), (S.BG, S.GRAY)]
x = 2
for nm, (fc, ec) in zip(names, colors):
    S.box(ax, x, 30, 16, 12, nm, fc=fc, ec=ec, fs=7.6)
    x += 20

for x0 in (18, 38, 58, 78):
    S.arrow(ax, (x0, 36), (x0 + 4, 36), lw=0.9, mutation=8)

S.box(ax, 33, 11, 34, 9, "标签错了，错误会一路放大",
      fc=S.RED_L, ec=S.RED, fs=7.8, tc=S.RED)
S.arrow(ax, (50, 20), (50, 29.4), color=S.RED, lw=0.9, ls="--", mutation=8)

S.save(fig, "crypto-market", "ch05", "fig05-1.png")
