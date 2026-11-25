相容流的共同方程与割外障碍：VP 与 VNP 研究续篇
日期：2026-11-09（北京时间）

结论状态
本包没有证明 VP != VNP，也没有证明 beta(T_H,n) 的全称超多项式下界。
新增内容是固定来源的逐层双核障碍商、四组全割反例、图目标同来源反例、
相位与对称化校准、固定候选短乘积评价证书。

文件
VPVNP_Joint_Equations_20261109.pdf：完整中文报告。
report.tex、preamble.tex、references.tex、sections/：报告完整 LaTeX 源码。
checks/：四份精确复算程序。
results/：本轮执行得到的精确结果。
research_notes/：三条独立研究与复核记录；正文为最终结论及量词的权威版本。
run_checks.py：顺序运行全部复算程序。

运行复算
使用 Python 3.10+，安装 SymPy 后运行：
    python run_checks.py
所有矩阵秩使用精确有理数或符号复数算术，不以浮点阈值代替秩。
有限实例验证不代替正文中的一般证明。

重建 PDF
使用支持 fontspec 的 XeLaTeX、Noto Serif CJK SC、Noto Sans CJK SC 字体：
    xelatex -interaction=nonstopmode -halt-on-error report.tex
    xelatex -interaction=nonstopmode -halt-on-error report.tex
首次编译有目录时可再运行一次以固定交叉引用。

继承与新结果
相容流刻画、原编译链和完整线性对偶为前轮结果，本轮保留并校准；
本文不把等价改写或已知文献方法声称为首次发现。
（29）的数值目标、（30）的局部对象均保持不动。

参考文献
准确书目信息、URL、定理位置及使用范围见 PDF 参考文献与 references.tex。
本包不重新分发第三方论文全文。
