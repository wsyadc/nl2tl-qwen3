# mismatch分析报告

- 输入: `/mnt/pfs/jh/Users/wangshenyang/working_paper/NL2TL/result/Qwen3-1.7B_direct_mismatches.jsonl`
- 总mismatch条数: **78**
- 使用改进等价判定后可判为正确: **19**（占比 24.36%）

## 类别统计

- **非等价（可能是真错误：算子缺失/多余、时序层级不同、区间不同等）**: 54（69.23%）
- **语义等价：规范化后AST一致（交换/结合律/括号差异/区间格式）**: 18（23.08%）
- **疑似仅分组/优先级差异（token多重集相同但AST不同）**: 5（6.41%）
- **仅格式差异（空白/多余括号/尾括号修复后字符串相同）**: 1（1.28%）

## 每类示例（截取）

### 非等价（可能是真错误：算子缺失/多余、时序层级不同、区间不同等）（54）

- 示例1
  - user: Transform the following sentence into Signal Temporal logic: In the event that (prop_1) or (prop_3), then the following condition holds: at a time in the future before the end of the execution (prop_2).
  - label: `globally ((prop_1 or prop_3) imply finally (globally prop_2))`
  - pred : `globally ((prop_1 or prop_3) imply finally prop_2)`

- 示例2
  - user: Transform the following sentence into Signal Temporal logic: If (prop_3) and (prop_1) then (prop_2).
  - label: `((prop_3 and prop_1) imply prop_2)`
  - pred : `globally ((prop_3 and prop_1) imply prop_2)`

- 示例3
  - user: Transform the following sentence into Signal Temporal logic: In the case the scenario that (prop_3) and (prop_1), then all of the following conditions hold: eventually there ought to be a time in the future before the end of the execution, at which (prop_2).
  - label: `globally ((prop_3 and prop_1) imply finally (globally prop_2))`
  - pred : `globally ((prop_3 and prop_1) imply finally prop_2)`

- 示例4
  - user: Transform the following sentence into Signal Temporal logic: It is always the case that whenever (prop_3) or the scenario that (prop_1) gets observed, then all of the following conditions hold: (prop_2).
  - label: `globally ((prop_3 or prop_1) imply finally prop_2)`
  - pred : `globally ((prop_3 or prop_1) imply prop_2)`

### 语义等价：规范化后AST一致（交换/结合律/括号差异/区间格式）（18）

- 示例1
  - user: Transform the following sentence into Signal Temporal logic: If (prop_2), (prop_1).
  - label: `prop_2 imply prop_1`
  - pred : `(prop_2 imply prop_1)`

- 示例2
  - user: Transform the following sentence into Signal Temporal logic: If (prop_3), (prop_2) until (prop_1).
  - label: `prop_3 imply (prop_2 until prop_1)`
  - pred : `(prop_3 imply (prop_2 until prop_1))`

- 示例3
  - user: Transform the following sentence into Signal Temporal logic: (prop_2) and then (prop_1).
  - label: `(prop_2 until prop_1)`
  - pred : `prop_2 until prop_1`

- 示例4
  - user: Transform the following sentence into Signal Temporal logic: (prop_2), then (prop_1).
  - label: `(prop_2 until prop_1)`
  - pred : `prop_2 until prop_1`

### 疑似仅分组/优先级差异（token多重集相同但AST不同）（5）

- 示例1
  - user: Transform the following sentence into Signal Temporal logic: If the event (prop_1) happens, then (prop_3) will happen and (prop_2) will happen without any delay.
  - label: `globally ((prop_1 and prop_3) imply prop_2)`
  - pred : `globally (prop_1 imply (prop_3 and prop_2))`

- 示例2
  - user: Transform the following sentence into Signal Temporal logic: Make (prop_3) happen at some point if (prop_2) is equivalent to (prop_1).
  - label: `((prop_3 equal prop_2) imply finally prop_1)`
  - pred : `(finally prop_3 imply (prop_2 equal prop_1))`

- 示例3
  - user: Transform the following sentence into Signal Temporal logic: Globally, while (prop_3), and (prop_2), (prop_1).
  - label: `globally ((prop_3 and prop_2) imply finally (globally prop_1))`
  - pred : `globally ((prop_3 and prop_2) imply globally (finally prop_1))`

- 示例4
  - user: Transform the following sentence into Signal Temporal logic: Until (prop_1) happens between 214 and 258 time units, keep (prop_3) happening and ensure that (prop_2) does not happen.
  - label: `((prop_3 until [214,258] prop_1) and negation prop_2)`
  - pred : `((prop_1 and negation prop_3) until [214,258] prop_2)`

### 仅格式差异（空白/多余括号/尾括号修复后字符串相同）（1）

- 示例1
  - user: Transform the following sentence into Signal Temporal logic: (prop_2), then (prop_1).
  - label: `prop_2 until prop_1)`
  - pred : `prop_2 until prop_1`
