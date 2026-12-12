---
name: redteam-tools-reference
description: Reference index of 150+ offensive security tools and techniques from the A-poc/RedTeam-Tools catalog, organized by attack phase (PTES / MITRE ATT&CK). Use to quickly recall which external tool fits a given red-team / pentest step — recon, weaponization, delivery, initial access, privilege escalation, defense evasion, credential access, lateral movement, C2, exfiltration. Authorized testing / educational use only.
---

# RedTeam-Tools — reference index

Source: https://github.com/A-poc/RedTeam-Tools (curated list of 150+ tools & techniques for red team / penetration testing). This skill is a **pointer and quick-recall index**, not the tools themselves — each tool lives in its own external repo and must be installed and run only against authorized, in-scope targets.

## How to use
When a red-team / pentest step needs a tool, map the step to a phase below and recall the canonical tool. Fetch the full entry (install + usage) from the repo README when needed.

## Phases & go-to tools

- **Reconnaissance (OSINT, asset discovery)**: spiderfoot, reconftw, AORT, subzy (subdomain takeover), crt.sh → httprobe → EyeWitness, shodan.io, dnsrecon, smtp-user-enum, spoofcheck (SPF/DMARC), GitHarvester / Gitrob / truffleHog (leaked secrets), gowitness / EyeWitness (screenshots), nuclei (templated scanning), gobuster / feroxbuster (content discovery), enum4linux (SMB), CloudBrute / AWSBucketDump (cloud buckets).
- **Weaponization / payloads**: msfvenom, Shellter, Freeze (EDR-evasive loaders), Chimera (AV bypass PS), OffensiveVBA / WordSteal (macro docs), remoteInjector.
- **Delivery / phishing**: evilqr (QR phishing), CredMaster & TREVORspray (password spray), CUPP (wordlists), Gophish-style flows, HTML smuggling, Google-translate proxy for phishing.
- **Initial access / exploitation**: nuclei, Metasploit, service-specific exploits; LOLBAS / living-off-the-land one-liners (PS DownloadString, live port scanner).
- **Privilege escalation**: PowerUp / unquoted service paths, Windows & Linux privesc checks, AppLocker rule enumeration.
- **Defense evasion**: cripple/disable Defender (signature deletion, PsSuspend), hide local admin, AMSI/ETW bypass patterns, VM-detection checks, mimikatz protection bypass.
- **Credential access**: mimikatz, Responder (SMB/NTLM), CredMaster, TREVORspray.
- **Lateral movement**: PsExec and local alternatives, enable multiple RDP sessions, SMB firewall checks.
- **Command & Control (C2)**: common frameworks referenced in the catalog (Sliver, Mythic, Havoc, Cobalt Strike-style) — pick per engagement rules of engagement.
- **Exfiltration / impact**: data staging + covert channels per the catalog.

## Rules
- Only on explicitly authorized, in-scope systems (bug bounty program, signed pentest engagement, lab/CTF, own infrastructure).
- Prefer the least-intrusive tool that proves the finding; document everything for the report.
- Pair with `claude-red` (methodology SKILL.md per attack surface) and `claude-bughunter` (bug-bounty hunt playbooks).
