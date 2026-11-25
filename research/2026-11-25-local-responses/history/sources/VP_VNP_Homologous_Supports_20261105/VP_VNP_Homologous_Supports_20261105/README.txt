VP vs VNP：同源支撑与联合系数研究记录
日期：2026-11-05

先阅读 VP_VNP_Homologous_Supports_Report_ZH.pdf。
report.tex 与 sections/、references.tex 是完整可编辑源码。
在安装 XeLaTeX、Noto Serif CJK SC、Noto Sans CJK SC、DejaVu Sans Mono 的环境运行 bash build.sh。
verification/ 下的检查只验证有限维恒等式与实现，不替代一般数学证明。

状态：未证明一般式 (52) 的超多项式平衡项数下界；未证明 VP != VNP。

本轮核心方法范围结果：原图全部通用渐近谱点的有限非负组合，以允许平衡单项统一计费时，证书最多为 n^(2+o(1))。这不是平衡partition rank的上界。
复算：python3 verification/algebra_checks.py；python3 verification/false_positive_checks.py；python3 verification/weighted_rank_checks.py。依赖NumPy、SymPy。
