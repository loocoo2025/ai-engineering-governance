# AI Software Engineering Governance Framework v0.3.1

An agent can recommend a safeguard. Turning that recommendation into a requirement that prevents users from completing an approved task needs a documented basis.

## What changed

- **Requirements and design.** Trace new restrictions to an approved decision or an applicable mandatory requirement. Separate verified technical limits from recommendations and assumptions. If a proposed restriction changes approved behavior or acceptance criteria, explain the impact and options to the project owner before implementation.
- **Implementation.** Do not silently disable a feature, delay activation, or require a capability known to be absent from the target environment. If a mandatory requirement conflicts with that environment, retain the protection and pause only the affected work.
- **Independent review.** Flag unapproved restrictions that prevent agreed use. A reviewer's preferred solution alone cannot block acceptance.
- **Verification.** Check that permitted operations work and required denials still hold under the intended deployment conditions. A temporary test setup only provides evidence for the conditions it covers.

This patch adds no new role, gate, form, or runtime dependency.

## Upgrade

Use the exact v0.3.1 tag and its upgrade manifest. From v0.3.0, merge the six updated rules and the matching version metadata. Keep project-specific decisions, safety requirements, permissions and acceptance thresholds. Review only the affected governance changes and direct regressions in an independent C04 before adoption.

## Review scope

Independent C04 review passed for the six changed rules and direct regressions on candidate `937c63a329ee065a714f6ab064cbd7181bc1bd67`. The release commit adds version metadata, upgrade guidance, the review record and release documentation. The six reviewed files are unchanged.
