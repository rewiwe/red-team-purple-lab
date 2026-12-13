# Red Team / Purple Team Lab Notes

Authorized adversary-emulation and detection-validation notes: how to plan a red-team exercise, map it to MITRE ATT&CK, check whether the blue team actually detects it, and turn every gap into a tested detection.

Built by Redeem ([@chensihao611](https://x.com/chensihao611)) as a learning and lab project. Companion to [ai-video-agent-pipeline](https://github.com/rewiwe/ai-video-agent-pipeline): same build-in-the-open approach, applied to security.

> **Authorization first.** Everything here is for systems you own or have explicit written permission to test, in an isolated lab or a strictly scoped staging environment, under signed Rules of Engagement. No payloads, no exploit code, no instructions for attacking third parties. The point of a red team is to make the defense measurably better — if nobody can tell whether you were detected, the exercise failed.

## What's inside

- `docs/roe-template.md` — Rules of Engagement template: scope, off-limits systems, emergency stop, deconfliction, evidence handling
- `docs/attack-chain-mapping.md` — planning an exercise as an ATT&CK-mapped chain with a detection checkpoint per phase
- `docs/web-pentest-checklist.md` — OWASP WSTG-aligned web testing checklist (12 categories, Pass / Fail / N/A with evidence)
- `docs/detection-engineering.md` — detection-as-code: Sigma rules in Git, CI validation, purple-team retest loop
- `templates/finding-report.md` — finding report template (severity with reasoning, evidence, fix, retest)
- `tools/coverage_tracker.py` — dependency-free CLI that turns exercise results into a detection-coverage table
- `examples/exercise-results.json` — example purple-team results to try the tracker on
- `tests/` — unit tests

## The loop

```text
Threat model → ATT&CK technique selection → RoE signed → emulate in lab
      ↑                                                        ↓
Retest ← fix/tune detection ← gap analysis ← did it alert, how fast, with what context?
```

For every technique, four questions decide pass or fail:

1. Did host/cloud telemetry record the event with full context?
2. Did the event reach the SIEM, parsed, within SLA?
3. Did a detection fire with enough context for an analyst to triage?
4. Could the analyst actually investigate and respond from the alert?

## Why Grok

With Grok for Builders access, the plan is to use the **Grok API** to draft exercise plans and finding reports from structured results, **Grok Build** to maintain the coverage tracker and detection rules as code, and share sanitized lab write-ups on **X**. Security tooling is exactly where a fast, honest feedback loop with the model team matters.

## References

See `docs/references.md`. Methodology synthesized from MITRE ATT&CK adversary-emulation guidance, OWASP WSTG, and public purple-team / detection-engineering write-ups; text is our own.
