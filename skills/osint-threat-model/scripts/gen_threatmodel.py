#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genereaza documentul Word al threat model-ului UMC & eCampus (sablon pe 6 sectiuni)."""
import os, datetime
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__))
NAVY = RGBColor(0x0F,0x2E,0x4E); ACCENT = RGBColor(0x1A,0x6E,0x8E)
GREY = RGBColor(0x55,0x55,0x55); RED = RGBColor(0xB0,0x2A,0x2A)
GREEN = RGBColor(0x1E,0x6B,0x3A); GOLD = RGBColor(0x7A,0x5B,0x00)
AZI = datetime.date.today().isoformat()

doc = Document()
doc.styles['Normal'].font.name='Calibri'; doc.styles['Normal'].font.size=Pt(10.5)

def shade(cell,hexc):
    tcPr=cell._tc.get_or_add_tcPr(); sh=OxmlElement('w:shd')
    sh.set(qn('w:val'),'clear'); sh.set(qn('w:fill'),hexc); tcPr.append(sh)
def h(t,l=1,c=NAVY):
    p=doc.add_heading(level=l); r=p.add_run(t); r.font.color.rgb=c; return p
def para(t,size=10.5,color=None,bold=False,italic=False,space=4):
    p=doc.add_paragraph(); r=p.add_run(t); r.font.size=Pt(size)
    r.bold=bold; r.italic=italic
    if color: r.font.color.rgb=color
    p.paragraph_format.space_after=Pt(space); return p
def bullet(t,color=None,bold=False):
    p=doc.add_paragraph(style='List Bullet'); r=p.add_run(t)
    if color: r.font.color.rgb=color
    r.bold=bold; return p
def table(headers,rows,widths=None,fill='0F2E4E',fs=9):
    t=doc.add_table(rows=1,cols=len(headers)); t.style='Table Grid'
    t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for i,htx in enumerate(headers):
        c=t.rows[0].cells[i]; c.text=''
        r=c.paragraphs[0].add_run(htx); r.bold=True
        r.font.color.rgb=RGBColor(0xFF,0xFF,0xFF); r.font.size=Pt(9.5); shade(c,fill)
    for row in rows:
        cells=t.add_row().cells
        for i,v in enumerate(row):
            cells[i].text=''; r=cells[i].paragraphs[0].add_run(str(v)); r.font.size=Pt(fs)
    if widths:
        for i,w in enumerate(widths):
            for row in t.rows: row.cells[i].width=Inches(w)
    return t

# ========== COPERTA ==========
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=p.add_run('THREAT MODEL'); r.bold=True; r.font.size=Pt(26); r.font.color.rgb=NAVY
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=p.add_run('UMC & eCampus'); r.bold=True; r.font.size=Pt(18); r.font.color.rgb=ACCENT
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=p.add_run('Universitatea Maritimă din Constanța — platforma eCampus și ecosistemul digital')
r.italic=True; r.font.size=Pt(12); r.font.color.rgb=GREY
doc.add_paragraph()
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
p.add_run(f'Data: {AZI}\nȘablon: „Threat model pe o pagină” (6 secțiuni) · STRIDE · PTES\n'
          'Livrabile: acest document + diagramă DFD + fișier OTM pentru IriusRisk').font.size=Pt(10.5)
doc.add_paragraph()
para('Notă: modelul folosește ca date de intrare rezultatele recunoașterii pasive din Tema 1 (subdomenii, '
     'arhitectura de hosting și e-mail). Nu a fost efectuat niciun test activ asupra sistemelor UMC.',
     size=9.5, italic=True, color=GREY)
doc.add_page_break()

# ========== 1. TINTA & SCOPE ==========
h('1 · Ținta & scope', 1)
para('Sistem analizat:', bold=True)
bullet('eCampus (campus.cmu-edu.eu) — platforma de e-learning (cursuri, teme, note, materiale).')
bullet('UMS (ums.cmu-edu.eu) — sistemul de management universitar (studenți, înmatriculări, note oficiale).')
bullet('Serviciile de suport: reverse proxy (nginx/TLS), API (api.cmu-edu.eu), depozitul de fișiere, PostgreSQL.')
bullet('Identitate și e-mail: Microsoft 365 / Exchange Online (login OAuth, mesagerie instituțională).')
para('Scop (obiectiv de securitate):', bold=True)
para('Protejarea INTEGRITĂȚII notelor și a datelor personale ale studenților și a DISPONIBILITĂȚII platformei '
     'eCampus în perioadele critice (admitere, sesiune de examene).', space=6)
