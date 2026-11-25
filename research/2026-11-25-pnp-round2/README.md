# 第二轮 P vs NP 研究：入口与复现

日期：2026-11-25。**没有证明 P=NP 或 P≠NP。** 本目录记录已闭合的受限模型定理、SAT 接口、共享读取算法、独立审计与来源核查。新推导不以 O/A 或 RH/GRH 为前提。

## 建议阅读顺序

| 内容 | 文件 |
|---|---|
| 中文综合报告 | [PNP_ROUND2_REPORT_ZH.md](PNP_ROUND2_REPORT_ZH.md) · [PDF](PNP_ROUND2_REPORT_ZH.pdf) |
| 任意多项式低秩扰动、共享通道及全部证明 | [EXPANDED_SOURCE_CERTIFICATE.md](EXPANDED_SOURCE_CERTIFICATE.md) |
| 来源证明的独立解析审计 | [INDEPENDENT_SOURCE_AUDIT.md](INDEPENDENT_SOURCE_AUDIT.md) |
| SAT 归约、精确重数与共同字典算法 | [BOOLEAN_GLOBAL_INTERFACE.md](BOOLEAN_GLOBAL_INTERFACE.md) |
| Boolean 接口的独立审计及修复状态 | [BOOLEAN_INDEPENDENT_AUDIT.md](BOOLEAN_INDEPENDENT_AUDIT.md) |
| RH/git 的定向研读、版本与实际阅读范围 | [RH_SOURCE_AND_TRANSFER.md](RH_SOURCE_AND_TRANSFER.md) · [简要说明](RH_TRANSFER_EXECUTIVE.md) |
| Grassmann/apolar 的准确归属 | [APOLAR_LITERATURE_CHECK.md](APOLAR_LITERATURE_CHECK.md) |
| 声明与依赖摘要 | [CLAIMS.md](CLAIMS.md) |

## 核心数学结果

写 $n=3k+m$、$m\in\{0,1,2\}$。对任意复权 $W$ 与符号秩至多 $d$ 的多项式矩阵 $R(X)$，来源为
$$
\det(W\odot X+R(X)).
$$
若 $r$ 项的线性组合在全部排列单项式上的系数匹配 permanent，则包括 border：
$$
rD_{k,d}\ge3^k,\qquad
D_{k,d}=\sum_{j\le\min(d,k)}\binom kj2^{k-j}.
$$
对逐行线性 $U(X)$、常数 $V$ 的共享通道 $R=UV$，可将预算换为
$$
E_{k,d}=\min\{D_{k,d},2^k\binom{2d}{d}\}.
$$
固定完整系数相对误差 $\delta<1$ 时，右侧可换为
$$
(1-\delta^2)^3(54/25)^k.
$$
任意多项式 rank-one 扰动也有 $2^{k+1}$ 的切向预算。模型、余数块、零权重、退化与有理扰动反例见完整证明。

Boolean 侧固定
$$
\Lambda=[y_1\cdots y_qz_1\cdots z_q]\prod_i y^\top A_i z.
$$
非负局部秩至多二的混合输入已包含 SAT 正性判定。若 $A_i=UC_iV^\top$ 共享固定维字典，双占据数卷积给出精确读取；字典及核全部非负且显式给出时，支持类型与固定维 ILP 给出判定 FPT。

这些是受限表示、读取与参数算法结论。全球首创性未建立，一般电路普适性仍未闭合。

## 复现

Python 3；来源证书脚本使用 SymPy 1.14.0，其他两个验证脚本仅用标准库。安装依赖：

    python -m pip install -r research/2026-11-25-pnp-round2/requirements.txt

从仓库根目录运行：

    python research/2026-11-25-pnp-round2/verify_boolean_interface.py
    python research/2026-11-25-pnp-round2/verify_expanded_source.py
    python research/2026-11-25-pnp-round2/verify_independent_source_audit.py

脚本按自身文件路径把 JSON 结果写回本目录。已记录的本轮输出：

- [BOOLEAN_INTERFACE_VERIFICATION.json](BOOLEAN_INTERFACE_VERIFICATION.json)
- [EXPANDED_SOURCE_VERIFICATION.json](EXPANDED_SOURCE_VERIFICATION.json)
- [INDEPENDENT_SOURCE_AUDIT_CHECKS.json](INDEPENDENT_SOURCE_AUDIT_CHECKS.json)
- [RH_TRANSFER_CHECK.json](RH_TRANSFER_CHECK.json)

前三组是独立有限计算与实现核对；RH_TRANSFER_CHECK 包含研读固定文件的摘要和本轮初等反例检查，不是完整 RH kernel 重跑记录。一般结论由书面证明支持，本轮没有新增 Lean 形式化。

## 归档边界

只归档本项目撰写的报告、代码、审计和验证记录。外部论文及大规模 RH 源码通过固定版本和来源链接引用；没有将其缓存复制成自己的成果。历史目录保留原貌，数学解释以最新声明及更正为准。

