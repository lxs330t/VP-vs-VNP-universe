式（22）与朗道—西格尔零点证明方法
日期：2026-11-09

研究状态
--------
没有证明一般式（22），没有证明 VP ≠ VNP。
本包整理此前结果，并阅读 OpenAI 2026-10-01 原始论文及 Banks、Kerr、Green 后续版本。
新增的是严格的迁移引理、候选来源的证书格式与具体反例，不是全称数值下界。

先读
----
VPVNP_Source22_Siegel_Methods_20261109.pdf
完整中文补充报告。包括：
1. 原来源模型、合法像 A ker B 及上轮三个已证校准结果。
2. OpenAI 原证明中同一非零行列式、共同加权选基及三角修正的作用。
3. 任意复系数多项式矩阵的共同消失重数与总行次数之间的严格预算。
4. 支撑不超过 n^2 R+1 个系数位置的条件性分离证书及同 DAG 核验成本。
5. 普通导数整除与 Taylor 归一化的阶乘损失。
6. 高度、数字标签插值、有限坐标理想幂及标签选择闭包的反例与范围。
7. 投影整数盒插值引理的维数推广与其参数代价。

文件
----
report.tex、preamble.tex：报告源码。
checks/check_transfer.py：五组有限精确核验的统一程序。
results/exact_checks.json：实际运行结果。
results/document_verification.json：最终版面核验记录。
reviews/：交叉复核记录与已落实的修订说明。
source_provenance.json：官方原始 PDF、TeX 的提交与哈希记录。
MANIFEST_SHA256.txt：交付文件校验和。

复算
----
使用 Python 3.10 或更新版本，安装 SymPy：
    python3 -m pip install -r requirements.txt
    python3 checks/check_transfer.py

全部计算采用符号或整数、有理数精确运算。有限检查不替代一般证明。
报告中的核验成本是复数精确算术操作数，不是位复杂度。

生成 PDF
-------
需要 XeLaTeX、Noto Serif CJK SC、Noto Sans CJK SC、DejaVu Sans Mono 字体，
以及源码中列出的标准 LaTeX 宏包。执行两次：
    xelatex -interaction=nonstopmode -halt-on-error report.tex

阅读范围
--------
原始论文固定提交 4eaee87548250b2682affda7d05d947c05554bae。
实际 TeX 路径在发行目录 build/paper.tex 下。
本轮未重建 Lean，未递归重证所引用的经典解析数论结果。
交付包不重复分发外部论文全文；准确来源链接与定位见报告参考文献。
