#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genereaza raportul OSINT pasiv pentru cmu-edu.eu in format Word (.docx)."""
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import datetime

NAVY = RGBColor(0x0F, 0x2E, 0x4E)
ACCENT = RGBColor(0x1A, 0x6E, 0x8E)
GREY = RGBColor(0x55, 0x55, 0x55)
RED = RGBColor(0xB0, 0x2A, 0x2A)
AZI = datetime.date.today().isoformat()

doc = Document()
st = doc.styles['Normal']
st.font.name = 'Calibri'; st.font.size = Pt(10.5)

def shade(cell, hexc):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement('w:shd'); sh.set(qn('w:val'),'clear'); sh.set(qn('w:fill'),hexc)
    tcPr.append(sh)

def h(text, level=1, color=NAVY):
    p = doc.add_heading(level=level)
    r = p.add_run(text); r.font.color.rgb = color
    return p

def para(text, size=10.5, color=None, bold=False, italic=False, space=4):
    p = doc.add_paragraph(); r = p.add_run(text)
    r.font.size = Pt(size); r.bold = bold; r.italic = italic
    if color: r.font.color.rgb = color
    p.paragraph_format.space_after = Pt(space)
    return p

def bullet(text, color=None, bold=False):
    p = doc.add_paragraph(style='List Bullet'); r = p.add_run(text)
    if color: r.font.color.rgb = color
    r.bold = bold
    return p

def table(headers, rows, widths=None, header_fill='0F2E4E'):
    t = doc.add_table(rows=1, cols=len(headers)); t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0].cells
    for i,htxt in enumerate(headers):
        hdr[i].text = ''
        run = hdr[i].paragraphs[0].add_run(htxt)
        run.bold = True; run.font.color.rgb = RGBColor(0xFF,0xFF,0xFF); run.font.size = Pt(9.5)
        shade(hdr[i], header_fill)
    for row in rows:
        cells = t.add_row().cells
        for i,val in enumerate(row):
            cells[i].text = ''
            run = cells[i].paragraphs[0].add_run(str(val))
            run.font.size = Pt(9)
    if widths:
        for i,w in enumerate(widths):
            for row in t.rows:
                row.cells[i].width = Inches(w)
    return t

# ============ COPERTA ============
title = doc.add_paragraph(); title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title.add_run('RAPORT OSINT — RECUNOAȘTERE PASIVĂ'); r.bold = True
r.font.size = Pt(22); r.font.color.rgb = NAVY
sub = doc.add_paragraph(); sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub.add_run('Țintă: domeniul cmu-edu.eu'); r.font.size = Pt(15); r.font.color.rgb = ACCENT
sub2 = doc.add_paragraph(); sub2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub2.add_run('Universitatea Maritimă din Constanța (UMC)'); r.italic = True; r.font.size = Pt(12); r.font.color.rgb = GREY
doc.add_paragraph()
meta = doc.add_paragraph(); meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
meta.add_run(f'Data întocmirii: {AZI}\nTip evaluare: OSINT 100% pasiv (fără atingerea infrastructurii țintei)\nMetodologie: PTES — Intelligence Gathering (pasiv) · OSINT Framework').font.size = Pt(10.5)

# Caseta avertisment pasiv
tbox = doc.add_table(rows=1, cols=1); tbox.style='Table Grid'
c = tbox.rows[0].cells[0]; shade(c,'E8F1F5'); c.text=''
pp = c.paragraphs[0]
rr = pp.add_run('DECLARAȚIE DE METODĂ — doar recunoaștere pasivă\n'); rr.bold=True; rr.font.color.rgb=ACCENT; rr.font.size=Pt(10.5)
rr = pp.add_run('Toate datele provin din surse publice și terțe (WHOIS/RDAP, rezolvere DNS publice 1.1.1.1, '
    'Certificate Transparency, Shodan InternetDB, Wayback Machine, ipinfo.io). Nu s-au trimis pachete '
    'direct către serverele țintei: fără scanări de porturi, fără brute-force, fără crawling, fără login. '
    'Porturile și serviciile „deschise” sunt date ISTORICE indexate de terți, nu rezultatul unei scanări active.')
rr.font.size=Pt(9.5)
doc.add_page_break()

# ============ 1. SUMAR EXECUTIV ============
h('1. Sumar executiv', 1)
para('cmu-edu.eu este domeniul instituțional al Universității Maritime din Constanța (UMC). Infrastructura web '
     'este găzduită preponderent în blocul 212.93.145.0/24 (AS8708 DIGI ROMANIA S.A., Constanța), cu câteva '
     'servicii în blocul 193.231.75.x. Poșta electronică este externalizată la Microsoft 365 (Exchange Online). '
     'Prin surse exclusiv pasive au fost identificate numeroase subdomenii, o suprafață de servicii expuse istoric '
     'și peste 200 de documente publice indexate (anunțuri de achiziții).', space=6)
