# AI Software Engineering Governance Framework v0.4.0

Projects can now run optional local APLS checks against approved decisions. Compatible APLS releases and new verification adapters can be adopted independently of the governance framework.

## What changed

- **Local verification.** The v1 caller checks the approved request, project identity, tool lock, compiler and inputs before accepting a report.
- **Separate rule and implementation results.** A rule match alone cannot establish that an implementation behaves correctly. Implementation checks require a single compatible adapter and evidence for each check.
- **Consistent outcomes.** The caller distinguishes conformance (0), violation (1), insufficient evidence (2) and pending confirmation (3). Contradictory evidence for a rule violation returns 2.

## Using this release

Document-based work remains the default. Projects that choose APLS can follow [the integration guide, section 7.1](https://github.com/loocoo2025/ai-engineering-governance/blob/v0.4.0/00_project/governance/integrations/apls/APLS_DESIGN_ALLOCATION_POLICY.md) and supply an approved local toolchain. The optional reference snapshot is unchanged. The external verification toolkit and project-specific adapters are not included in this release.

Upgrade from an exact source revision using the v0.4.0 tag and upgrade manifest. Preserve project customizations and review only the applicable delta and direct regressions. Existing review and approval requirements remain in effect.

## Verification

Independent C04 reviewed the APLS integration and adapter changes at 60e9c7cc392db29a6468ac090c6aa1463747b491. A focused independent re-review at 77087b143ac96908ec350d977eb6e44d45ea458e closed the single S2 finding. Seven caller tests and 22 regression guards passed. The final commit contains only the review records and release metadata, documentation and index.

The source archive, optional PLC and MCU engineering profiles, and SHA256SUMS are attached.
