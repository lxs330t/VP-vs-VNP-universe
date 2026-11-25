联合 Gram 不等式：图对称性下的下界与一般退化的成本
VP vs VNP 集中研究记录，2026-11-05

结论状态
一般式 (42) 及 VP vs VNP 分离仍未证明。
图目标在总原始支撑空间保持图相位环面对称性时，满足 chi <= r^3 n^(-b)。
一般候选的保成本对称化尚未证明。报告详细分析跨切分共同极限、正提升成本与低阶无标记条件的边界。

阅读顺序
1. output/pdf/VP_VNP_Joint_Gram_Report_ZH.pdf：完整中文报告。
2. sections/02_graph_symmetry.tex：图目标正面定理与极限平面缺口。
3. sections/03_gram_border.tex：精确 6 / 边界 3 例子、Gram 与最优三项成本。
4. sections/04_ppt_lifts.tex：PPT 核填充、可分提升的准确计费。
5. 后续文献、共同理想和固定阶限制各节：见 PDF 目录。

源码
report.tex、preamble.tex、sections/：完整 XeLaTeX 源码。
references.tex：正文参考文献及原文定位。
references.bib：可复用的书目信息。
checks/：五个有限维复算程序与 JSON 结果。

编译
需要 XeLaTeX 以及 Noto Serif CJK SC、Noto Sans CJK SC、DejaVu Sans Mono、DejaVu Serif 字体。
在包根目录运行两次 xelatex report.tex。

检查
Python 3 依赖：numpy、sympy、scipy。
分别运行 checks/ 中五个 verify_*.py 文件。
数值检查用于排查公式和指标错误，不代替一般数学证明。

来源
原始三项退化形式来自 Baily--Danelon (arXiv:2610.28792)。
报告明确区分文献定理、本轮自含推导、条件性推论和开放接口。
不声称已完成全球新颖性检索或外部同行评议。
