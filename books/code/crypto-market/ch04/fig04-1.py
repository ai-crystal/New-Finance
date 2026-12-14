import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
import figstyle as S

# 图 4-1 平方根冲击模型：冲击成本随参与率的变化
#
# 公式与参数来源：
#   R. Almgren, C. Thum, E. Hauptmann, H. Li, "Direct Estimation of Equity
#   Market Impact", Risk, 2005. 该文用美股大样本估计出
#       I = Y * sigma * (Q / V) ** 0.6 ,  Y = 0.314
#   此处取其常用的平方根近似（指数 0.5），Y 仍用 0.314：
#       I = 0.314 * sigma * sqrt(Q / V)
#   sigma 为日波动率。图中两条曲线分别取 sigma = 3% 与 6%，
#   这两个数值是为说明数量级而设的假设值，不代表任何具体币种的历史波动率。
#   注意该参数来自股票市场，套用到加密市场只用于看数量级。
Y = 0.314
q = np.logspace(-3.3, 0, 240)          # Q/V: 0.05% ~ 100%
fig, ax = S.canvas(6.4, 3.4)
ax.set_xscale("log")
for sigma, color, name in ((0.03, S.DEEP, "日波动 3%"), (0.06, S.GOLD, "日波动 6%")):
    impact_bp = Y * sigma * np.sqrt(q) * 1e4
    ax.plot(q * 100, impact_bp, color=color, lw=1.6, label=name)
ax.set_xlabel("下单量占日成交量的比例（%，对数刻度）")
ax.set_ylabel("冲击成本（基点，1 基点 = 0.01%）")
ax.set_xlim(0.05, 100)
ax.set_ylim(0, 380)
ax.legend(loc="upper left", frameon=False)

ax.text(0.075, 205,
        "同样 5% 的参与率\n波动率从 3% 升到 6%，冲击成本从 21 基点升到 42 基点",
        fontsize=9.5, color=S.GRAY, va="top", ha="left")

S.save(fig, "crypto-market", "ch04", "fig04-1.png")
