# AI Software Engineering Governance Framework v0.3.2

Design from approved architectural drivers, evaluate the tradeoffs, and preserve normal product usability without sacrificing required safeguards.

## What changed

- **Architecture design (ADD).** Identify architecturally significant functions, six-part quality-attribute scenarios and constraints. Compare realistic designs, assign responsibilities and boundaries, and trace decisions to evidence.
- **Lightweight architecture tradeoff analysis (ATAM).** Evaluate risks, sensitivity and tradeoff points, distinguishing predictions from verified evidence. C02 analyses and C04 independently verifies within existing scope.
- **Minimum necessary product blocking.** Keep approved legitimate operations reachable. Choose the least restrictive effective response: allow, warn, recover/defer, confirm or block. Never bypass required security, permissions, compliance or data integrity.
- **Verification.** C03 preserves legitimate paths; C04 checks unjustified restrictions as well as necessary protection; C05 validates both actual permitted effects and required refusals under applicable delivery conditions.

No new role, formal gate, mandatory form, test quota or runtime dependency. Apply proportionately to the current change; do not redesign unchanged architecture or invent requirements.

## Upgrade

Use the exact v0.3.2 tag and its upgrade manifest. From v0.3.1, merge the changed governance rules, role briefs and applicable NFR, ADR and architecture-review template guidance. Preserve project-owned requirements, decisions, permissions, safety requirements and acceptance thresholds. Complete the scoped independent C04 before adoption; do not re-review unrelated history.

## Review scope

Independent C04 passed the governance delta and direct regressions on candidate dbbaf41765d1c98a36b9bd61da96409daa8e2fec, with zero findings and all 22 regression guards passing. The release commit adds only version metadata, the review archive, upgrade guidance, index and release documentation; reviewed rule and template bodies are unchanged. This is a governance framework release, not a product runtime acceptance result.
