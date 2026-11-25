VP vs VNP / FRO 第五轮研究包，2026-10-17
=====================================

阅读顺序
1. main.pdf：13页左右的纯英文主报告，先定义对象，再给完整主证明和局限。
2. CLAIM_LEDGER.tsv：逐项区分已证、引用定理、外部依赖推论、方法上限和未解决目标。
3. agents/：六个研究分支及最终独立审查，含较长的文献证明重构和反例。
4. code/、results/：精确整数、有理数、符号计算与验证记录。
5. previous/ 中的 Round4 压缩包：上一轮完整历史，可独立解压。

本轮主成果
-----------
固定 C 上的齐次多项式 p，N 为物理变量数，mu 为共同分次状态的最小内部维数。
若 H(x)=R grad_z p(B+Vx) 在 D 变量中齐次、公共次数 delta，且复数域上 H^(-1)(0)={0}，则

    delta^D <= 2^mu * binom(mu+D,D).

证明通过实际共享的正向二次方程与反向伴随方程，再用双齐次 Bezout 计数。
R 不必等于 V 的转置；先做完整物理梯度，再限制到仿射切片。

一般 division-free 乘法电路 m 门直接用 m-1 内部寄存器，完全保留非齐次相消。
允许有效除法时，通过完整的闭合梯度图，安全地得到

    deg Gamma_grad(p) <= 2^m * binom(m+N,N).

其中 N 是环境变量数，不能擅自换为切片维数 D。此证明处理了分母在特殊切片上恒零的问题。

结合本轮逐步重构的 Guo matching-minor / root-of-unity 既有切片，得到

    liminf mu(per_n)/(n^2 log_2 log_2 n) >= 1/4,
    liminf L_div(per_n)/(n^2 log_2 log_2 n) >= 1/4.

这个渐近量级已有文献。本轮推导给出状态版本、不同的精细计数及其常数后果；
没有宣称优先权或已经建立相对所有文献的新颖性。

更强的 n^2 log n 推论依赖单独的外部光滑切片定理，其较小正式源码版本被阅读与组合审查，
但本环境未执行 Lean，也没有重新证明全部几何核心。主报告和账本均与完整重构路线分开列出。

其它结论与精确限制
------------------
* 多尺度 band 下界；任意 d>=4 的 mu>=codim Crit(p)；通式 mu>=nu(kappa,d-1)。
* Fermat 独立幂的内部状态成本渐近为 N log_2 d（主报告展示 dyadic d）；
  与径向 q_N^(2^h) 只需 h 个内部状态形成严格对照。
* permanent 理想幂生成元数 sigma_k=kn，2<=k<=n；依赖引用并重构的 Xie 维数定理。
* 高阶 jet 存在局部约化的零行分量；per_3 梯度环又有显式非零平方零元。
* 单个梯度纤维次数证书的强制下界值有 O(N log d) 上限；全部纯余维/profile 约束也有多项式可行松弛。
  因而以上结果没有证明 VP!=VNP。
* 另给有界输出次数下梯度图次数的特殊化/边界扩展；没有构造有界次数的显式共同消去方程。

复现
----
需要 Python 3.10+；两个符号脚本需要 SymPy，其余使用标准库。

    python3 -m pip install -r requirements.txt
    python3 verify_all.py

完整正式源码检查是可选的，离线默认只重跑整数参数检查：

    python3 code/smooth_slice5_fetch.py --all --destination sources/smooth_slice5
    python3 code/smooth_slice5.py --source-dir sources/smooth_slice5

代码下载的是固定 commit 的公开源码，并校验本轮保存的 SHA-256。
源码文字检查不等于 Lean 执行，更不等于完整的 axioms 检查。原始审核快照位于 results/smooth_slice5.json。
普通离线复跑另写 results/smooth_slice5_parameters.json，不覆盖原始源码审核快照。

重新编译 PDF（TeX Live）：

    pdflatex -interaction=nonstopmode -halt-on-error main.tex
    bibtex main
    pdflatex -interaction=nonstopmode -halt-on-error main.tex
    pdflatex -interaction=nonstopmode -halt-on-error main.tex

SOURCES.tsv 记录主要原始文献和依赖边界。所有“已证”指给出了本轮推导并完成内部独立审查；
有限检查用于发现错误，不代替一般数学证明，也不代表外部同行审稿。
