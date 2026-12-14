import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 9-1 三种跨链桥的信任模型对照（示意图）
fig, ax = S.diagram(6.8, 3.6, ylim=(0, 52))

S.label(ax, 16.5, 49, "锁定铸造", fs=8.2, color=S.DEEP, weight="bold")
S.label(ax, 50, 49, "轻客户端", fs=8.2, color=S.DEEP, weight="bold")
S.label(ax, 83.5, 49, "消息传递", fs=8.2, color=S.DEEP, weight="bold")

# 一、锁定铸造：一条向下的链，钥匙在旁边
S.box(ax, 2, 36, 15, 9, "源链用户\n转入资产", fc=S.BG, ec=S.GRAY, fs=7.0)
S.box(ax, 2, 23, 15, 9, "金库\n锁住资产", fc=S.RED_L, ec=S.RED, fs=7.0)
S.box(ax, 2, 10, 15, 9, "目标链\n包装凭证", fc=S.BG, ec=S.GRAY, fs=7.0)
S.arrow(ax, (9.5, 35.6), (9.5, 32.4), mutation=7)
S.arrow(ax, (9.5, 22.6), (9.5, 19.4), mutation=7)
S.arrow(ax, (23.5, 27.5), (17.6, 27.5), color=S.RED, ls="--", mutation=7)
S.label(ax, 26.5, 21.5, "钥匙在\n谁手里", fs=7.0, color=S.RED)

S.line(ax, (34, 8), (34, 46), color=S.LGRAY, lw=0.7)

# 二、轻客户端
S.box(ax, 37, 36, 13, 9, "源链\n区块头", fc=S.BG, ec=S.GRAY, fs=7.0)
S.box(ax, 53, 36, 13, 9, "目标链\n验证共识", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.0)
S.box(ax, 37, 21, 13, 9, "默克尔\n证明", fc=S.BG, ec=S.GRAY, fs=7.0)
S.box(ax, 53, 21, 13, 9, "执行\n跨链动作", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.0)
S.arrow(ax, (50.2, 40.5), (52.8, 40.5), mutation=7)
S.arrow(ax, (43.5, 35.6), (43.5, 30.4), color=S.DEEP_L, mutation=7)
S.arrow(ax, (50.2, 25.5), (52.8, 25.5), mutation=7)
S.label(ax, 51.5, 15.0, "信任源链共识", fs=7.0, color=S.DEEP)

S.line(ax, (68, 8), (68, 46), color=S.LGRAY, lw=0.7)

# 三、消息传递：S 形流
S.box(ax, 71, 36, 13, 9, "源链\n发出事件", fc=S.BG, ec=S.GRAY, fs=7.0)
S.box(ax, 86, 36, 12, 9, "验证者\n集合签名", fc=S.GOLD_L, ec=S.GOLD, fs=6.8)
S.box(ax, 71, 21, 13, 9, "目标链\n执行", fc=S.BG, ec=S.GRAY, fs=7.0)
S.box(ax, 86, 21, 12, 9, "中继者\n搬运消息", fc=S.GOLD_L, ec=S.GOLD, fs=6.8)
S.arrow(ax, (84.2, 40.5), (85.8, 40.5), mutation=7)
S.arrow(ax, (92, 35.6), (92, 25.4), color=S.GOLD, mutation=7)
S.arrow(ax, (85.8, 25.5), (84.2, 25.5), mutation=7)
S.label(ax, 84, 15.0, "信任签名的一组人", fs=7.0, color=S.GOLD)

S.label(ax, 50, 4.0, "三种模型都在搬运信任，只是搬到了不同的地方", fs=7.2, color=S.GRAY)
S.save(fig, "chain-eng", "ch09", "fig09-1.png")
