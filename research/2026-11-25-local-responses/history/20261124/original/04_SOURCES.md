# 04 · 外部结果与本包推导的界线

核对版本日期为 2026-11-24。01 的局部恒等式、完成问题双向归约、02 的基点秩与实现困难块的构造，以及 03 的研究任务均在包内给出推导。列出文献是为了复核依赖；这些组合陈述的文献优先权未作系统考证。

**S1｜Claude（Anthropic）, VP ≠ VNP over every field，v1。** 外部输入是定理 1.1 和 1.4，以及附录 M.3、N.5。界为 \(m^{c(\log_2 m)^{1/3}}\)，即 \(2^{c(\log_2 m)^{4/3}}\)。\(c>0\) 可取绝对常数，充分大的门槛可随特征变化，HC 适用每个域，PER 适用特征不等于 2 的域。附有固定提交中原样保存的 Mathlib 定义和声明 [Statement.lean](sources/anthropic/Statement.lean)，包括 Computes、Approximates、MainTheorem、MainTheoremApprox。包内还附有同一仓库的 [原稿 PDF](sources/anthropic/paper.pdf)，可离线查阅第 1、3 节和附录 N。完整 Lean 证明及依赖可在原仓库取得。本包脚本核验局部恒等式，外部 Lean 的完整构建不属于脚本的测试范围。附带文件保留原 [LICENSE](sources/anthropic/LICENSE) 和 [NOTICE](sources/anthropic/NOTICE)。[论文](https://hexagonmath.org/pdf/2611.00954v1) · [固定提交](https://github.com/anthropics/formal-math/tree/11b6c7e3c927df2658f513b6b68ea7f8929c62c5/vp-vnp)

**S2｜David Glynn, The factorization of the permanent of a matrix with minimal rank in prime characteristic。** 固定素特征 \(p\)，若 \(d\) 阶矩阵秩小于 \(d/(p-1)\)，其永久式为零。02 同时提供平方零变量商环上的短证。[作者机构记录](https://researchnow.flinders.edu.au/en/publications/the-factorization-of-the-permanent-of-a-matrix-with-minimal-rank-/) · [DOI](https://doi.org/10.1007/s10623-011-9501-5)

**S3｜I. P. Goulden、D. M. Jackson，1981，关于 Euler 路与 Hamilton 圈的行列式恒等式。** 02 的式 (4) 属于这一类恒等式，并给出了固定一个标记顶点的逐排列证明。最低秩处的有向线图见证及扰动拼接也在 02 中独立列出。[原文扫描件](https://uwaterloo.ca/math/sites/default/files/uploads/documents/euler-ham-lagejc1981.pdf)

**S4｜R. Bhatia、P. Grover、T. Jain, Derivatives of tensor powers and their norms。** 永久式的多线性高阶导数有子矩阵展开，可作特征零的背景对照；本包用单参数形式系数处理特征 \(p\) 下的阶乘消失。[作者论文](https://arxiv.org/abs/1102.2414)

**S5｜OpenAI, VP and VNP are different，固定原稿提交 e07100d。** 03 的候选来源为原稿末尾的 Low degree application，使用文中明确给出的 \(5/4\) 指数即可启动研究。另一个条件输入为 stretch 定理，在严格缩线假设下得到 \(2^{u^\sigma}\) 的通用族边界下界。若引用到 PER，须按投影的多项式尺度重算正指数。01、02 的证明均不依赖这个假设。[低次数团](https://github.com/openai/math/blob/e07100d36b22bcf8bb759f2f1abc7976ba472e47/preprints/VP-and-VNP-are-different-November-23-2026/build/Paper.tex#L1296-L1316) · [伸展定理](https://github.com/openai/math/blob/e07100d36b22bcf8bb759f2f1abc7976ba472e47/preprints/VP-and-VNP-are-different-November-23-2026/build/Paper.tex#L279-L288)

**S6｜R. Curticapean、D. Marx, Complexity of counting subgraphs: only the boundedness of the vertex-cover number counts。** 对二分图匹配的参数化计数难度有精确结果，可借鉴其归约结构。它讨论的是算法时间和参数化计数，移植到符号多项式、任意复常数的非一致电路及边界复杂度，需独立证明。[作者论文](https://arxiv.org/abs/1407.2929)
