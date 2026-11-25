# 可复核内容与实际运行

## 运行方式

```bash
python -m pip install -r requirements.txt
python verification/run_all.py
```

实际环境：Python 3.12.14、SymPy 1.14.0。不要使用 `python -O` 或 `-OO`，核验使用 `assert`。

## 2026-11-25 的实际结果

七组脚本均 exit code 0；完整输出在 `verification/RESULTS.txt`，结构化运行结果在 `verification/RESULTS.json`。

| 脚本 | 有限检查的数学意义 |
|---|---|
| verify_original_jets.py | 原始 permanent/rook 响应与小阶恒等式 |
| verify_clone_reduction.py | 显式克隆图的匹配枚举、颜色 inclusion-exclusion、下降阶乘最低系数 |
| verify_additions.py | 占据数公式、R2/R3 公式、阶数 padding、incidence 图张量对应 |
| verify_rank_space.py | 无预给因子的实际截断逆递推与 occupancy DP；非线性矩阵族、Laurent 极点、零秩/零阶 |
| verify_r08_root_extraction.py | 历史有限 Lagrange 恢复、2d−1 截断边界、重根与泛点平移 |
| verify_singular_center.py | 原点正则、目标中心没有有限驻点，但 Laurent 分支仍恢复正确多项式 jet 的例子 |

| verify_weft_membership.py | N=1 至 4、含 h>N 的 18 个符号单项式比较；独立匹配枚举与 weft-1 验证多项式一致 |

它们使用整数、有理数和符号运算；不用浮点近似推断一般恒等式。小实例不能证明 expander 渐近界、共同价格存在性或 general circuit lower bounds。一般结论的依据是对应 Markdown 中的推导与列出的外部前提。

## 证明审计范围

本轮分别核对了以下具体风险：不同 cuts 的共同 terminal placement；shared rank label 的计费；selector 的 Gaussian mean width；formal Laurent 极限与 Zariski sublevel；clone 和 padding 对 border 的兼容；所有 N 与全部允许 h 的统一参数窗；无因子算法的输入成本、generic rank 与 degree；R08 重构是否依赖未证明的 ABP 因子闭包；奇异中心的原分支传播、étale lift 和 Puiseux 极点。

本轮没有重跑所有历史脚本，也没有运行 O+A 的完整 Lean 构建、Comparator 或独立内核。历史日志原样保存为过去运行记录，不冒充本轮新运行。文件哈希只核对材料身份，不证明其内容正确。


## 2026-11-25 查新修订

新增的三份独立审计与主文短证明已交叉复核；本轮修改未改变原七组验证程序，因此未重复运行。检查了当前 23 份 Markdown 的 1,523 个数学片段和本地链接；归档中的 873 项历史文件与前一交付清单逐项哈希一致。两份最终 PDF 已渲染并检查布局。详见 [查新修订核验记录](audit/NOVELTY_VERIFICATION.json)。这些检查不认证外部重大定理，也不认定全球优先权。
