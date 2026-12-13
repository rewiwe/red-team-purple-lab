# Detection engineering (detection-as-code)

A detection rule that lives only in a SIEM web UI — no version history, no tests, no owner — breaks silently. Treat detections like software.

## The lifecycle

```text
Threat / security objective
  → adversary behavior (ATT&CK technique)
  → detection hypothesis (what telemetry should show, how it differs from normal)
  → telemetry contract (log source, required fields, verified present in pipeline)
  → rule as code (Git, metadata, owner, runbook link)
  → CI validation (schema, compile to SIEM query, test vs sample events)
  → purple-team exercise (emulate, measure time-to-detect, check alert context)
  → tune / fix / retest
```

## Rule metadata (required)

Every rule carries: owner, ATT&CK technique IDs, required log source and fields, expected false positives, triage runbook link, and the date it was last validated by an exercise. ATT&CK mapping organizes detections; it does not prove they work — only a retest does.

## Example Sigma rule (defensive)

Detects encoded PowerShell execution, a common execution technique (T1059.001). Benign admin automation is the expected false positive; exclusions must be explicit and reviewed in Git, never broadened quietly.

```yaml
title: PowerShell Encoded Command Execution
status: experimental
logsource:
    product: windows
    service: powershell
detection:
    selection:
        EventID: 4104
        ScriptBlockText|contains:
            - '-encodedcommand'
            - 'FromBase64String'
    condition: selection
falsepositives:
    - Legitimate admin automation scripts (allow-list by signer/path, reviewed)
level: medium
tags:
    - attack.execution
    - attack.t1059.001
```

## Measuring quality (beyond rule count)

- **Coverage:** % of in-scope ATT&CK techniques with a validated detection
- **Time to detect:** emulation start (UTC) → alert, per technique
- **Alert context:** could an analyst triage from the alert alone (host, user, parent process, asset criticality)?
- **False-positive rate** after tuning, and **rule survival**: does it still fire on realistic variations at retest?
