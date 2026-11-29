# CR-GOV-008：v0.2.2 追溯校验、升级评审与工控 Profile

```text
CHANGE_CLASS: GOVERNANCE_CLARIFICATION / TEMPLATE_CHANGE
SOURCE_VERSION: v0.2.1
SOURCE_COMMIT: 7457614d3a087b9659efca7d5c18655934267a67
IMPLEMENTATION_BASE_COMMIT: ff5a16078dc95ba3c382caccf09147c8940a282a
TARGET_VERSION: v0.2.2
STATUS: C04_PASS_RELEASE_READY
AUTHORITY_OWNER: Human Project Owner
```

负责人先行批准 PLC 和 MCU Profile 更新，以及追溯校验与升级评审两项修复，并要求“发布一个正式的v0.2.2版本吧”。发布范围是上述已批准差异及必要的版本、评审归档和发布材料。此前暂缓的会话阈值和 Lite 更新路径不在本版范围内。

## 影响和接受条件

- 正式追溯至少识别一个 SYS / NFR / IF 需求。空输入或标题无法识别时校验失败。有效需求的节点覆盖和边一致性判据继续适用。
- 治理升级先按当前项目有效的保障政策第 5 节判断强制 C04，再检查其他适用要求。命中强制项的升级必须经正式 C04 通过才采用。
- PLC 和 MCU Profile 仍由项目自选采用。既有项目定制和采用决定须保留。APLS 仅在项目已启用时适用，两份 Profile 引用既有设计分配。
- 采用本版本会影响追溯门禁和升级评审判断。现有项目按累计差异做增量 C04，保留项目事实和不受影响的证据。

## 发布控制

发布前按保障政策第 5 节第 3 项完成独立增量 C04。以 v0.2.1 的精确 Commit 为对照基线，对冻结候选及直接受影响的规则评审。第 4 项约束下游正式采用的评审触发。预定义记录位置为 `05_reviews/C04-GOV-008-v0.2.2-incremental.md`。

按负责人本次发布请求记录以下动作范围。候选以本记录所指实施 Commit 为父节点，正式发布前再登记完整的发布 Commit。每项以对应输出首次成功形成为消费事件。有效期至本次发布完成或取消。结果未知时先核对实际状态，不自动重试。

| Action Class | 作用及生效条件 | 次数 |
|---|---|---|
| `FILE_MODIFICATION` | 整理候选版本清单、索引、变更与发布说明。C04 通过后保真归档评审记录并登记正式版本 | 候选和归档各一次 |
| `COMMIT` | 创建本地候选 Commit。C04 通过后只提交保真归档和版本元数据 | 各一次 |
| `TAG_CREATION` | C04 通过并核验发布 Commit 后创建 `v0.2.2` | 一次 |
| `PUSH` | GitHub `main` 仅快进，新的 `v0.2.2` Tag 指向同一发布 Commit | 一次 |
| `RELEASE` | 发布 GitHub 稳定 `v0.2.2`，附英文说明、精确 archive、两份 Profile 和校验值 | 一次 |

创建独立 Session、派发正式 C04 和实际调用模型需要各自的有效授权。候选准备不消费这些授权。无法取得正式评审结果或发现目标冲突时，停止相应发布动作并报告负责人。

候选准备与发布均不得改写历史、移动既有 Tag 或改动下游产品事实。本发布不代表任何下游项目采用基线或签发 Formal Seal。

## 独立评审、整改与发布准备

- 初审在只读 Codex 会话 `01a227e0-f3fa-7140-ab44-aa4e6f49eb7f` 针对候选 `8f6cfdf7669e27d3f9ce85eca0bd9a4b7f70dc9c` 返回 `CHANGES_REQUESTED`。唯一开放项为 `C04-GOV-008-S1-001`。初审记录保留当时的原结论和 OPEN 状态。
- 负责人在本会话明示授权一次 Expert 咨询、按已准备补丁整改和本地 Commit，并分别授权新建一次独立只读 Codex 会话、正式 C04 派发和模型调用。一次 Expert 咨询聚焦 Step 7，确认强制项与追加项叠加、所有必需评审的通过条件及合并证据。唯一整改提交 `a2293188b634308fb8e22b9ff9ef94457a190ee1` 只修改 Step 7。
- 新的独立只读 Codex 会话 `01a227ea-e821-76c2-855b-f5194e7ad1ea` 针对 `a2293188b634308fb8e22b9ff9ef94457a190ee1` 仅复核 S1 关闭条件和整改的直接回归，返回 `PASS`，该 S1 在复审中记为 `CLOSED_BY_FIX`。先前检查中未被整改影响的证据适用于原范围。

| 正式记录 | 精确评审 Target | 原文 SHA-256 |
|---|---|---|
| `05_reviews/C04-GOV-008-v0.2.2-incremental.md` | `8f6cfdf7669e27d3f9ce85eca0bd9a4b7f70dc9c` | `1baccb229979b104af71e08d8058161a4d4a060074f9cac6794c7fb99e051be4` |
| `05_reviews/C04-GOV-008-v0.2.2-rereview-01.md` | `a2293188b634308fb8e22b9ff9ef94457a190ee1` | `3712e5ab9cfcde32fd356cd7a657f36d7b1096b18467c770107e7a55ed70b443` |

两份原文从各自独立会话的正式返回标记之间提取，保留 UTF-8、LF 及正文结尾换行。Caller 保存前后的字节和 Hash 一致。复审的结论仅绑定上述精确目标。后续提交只归档两份记录和更新正式版本元数据，按保障政策 §5.1 检查。
