# APLS 设计分配策略

> 本文件是项目启用 APLS 后，C02 在 APLS 行为规格、详细设计、算法规格和 Target Profile 之间进行设计事实分配的唯一权威来源。
>
> APLS 是可选集成，不改变 C00～C06、Current Truth、Baseline、C04、Testing Governance 或 Authorization。当前是否启用只由 `CURRENT_STATE.md` 的 `BEHAVIOR_SPECIFICATION_MODE` 记录。

## 1. 核心判定

> 如果不同解释会导致系统产生不同的外部可观察行为，优先进入 APLS；如果更换实现仍保持同一行为契约，则进入详细设计、算法规格或 Target Profile。

APLS 采用 `Minimum Sufficient Specification`：只表达高价值、稳定且必须无歧义的行为，不复制类、函数、Task、驱动和代码组织。

## 2. Owner 分配

| 内容 | 默认 Owner |
|---|---|
| 状态、事件、允许/禁止条件、故障行为、恢复条件、安全联锁 | `APLS` |
| Deadline、行为级时间约束、跨组件行为契约、验收条件 | `APLS` |
| 模块、类、函数、线程/RTOS Task、缓存、资源和驱动组织 | `DETAILED_DESIGN` |
| PID、滤波、控制律、数学和数值算法 | `ALGORITHM_SPEC` |
| ADC/PWM/DI/DO/总线映射、硬件绑定和部署目标参数 | `TARGET_PROFILE` |
| 需求尚未决定且 C02 无权补齐的行为 | `SPEC_GAP` |
| APLS 当前 Profile 无法完整表达的规范行为 | `APLS_PROFILE_GAP` |

一个数值是否进入 APLS，不取决于它看起来像需求还是实现，而取决于改变该数值是否改变系统合同。

## 3. Design Allocation Table

C02 在正式详细设计前必须对重要事项形成：

| 事项 | 是否影响可观察行为 | 是否涉及安全/状态/时序 | APLS Profile 能否表达 | Owner | 理由 | 上游 Requirement/Decision |
|---|---|---|---|---|---|---|
| | YES / NO | YES / NO | YES / NO / PARTIAL | `APLS / DETAILED_DESIGN / ALGORITHM_SPEC / TARGET_PROFILE / SPEC_GAP / APLS_PROFILE_GAP` | | |

Allocation 未完成、存在双 Owner 或上游事实不明确时，不得进入正式设计输出。

## 4. C02 机械流程

```text
确认 APLS_ENABLED
→ 固定 APLS 精确 Tag / Commit / Language Profile / Compiler Version
→ 读取已批准需求、ADR 和接口
→ 生成 Design Allocation Table
→ 关闭 SPEC_GAP 或 APLS_PROFILE_GAP
→ 编写最小充分 APLS Source
→ 执行 apls check
→ 执行 apls emit-ir
→ 固定 Source、Verified IR、Digest 和诊断证据
→ 形成 Detailed Design / Algorithm Spec / Target Profile
→ 建立追溯
→ 交付 C03 或进入适用评审
```

只有 `apls check` 成功且 `apls emit-ir` 退出码为 `0` 的输出才能标记为 `VERIFIED_IR`。被拒绝、部分生成、版本不明或无法重现的输出必须标记 `APLS_INPUT_NOT_READY`。

## 5. One Fact, One Owner

- APLS Source 拥有已分配的规范行为语义；
- 详细设计引用 APLS Rule/Requirement ID，不复制或重新解释该行为；
- 算法规格拥有 APLS Profile 无法表达的数学细节，由 APLS 或详细设计精确引用；
- Target Profile 拥有硬件和部署绑定；
- C03 不得通过代码偷偷增加、削弱或替代 APLS 已冻结行为；
- C04/C05 的记录是评审和验证证据，不成为行为语义 Owner。

## 6. 下游交付合同

启用 APLS 时，C02 向 C03 交付至少包含：

```text
APLS_VERSION:
APLS_EXACT_TAG:
APLS_EXACT_COMMIT:
APLS_LANGUAGE_PROFILE:
APLS_COMPILER_VERSION:
APLS_SOURCE:
APLS_SOURCE_DIGEST:
APLS_CHECK_RESULT: PASS
VERIFIED_IR:
VERIFIED_IR_DIGEST:
DESIGN_ALLOCATION_TABLE:
DETAILED_DESIGN:
ALGORITHM_SPEC:
TARGET_PROFILE:
TRACEABILITY:
```

C03 发现这些输入缺失、冲突或过期时输出 `APLS_INPUT_NOT_READY` 并返回 C02，不得自行解释 Source 补齐行为。

