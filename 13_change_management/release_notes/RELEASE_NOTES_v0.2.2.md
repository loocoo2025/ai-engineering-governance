# AI Software Engineering Governance Framework v0.2.2

This patch fixes an empty-input pass in the requirements traceability validator and clarifies when a governance upgrade needs formal independent review. It also updates the optional PLC and MCU engineering profiles.

## Fixes

- The traceability validator fails if it recognizes no SYS, NFR, or IF requirement IDs, and tells the caller to check the inputs and Markdown format. Coverage and edge checks still apply to recognized requirements.
- The upgrade protocol checks mandatory C04 triggers in the project's current assurance policy first. The target manifest, project profile, and owner can require additional reviews. Upgrades that trigger a mandatory formal review need a passing result before adoption.

## Optional industrial profiles

- Both profiles require criteria for confirming a critical state, conditions that invalidate its evidence, and the actions permitted when evidence is insufficient. They distinguish an unknown state from a confirmed negative. Projects that already use APLS express the applicable behavior in their specifications.
- The PLC profile adds checks for target CPU instruction semantics, actual PLC/HMI versions and write results, recovery from a stopped state, shared output arbitration, and the signal injection and observation points of bench evidence. Apply checks to the affected behavior and risks.

## Upgrade

Use the exact v0.2.2 tag and its upgrade manifest. Adoption requires an incremental formal C04 covering the cumulative governance changes and directly affected rules. Preserve project facts and local profile customizations. The profiles remain opt-in and APLS keeps its existing activation rules.

The traceability check is a mechanical consistency check. Semantic correctness and hardware behavior still require the relevant engineering evidence.
