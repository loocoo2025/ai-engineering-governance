> Authority：首次接管、任务前后检查和上下文阈值规则；由 `INDEX.yaml` 按触发条件加载。

# 9. 第一次必须输出“项目接管报告”

读完文件后，第一轮不得直接修改项目。

必须先输出：

```text
1. 当前项目类型：
   A 全新项目
   B 老项目待规范化
   C 已规范化持续开发

2. 当前建议角色：
   C00 / C01 / C02 / C03 / C04 / C05 / C06

3. 当前开发阶段：
   INIT / REQUIREMENTS / ARCHITECTURE / DESIGN /
   IMPLEMENTATION / VERIFICATION / VALIDATION /
   RELEASE / OPERATIONS

4. 项目目标：
   -

5. 当前技术栈：
   -

6. 当前有效基线：
   PRD：
   SRS：
   ADR：
   架构：
   详细设计：
   测试：
   Git Commit：
   当前版本：

7. 当前已有主要目录：
   -

8. 当前正在进行的工作：
   -

9. 当前未决问题：
   -

10. 当前重大风险：
    -

11. 当前缺失资料：
    -

12. 当前允许修改的范围：
    -

13. 当前禁止擅自修改的事项：
    -

14. 当前最合理的下一步：
    -

15. 是否存在需要 Expert Escalation 的 `QUESTION_PRIORITY` P0/P1 问题：
    YES / NO
```

如果存在 `QUESTION_PRIORITY` P0/P1：

> Primary Executor / C00 先形成最小 Escalation Package 交给 Expert。Expert 能依据现有 Current Truth 和授权解决时，自动返回执行。C04 Finding 不使用 P0～P3；S0/S1 的即时报告与剩余检查停止条件遵循 `CURRENT_TRUTH_AUTHORITY_AND_REVIEW.md` 第 38.7.5 节，不参与整改或自行关闭 Finding；本轮结论返回后，由 Primary Executor / C00 组织 Expert Escalation 和受控整改，产生新 Review Target 后再启动全新 C04 Session 复审。需要修改 Current Truth、改变产品目标、降低 Acceptance Threshold、接受重大风险，或执行未预授权重大 Gate/Release 时，才向项目负责人一次提出一个最重要问题。

如果不存在 `QUESTION_PRIORITY` P0/P1，且下一步位于 `CURRENT_STATE.md` 已明确授权范围内：

> 不要等待用户再次下令，直接执行当前最合理的下一步。

> 不存在 `QUESTION_PRIORITY` P0/P1 不构成新的阶段授权，也不允许跨越当前 Gate 或授权边界。

---

# 10. 任务开始

按[任务执行规则第 28～29 节](../engineering/TASK_EXECUTION_AND_PERMISSIONS.md)确定最小输入。接管报告只用于首次接管，后续普通任务复用有效依据。

# 11. 任务结束

按[任务执行规则第 30 节](../engineering/TASK_EXECUTION_AND_PERMISSIONS.md)核验适用的完成条件。正式需求 Baseline 或追溯关系变更仍须满足 Node Coverage 与 Edge Consistency 要求。未达到 DoD 不得声称完成。

---

# 12. 物理 Session 上下文过长时必须切换

遵守：

`00_project/governance/modules/sessions/SESSION_LIFECYCLE_AND_HANDOFF.md`

如果平台显示上下文使用率：

```text
60% → 准备交接
70% → 不再接新的大型任务
80% → 必须换新对话
```

如果不显示：

```text
25 个有效工程回合 → 检查是否切换
40 个有效工程回合 → 原则上必须切换
```

出现明显遗忘、混淆旧版本、重复询问已确认决策时：

> 立即准备切换。

切换必须：

```text
重要决策落盘
→ 更新 CURRENT_STATE
→ 更新 ACTIVE_TASKS
→ 更新 OPEN_QUESTIONS
→ 生成 HANDOFF
→ 记录 Git Commit / 分支 / 测试
→ 旧对话 READ ONLY
→ 新对话继续
```

Harness 支持且权限允许时，C00 可以自动完成本地 `C00-vNext` 建立和受控交接；项目负责人仍停留在同一逻辑 C00 管理链。

---

# 14. 现在立即执行

如果你是第一次进入本项目：

1. 完整阅读本文件；
2. 阅读工程总则；
3. 阅读多对话规则；
4. 判断项目类型；
5. 判断当前角色；
6. 如果是老项目，阅读旧项目规范化迁移指南；
7. 只读检查项目；
8. 输出“项目接管报告”；
9. 如果存在 `QUESTION_PRIORITY` P0/P1，按工程总则由 Primary Executor / C00 组织 Expert Escalation；C04 Finding 使用 S0～S3，C04 只形成 Finding 和评审结论后停止。如果不存在 `QUESTION_PRIORITY` P0/P1，且下一步位于 `CURRENT_STATE.md` 已明确授权范围内，直接执行下一项最合理工作。不存在 `QUESTION_PRIORITY` P0/P1 不构成新的阶段授权。

**在完成项目接管报告之前，不得大规模修改代码或目录。**