para('Principalele constatări de securitate (din date pasive):', bold=True)
bullet('Lipsește înregistrarea DMARC — domeniul este expus la spoofing de e-mail, deși SPF este configurat strict (-all).', RED)
bullet('Lipsește înregistrarea CAA — orice CA poate emite certificate pentru domeniu.', RED)
bullet('Zona DNS nu are DNSSEC activ (fără DNSKEY) — răspunsuri DNS neautentificate.', RED)
bullet('Software învechit indexat pe gazdele api/ums (CentOS, Apache 2.4.6, OpenSSL 1.0.2k — ieșite din suport).', RED)
bullet('Servicii sensibile expuse istoric: PostgreSQL (5432) și port rpcbind (111) vizibile din Internet pe gazde publice.', RED)
bullet('Adresă de contact tehnic și arhitectura de e-mail (M365) deductibile public; >200 documente de achiziții indexate.', GREY)

# ============ 2. DOMENIU & INREGISTRARE ============
h('2. Domeniu și înregistrare (WHOIS / RDAP)', 1)
table(['Atribut','Valoare','Sursă · Încredere'], [
 ['Domeniu','cmu-edu.eu','IANA/EURid · confirmat'],
 ['Registru (TLD .eu)','EURid vzw, Diegem, Belgia','whois · confirmat'],
 ['Data creării','2005-04-28','whois · confirmat'],
 ['Ultima modificare','2025-12-22','whois · confirmat'],
 ['Status','ACTIVE','whois · confirmat'],
 ['Registrant','Redactat (GDPR / politică EURid)','whois · confirmat'],
 ['Nameservere','ns1.globaldns.ro, ns2.globaldns.ro','DNS NS · confirmat'],
 ['Contact zonă (SOA)','gabriel.raicu@cmu-edu.eu','DNS SOA · confirmat'],
], widths=[1.6,3.2,1.9])
para('Observație: datele registrantului sunt ascunse de EURid conform GDPR. Totuși, câmpul RNAME din înregistrarea '
     'SOA a zonei expune o adresă de contact administrativ (gabriel.raicu@cmu-edu.eu). Nameserverele sunt la un '
     'furnizor românesc (globaldns.ro).', italic=True, size=9.5, space=8)

# ============ 3. DNS & EMAIL ============
h('3. Infrastructură DNS și e-mail', 1)
table(['Tip','Valoare','Interpretare'], [
 ['A','212.93.145.10','Web principal (DIGI RO, Constanța)'],
 ['MX','0 cmuedu-eu0i.mail.protection.outlook.com','Poștă pe Microsoft 365 / Exchange Online'],
 ['NS','ns1/ns2.globaldns.ro','DNS la furnizor RO'],
 ['TXT (SPF)','v=spf1 include:spf.protection.outlook.com -all','SPF strict (hard-fail) → M365'],
 ['DKIM','selector „google” prezent','Istoric/parallel Google Workspace'],
 ['DMARC','ABSENT','Fără politică anti-spoofing'],
 ['CAA','ABSENT','Orice CA poate emite certificate'],
 ['DNSSEC','Fără DNSKEY','Zonă nesemnată'],
], widths=[1.1,3.6,2.0])
para('Concluzie e-mail: deși SPF este configurat corect cu „-all”, absența DMARC face ca mesajele falsificate să nu '
     'fie respinse de o politică explicită a domeniului — vector clasic de phishing în numele UMC.', size=9.5, italic=True, space=8)

# ============ 4. SUBDOMENII ============
h('4. Subdomenii identificate (pasiv)', 1)
para('Surse: Certificate Transparency (crt.sh), HackerTarget, RapidDNS, Wayback Machine. Rezolvare prin 1.1.1.1.', size=9.5, color=GREY)
subs = [
 ['www / cmu-edu.eu','212.93.145.10','Site principal UMC'],
 ['campus','212.93.145.11','Platformă eCampus (e-learning)'],
 ['ums','212.93.145.70','University Management System'],
 ['api','212.93.145.50','API intern/servicii'],
 ['cmulibrary','212.93.145.24','Bibliotecă digitală'],
 ['live','212.93.145.40','Streaming / mesagerie (XMPP)'],
 ['edumec','212.93.145.31','Platformă educațională'],
 ['annals','212.93.145.52','Analele universității (publicații)'],
 ['viitorsigur','212.93.145.39','Proiect „Viitor Sigur”'],
 ['mail','212.93.145.60','Servicii mesagerie/comunicații'],
 ['admitere','193.231.75.40','Portal admitere'],
 ['admiteretest','193.231.75.43','Admitere — mediu de test'],
 ['www2, next, forum, practica,\nstcw-training, icmb, docman,\ndivsea, howtoresearch','(neresolvat momentan)','Apărute în surse istorice'],
]
table(['Subdomeniu','IP (A)','Rol probabil'], subs, widths=[2.4,1.7,2.6])

