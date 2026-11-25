VP vs VNP — R08 研究报告与可复现精确检查
========================================

一、结论范围

本报告研究复数域 C 上的非一致代数计算模型，允许任意复常数。
对象是正则三次作用量在指定局部驻值分支上的“完整多项式”输出 p，
不是将任意形式幂级数截取到有限阶后得到的多项式。

N 为物理变量数，M 为辅助变量数；r 是纯辅助三次项的本质变量数，
即经可逆线性换元后表达该三次齐次多项式所需的最少线性变量数。
r 不是三次张量秩，也不是响应次数。

令 b_r = binom(2r+3, r)。主定理给出
    deg(p) <= (M+3) b_r，
    abp(p) <= C_0 (N+M+1)^14 b_r^12 = poly(N,M) 2^{O(r)}，
其中 abp(p) 为代数分支程序规模，C_0 是通用常数。
完整假设、规模约定和一般性证明见报告第 1、2、4 节。

本轮没有证明 VP 与 VNP 分离，也没有证明 permanent 的一般代数电路
超多项式下界。报告说明已闭合的范围和仍缺少的下界机制。

二、目录

report/VP_VNP_R08.pdf       完整中文报告
source/VP_VNP_R08.tex       报告 LaTeX 源码
source/fonts/              排版所用字体
CLAIMS.json                论断与闭合状态清单
SOURCES.json               文献来源清单
code/                      四组精确检查和统一运行入口
validation/                本次运行的 JSON 结果及环境信息
requirements.txt           固定版本的 Python 依赖

三、一次运行全部检查

需要 Python 3.9 或更新版本。建议在虚拟环境中安装依赖。
在本目录运行：

    python -m pip install -r requirements.txt
    python code/reproduce_all.py

统一入口也可从任意工作目录运行；将下列路径换成实际绝对路径：

    python /绝对路径/VP_VNP_R08/code/reproduce_all.py

结果始终写入本代码包的 validation/，不会写入调用者的当前目录。
所有组成功时退出码为 0；任一组断言失败或结果无效时退出码非零。
断言失败的原始 traceback 会显示，并保存在相应 stderr 日志中。
不要使用 -O、-OO 或 PYTHONOPTIMIZE；入口和四个脚本会拒绝关闭断言。

validation/reproduction_summary.json 记录 Python、SymPy、mpmath 版本、
每组退出码、耗时、结果位置以及脚本 SHA-256。各组 JSON 保存精确
检查结果。重跑会更新这些结果；运行失败的组不会沿用旧的成功结果。

四、四组检查具体覆盖什么

1. linear_sector_verify.py（报告第 2、3 节）
   检查辅助二次模型的尖锐幂次实例、Hankel 秩、实惯性、分支程序
   到驻值表达的符号和转置、仿射正规化，以及有限 jet 的反例。

2. response_laws_exact.py（报告第 2、5、6 节）
   用标准库的精确有理稀疏多项式检查四至八阶共同响应、正规化、
   各向同性抵消、单状态闭式、六次与八次幂实例及两平方乘积。

3. target_audit_checks.py（报告第 4.3、4.4 节及消去矩阵校准附录）
   用精确有理数检查 5×5 三次读出矩阵与 6×6 四次读出矩阵，
   包括最低非零扰动系数和代入指定多项式分支后的消失。

4. root_extraction_verify.py（报告第 4.6 节）
   检查有限 Lagrange 恢复、2d-1 截断界、少一项损失的 Catalan
   系数，以及重因子在泛物理平移后的多项式根恢复。

这些检查全部使用精确整数、有理数或符号运算，不使用浮点近似
判断恒等式。四组只验证有限实例和公式一致性，不构成一般定理的
计算机证明；一般证明必须阅读并审查报告正文。JSON 中的记录条数
也不等于断言执行次数，更不等于所证明的一般定理数量。

五、重新编译报告

需要 XeLaTeX（测试版本：TeX Live 2023 / XeTeX 0.999995），以及常用
LaTeX 包 fontspec、amsmath、amssymb、amsthm、mathtools、geometry、
booktabs、longtable、array、xcolor、hyperref、fancyhdr、enumitem。
系统另需 DejaVu Sans 与 DejaVu Sans Mono 字体；中文 Noto Serif CJK SC
字体随源码附带，许可与来源在 source/fonts/ 中。

进入 source/ 目录运行两次，以更新目录、编号和引用：

    xelatex -interaction=nonstopmode -halt-on-error VP_VNP_R08.tex
    xelatex -interaction=nonstopmode -halt-on-error VP_VNP_R08.tex

生成的 PDF 位于 source/VP_VNP_R08.pdf；交付版位于 report/。
MANIFEST.json 给出包内文件 SHA-256；重跑验证或重新编译后，输出文件
可能变化，原 manifest 对应的是交付时的文件版本。
