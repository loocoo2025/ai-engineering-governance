# AI Software Engineering Governance Framework v0.2.3

This patch clarifies how projects approve interface restrictions, decide when evidence is needed, and preserve confirmed decisions in long-running conversations.

- **Interface design and acceptance.** Explain the actual risk and impact before proposing a safety restriction that reduces functionality or changes when it takes effect. The owner decides whether to proceed or change scope. Verify the approved observable result when acceptance requires a feature to take effect. A draft, receipt, queue entry, or unapplied write establishes only its own stage.
- **Missing information.** State exactly which design, implementation, or verification step depends on the missing item. Continue unaffected work within existing authority. Collect real-environment records when required for the corresponding integration or acceptance work, and report unverified results accurately.
- **Long-running C00 conversations.** Record confirmed changes in the authoritative files during the current turn. Correct stale references after checking their source, retain superseded decisions, and escalate unresolved conflicts. After compaction, recover only the authoritative information needed to continue.

## Upgrade

Use the exact v0.2.3 tag and its upgrade manifest. Compare the cumulative delta and preserve project-owned facts, approved thresholds, and custom templates. Review the applicable governance changes through an incremental independent C04. Existing safety, authorization, release, and independent review gates remain in force.

## Independent review

An incremental independent C04 covered the three changes and their direct regressions. A separate review verified the closure of its sole finding on candidate `f229efb974d5bf7d7e745583029303c48bb8edf3` and returned PASS. The release commit preserves the review records and updates release metadata.