# ============ 5. IP & HOSTING ============
h('5. Adrese IP, ASN și găzduire', 1)
table(['IP','rDNS / gazdă','ASN / Organizație','Locație'], [
 ['212.93.145.0/24','*.cmu-edu.eu','AS8708 DIGI ROMANIA S.A.','Constanța, RO'],
 ['193.231.75.40/43','admitere*','AS8708 DIGI ROMANIA S.A.','Constanța, RO'],
], widths=[1.5,1.6,2.4,1.1])
para('Întreaga suprafață publică este concentrată la un singur operator (DIGI Romania), majoritar în subrețeaua '
     '212.93.145.0/24 — ceea ce sugerează găzduire proprie/colocare, nu cloud public.', size=9.5, italic=True, space=8)

# ============ 6. PORTURI & SERVICII ISTORICE ============
h('6. Porturi și servicii expuse (istoric, pasiv — Shodan InternetDB)', 1)
para('Datele de mai jos sunt OBSERVAȚII ISTORICE indexate de Shodan, NU rezultatul unei scanări active. '
     'Serviciile și versiunile pot fi schimbate între timp. Nivel de încredere: probabil/neverificat.',
     size=9.5, color=GREY, italic=True)
table(['IP (subdomeniu)','Porturi istorice','Tehnologii indexate'], [
 ['212.93.145.10 (www)','22, 80, 443','Debian · Apache · OpenSSH 8.4p1'],
 ['212.93.145.11 (campus)','22, 80, 111','Debian · Apache · OpenSSH 8.4p1 · rpcbind(111)'],
 ['212.93.145.24 (cmulibrary)','22, 25, 80, 443, 5432, 6001, 8080, 8081','Ubuntu · Tomcat · PostgreSQL(5432) · Postfix · Oracle JRE'],
 ['212.93.145.40 (live)','22, 80, 443, 3478, 5222, 5269, 9090','nginx · XMPP/Openfire · STUN · OpenSSH 9.2p1'],
 ['212.93.145.50 (api)','22, 80, 443','CentOS · Apache 2.4.6 · OpenSSL 1.0.2k · OpenSSH 7.4'],
 ['212.93.145.60 (mail)','22, 443, 3478, 8008, 8083, 9001, 9002','Debian · nginx · OpenSSH 10.0p2 · STUN'],
 ['212.93.145.70 (ums)','80, 443','CentOS · Apache 2.4.6 · OpenSSL 1.0.2k'],
 ['193.231.75.40 (admitere)','22, 80','Apache · OpenSSH 9.9'],
 ['193.231.75.43 (admiteretest)','80','Apache'],
], widths=[2.0,2.0,2.6])
para('Observații relevante (din amprenta de versiuni — a se verifica, nu confirmate activ):', bold=True, size=10)
bullet('api (.50) și ums (.70): stivă CentOS cu Apache 2.4.6 și OpenSSL 1.0.2k — componente ieșite din suport; '
       'Shodan asociază un volum mare de CVE-uri potențiale pe baza versiunilor banner.', RED)
bullet('cmulibrary (.24): PostgreSQL pe 5432 vizibil din Internet — baza de date nu ar trebui expusă public.', RED)
bullet('campus (.11): port 111 (rpcbind) expus — serviciu de infrastructură care nu ar trebui să fie accesibil extern.', RED)
bullet('live (.40): stack de mesagerie XMPP (Openfire 9090/5222/5269) + nginx — CVE-2023-44487 (HTTP/2 Rapid Reset) asociat.', GREY)

# ============ 7. DOCUMENTE ============
h('7. Documente și fișiere publice indexate', 1)
para('Sursă: Wayback Machine (CDX API) — index pasiv al fișierelor expuse pe site, fără descărcare de pe server.', size=9.5, color=GREY)
table(['Tip fișier','Număr (unic indexat)'], [
 ['PDF','141'],['DOC','54'],['DOCX','5'],['Total (eșantion)','200'],
], widths=[2.0,2.0])
para('Directoare expuse recurent: /achiziti/, /achizitii/, /uploads/. Conținutul predominant: anunțuri de achiziții '
     'publice (echipamente, simulatoare navale — ECDIS, Full Mission Ship Simulator, DP clasa 2 —, lucrări la Baza '
     'Nautică a UMC, servicii de audit). Exemple de fișiere indexate:', size=9.5, space=4)
