---
name: osint-threat-model
description: >
  Rețeta lui Ciprian pentru temele de cyber security: (1) raport OSINT 100% pasiv pe un domeniu
  (subdomenii, IP/ASN, DNS, mail, porturi istorice, documente) livrat ca document Word, și
  (2) threat model pe șablonul „pe o pagină" (6 secțiuni: țintă&scope, crown jewels, atacatori,
  DFD+STRIDE, arbore de atac, top 3 riscuri→plan de test) livrat ca Word + diagramă DFD + fișier
  OTM pentru import în IriusRisk. Folosește când Ciprian cere OSINT pasiv, recunoaștere pe un
  domeniu, threat model, schemă IriusRisk, sau o temă de securitate de acest tip. Totul pe
  calculatorul lui, fără interacțiune activă cu ținta.
---

# OSINT pasiv + Threat model (teme cyber security)

Documentația proiectului: `/Volumes/Slim/Cyber Security/` (și Obsidian `Proiecte/Cyber Security.md`).
Salvează fiecare temă în `teme/<data>_<nume>/`, loghează în `memorie/jurnal.md`, copiază chatul în `chat/`.

## REGULI (obligatorii)
- **Doar pasiv** dacă nu se autorizează explicit test activ. Fără nmap/scanări/brute-force/crawling/login
  pe ținta reală. Permis: surse publice/terțe.
- Porturile/CVE din Shodan InternetDB = **date istorice terțe**, marcate „de confirmat".
- Fiecare dată: **sursă + dată + nivel de încredere** (confirmat/probabil/neverificat).
- Minimizare date personale (GDPR): doar adrese cu rol/publicate.
- Livrabil final = **Word (.docx)** generat cu `python-docx` dintr-un venv.

## Setup
```bash
python3 -m venv .venv && .venv/bin/pip install python-docx pyyaml
mkdir -p tema1-osint/{raw,evidente,output} tema2-threat-model/{diagrame,output}
```

## PARTEA 1 — OSINT pasiv (vezi scripts/recon_pasiv.sh)
Faze și unelte (toate pasive):
1. **Înregistrare:** `whois <domeniu>`, RDAP (`curl https://rdap.org/domain/<d>`). Atenție: `.eu` ascunde
   registrantul (GDPR), dar câmpul SOA RNAME din DNS poate expune un contact.
2. **DNS prin rezolver public:** `dig +noall +answer @1.1.1.1 <d> A/AAAA/MX/NS/TXT/SOA/CAA`, plus
   `_dmarc.<d> TXT`, selectoare DKIM (default/google/selector1/selector2), `DNSKEY` (DNSSEC).
   Lipsa DMARC/CAA/DNSSEC = constatări.
3. **Subdomenii (pasiv):** crt.sh (`?q=%25.<d>&output=json`), HackerTarget hostsearch, RapidDNS. Consolidează
   și rezolvă fiecare cu `dig @1.1.1.1`.
4. **IP/ASN:** `curl https://ipinfo.io/<ip>/json` (org, ASN, geo), reverse DNS `dig -x <ip>`.
5. **Porturi/servicii ISTORICE:** `curl https://internetdb.shodan.io/<ip>` (porturi, CPE, CVE pe versiune).
6. **Documente:** Wayback CDX `http://web.archive.org/cdx/search/cdx?url=*.<d>/*&filter=original:.*\.(pdf|docx?|xlsx?|pptx?)`.

Apoi generează raportul Word (vezi `scripts/gen_raport_osint.py` ca șablon): copertă + declarație de metodă pasivă,
sumar executiv, WHOIS/RDAP, DNS&email, tabele subdomenii/IP/porturi, documente, email, sinteză riscuri, metodologie.

## PARTEA 2 — Threat model pe 6 secțiuni (vezi scripts/gen_threatmodel.py)
Șablonul „pe o pagină" (din slide-ul temei):
1. **Țintă & scope** — ce sistem, ce lași deliberat afară.
2. **Crown jewels** — 3 active + de ce + elementul CIA principal.
3. **Atacatori** — 3 agenți: motivație · capabilitate · ce ar ținti.
4. **DFD** — entități, procese, depozite, fluxuri numerotate, granițe de încredere; STRIDE pe fluxurile
   care traversează granițe (S/T/R/I/D/E).
5. **Arbore de atac** — scenariul cel mai grav, SAU/ȘI, drumul cel mai ieftin marcat [★].
6. **Top 3 riscuri → plan de test** — probabilitate × impact · ipoteza de verificat · faza PTES · în scope sau cere extindere.

### Diagrama DFD
Scrie un SVG cu zone de încredere (benzi colorate cu trustRating), componente, fluxuri numerotate,
crown jewels evidențiate. Convertește în PNG pe macOS fără cairo:
```bash
qlmanage -t -s 1860 -o <dir> <diagrama>.svg   # produce <diagrama>.svg.png
```
(cairosvg NU merge fără libcairo pe acest Mac).

### Export OTM pentru IriusRisk
Scrie `*.otm.yaml` (OTM 0.2.0): `project`, `trustZones` (cu `risk.trustRating`), `components`
(cu `parent.trustZone`), `dataflows` (source/destination), opțional `threats`+`mitigations`.
Import: IriusRisk → proiect nou → Import → Open Threat Model (OTM).

## La final (persistență)
- Copiază livrabilele în `/Volumes/Slim/Cyber Security/teme/<data>_<nume>/`.
- Actualizează `MEMORIE.md` (Slim) și oglinda `Proiecte/Cyber Security.md` (Obsidian) — identice.
- Adaugă intrare în `memorie/jurnal.md`.
- Oglindește orice skill nou și în `/Volumes/Slim/Cyber Security/skills/` + `Proiecte/Skills/`.
