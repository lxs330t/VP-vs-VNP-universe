式（28）：共同来源与精确标签约束
2026-11-10

研究状态
本轮没有证明式（28）的全称数值下界，没有证明 VP != VNP。
固定对象为 T_{H,n}，全部前向来源 U_S，以及末层合法像 A_E ker B_E。

主要文件
VPVNP_Source28_Joint_Certificates_20261110.pdf：21页自含报告。
report.tex / preamble.tex / references.tex / sections/：可编辑数学源码。
checks/：两个精确复算程序。
results/：本次实际运行所得完整JSON（含采样点、矩阵及证书）。
source_literature_map.json：原始文献链接、阅读范围及撤稿状态。
baseline/：上一轮两份报告，保留本轮所用编译界及既有反例的上下文。
MANIFEST_SHA256.txt：交付文件哈希。

最主要的已证结果
1. 独立半边 Segre 代入在组多线性空间上单射，目标可在 O(kn) 成本求值。
   固定候选来源可用单侧错误随机算法核验；任何实际拒绝都给出确定正确的
   求值线性组合证书。候选必须在采样前固定。任意复常数使用精确算术模型。
2. 对所有合法和非法坐标通用的线性恢复，其响应代数维数至少 n^b，b为边界大小。
   联合 jets 因而有总响应数下界。这不是一般算术门数下界。
3. 保持目标的加法权重被半边势完整分类；低度有理编码有两项非法响应合成合法响应的反例。
4. 合法投影的算子 Schmidt 秩精确为 n^b；来源对称化的两种常用操作分别付出维数或破坏递推。
5. 指定三正则图目标存在恒维的来源稳定子轨道，所有真类型递推在极限通过，
   末层却丢失目标；合法像维数保持而位置改变。预算为 n^{Theta(k)}，不是式（28）的反例。

精确复算
本次环境：Python 3.12.14，SymPy 1.14.0。
在此目录运行：
  python checks/check_evaluation.py
  python checks/check_graph.py
两程序均使用整数/有理数或符号运算，不用浮点秩。
第一程序会重建 results/evaluation_check.json；第二程序会重建 results/graph_check.json。
有限检查不能替代一般证明，亦不宣称全称下界。

PDF重建
使用 XeLaTeX；需要 Noto Serif CJK SC、Noto Sans CJK SC、DejaVu Sans Mono，
以及常规AMS数学宏包、fontspec、hyperref、fancyhdr等。
  xelatex -interaction=nonstopmode -halt-on-error report.tex
  xelatex -interaction=nonstopmode -halt-on-error report.tex
若日志提示交叉引用仍有变化，再编译一次。

文献状态
Kush 的 arXiv:2604.00746v2 / ECCC TR26-043 revision1 已撤回。
本报告明确记录该状态，不把其增强障碍当作已证定理。
上一轮自己的廉价满秩来源校准不依赖这篇撤稿。
不重复分发外部论文全文。本文“本轮推导”不声明历史首创。
