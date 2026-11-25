# 本次核验与复现范围

## 已运行

统一入口 `reproduce_all.py` 在临时副本中运行 R01–R07 各自的原始测试入口；七组全部 exit 0。日期、Python 版本、用时与日志路径见 `REPRODUCTION_20261020.json`。每轮详细 stdout/stderr 保存在 `LATEST_RUN`。旧结果文件不被覆盖。

原始入口为：R01–R04 的 `code/run_all.py`；R05 的 `verify_all.py`；R06 的 `run_all_checks.py`；R07 的 `reproduce.py`。R05 最后一项只运行 `smooth_slice5 --parameters-only`，不调用 Lean、不重新证明外部几何。

R03 三个脚本假定工作目录名为 `vp_round3`。首次用普通 R03 名称复制时产生路径错误；新统一入口仅把临时目录命名为 `vp_round3`，随后全组通过。原始脚本没有被修改。首次日志 `R03_FIRST_ATTEMPT_PORTABILITY.log` 保留，防止将可移植性修复误写成数学结果变动。

## 计算说明

要求 Python 3.10+、NumPy、SymPy。精确整数、有理数、符号运算和明确模素数的矩阵核验是主要证据；浮点数输出不是一般恒等式证明。模素数行列式非零可证明对应整数行列式非零，不能把模素数为零当作有理数为零的充分条件。

有限计算核对共享 AD、低成本分类、Gram/projector、参数拉回、纤维容量反演、目标小例子、syzygy ranks、critical jets 与反例。参数表覆盖不等于全参数定理；一般结论依赖原始完整证明，而非测试通过。

## 未运行或不作的声明

- 没有运行 Lean/lake/elan，也没有核验外部 Mathlib proof closure。
- 没有将所有外部论文重新独立证明一遍。
- 没有从有限例子外推 VP/VNP 分离或新渐近界。
- 没有声称历史 agent 的一致判断可替代证明。

## 来源与完整性

`08_PROVENANCE/SOURCE_ARCHIVES.json` 记录 8 个来源归档的 495 项文件条目；保留文件按原始 SHA-256 核验。旧压缩包中重复嵌套的 5 个 ZIP 由对应展开目录替代，而不是删除数学内容。新增的启动稿、综合稿和索引作为本次整理文件单列，不伪装成历史原件。

冻结外部形式化材料的 57 个源文件和论文快照匹配 R05 旧记录哈希。它们的核验只证明找回的是同一文本。新增整体 SHA-256 清单和独立验证入口便于新对话检查文件是否传输完整。
