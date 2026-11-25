# VP vs VNP 独立研究交接包

整理日期：2026-10-20。这是从原始物理方法论到七轮 VP/VNP 研究的完整可恢复记录，不需要读取旧对话才能开始研究。用户所写 VPNP、vpnp 均按既定目标解释为 VNP。

**当前没有证明 VP≠VNP，没有得到超多项式 permanent 一般电路下界。** 包中包含已经给出证明的模型转换、精确有限分类、反例与机制上限，也保留带外部定理依赖的多项式下界推导。历史状态标签须结合现行纠正表理解。

## 新对话如何开始

上传整个 ZIP，然后把 [新对话启动提示词](00_START/START_NEW_GPT_PRO_PROMPT.zh.txt) 的内容发给新模型。先读下列材料，再决定研究下一命题：

1. [阅读路线与资料边界](00_START/READING_GUIDE.zh.md)。
2. [独立研究主稿](01_MASTER/MASTER_RESEARCH_NOTE.zh.md) 与 [纠正和适用范围](01_MASTER/CURRENT_CORRECTIONS.md)。
3. [CV/FRO 方法的来源与局限](02_METHODS/CV_FRO_ORIGIN_AND_LIMITS.zh.md) 和 [构造性证明研究方针](02_METHODS/CONSTRUCTIVE_PROOF_PROGRAM.zh.md)。
4. [尚未闭合的证明链](06_OPEN/OPEN_PROBLEMS_AND_PROOF_CHAIN.zh.md) 与 [下一轮任务约定](06_OPEN/NEXT_ROUND_CONTRACT.zh.md)。
5. 在任何新推导实际调用旧结论时，查 [全部结论账本](01_MASTER/UNIFIED_CLAIMS.md) 并阅读相应原始证明。

## 内容组织

| 目录 | 内容 |
|---|---|
| `00_START` | 新对话启动词、阅读路线、快速符号表 |
| `01_MASTER` | 统一主稿、151 条历史账本记录、77 份去重证明文档汇编、定理语句索引、纠正表 |
| `02_METHODS` | 离散→连续、函数—表示论—算子、构造性证明的角色与界限 |
| `03_PROOFS/R01–R07` | 七轮原始完整报告、LaTeX/PDF、各分支证明、账本、代码与历史结果 |
| `04_LITERATURE` | 本次文献辨析、历轮来源索引、冻结外部形式化源文件及论文 |
| `05_COMPUTATION` | 可离线复现的统一入口、本次七组运行日志、核验范围 |
| `06_OPEN` | 未决命题、目标量词、关键困难、必要反例控制、下轮方案 |
| `07_CONTEXT/OGf` | 原始 O/G/f 方法论完整包、物理分类图谱、GBS/Hahn 等例子、英文讲稿、文献库和来源材料 |
| `08_PROVENANCE` | 八个来源归档的逐文件出处、哈希、内容覆盖边界和完整性检查程序 |

## 复现与完整性

环境要求 Python 3.10+。先安装 `05_COMPUTATION/requirements.txt`，再运行：

```sh
python3 08_PROVENANCE/verify_integrity.py
python3 05_COMPUTATION/reproduce_all.py --jobs 3
```

本次七轮附带计算核验均通过。它们是有限回归，不代替一般数学证明；没有运行 Lean。原始文件逐字节保留，第三轮的相对路径假设由新入口在临时副本中兼容处理。

## “完整”的准确含义

本包保留已找回的全部七轮研究记录及原始方法论包，未只保留最近一轮摘要。五份旧嵌套 ZIP 已由对应展开内容替代，避免反复嵌套。完整性清单逐项记录这种处理。

旧对话逐字 transcript 和早期逐条检索长描述未全部恢复；原 OGf 包已有这一说明。本包没有伪造缺失文字，也不声称重新完整审查了全部 quant-ph 或本领域文献。已有来源、恢复深度、外部输入和未证部分均单独标记。后续研究应以证明和适用条件为准，而不是依赖历史对话的乐观措辞。
