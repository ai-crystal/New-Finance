import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import figstyle as S

# 图 3-1 从源码到链上地址的流程（示意图，不含真实数据）
fig, ax = S.diagram(6.8, 3.4, ylim=(2, 44))

S.box(ax, 1.5, 31, 15, 9, "源码\n.sol 文件", fc=S.BG, ec=S.GRAY, fs=7.4)
S.box(ax, 21, 31, 15, 9, "编译器\nsolc 版本锁定", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.2)
S.box(ax, 40, 31, 16, 9, "字节码 + ABI\n两样一起产出", fc=S.GOLD_L, ec=S.GOLD, fs=7.2)
S.box(ax, 60, 31, 15, 9, "部署交易\n构造参数随后", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.2)
S.box(ax, 79, 31, 15, 9, "链上代码\n一个地址", fc=S.PLUM_L, ec=S.PLUM, fs=7.2)

S.arrow(ax, (16.5, 35.5), (20.9, 35.5))
S.arrow(ax, (36.1, 35.5), (39.9, 35.5))
S.arrow(ax, (56.1, 35.5), (59.9, 35.5))
S.arrow(ax, (75.1, 35.5), (78.9, 35.5))

# 下游：测试、调用、验证
S.box(ax, 18, 13, 18, 9, "测试用例\n在本地链跑一遍", fc=S.BG, ec=S.GRAY, fs=7.2)
S.box(ax, 43, 13, 15, 9, "ABI\n给脚本与前端", fc=S.GOLD_L, ec=S.GOLD, fs=7.2)
S.box(ax, 66, 13, 22, 9, "区块浏览器\n源码与字节码比对", fc=S.DEEP_BG, ec=S.DEEP_L, fs=7.0)

S.arrow(ax, (44.0, 30.6), (32.0, 22.4), color=S.GRAY, mutation=8)
S.arrow(ax, (50.5, 30.6), (50.5, 22.4), color=S.GOLD, mutation=8)
S.arrow(ax, (86.5, 30.6), (86.5, 22.4), color=S.DEEP, mutation=8)
S.label(ax, 74.5, 25.2, "重新编译并比对", fs=6.6, color=S.GRAY)

S.label(ax, 50, 5.5, "编译是确定的，字节码与 ABI 必须来自同一次编译", fs=7.2, color=S.GRAY)
S.save(fig, "chain-eng", "ch03", "fig03-1.png")
