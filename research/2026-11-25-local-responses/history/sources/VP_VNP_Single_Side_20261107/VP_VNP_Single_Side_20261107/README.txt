VP vs VNP：单侧标签覆盖研究包（2026-11-07，北京时间）

先读 VP_VNP_Single_Side_Counterexample.pdf（13 页，中文）。

本轮已证：
对原指定扩张图和任意偶数 n，构造精确真实组多线性电路，保持原共同门源 Z={f_g,q_{u,g},h_g^fr}，使 |Q|>4d 时所有 V_S^[d] 与纯标签空间 H_{S,alpha} 的交均为零。因此 d=O(log k)、t=ceil((log k)^2) 时覆盖率为零。附稳定夹角界、奇数 n 和乘积深度平衡的推广。

范围必须保留：
构造大小 L=n^{Theta(k)}，不是多项式大小电路。本轮否定的是不加 L 上界的全称覆盖命题。L<=n^C 版本、增强来源的一般覆盖定理、任意因子的共同修正总秩猜想、VP 与 VNP 分离，均未解决。

新增已证接口：
对至多 t 个顶点进行单比特变量置零限制，来源扩张成本 B_t=sum_{j<=t} binom(v,j)2^j。增强来源的 d 阶总维数 <= B_t^d (L+1)^{2d}。它使本轮反例一阶全覆盖，但没有证明一般电路也覆盖。

目录：
- VP_VNP_Single_Side_Counterexample.pdf：本轮定稿。
- report.tex、preamble.tex、references.tex、sections/：完整 XeLaTeX 源码。
- checks/verify_low_character_circuit.py：独立精确复算脚本。
- checks/verify_low_character_circuit_results.json：实际运行结果。
- checks/pdf_build_check.json：PDF 编译和逐页视觉检查记录。
- source_notes/：并行推导与独立审稿笔记；如有措辞差异，以定稿为准。
- prior_work/VP_VNP_Joint_Correction_Rank_20261107.pdf：上一轮原报告，保留供追溯；必须结合 STATUS_UPDATE.txt 阅读。
- STATUS_UPDATE.txt：对旧猜想状态的明确更新。
- result_status.json：机器可读的结论范围。

复算：
python3 checks/verify_low_character_circuit.py
脚本核查有限图上的实际原变量电路、全部门对响应、常数端口、前沿重构和合法/非法输出系数。它不是一般图定理的证明；一般证明见主报告第 2--4 节。

TeX：
使用带中文字体的 XeLaTeX 编译 report.tex 两次。原运行环境使用自定义 TEXMF/TEXFORMATS 搜索路径；这些临时路径不是数学或复算依赖。

文献定位：
主报告参考文献列出六篇已阅读关键原文的准确链接及章节。文献结论、本轮自含推导、待证猜想分开标识。不主张本轮构造的文献优先权。
