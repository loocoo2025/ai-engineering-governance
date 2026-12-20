# CR-GOV-011 产品强制条件的依据与验收

```text
CHANGE_CLASS: GOVERNANCE_CLARIFICATION / TEMPLATE_CHANGE
SOURCE_VERSION: v0.3.0
SOURCE_COMMIT: 9312b39fb95cfd26e6357f9e6e841c95170809b0
REVIEWED_COMMIT: 937c63a329ee065a714f6ab064cbd7181bc1bd67
RELEASE_VERSION: v0.3.1
STATUS: C04_PASS_RELEASE_READY
AUTHORITY_OWNER: Human Project Owner
```

## 范围与接受条件

项目负责人批准在 6 份现有规则中澄清产品限制的依据，要求只检查本次改动和直接回归。先完成本地候选提交，随后负责人决定继续正式发布 v0.3.1。

- 启动内核和 C01 要求反查新增或收紧的产品限制。普通代码判断无需逐条建档。
- C02 区分强制要求、客观技术限制、建议和假设。已确认现场不具备的能力不得擅自设为前提。改变已批准的行为或验收条件由负责人裁决，适用的强制保护继续有效。
- C03 不得把未经批准的建议或未经证实的假设固化为执行障碍。C04 识别导致约定功能不可用的擅加限制，评审偏好不能代替接受条件。C05 在目标环境和交付配置下核对允许与拒绝的操作。

## 发布与升级

[独立增量评审](../../05_reviews/C04-GOV-011-v0.3.1-incremental.md) 仅针对上述精确候选，结论为 PASS，开放 Finding 为 0。归档以返回的 Markdown 正文为准，统一 LF 和一个末尾换行，归档前后 SHA-256 均为 `ff6e24a02c7e35a0b0dd7c28e8ca6cb04e765174da41f3d18f8bf56f5049ffb6`。

发布差异限于版本标识、升级清单、变更与评审记录、[发布说明](../release_notes/RELEASE_NOTES_v0.3.1.md)及索引，按保障政策第 5 节和第 5.1 节核对，保留已审规则原文。发布不替代下游项目的采用决定。升级时保留项目定制，只对受影响的规则及直接回归进行增量独立评审。