for ex in [
 'cmu-edu.eu/achiziti/05.09.2014 - Complex de simulare ECDIS.pdf',
 'cmu-edu.eu/achiziti/09.05.2011 - Simulator Full Mission Ship Simulator cu funcționalitate DP Clasa 2.doc',
 'cmu-edu.eu/achiziti/04.08.2014 - Servicii de audit financiar - Anunt S.E.A.P. nr. 5826.pdf',
 'cmu-edu.eu/achiziti/10.07.2013 - Supraetajare Pavilion A - Baza Nautica a UMC.pdf',
]:
    bullet(ex, GREY)
para('Risc: astfel de documente conțin frecvent metadate (autor, versiune software, căi interne) și dezvăluie '
     'furnizori, bugete și structura internă — utile unui atacator pentru pretexting/phishing țintit.',
     size=9.5, italic=True, space=8)

# ============ 8. E-MAIL & PERSOANE ============
h('8. Adrese de e-mail și arhitectură de comunicație', 1)
bullet('gabriel.raicu@cmu-edu.eu — contact administrativ al zonei DNS (câmp SOA RNAME). Sursă: DNS · confirmat.')
bullet('Model de adresă deductibil: prenume.nume@cmu-edu.eu (din exemplul SOA).')
bullet('Poșta instituțională rulează pe Microsoft 365 (Exchange Online) — țintă probabilă pentru phishing de credențiale M365.')
para('Notă etică: raportul listează doar adrese cu rol/publicate în surse tehnice. Nu s-au colectat date personale '
     'sensibile (telefoane, adrese private) și nu s-au agregat profiluri de persoane.', size=9.5, italic=True)

# ============ 9. SINTEZA RISCURI ============
h('9. Sinteza constatărilor și recomandări', 1)
table(['#','Constatare','Impact','Recomandare','Încredere'], [
 ['1','Fără DMARC','Spoofing / phishing în numele UMC','Publicare DMARC (p=quarantine→reject) + DKIM','Confirmat'],
 ['2','Fără CAA','Emitere necontrolată de certificate','Adăugare înregistrare CAA','Confirmat'],
 ['3','Fără DNSSEC','Răspunsuri DNS nesemnate','Activare DNSSEC pe zonă','Confirmat'],
 ['4','Software EOL (api/ums)','Vulnerabilități cunoscute','Upgrade OS/Apache/OpenSSL','Probabil'],
 ['5','PostgreSQL 5432 expus','Acces la baza de date','Firewall / legare pe loopback / VPN','Probabil'],
 ['6','rpcbind 111 expus','Recon / amplificare','Blocare la firewall','Probabil'],
 ['7','Documente + metadate','Pretexting / scurgere info','Curățare metadate, revizuire index','Confirmat'],
], widths=[0.3,1.7,1.5,2.0,0.9])

# ============ 10. METODOLOGIE ============
h('10. Metodologie și unelte (toate pasive)', 1)
table(['Fază','Unealtă / Sursă','Ce a oferit'], [
 ['Înregistrare','whois, RDAP (rdap.org), IANA','Registru, date, nameservere, contact'],
 ['DNS','dig @1.1.1.1 (rezolver public)','A/MX/NS/TXT/SOA/CAA/DMARC/DNSKEY'],
 ['Subdomenii','crt.sh, HackerTarget, RapidDNS','Certificate Transparency + dataset-uri DNS'],
 ['IP / ASN','ipinfo.io','Organizație, ASN, geolocație'],
 ['Porturi (istoric)','Shodan InternetDB','Porturi, CPE, CVE asociate (banner)'],
 ['Documente','Wayback Machine (CDX)','Fișiere publice indexate'],
], widths=[1.3,2.3,2.6])
para('Toate răspunsurile brute sunt păstrate în folderul tema1-osint/raw/ (whois.txt, dns.txt, crtsh.json, '
     'rezolvare.txt, porturi_istorice.txt, wayback_docs_unique.txt etc.) ca evidențe reproductibile.',
     size=9.5, color=GREY, italic=True)

# Footer disclaimer
doc.add_paragraph()
foot = doc.add_paragraph(); foot.alignment=WD_ALIGN_PARAGRAPH.CENTER
r = foot.add_run('Document întocmit în scop educațional (temă academică). Recunoaștere strict pasivă, '
    'fără interacțiune directă cu sistemele țintei.'); r.italic=True; r.font.size=Pt(8.5); r.font.color.rgb=GREY

import os
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'output', 'Raport_OSINT_cmu-edu.eu.docx')
doc.save(out)
print('Salvat:', out)
