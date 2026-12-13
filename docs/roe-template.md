# Rules of Engagement (template)

No exercise starts without this signed. Fill every field; "TBD" means not authorized yet.

## 1. Authorization
- Authorizing executive / system owner:
- Written authorization reference (letter/ticket ID):
- Legal review completed: yes / no

## 2. Scope
- In-scope systems (exact hostnames, IP ranges, accounts, environments):
- Out of scope (third-party services, production safety systems, personal devices):
- Test type: black box / gray box (accounts per role) / white box
- Social engineering / physical access: allowed or explicitly excluded

## 3. Objectives
- Measurable objectives (e.g. "reach the lab file server's canary file", "test detection of T1059.001"):
- Crown-jewel assets represented by canaries — never real sensitive data:

## 4. Safety controls
- Test window (start/end, timezone):
- Emergency stop: code word + 24/7 contact + who can call it:
- Deconfliction channel (how defenders distinguish exercise from real attack):
- Rollback plan: test accounts/artifacts to remove, and who verifies removal:
- Rate limits / load limits to avoid denial of service:

## 5. Evidence handling
- What may be accessed, copied, screenshotted:
- Where evidence is stored, encryption, retention, deletion date:
- Personal data: minimize, never exfiltrate real personal data to prove a point:

## 6. Reporting
- Deliverable: executive summary + technical findings + ATT&CK coverage map
- Severity method (e.g. CVSS with contextual adjustment, reasoning required):
- Debrief date, retest scope and timeline:
