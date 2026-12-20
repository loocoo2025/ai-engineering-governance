> Authority：需求编号、可验证性和追溯规则；由 `INDEX.yaml` 按触发条件加载。

# 5. 需求必须编号

所有重要需求必须有唯一编号。

推荐格式：

```text
PRD-xxx    产品需求
SYS-xxx    系统需求
NFR-xxx    非功能需求
IF-xxx     接口需求
ARCH-xxx   架构设计项
DES-xxx    详细设计项
ADR-xxx    架构决策
TC-xxx     测试用例
BUG-xxx    Bug
CR-xxx     变更请求
```

可以增加领域前缀，例如：

```text
SYS-NET-001
SYS-DEV-003
ARCH-NET-002
DES-STORAGE-004
TC-NET-017
```

---

# 6. 每条重要需求必须可验证

禁止使用无法判断是否完成的模糊需求，例如：

```text
系统要稳定。
界面要流畅。
网络连接要可靠。
尽量避免崩溃。
系统性能要好。
```

必须尽可能改成可验证的要求。

例如：

```text
SYS-NET-001

要求：
当设备网络连接异常中断后，系统必须自动检测连接失效并执行重连。

验收条件：
1. 网络恢复后无需人工重启软件；
2. 自动恢复通信；
3. 主业务线程不得被重连阻塞；
4. 重连过程必须记录日志；
5. 连续执行 100 次断网/恢复测试后，不得发生崩溃；
6. ASan 不得报告非法内存访问；
7. 不得出现持续增长的资源泄漏。
```

## 6.1 按约定结果验收

验收条件必须说明在何种条件下、何时、通过什么证据确认需求约定的可观察结果。若承诺功能实际生效，验收必须确认目标对象的生效状态或实际行为。保存草稿、请求受理、入队、通信成功或写入待应用只证明对应阶段。实际生效未获证实时，不得判定该功能通过验收。

若已批准的需求只承诺提交或受理，则验收该阶段能够完成，交付结论也只覆盖这一阶段。

实板、部署环境或外部系统的联调与验收记录，在依赖这些记录的联调或验收步骤需要时索取。缺少必需证据时，将对应项目标为待验证。离线验证结果按实际覆盖范围记录，适用的验收和上线条件仍须满足。

## 6.2 产品用户权限

首次定义、变更或无法确定产品用户权限时，先向项目负责人说明哪些角色在什么环境下能对哪些对象执行哪些操作、操作何时生效，以及建议方案的风险和使用影响。由负责人确认后写入对应需求。已有明确决定时直接沿用，只询问未决部分。

AI 的任务授权、开发与联调账号的权限、交付给用户的权限分别适用。「本轮只读验证」只约束本轮验证。开发与联调在已授权范围内可直接执行所需的读写和生效操作。不得把临时限制固化为交付版的只读、仅存草稿或禁止生效，也不得把调试特权带入交付版。

验收时用交付配置下的目标角色验证其能对授权对象完成约定操作，按第 6.1 节确认结果，并核对适用的越权操作会被拒绝。若本轮只允许读取，缺少有效写入或生效证据的验收项保留为待验证。

---

# 7. 建立完整需求追溯关系

重要需求必须尽量形成如下链路：

```text
需求
 ↓
架构
 ↓
详细设计
 ↓
代码模块
 ↓
测试
 ↓
测试结果
```

例如：

```text
SYS-NET-001
    ↓
ARCH-NET-003
    ↓
DES-NET-012
    ↓
ConnectionManager
ReconnectController
    ↓
TC-NET-021
TC-NET-022
TC-NET-023
```

`requirements_traceability.md` 至少应能回答：

| 需求 | 架构/设计 | 代码模块 | 测试 | 状态 |
|---|---|---|---|---|
| SYS-NET-001 | ARCH-NET-003 / DES-NET-012 | ConnectionManager | TC-NET-021~023 | PASS |

如果一个重要需求找不到对应测试，视为测试缺口。

如果一个重要模块完全找不到对应需求或设计依据，需要检查是否存在无必要功能或设计漂移。

对新增或收紧的产品限制，C01 从「谁在什么条件下无法完成哪项操作」反查设计及其依据，核对已批准的需求、负责人决定或适用强制要求。涉及客观技术限制时，按[设计规则第 12.2 节](ARCHITECTURE_AND_DESIGN.md#122-接口功能与生效条件)区分已证实的边界和拟采用的处置方案。复用已有引用，不为普通代码判断逐条建档。

## 7.1 需求追溯必须同时验证“节点”和“关系边”

需求追溯闭合不得只证明需求 ID 都出现过。

必须分别验证：

```text
Node Coverage
节点覆盖

Edge Consistency
关系边一致性
```

> **节点完整不等于关系完整。**

### Node Coverage

对于当前正式 SYS / NFR / IF 集合，至少检查：

```text
Expected IDs
Covered IDs
Missing IDs
Unexpected IDs
```

正式需求 Baseline 的默认门禁要求：

```text
Missing IDs = 0
Unexpected IDs = 0
```

### Edge Consistency

默认情况下，详细 SYS / NFR / IF 元数据中的正式上游追溯关系，与 `requirements_traceability.md` 中的正式上游追溯关系，必须表达同一关系集合。

设：

```text
A = Detailed Metadata Edge Set
B = Traceability Matrix Edge Set
```

默认闭合要求：

```text
A - B = ∅
B - A = ∅
```

也就是：

```text
Detailed-only = 0
Matrix-only = 0
```

不得再使用“所有 ID 至少出现一次”作为关系边已经闭合的证明。

## 7.2 差异关系必须逐条分类，禁止机械覆盖

发现 Detailed-only 或 Matrix-only 关系时，不得直接把任意一侧批量覆盖到另一侧。

每条差异必须分类为：

```text
VALID_FORMAL_TRACE
关系有效，应在两侧同步。

INVALID_RELATION
关系无效，应从错误一侧删除。

DIFFERENT_RELATION_SEMANTICS
两侧表达的不是同一种关系。
```

若项目没有已经批准的多关系语义，默认只使用：

```text
FORMAL_TRACE
```

未经正式批准，不得为了消除差集临时发明 `SUPPORTS`、`ALLOCATES_TO`、`CONSTRAINS` 等新关系类型。

如果项目正式批准多种关系类型，机械比较单位必须从：

```text
(source, target)
```

升级为：

```text
(source, target, relation_type)
```

并明确每种关系的规范来源、允许方向和校验规则。

## 7.3 追溯机械门

模板提供：

```text
09_quality/traceability/validate_traceability.py
```

在建立或复审正式需求 Baseline 前，C01 必须先运行该机械校验；C04 在独立需求评审中必须独立复核。

机械校验必须至少识别出一个 SYS / NFR / IF 需求 ID。没有识别到需求时校验失败，即使所有差异计数都是零。

满足此项后，默认只有同时满足：

```text
Missing Nodes = 0
Unexpected Nodes = 0
Detailed-only Edges = 0
Matrix-only Edges = 0
```

或所有非零差异均已有正式批准、逐条标注且可机械验证的关系语义例外时，才允许声明：

```text
TRACEABILITY_CLOSED
```

否则必须保持：

```text
TRACEABILITY_NOT_CLOSED
```

---