para('Lăsăm deliberat în afara scope-ului:', bold=True)
bullet('Rețeaua fizică a campusului, Wi-Fi și stațiile de lucru ale angajaților.')
bullet('Securitatea internă a Microsoft 365 (responsabilitatea furnizorului — model partajat).')
bullet('Aplicațiile terțe neintegrate (forum, bibliotecă) decât ca vecini de rețea.')
bullet('Testarea activă / exploatarea — temă pur de modelare, nu pentetest.')

# ========== 2. CROWN JEWELS ==========
h('2 · Crown jewels (active critice)', 1)
table(['Activ','De ce contează','Element CIA principal'], [
 ['Notele și catalogul electronic (PostgreSQL)',
  'Falsificarea unei note compromite actul de studii și încrederea în diplomă; impact legal și reputațional.',
  'INTEGRITATE'],
 ['Datele personale ale studenților (CNP, contact, dosar)',
  'Date cu caracter personal sub GDPR; scurgerea atrage sancțiuni și prejudiciu persoanelor.',
  'CONFIDENȚIALITATE'],
 ['Disponibilitatea eCampus în sesiune/admitere',
  'Indisponibilitatea în examene online sau la admitere blochează procese cu termene legale.',
  'DISPONIBILITATE'],
], widths=[2.1,3.3,1.3])
para('Element CIA principal pentru întregul model: INTEGRITATEA notelor — un atacator care modifică note '
     'produce cel mai mare rău ireversibil.', italic=True, size=9.5, space=6, color=GOLD)

# ========== 3. ATACATORI ==========
h('3 · Atacatori (agenți de amenințare)', 1)
table(['Agent','Motivație','Capabilitate','Ce ar ținti'], [
 ['Student fraudator (insider parțial)',
  'Mărirea propriilor note / promovare',
  'Scăzută-medie; cont legitim, cunoaște platforma',
  'eCampus/UMS: alterarea notelor, acces la catalog'],
 ['Atacator extern oportunist',
  'Date pentru revânzare, ransomware, defacement',
  'Medie; scanează automat, exploit-uri publice',
  'Servicii publice vechi (api/ums), credențiale M365'],
 ['Grup organizat / hacktivist',
  'Perturbare, notorietate, date în masă',
  'Ridicată; phishing țintit, lanț de exploit-uri',
  'Baza de date completă, disponibilitatea în sesiune'],
], widths=[1.7,1.9,1.9,2.0])

# ========== 4. DFD ==========
h('4 · Diagramă flux de date (DFD) & STRIDE', 1)
para('Entități externe, procese, depozite și fluxuri numerotate, cu granițele de încredere marcate. '
     'STRIDE se aplică fluxurilor care traversează o graniță.', size=9.5, color=GREY)
img = os.path.join(HERE,'diagrame','umc_ecampus_dfd.png')
if os.path.exists(img):
    doc.add_picture(img, width=Inches(6.4))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
para('STRIDE pe fluxurile care traversează granițe de încredere:', bold=True, space=4)
table(['Flux','Graniță traversată','Amenințare STRIDE dominantă','Control recomandat'], [
 ['1 Student→Proxy (HTTPS)','Internet→DMZ','S/T: sesiuni furate, MITM','TLS strict (HSTS), cookie-uri secure'],
 ['2 Proxy→eCampus','DMZ→App','T: request smuggling, header injection','Validare/normalizare la proxy'],
 ['3/7/8 App→PostgreSQL','App→Date','T/I: SQL injection, citire date','Interogări parametrizate, least-privilege'],
 ['4 eCampus→M365','App→Cloud','I/S: token/mail interceptat','OAuth, TLS, DKIM aliniat'],
 ['5 Student→M365 (OAuth)','Internet→Cloud','S/E: phishing credențiale','MFA + Conditional Access'],
 ['9 Admin→eCampus','Internet→App','E: preluare cont admin','MFA, acces admin pe VPN/IP allowlist'],
 ['10 Atacator→Proxy','Internet→DMZ','D/E: exploit serviciu expus','Patching, WAF, rate-limiting'],
], widths=[1.6,1.3,2.3,2.0], fs=8.5)
para('Legendă STRIDE: S=Spoofing, T=Tampering, R=Repudiation, I=Information Disclosure, D=Denial of Service, '
     'E=Elevation of Privilege.', size=8.5, italic=True, color=GREY, space=6)

# ========== 5. ARBORE DE ATAC ==========
h('5 · Arbore de atac', 1)
para('Scenariul cel mai grav (obiectivul atacatorului): „Modificarea notelor unui student în catalogul oficial”.',
     bold=True, color=RED, space=6)
