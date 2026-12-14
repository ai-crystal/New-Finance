import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 5-1 借款利率随资金利用率变化
# 数据来源与算法说明：按借贷协议常见的两段线性利率模型计算，公式为
#     u <= u*:  R = R0 + (u / u*) * R1
#     u >  u*:  R = R0 + R1 + ((u - u*) / (1 - u*)) * R2
# 参数取常见设定：R0 = 0%，R1 = 4%（拐点处），拐点 u* = 80%，u = 100% 时为 75%，
# 因此 R2 = 71%。曲线是模型计算结果，不是任何协议的实测数据。
import matplotlib.ticker as mtick

R0, R1, R2, UK = 0.0, 4.0, 71.0, 0.80


def rate(u):
    if u <= UK:
        return R0 + (u / UK) * R1
    return R0 + R1 + ((u - UK) / (1.0 - UK)) * R2


fig, ax = S.canvas(6.4, 3.3)
us = [i / 200 for i in range(201)]
rs = [rate(u) for u in us]
ax.plot(us, rs, color=S.DEEP, lw=1.6)
ax.plot([UK], [rate(UK)], marker="o", ms=4, color=S.GOLD, zorder=4)

ax.axvline(UK, color=S.LGRAY, lw=0.8, ls="--")
ax.annotate("拐点 80%", xy=(UK, rate(UK)), xytext=(0.52, 22),
            fontsize=9.5, color=S.GOLD,
            arrowprops=dict(arrowstyle="-", color=S.LGRAY, lw=0.7,
                            connectionstyle="arc3,rad=-0.15"))
ax.text(0.10, 9.5, "低段缓升\n借款人不被赶走", fontsize=9.5, color=S.GRAY)
ax.annotate("高段陡升\n把借款人挤出去", xy=(0.93, 52), xytext=(0.28, 62),
            fontsize=9.5, color=S.RED,
            arrowprops=dict(arrowstyle="-|>", color=S.RED, lw=0.7, mutation_scale=8,
                            connectionstyle="arc3,rad=-0.12"))

ax.set_xlim(0, 1)
ax.set_ylim(0, 80)
ax.xaxis.set_major_formatter(mtick.PercentFormatter(1.0, decimals=0))
ax.set_yticks(range(0, 81, 20))
ax.set_xlabel("资金利用率")
ax.set_ylabel("借款年化利率（%）")
S.save(fig, "chain-eng", "ch05", "fig05-1.png")
