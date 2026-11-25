VP vs VNP：完整标签结构研究包
日期：2026-11-07

结论状态
--------
没有证明 VP != VNP。
候选 (35) 的小电路增强来源覆盖下界仍未证明，也没有构造针对该小电路假设的目标反例。

本轮闭合的主要结果
------------------
1. 完整循环标签群下，精确组多线性电路的最小最大门字符宽度
   min_C cw_H(C) = max(2, branchwidth(H))，条件 n >= max(2,Delta(H))。
   它允许复数抵消与复用，但不是大小下界。
2. 大小 4 k n^2 - 1 的实际加权乘积电路，在任意非零权重下，
   经一位编码限制增强后，t>2d 时仍无低阶纯标签方向。
   特选相位词同时使全部合法输出系数正确、达到同一字符宽度；
   非法系数不为零，所以它只是校准，不是目标的小电路。
3. 增强来源的精确 Schur 掩码结构，粗标签正规化的真实来源包含，
   残余标签目标的切分秩，通用标签拼接的精确双线性秩。
4. 真实前沿的全部加权 Fourier 系数方程；支持统计的廉价跨切分零电路反例。
5. 覆盖命题的列删除秩缺陷形式与准确量词。
   对每个固定 C 单独选择 c_C 的候选，若成立足以排除所有多项式规模，
   但不自动给统一 n^{Omega(log log n)} 数值下界。
6. 完整平移不变空间的轨道维数恰为 n^{2k-v}，由各顶点半边标签差值参数化。
   全部合法原标签只是一个轨道；廉价相位词已经满足全部非守恒 Fourier 零条件。
   原非法标签零系数与非守恒频率零系数不能混同，完整 Fourier 模式两部分均须保留。

文件
----
VP_VNP_Full_Label_Structure_20261107.pdf：完整中文报告。
report.tex、preamble.tex、sections/、references.tex：完整 LaTeX 源码。
checks/verify_full_character_width.py：标准库精确复算脚本。
checks/verify_full_character_width_results.json：本轮执行结果。
checks/pdf_build_check.json：排版与引用核查结果。
result_status.json：结果、假设及未完成项的结构化记录。
prior_context/VP_VNP_Single_Side_Counterexample.pdf：已同步的上一轮报告，
保留单比特实际大电路反例及增强来源修复的原证明。

复现
----
在本目录执行：
  python3 checks/verify_full_character_width.py
脚本使用 cyclotomic 整数对和 Fraction 有理数消元，不用浮点判零。
有限图核查不替代报告的一般证明。

PDF 源码可用安装了 Noto Serif CJK SC / Noto Sans CJK SC 的 XeLaTeX 编译：
  xelatex report.tex
重复运行直到交叉引用稳定。数学字体及常规 LaTeX 宏包来自 TeX Live。

研究衔接
--------
上一轮未增强来源的全规模覆盖被一个 n^{Theta(k)} 的真实目标电路反驳。
该反例不能否定“小电路 + 增强来源”的候选 (35)。本轮的相位乘积校准
亦不否定 (35)，因为其非法系数不正确。两种对象必须严格区别。

仍待证明的步骤
--------------
从实际小电路的门递推和“所有非法系数同时为零”，推出对多数合法标签，
某个增强来源系数矩阵在删除相应纯标签块后严格降秩。
本轮不把该步骤重新命名成已经证明的生成成本不等式。
