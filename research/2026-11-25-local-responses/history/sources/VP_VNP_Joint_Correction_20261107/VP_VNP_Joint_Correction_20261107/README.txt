VP vs VNP：共同修正的总秩
本轮整理：2026-11-07（北京时间）

阅读入口
1. VP_VNP_Joint_Correction_Rank.pdf：22 页正式中文报告。
2. report.tex、preamble.tex、references.tex、sections/：完整 LaTeX 源码。
3. result_status.json：已证、条件定理和未证命题的机器可读状态。
4. checks/：精确有限复算程序、原始结果及 PDF 检查记录。
5. source_notes/：各分支的辅助推导笔记。最终量词、修正后的边界与正式结论以 PDF 和 sections/ 为准。
6. prior_work/：上一轮报告，保留原版本供核对反例；不据此宣称本轮重证全部历史归约。
7. manifest.json：交付文件及 SHA-256 校验值。

结论状态
尚未证明扩张图上的共同修正总秩预算 exp(O(k log k)) L^{O(log k)}。
尚未证明一般算术电路超多项式下界；没有证明 VP != VNP。

已闭合的正面接口
从给定 L 门组多线性电路生成全部原门值、全部门对反向响应及原前沿乘数，
源数至多 L^2+2L，联合门数至多 6L^2。
至多 d 个不交源乘积所张成空间的总维数至多 (L+1)^{2d}。
如果图目标属于正文所定义的共同纯标签交空间之和，
则修正总秩至多 L+(L+1)^{2d}。
预算引理成立；扩张图目标在 d=O(log k) 时的包含条件未证，且可能过强。

精确复算
这些脚本使用 Python 3 与 SymPy，并按有理数精确运算。
在 checks/ 目录运行相应 .py 脚本。
有限检查只核对公式、指标、门数和小规模恒等式；不代替正文的一般证明。

PDF 生成
需要 XeLaTeX、amsmath/amsthm/mathrsfs 等常见 TeX 包及 Noto CJK 字体。
在本目录执行 xelatex report.tex 两次，输出 report.pdf。
交付文件 VP_VNP_Joint_Correction_Rank.pdf 与最终 report.pdf 字节相同。