para('Structură (SAU = oricare ramură reușește; ȘI = toate necesare). Drumul cel mai ieftin este marcat [★].', size=9.5)
tree = [
 ('OBIECTIV: Alterarea notelor în PostgreSQL', 0, NAVY, True),
 ('SAU 1. Prin aplicație (eCampus/UMS)', 1, ACCENT, True),
 ('[★] 1a. Furt credențiale cadru didactic prin phishing M365 (ieftin, fără MFA)', 2, RED, False),
 ('1b. SQL injection pe un flux App→DB → UPDATE direct', 2, None, False),
 ('1c. Preluare cont admin eCampus (flux 9, fără MFA)', 2, None, False),
 ('SAU 2. Direct pe nivelul de date', 1, ACCENT, True),
 ('2a. Acces la PostgreSQL 5432 expus + credențiale slabe', 2, None, False),
 ('   ȘI 2a-i. Port 5432 accesibil din exterior', 3, GREY, False),
 ('   ȘI 2a-ii. Parolă DB slabă/implicită sau scursă', 3, GREY, False),
 ('SAU 3. Prin compromiterea serverului', 1, ACCENT, True),
 ('3a. Exploit software EOL (Apache 2.4.6 / OpenSSL 1.0.2k) pe api/ums → RCE → acces DB local', 2, None, False),
]
for txt,ind,col,bold in tree:
    p=doc.add_paragraph(); p.paragraph_format.left_indent=Inches(0.3*ind)
    r=p.add_run(('└─ ' if ind>0 else '')+txt); r.font.size=Pt(10)
    if col: r.font.color.rgb=col
    r.bold=bold
para('Drumul cel mai ieftin [★]: phishing pe un cont de cadru didactic (lipsa DMARC ușurează livrarea mesajului, '
     'lipsa MFA permite folosirea credențialelor) → autentificare în eCampus → modificarea notelor. Cost redus, '
     'abilități scăzute, fără exploit tehnic.', italic=True, size=9.5, color=RED, space=8)

# ========== 6. TOP 3 RISCURI -> PLAN DE TEST ==========
h('6 · Top 3 riscuri → plan de test', 1)
para('Probabilitate × impact · ipoteza de verificat · faza PTES · în scope sau cere extindere.', size=9.5, color=GREY)
table(['#','Risc','P × I','Ipoteza de verificat','Faza PTES','Scope?'], [
 ['R1','Phishing M365 fără MFA → preluare cont → alterare note',
  'Mare × Critic','„Conturile cadrelor didactice nu au MFA obligatoriu și domeniul livrează mail falsificat (fără DMARC).”',
  'Threat Modeling → (Exploitation simulată: campanie phishing cu acord)','Cere extindere (test activ pe oameni)'],
 ['R2','SQL injection pe fluxurile App→PostgreSQL',
  'Medie × Critic','„Cel puțin un parametru din eCampus/UMS ajunge neparametrizat în interogarea SQL.”',
  'Vulnerability Analysis → Exploitation','Cere extindere (test activ pe aplicație)'],
 ['R3','Servicii/DB expuse + software EOL (api/ums, 5432)',
  'Medie × Mare','„PostgreSQL 5432 și componentele EOL sunt accesibile din Internet și exploatabile.”',
  'Intelligence Gathering (confirmat pasiv) → Vulnerability Analysis',
  'Parțial în scope (confirmarea e pasivă; exploatarea cere extindere)'],
], widths=[0.3,1.7,0.9,2.3,1.5,1.3], fs=8.5)
para('Recomandare de prioritizare: R1 primul — cost de atac minim și impact maxim; se tratează rapid prin '
     'activarea MFA + publicarea DMARC. R3 este deja confirmat pasiv și se remediază prin segmentare de rețea și patching.',
     italic=True, size=9.5, space=6)

# ========== ANEXA: Livrabile ==========
h('Anexă · Livrabile și import în IriusRisk', 1)
bullet('Diagramă DFD: tema2-threat-model/diagrame/umc_ecampus_dfd.svg (+ .png).')
bullet('Model pentru IriusRisk: tema2-threat-model/diagrame/umc_ecampus.otm.yaml (format Open Threat Model, OTM 0.2.0).')
para('Import în IriusRisk:', bold=True, space=2)
para('IriusRisk → proiect nou → Import → Open Threat Model (OTM) → încarcă umc_ecampus.otm.yaml. '
     'Fișierul conține cele 5 zone de încredere, 10 componente, 10 fluxuri și amenințările/mitigările STRIDE, '
     'astfel încât diagrama „cu obiectiv” se construiește automat.', size=9.5, space=6)
foot=doc.add_paragraph(); foot.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=foot.add_run('Document educațional (temă academică). Modelare teoretică, fără testare activă a sistemelor UMC.')
r.italic=True; r.font.size=Pt(8.5); r.font.color.rgb=GREY

out=os.path.join(HERE,'output','Threat_Model_UMC_eCampus.docx')
doc.save(out); print('Salvat:', out)
