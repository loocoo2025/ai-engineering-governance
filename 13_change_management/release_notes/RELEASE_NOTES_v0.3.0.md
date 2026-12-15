# AI Software Engineering Governance Framework v0.3.0

This stable release simplifies everyday development while preserving mandatory reviews, verification and authorization boundaries.

## What changed

- **Engineering and testing.** Reuse approved design intent and valid evidence. Select tests by risk and acceptance criteria. Critical regression coverage remains mandatory.
- **Exception handling.** Distinguish a confirmed failure from an unknown outcome. Add specialized recovery only when evidence supports it. Retry within approved limits when repeating an operation is safe.
- **Product permissions.** Separate agent restrictions, development access and shipped user rights. Verify that authorized users can complete the intended operation and observe its effect.
- **Multi-agent work.** Keep shared decisions, dependent work and integration in the main session. Delegation remains opt-in. Parallel writers use distinct branches and worktrees. Ordinary tasks can deliver reproducible patches when their contracts permit it.
- **Authorization and continuity.** Prepare separate contracts for explicitly approved actions and check their structure before use. Resume long-running work from the relevant facts and evidence.

## Upgrade

Use the exact v0.3.0 tag and its upgrade manifest. Apply the cumulative delta from the adopted version, retain project-specific settings and verify affected behavior. Changes to execution and testing controls require an incremental independent C04 before project adoption.

## Review scope

An independent C04 passed the seven changes and direct regressions on candidate `2aa5ebfda077f9eb2d175c442795680a67ca3d6c`. The stable release adds release metadata and the review record. The candidate was reviewed locally and went directly to stable without a public prerelease or a downstream pilot.
