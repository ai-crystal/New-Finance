import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 11-1 套期保值前后的损益对照
# 示例参数：现货 4000 元/吨，期货建仓价 4000 元/吨，持仓 100 吨；
# 基差假设不变（基差风险单独在正文说明），按线性公式计算，非真实行情。
fig, ax = S.canvas(6.4, 3.1)
base = 4000.0
qty = 100.0
spot = [base + d for d in range(-500, 501, 50)]
naked = [(p - base) * qty for p in spot]                  # 未套保：只承担现货价格变化
hedged = [v * 0.0 for v in naked]                         # 完全套保：价格风险被抵消
ax.plot(spot, naked, color=S.RED, linewidth=1.5, label="未套保（仅持现货）")
ax.plot(spot, hedged, color=S.DEEP, linewidth=1.6, label="完全套保（现货 + 期货空头）")
band = 2000.0   # 示例：基差在套保期间波动 20 元/吨所对应的残差
ax.fill_between(spot, [v - band for v in hedged], [v + band for v in hedged],
                color=S.DEEP, alpha=0.12, linewidth=0,
                label="基差波动带来的残差（示例）")
ax.axhline(0, color=S.GRAY, linewidth=0.6)
ax.set_xlabel("三个月后的现货价格（元/吨）")
ax.set_ylabel("相对开仓时的损益（元）")
ax.legend(loc="upper left", frameon=False, fontsize=9.0)
ax.text(base + 60, -36000, "套保把这条斜线压成了零，\n剩下的敞口来自基差", fontsize=8.6, color=S.DEEP)
S.save(fig, "intro", "ch11", "fig11-1.png")
