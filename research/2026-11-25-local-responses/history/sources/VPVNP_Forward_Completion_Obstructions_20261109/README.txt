前向完成、层障碍与联合限制
VP 与 VNP 研究续篇，2026-11-09（北京时间）

研究目标：保持（29）相容流总秩、（30）局部生成映射与（24）逐层障碍。

本轮状态：
没有证明 VP != VNP，也没有得到对全部精确相容流成立的目标端
超多项式数值下界。

最重要的已证结论：
完整前向来源通过所有局部生成并到达终点，即已给出同预算真实程序；
重新计算后向响应并语义压缩，总能得到逐类型预算不增的相容完成。
因此非零 omega 否定指定配对，不能否定已可生成终点的前向预算。
对各层和正确的节点族，可作逐层零和修正，总切分秩 <= 2R。

其他交付：
* 坐标限制后重取最小来源可制造假失败。
* 全节点秩和逐边单射均保留，仍可能在全部真坐标投影中抹掉真障碍。
* 固定输出、固定节点秩的指定相容族可以非闭，所有共同解强制有 1/t 极点。
* 指定图目标中，同来源障碍含 n^m 维标签函数及纯高阶边缘盲区；
  该族本身预算高，不是低预算反例。
* β 在逐组线性变换、整组常数收缩和图 minor 投影下不增加。
* 少量线性输出观测可被合法稀疏输出精确匹配。

文件：
VPVNP_Forward_Completion_Obstructions_20261109.pdf  完整中文报告
report.tex, preamble.tex, sections/, references.tex  LaTeX 源码
checks/                                            独立精确复算
results/                                           本次实际复算 JSON
research_notes/                                    完整推导与交叉审稿札记
MANIFEST.json                                      交付文件 SHA-256

复算：
1. 安装 Python 3.10+。
2. python3 -m pip install -r requirements.txt
3. python3 run_checks.py

各脚本仅依赖 SymPy，使用有理数与符号计算，不依赖先前研究包。
检查错误会直接触发异常；统一入口会在 results/ 重写本地结果。
没有浮点近似判秩。有限复算验证公式和实现，不替代正文的一般证明。

排版：
使用 XeLaTeX 编译 report.tex 两至三次以消除交叉引用。
需 Noto Serif CJK SC、Noto Sans CJK SC、DejaVu Sans Mono 字体，
以及常用 amsmath / amsthm / hyperref / booktabs / fontspec 等宏包。
更换字体时可仅修改 preamble.tex。

范围：
原文文献的结果与本轮自含推导已分别说明；没有把撤回稿件作为定理。
相同名称的 tensor network、固定顺序 ABP、一般分类 ABP 不混同。
本报告中的 R 计总状态维数，s 计一般算术电路门数。
