VP vs VNP：共同支撑流与精确抵消
2026-11-08

本包内容
1. VP_VNP_Compatible_Flows_20261108.pdf：完整中文研究报告。
2. report.tex、preamble.tex、sections/、references.tex：全部 LaTeX 源码。
3. checks/：有限参数的精确核验脚本、统一入口与 results.json。

主要结论
任意实际 typed ABP 可以在不增状态、保持交换输出的前提下语义压缩。
压缩后的实际生成机制等价于保留两端最小系数支持的双向张量流。
固定节点后，边流可行性是一套可以独立核算的线性系统。
报告也给出矩形共同秩缺陷公式、最优二组提升分类、三路真实来源反例、
所有平衡切分高秩但三个顺序很廉价的反例、GHZ/EPR 精确限制，
以及部分对称投影的精确成本和自适应通用预算反例。

状态说明
尚未证明对扩张图目标的所有精确提升都有超多项式联合状态下界。
本包不包含 VP != VNP 的证明。文献定理、本文推导、待证命题已区分。
有限程序不是数学证明的替代品，不从小规模样例外推渐近结论。

复算
依赖：Python 3.10 或更高，SymPy。
在本目录运行：python3 checks/run_all.py
全部使用整数或有理数运算；无需访问网络。

重新排版
依赖：XeLaTeX、Noto Serif CJK SC、Noto Sans CJK SC、DejaVu 字体。
运行两次：xelatex -interaction=nonstopmode -halt-on-error report.tex

引用
每项文献的准确标题、作者、年份、定理定位和原文 URL 位于报告末尾。
本包不重新分发外部论文全文。
