混合平衡切分：切分多样性下界与抵消障碍
研究日期：2026年11月5日（北京时间）

结论状态
--------
完整式（52）及 VP 与 VNP 分离仍未证明。
本包给出对任意复系数抵消有效的受限下界、完整数学证明、文献归属和有限核验。
“本轮独立推导”不表示已经完成新颖性认定、形式证明验证或外部同行评议。

核心结论
--------
令 H 有 k 条边、最大度 D，并满足全部边子集的边界扩张
  |∂_H S| >= h min(|S|, k-|S|).
对 T_{H,n} 的一个混合平衡分解，r 是项数，m 是不同无序切分数，
g 是这些实际切分的共同细分中的非空单元数，g <= min(k,2^m)。

1. 精确有限规模下界：
   r >= floor(n^(1/[2(D-1)]))^ceil(hk/(3g)).
   若 n >= 2^[4(D-1)]，则 g log_n r >= hk/[12(D-1)]。
   因而 g=o(k)，尤其 m <= (1-epsilon) log_2 k 时，得到超多项式项数下界。

2. 对任意两种切分 P,Q 和 F=X+Y，若相应矩阵秩分别 <=p,s，
   gamma_{P,Q}(F) <= [2ps + 4 sqrt(p) + (4+sqrt(2))sqrt(s)] ||F||_2。
   可以增加分解项数；常数不依赖局部维数。
   这给出图张量两切分分解的 r >= (1/2)n^(b/4)，
   其中 b=min_{S balanced}|∂_H S|。

3. 支撑相容或非负分解的精确答案是 n^b；任意复分解不受此结论直接约束。
   同时证明精确原子范数、泄漏计数和 Gram 病态性的必要条件。

4. 对数个二进制切分已经能逐边区分全部参与方；这解释共同局部限制方法的边界。
   不同切分数不受限制的正规化仍是开放步骤。

文件导航
--------
VP_VNP_Mixed_Cuts_Report_ZH.pdf：完整中文报告，34 页。
report.tex：主 LaTeX 文件。
report_standalone.tex：展开所有 sections 的单文件版本，便于检索和再编译。
sections/：分节源文件，含全部证明、文献、局限与后续精确命题。
checks/verify_identities.py：整数与符号运算的有限核验。
checks/results.txt：上述脚本的实际运行记录。
checks/verify_regularization.py：固定种子的两切分复数数值核验。
checks/regularization_results.txt：上述脚本的实际运行记录。
STATUS.txt：证明状态与关键限制。
build.sh：标准 XeLaTeX 编译入口。
MANIFEST.sha256：交付文件的 SHA-256 摘要。

编译与复算
----------
PDF 源码使用 XeLaTeX、fontspec、amsmath 等常用宏包，以及 Noto Serif CJK SC、
Noto Sans CJK SC、Noto Sans Mono CJK SC 字体。安装依赖后，在本目录执行：
  bash build.sh
也可以用 XeLaTeX 编译 report_standalone.tex 两遍。

核验依赖 Python 3、NumPy 与 SymPy。执行：
  python3 checks/verify_identities.py
  python3 checks/verify_regularization.py
两个脚本将各自的结果写回 checks 中的相应结果文件。

证明与核验的区别
--------------
有限核验检验了精确展平秩、独立 EPR 数字编码、树融合、Hamming 改切分展开、
Laurent 极点抵消、支撑容量和泄漏，以及两切分投影迹与核心/尾部分解。
它们没有证明无限图族的一般下界，也没有验证文献所用的非闭性存在定理。
这些量词分别由正文数学证明和明确引用的原始定理承担。

资料范围
--------
参考文献均列于报告末尾，并提供原始论文网址。本包不复制第三方论文全文。
上一轮的固定行列式求积模型下界不等于任意三次辅助状态的下界；
本轮的切分数限制同样不能自动施加于一般算术电路。
