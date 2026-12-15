# AI Software Engineering Governance Framework v0.3.0-rc.1

Release candidate for evaluation. The latest published stable baseline remains v0.2.3.

## What changes

- Reuse approved design intent and relevant evidence. Stop when the acceptance conditions and mandatory controls are satisfied. Test scope follows risk and impact, without a case quota.
- Keep an unknown outcome distinct from a confirmed failure with an unknown cause. Add special handling only for recognizable conditions with an effective response. Retry only when safe and permitted by the existing policy.
- Separate agent permissions, development access and shipped user rights. Verify the intended effect for authorized users and the applicable denial cases.
- Retain strong dependencies and integration in the main session. Opt-in delegation separates read-only analysis, isolated writers and formal child projects. A reproducible patch can satisfy an ordinary output contract that permits it. Formal review still requires a frozen target.
- Prepare separate contracts for explicitly approved actions and check them before use. The local helper checks structure only. It never grants authority or dispatches an action.

## Evaluation and upgrade

Select the candidate explicitly. Use the cumulative change set from the adopted version, retain local customizations and resume from affected facts only. Automatic delegation stays off unless enabled by the owner. Concurrent writers require distinct branches and worktrees.

The testing and execution changes require incremental independent review before adoption. Existing mandatory reviews, locked guards, safety requirements and acceptance thresholds remain in force.
