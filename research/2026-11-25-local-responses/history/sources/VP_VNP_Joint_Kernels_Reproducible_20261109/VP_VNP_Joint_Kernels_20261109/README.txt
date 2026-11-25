相容流的共同核与精确抵消
VP vs VNP 集中理论推导，2026-11-09

结论状态
========
一般超多项式下界及 VP != VNP 尚未证明。本包保持原目标（29）和局部对象（30）不变。

主要已证结果
============
1. 互补组来源的合成映射满足 dim ker(mu) <= m(r-m)，其中 r 为来源维数之和、m 为最大来源维数。界不含单组环境维数，允许任意复系数。
2. 同一实际门图的所有前向、后向共同核维数之和 <= R^2 - sum_S r_S^2。
3. 局部核中的自由因子来自其他真实来源的单组截面；全部局部核可由有限共同一阶响应精确识别。
4. 固定候选节点张量后，全部前向转移恰为 C_T^0 + K_T Z_T，剩余参数 D = sum_T r_T dim ker(mu_T) = O(R^3)。后向相容性是一套使用同一转移的仿射线性系统。
5. determinant 来源给出达到秩一前驱极值、任何真来源子族都无关系的实际双向饱和程序。
6. 最小有序实现的一阶核等于内部换基方向；交换化额外允许真实非换基变化。两组满配对在全局最小状态数下仍有这种变化。
7. 一套实际多项式规模程序，可在所有半边标签固定和所有物理组切分后同时满秩；这排除只单调聚合这些秩下界的路线。
8. 给定双向饱和提升的完整标签投影可以从 O(k) 状态增至 n^{Omega(k)}。该反例的输出是一个单项式，并不是图目标的小实现。

文件
====
VP_VNP_Joint_Kernels_20261109.pdf：22 页报告，含所有一般数学证明、限制范围、参数核算与文献定位。
report.tex、preamble.tex、references.tex、sections/：报告的完整 XeLaTeX 源码。
checks/：有限精确复算代码及本次实际运行的 JSON 结果。
SOURCES.txt：主要原文网址和本轮使用范围。

复算
====
需要 Python 3 和 sympy；其余依赖均为 Python 标准库。
从本目录执行：

python3 checks/general_kernel_checks.py
python3 checks/verify_tangent.py
python3 checks/verify_rank_profile.py
python3 checks/verify_halfedge_profile.py
python3 checks/verify_label_mask.py

这些脚本只向标准输出打印结果。JSON 中保存的是本次运行记录。

general_kernel_checks.py：一般来源、共同评价观测、有限一阶响应、determinant 核与实际外幂程序、全图预算。
verify_tangent.py：两组最小实现的导数矩阵、换基核、非换基维数、Ward 障碍以及共同线性系统的小实例。
verify_rank_profile.py：二组块构造在全部整组坐标限制及切分上的精确秩。
verify_halfedge_profile.py：k=4,n=2 时三组块构造的 104,976 个半边限制/切分事件。用固定素数计算非零子式，严格推出复数域满秩。
verify_label_mask.py：四边圈 n=2 的给定提升合法投影状态增长；保留 m+T 的秩可能严格增大的情况。

有限计算不替代报告的一般证明；特别是不构成对全部相容流的数值遍历。

编译报告
========
安装 XeLaTeX、ctex、Noto Serif CJK SC、Noto Sans CJK SC 等常规依赖后，在本目录运行 xelatex report.tex 至交叉引用稳定。源码不依赖生成环境的绝对路径。

文献状态
========
Deepanshu Kush 的 ECCC TR26-043 / arXiv:2604.00746 已于 2026-05-11 撤回；本报告没有使用其原主结论。FLSY TR26-001 的已证准多项式结果不能被替换成该撤稿声称的多项式结果。

本报告中的新推导均自含证明，但没有就其是否首次出现于文献作优先权主张。第三方论文全文未重复分发。
