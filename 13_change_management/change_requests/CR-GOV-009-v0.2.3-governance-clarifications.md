# CR-GOV-009：v0.2.3 接口验收、取证时机与持续会话记录

```text
CHANGE_CLASS: GOVERNANCE_CLARIFICATION / TEMPLATE_CHANGE
SOURCE_VERSION: v0.2.2
SOURCE_COMMIT: 6d6b738a8b0c2ff77fd8cbe44f5d888c0a0f6318
IMPLEMENTATION_BASE_COMMIT: f1f5fc49fd06a3c1d01c55c7aa20ae0ae0d025e1
TARGET_VERSION: v0.2.3
STATUS: C04_PASS_RELEASE_READY
AUTHORITY_OWNER: Human Project Owner
```

负责人授权三项治理澄清，随后要求合并本地提交。本次又明确要求准备 v0.2.3，先做一次独立增量 C04，只审本次改动和直接回归，通过后打 Tag、推送并正式发布。

## 范围与接受条件

1. C02 说明安全限制的具体风险、功能和验收影响，由负责人按既有权限裁决。实际生效由约定结果和可观察证据确认。适用的安全约束仍须满足，草稿或中间状态只证明各自阶段。
2. 指出缺项的具体依赖，只暂停受影响步骤。依据现有批准设计推进无依赖的实现和离线验证。适用的真实环境证据仍在联调或验收时核对，必需证据缺失时保留待验证。
3. 同一会话中的已确认治理变化当轮归位。依照唯一权威更正过时引用，明确替代时保留历史，实质冲突或授权不明时暂停依赖动作。压缩后按需恢复，保留既有强制切换和独立评审边界。

实际规则差异以本记录指定的实施提交为准。候选仅附必要的变更记录、版本和升级清单。已有项目按累计差异合并，保留项目事实、已批准阈值和本地定制。未变化的产品、APLS、工控 Profile、历史评审和旧版本内容不在本次审查范围。

## 发布与评审授权

适用保障政策第 5 节公开候选触发。候选冻结后登记精确 Git Commit，并以此为唯一评审 Target。一次 `INDEPENDENT_SESSION_CREATION`、一次 `FORMAL_C04_DISPATCH` 和该会话的一次 `REAL_MODEL_INVOCATION` 分别登记在请求中。Reviewer 只接收受控资料，无候选或远端写权限。预定义的正式记录位置为 `05_reviews/C04-GOV-009-v0.2.3-incremental.md`。

`FILE_MODIFICATION` 与 `COMMIT` 仅用于必要候选材料，以及通过后归档评审记录和登记正式版本。`TAG_CREATION`、GitHub `main` 与 `v0.2.3` 的快进 `PUSH`、GitHub 稳定 `RELEASE` 分开核对，均只在独立 C04 通过且发布目标绑定一致后执行一次。未知结果先对账，不自动重试。发布不改旧 Tag，不代表任何下游项目已采用。

## 初审与负责人确认的复审范围

初审 `C04-GOV-009-v0.2.3-incremental` 对 `1372ec2ca21d4d4e2be1a38c1c98d9cc7e9b7df5` 给出 `CHANGES_REQUESTED`，唯一开放项为 `C04-GOV-009-S2-001`。初审包的接口事前裁决条件漏写了「以安全为由」，因而纳入了候选此次未要求负责人专项裁决的其他动机。初审记录和精确 Target 保留。

负责人明确确认复审按原来的「以安全为由」执行。拟以安全为由限制功能或改变生效条件时，核对 C02 是否先说明具体风险、可行方案及对功能和验收的影响，并由项目负责人裁决。成本、性能等原因如改变已批准的需求、接口或验收条件，仍适用既有变更流程。本次仅冻结更正后的接受条件，未修改架构设计规则、验收规则或其他治理语义。

负责人授权一次新的独立只读会话、正式 C04 复审派发和该会话一次模型调用。只验证该 S2 的关闭条件和更正引入的直接回归，预定义复审记录为 `05_reviews/C04-GOV-009-v0.2.3-rereview-01.md`。通过后可直接创建 `v0.2.3` Tag、快进推送并正式发布。

## 复审结论与发布准备

- 全新独立只读 Codex 协作会话 `/root/v023_independent_rereview_02` 按请求 `REQ-GOV-009-V023-C04-REREVIEW-02`，仅复审 S2 和直接回归。对 `f229efb974d5bf7d7e745583029303c48bb8edf3` 返回 `PASS`，S2 以 `CLOSED_BY_FIX` 关闭，S0～S3 开放数均为 0。
- 前一次复审在就绪阶段结束。新复审派发前校验三份独立授权合同，原记录继续保留。
- 归档保留每份 Reviewer 原始 UTF-8、LF 和结尾换行。正文从 `# Code Review` 到文件末尾。归档前后字节和 SHA-256 一致。

| 原文 | 精确评审 Target | 归档前 SHA-256 |
|---|---|---|
| [初审](../../05_reviews/C04-GOV-009-v0.2.3-incremental.md) | `1372ec2ca21d4d4e2be1a38c1c98d9cc7e9b7df5` | `42d7cc95c8feefee32da1ec86394e39bd3c28135d2ced5c6de0df422806ab88a` |
| [未就绪记录](../../05_reviews/C04-GOV-009-v0.2.3-rereview-01.md) | `f229efb974d5bf7d7e745583029303c48bb8edf3` | `a0e69cd359b08759c8a57394cbb3f5a6fb7a44d9749820879fd7d6172efaf12e` |
| [通过的复审](../../05_reviews/C04-GOV-009-v0.2.3-rereview-02.md) | `f229efb974d5bf7d7e745583029303c48bb8edf3` | `1d599e455a3a41e49b301e44c1faa8c40af8483a1f7034877e3602193ef40273` |

`PASS` 仅绑定复审候选。发布后代提交只保真归档评审原文及更新版本、变更日志、发布说明和索引，按保障政策 §5.1 核对。项目采用和 Formal Seal 按各项目自身流程执行。
