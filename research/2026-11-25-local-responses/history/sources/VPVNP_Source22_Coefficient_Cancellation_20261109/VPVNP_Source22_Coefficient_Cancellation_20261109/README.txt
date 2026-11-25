式（22）研究续篇：局部生成像、标签抵消与精确来源
日期：2026-11-09

研究状态
--------
没有证明一般式（22）的超多项式来源下界，没有证明 VP ≠ VNP。
本包交付一般证明、明确反例、文献接口审计和有限规模精确核验。
所谓“本轮推导”只表示本次完成推导，不声明历史优先权。

先读
----
VPVNP_Source22_Coefficient_Cancellation_20261109.pdf
29 页完整中文报告，含对象、量词、全部证明、预算、参考原文与范围限制。

主要已证结果
------------
1. 完整局部关系核 ker μ 与非法抵消核 ker(π_bad μ) 的短正合列。
   对合法目标 u，精确条件为 u∈A ker B；合法侧分离泛函可提升为（22）证书。
2. 全局最优 GHZ 来源：β=2n+2，所有局部 μ 单射，仍有唯一非法系数抵消。
   给定来源的逐类型规范投影保留多个维数统计，却破坏终点。
   此目标另有同预算规范程序；不声称所有规范化都必须增价。
3. 简单且最小度至少 3 的规范图来源：共同基、两前驱交空间生成全部核、
   精确 κ_T 公式；末层核仅 O(kn)。
4. 同一个真实共享 DAG 以 n^(2+o(1)) 状态使全部切分同时满秩。
   有初等公共平衡链族构造；FLSY 文献可改善子多项式因子。
5. 对上述来源库换成图目标，单射合法赋值的系数泛函直接给出末层（22）证书。
   廉价可逆稠密换基后，所有活跃坐标都有满支撑，单个系数证书失效；
   仍有紧凑乘积证书湮灭所有前驱，并在图目标上取值大于 1/2。
   适用于该明确来源及指定换基，未推广到任意来源，未使用扩张性。
6. Wick 多项式的实际来源预算、精确全切分秩及每种固定读取顺序的成本。
7. k! 接口的准确代价、CKSS 窗口、MFCS 固定切分范围及离散边界修复、
   仿射满秩矩阵空间定理的严格但目前不够强的迁移。

文件
----
report.tex, preamble.tex, references.tex：主稿、排版、书目。
sections/：分节 LaTeX 源码。
checks/：五个独立精确核验程序。
results/：本次实际运行得到的 JSON 结果及汇总。
research_notes/：推导分支笔记与交叉复核记录；正式陈述以 PDF 正文为准。
requirements.txt：Python 依赖。
run_checks.py：统一入口。
MANIFEST_SHA256.txt：文件校验和。

复算
----
Python 3.10 或更新版本，安装 SymPy：
    python3 -m pip install -r requirements.txt
    python3 run_checks.py

全部检查采用整数、有理数精确消元或符号运算，不用浮点秩判定。
有限检查不替代正文中的一般证明，也不支持一般复杂性分离。

生成 PDF
-------
需要 XeLaTeX、Noto Serif CJK SC、Noto Sans CJK SC、DejaVu Sans Mono 字体，
以及 fontspec、amsmath、amsthm、mathtools、hyperref 等标准 LaTeX 宏包。
在本目录执行：
    xelatex -interaction=nonstopmode -halt-on-error report.tex
    xelatex -interaction=nonstopmode -halt-on-error report.tex
如目录或页码发生变化，再编译一次。输出为 report.pdf。

参数提醒
--------
图标签数 n，每边变量组维数 N=n²，组数 k=Θ(log n)。
一般电路编译保持 L≤2·3^k(s+1)，β≤(L+1)^(A log(k+1))。
只有对全部来源成立的 β≥n^(c(log k)²) 才能代回得到
s≥n^Ω(log log n)。本包没有证明这条全称目标下界。