## 7. C04 与 C05

适用 Review Scope 包含 APLS 时，C04 检查：

- 本应进入 APLS 的行为是否被埋在详细设计或代码中；
- 同一事实是否存在多个 Owner；
- `SPEC_GAP / APLS_PROFILE_GAP` 是否被掩盖；
- APLS Source、Verified IR、版本、Digest 和 Review Target 是否一致；
- 实现是否偏离冻结行为契约。

C05 根据已批准 APLS Acceptance、需求和风险选择最小充分验证；APLS 不自动制造全量测试或绕过现有 Testing Governance。

### 7.1 可选的本地业务核对（接口 v1）

仅在目标项目已启用 `APLS_ENABLED` 且本次需要核对时调用。框架默认的 `DOCUMENT_BASED` 和已启用项目原有的编译流程都不自动运行此入口。独立工具包由项目选定，不随框架分发。

`contract=1` 和 `apls-rules/1` 标识接口版本，APLS 发行版本可独立变化。v1 从已核准的工具锁读取同目录 Python 模块清单及编译器摘要，经 `apls_rules.py verify` 调用，读取单份 JSON 报告。

1. 用已确认的决定列出场景和预期，不能用候选规则或代码反推答案。调用方独立核对项目、规范化根目录、决定源、操作、检查清单、输入快照及工具锁。十列决定表按 [DECISION_INDEX.md](../../../ai_context/DECISION_INDEX.md) 第 1、2、4、6 节解释。旧决定被替代时重新确认受影响的预期。
2. 在可信安装处用工具的 `lock` 和 `prepare` 准备候选锁和请求。核对后在调用方保留请求文件原始字节的 SHA-256，不能直接采信待验项目自报的摘要。每次核对使用新的 `run_id`。工具路径和编译器路径由调用方提供。
3. 从框架根目录运行以下命令。输入、报告和证据留在获授权的本地范围。

```sh
python3 -B 09_quality/apls/verify_apls.py \
  --request "$REQUEST" --request-sha256 "$APPROVED_REQUEST_SHA256" \
  --lock "$TOOL_LOCK" --tool "$APLS_RULES_PY" --apls "$APLS_COMPILER"
```

`rules` 只核对规则，不选择实现适配器。验证实际行为时另发 `implementation` 请求。规则通过不能代替实现证据。

- **APLS** 在工具包中登记适配器，在工具锁的 `capabilities` 和 `adapters` 中声明能力。适配器限定可执行目标、采集原始记录并复核业务判据。项目只选择已登记能力，不能从项目配置加载程序。
- **框架** 按实现请求的 `requires`（`rules`、`implementation` 和一个适配器标识）从锁中选出唯一适配器。其 `source` 必须匹配决定源格式，`evidence` 为 `records-v1`。框架核对绑定、目标摘要、运行与尝试、检查项覆盖、逐项非空记录、摘要及结论。具体项目名、检查编号和记录内容由适配器解释。
- **旧锁兼容** 仅当锁中没有 `adapters` 字段时，沿用原有规则核对和 `traceability-v0.3.2` 实现试点。声明存在但不匹配时停止本次调用，不回落到旧试点。

标准输出为单份 JSON。退出码 0 表示本次请求范围内符合要求，1 表示违反要求，2 表示证据不足，3 表示需求尚未确认。仅暂停依赖该结论的工作。结果不代替 Verified IR、C04 或负责人批准，不自动写回治理状态。

## 8. 权限和变更

- C02 不得用 APLS 补写未经批准的产品行为；
- 改变 APLS 规范行为必须回到正确 Requirement/Decision Owner；
- 项目独立选择 APLS 工具版本。内置快照只约束随附文件，外部工具按项目选定版本查阅说明。APLS Profile 或编译器变化仍须分析兼容性和影响；
- 工具升级或新增适配器时，只要 v1 调用方式、锁与报告格式、证据协议和判定含义兼容，采用项目只需核对新锁、请求及受影响场景，无需修改治理框架或升级其他项目。兼容性未确认时继续使用原组合，不自动切换；
- 技术上能运行 APLS CLI 不扩大 Role、文件写入、Commit、Push、Release 或远程权限；
- 框架在 `optional/apls/` 随附精确 Commit 固定的可选说明书、Schema 与编译器快照；上游 APLS 仓库仍是该语言的来源 Owner，导入边界由 `optional/apls/SOURCE_MANIFEST.yaml` 维护。默认 `DOCUMENT_BASED` 不读取、构建或运行该 Bundle，且模板不得记录任何本机路径。
