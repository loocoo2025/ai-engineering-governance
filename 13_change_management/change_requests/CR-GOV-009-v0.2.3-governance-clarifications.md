# CR-GOV-009：v0.2.3 接口验收、取证时机与持续会话记录

```text
CHANGE_CLASS: GOVERNANCE_CLARIFICATION / TEMPLATE_CHANGE
SOURCE_VERSION: v0.2.2
SOURCE_COMMIT: 6d6b738a8b0c2ff77fd8cbe44f5d888c0a0f6318
IMPLEMENTATION_BASE_COMMIT: f1f5fc49fd06a3c1d01c55c7aa20ae0ae0d025e1
TARGET_VERSION: v0.2.3
STATUS: PENDING_INCREMENTAL_C04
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
