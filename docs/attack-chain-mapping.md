# Attack-chain mapping with detection checkpoints

Plan the exercise as a chain, not a bag of tricks. Each phase names the ATT&CK tactic, the technique being emulated **in the lab**, and the detection checkpoint that decides whether the defense saw it.

| Phase | ATT&CK tactic | Example technique to emulate | Detection checkpoint |
| --- | --- | --- | --- |
| Recon | TA0043 Reconnaissance | T1595 Active Scanning (lab range only) | Network IDS / firewall logs show scan pattern; alert within SLA |
| Initial access | TA0001 Initial Access | T1566 Phishing (test mailbox, safe link) | Mail gateway verdict + user-report workflow triggered |
| Execution | TA0002 Execution | T1059.001 PowerShell (benign marker command) | Script-block logging captured; Sigma rule fired with parent process |
| Persistence | TA0003 Persistence | T1053 Scheduled Task (lab host) | Task-creation event logged and alerted |
| Privilege escalation | TA0004 Privilege Escalation | T1078 Valid Accounts (test account misuse) | Impossible-travel / off-hours logon detection |
| Defense evasion | TA0005 Defense Evasion | T1070 Indicator Removal (canary log) | Log-gap detection notices missing telemetry |
| Credential access | TA0006 Credential Access | T1110 Brute Force (test account, throttled) | Failed-logon threshold alert; account lockout policy verified |
| Lateral movement | TA0008 Lateral Movement | T1021 Remote Services (lab segment) | East-west traffic baseline deviation alert |
| Collection / exfiltration | TA0009 / TA0010 | T1048 Exfiltration Over Alternative Protocol (canary data, lab DNS) | DNS analytics flag volume/entropy anomaly |

## Rules for a useful chain

- **Benign markers, real telemetry.** Emulate the observable behavior with harmless payloads (canary files, marker strings, test accounts). The detection does not care whether the payload was real; the logs look the same.
- **Timestamp everything (UTC).** Source host, account, exact start time per step — time-to-detect is a headline metric.
- **One variable at a time.** If three techniques fire at once and one alert appears, nobody learns which detection worked.
- **Choke points first.** Techniques that many attack paths depend on (valid accounts, remote services, scripting interpreters) give the most coverage per detection built.
- **Score honestly.** Detected / partially detected / missed, with evidence links. A missed detection that becomes a tested rule is a win, not an embarrassment.
