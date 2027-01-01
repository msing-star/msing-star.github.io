import re
import html, os
E=html.escape
ACC="#1F5FAD"
BTN_DARK="display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border-radius:6px;background:#1C2430;color:#FFFFFF;font-size:14px;font-weight:600;text-decoration:none"
BTN_LIGHT="display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border-radius:6px;border:1px solid #B7C0CC;color:#1C2430;font-size:14px;font-weight:600;text-decoration:none"
TAGS={"green":"background:#E3F1E7;color:#1B5E33","gray":"background:#E8ECF2;color:#3A4658"}
ICONS={
"bolt":'<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
"gauge":'<path d="M4 18a8 8 0 1 1 16 0"/><path d="m12 18 4-5"/>',
"drop":'<path d="M12 2.7c-3.5 4.6-6 8.1-6 11.3a6 6 0 0 0 12 0c0-3.2-2.5-6.7-6-11.3z"/>',
"snow":'<path d="M12 2v20M4.9 6.5l14.2 11M4.9 17.5l14.2-11M9 3l3 3 3-3M9 21l3-3 3 3"/>',
"shield":'<path d="M12 3 4 6v6c0 4.5 3.4 8 8 9 4.6-1 8-4.5 8-9V6z"/><path d="M12 9v6M9 12h6"/>',
"clip":'<rect x="6" y="4" width="12" height="17" rx="2"/><path d="M9 4h6v3H9zM9 12h6M9 16h4"/>',
"wrench":'<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/>',
"flame":'<path d="M12 22a7 7 0 0 0 7-7c0-4-3-6.5-4-10-2 2-3 4-3 6-1.5-1-2.5-2.5-2.5-4C6.5 9.5 5 12 5 15a7 7 0 0 0 7 7z"/>',
"tripod":'<path d="M9 3h6v4H9zM12 7v3M12 10 5 21M12 10l7 11M12 10v11"/>',
"star":'<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
}
def card(title,tag,tagc,issuer,mono=None,buttons=(),note=None):
    t=f'<span style="flex:none;font-size:12px;font-weight:600;padding:3px 8px;border-radius:99px;{TAGS[tagc]}">{E(tag)}</span>' if tag else ''
    m=f'<p style="margin:0;font-family:\'IBM Plex Mono\',monospace;font-size:13px;line-height:1.5;color:#4A5565">{E(mono)}</p>' if mono else ''
    n=f'<p style="margin:0;font-size:13px;line-height:1.5;color:#4A5565">{E(note)}</p>' if note else ''
    b=''
    if buttons:
        b='<div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:auto;padding-top:6px">'+''.join(
            f'<a href="{E(u)}" target="_blank" rel="noopener" style="{BTN_DARK if d else BTN_LIGHT}">{E(l)}</a>' for l,u,d in buttons)+'</div>'
    return f'''<article style="flex:1 1 300px;background:#FFFFFF;border:1px solid #D8DDE4;border-radius:10px;padding:20px;display:flex;flex-direction:column;gap:10px">
<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:12px"><h3 style="margin:0;font-size:18px;line-height:1.3;font-weight:600">{E(title)}</h3>{t}</div>
<p style="margin:0;font-size:14px;line-height:1.5;color:#4A5565">{E(issuer)}</p>{m}{n}{b}
</article>'''
def section(icon,name,cards):
    pad='<div aria-hidden="true" style="flex:1 1 300px"></div>' if len(cards)%2 else ''
    return f'''<section style="display:flex;flex-direction:column;gap:16px">
<h2 style="margin:0;display:flex;align-items:center;gap:10px;font-size:14px;font-weight:700;letter-spacing:0.1em;text-transform:uppercase;color:{ACC}"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[icon]}</svg>{E(name)}</h2>
<div style="display:flex;flex-wrap:wrap;gap:16px">{"".join(cards)}{pad}</div>
</section>'''
DIR="https://dir.ca.gov/dlse/ecu/ElectCert/electcertsearch.asp"
SWRCB="https://wbapps.waterboards.ca.gov/opcert/PublicSearchDw.xhtml"
ETA="https://www.electricaltrainingalliance.org/training/InstrumentationCertification#tabCandidates"
S=[
section("bolt","Electrical",[
 card("Certified General Electrician","Active","green","State of California, Dept. of Industrial Relations","No. 175770 · Valid Dec 28, 2026 – Dec 28, 2029",[("Verify with state",DIR,1),("View card","guides/dir-electrician-card.jpg",0)],"On the state lookup, search by name: Quach"),
 card("Certificate of Completion of Apprenticeship: Electrician","Complete","green","U.S. Department of Labor, Office of Apprenticeship · Sponsor: Los Angeles County Electrical JATC","Completed Dec 28, 2023 · Digital ID 2276925",[("View certificate","guides/dol-apprenticeship-certificate.jpg",0)]),
 card("Medium Voltage Cable Splicing, 1–35 kV","Active","green","LA Electrical Training Trust (IBEW Local 11)","Since June 2026 · Union classification: Cable Splicer",[("View union card (CBLSPL)","guides/ibew-dues-receipt.jpg",0)],"Valid while an active union member. Terminations, hand-taped splices, cold/heat shrink kits, hi-pot testing."),
 card("EVITP Certification","Active","green","Electric Vehicle Infrastructure Training Program"),
 card("IBEW Local 11 — Inside Wireman Journeyman","Member","green","International Brotherhood of Electrical Workers","Journeyman Wireman · Cable Splicer",[("View union card","guides/ibew-dues-receipt.jpg",0)]),
 card("California Advanced Lighting Controls Technical Program","Complete","green","CALCTP · LA Electrical Training Trust · Instructor Kevin Coke","Completed Jul 31, 2025",[("View certificate","guides/calctp-certificate.jpg",0)]),
]),
section("gauge","Instrumentation & fiber optics",[
 card("Instrumentation Calibration Technician","Active","green","Electrical Training Alliance · EPRI STE IC.04.01","Aug 2024 – Aug 2027",[("Verify",ETA,1)],"On the Candidates tab, search: Quach"),
 card("Electrical & Instrumentation Technologist, Grade 1","Active","green","California Water Environment Association (CWEA)","Dec 2026 – Dec 2027",[("E/I study binder","guides/ei-technician-binder.pdf",0)],"My study binder for CWEA E/I Grades 1–2 and ISA CCST Levels 1–2 is under Books & field guides."),
 card("Certified Fiber Optic Technician (CFOT)","Active","green","The Fiber Optic Association (FOA)","Jun 2025 – Jun 2028",[("Verify credential","https://bcert.me/sqhrsqzyg",1)]),
 card("Certified Control Systems Technician (CCST)","Planned","gray","International Society of Automation (ISA)"),
]),
section("drop","Water operations",[
 card("Water Distribution Operator, Grade D2","Active","green","CA State Water Resources Control Board · also holds D1","No. 59435 · Valid through Sep 2028",[("Verify with state",SWRCB,1)]),
 card("Water Treatment Operator, Grade T2","Active","green","CA State Water Resources Control Board · also holds T1","No. 48366 · Valid through Sep 2028",[("Verify with state",SWRCB,1)]),
]),
section("snow","HVAC / Refrigeration",[
 card("EPA Section 608, Universal","Lifetime","green","ESCO Institute (EPA-approved certifying organization) · Core, Type I, II and III passed","Cert # 2412239693113 · Student ID 2412239 · Nov 5, 2026",[("Verify with ESCO","https://www.escogroup.org/Training/CertifiedEpa608.aspx",1),("View ESCO record","guides/epa-608-esco-record.png",0)],"On the ESCO lookup, search Last Name: Quach, First Name: Allen. Section 608 certification does not expire."),
]),
section("flame","Welding",[
 card("SMAW (Stick)",None,"green","E7018 and E6010 · plate in all standard positions: flat, horizontal, vertical, overhead (1G–4G, 1F–4F)",None,(),"Not pipe positions (5G/6G)."),
 card("GMAW (MIG)",None,"green","Flat, horizontal and vertical uphill · sheet metal to 3/8 in steel"),
 card("FCAW (Flux-Core)",None,"green","NR-232 self-shielded wire · flat and horizontal"),
 card("GTAW (TIG)",None,"green","Flat and horizontal · sheet metal steel and aluminum"),
 card("Training",None,"green","Mt. San Antonio College welding program · welds inspected by a working AWS Certified Welding Inspector",None,[("Welding symbols guide","guides/welding-symbols-guide.pdf",0)],"These are skills, not welding certifications."),
]),
section("tripod","Surveying",[
 card("Total station operation",None,"green","Set up over a point: tripod, leveling and centering · combined angle and EDM distance measurement"),
 card("Differential leveling",None,"green","Level and rod · backsights, foresights, turning points and elevation field notes"),
 card("Angles (theodolite)",None,"green","Horizontal and vertical angles · bearings and azimuths"),
 card("Training",None,"green","Mt. San Antonio College SURV 1A, Total Station Surveying · Fall 2026",None,(),"Entry-level field skills from one course, plus traverse, area and mapping computations. These are skills, not certifications."),
]),
section("shield","Safety",[
 card("OSHA 30, Construction","Active","green","Cal/OSHA endorsement · UC San Diego Extension OTI Education Center","No. 34-602298498 · Issued Mar 3, 2024",[("View card","guides/osha30-card.jpg",0)],"Trainer: Murat Kayali"),
 card("BLS Provider (CPR & AED)","Active","green","American Heart Association","eCard 265413390508 · Jul 2025 – Jul 2027",[("Verify eCard","https://ecards.heart.org/Student/MyeCards",1),("View card","guides/aha-bls-card.jpg",0)],"Use the Employer tab and enter the eCard code."),
 card("Refinery Safety Overview (RSO), 20-Hour","Active","green","OSCA High Hazard Facility Training","Sep 2025 – Sep 2028"),
 card("Other safety qualifications",None,"green","OSHA 10 · Los Angeles Qualified Safety Person · Scissor lift certified"),
]),
section("clip","Construction management",[
 card("Procore Certified: Project Manager (Project Management)","Active","green","Procore Academy","Credential ID wsomyje9mtmp"),
 card("Procore Certified: Project Manager (Quality & Safety)","Active","green","Procore Academy","Credential ID corpg6fw4c57"),
 card("Procore Certified: Intro to Construction Contracts","Active","green","Procore Academy","Credential ID x4rmy9uev3j8"),
]),
section("star","Recognition",[
 card("“Top Gun” Merit Award, 2020 and 2022",None,"green","Work Merit Program, Taft Electric"),
 card("NECA Electrical Excellence Award, 2022",None,"green","Project team: Santa Monica City Yards Fleet Building"),
]),
]

def guide(title,sub,status,meta,href,more=()):
    ex=''.join(f'<a href="{h}" target="_blank" rel="noopener" style="{BTN_LIGHT}">{E(l)}</a>' for l,h in more)
    st=f'<span style="flex:none;font-size:12px;font-weight:600;padding:3px 8px;border-radius:99px;{TAGS["green" if status in ("Complete","First Edition") else "gray"]}">{E(status)}</span>'
    return f'''<article style="background:#FFFFFF;border:1px solid #D8DDE4;border-radius:10px;padding:18px;display:flex;flex-direction:column;gap:8px">
<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:10px"><h3 style="margin:0;font-size:16px;line-height:1.3;font-weight:600">{E(title)}</h3>{st}</div>
<p style="margin:0;font-size:13px;line-height:1.5;color:#4A5565">{E(sub)}</p>
<p style="margin:0;font-family:'IBM Plex Mono',monospace;font-size:12px;color:#4A5565">{E(meta)}</p>
<div style="{'display:flex;flex-wrap:wrap;gap:8px;' if more else ''}padding-top:4px"><a href="{href}" target="_blank" rel="noopener" style="{BTN_LIGHT}">Open PDF</a>{ex}</div>
</article>'''

ROOT=os.environ.get('SITE_ROOT') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
def pdfmeta(href,extra=''):
    f=os.path.join(ROOT,href); kb=os.path.getsize(f)/1024
    try:
        assert f.endswith('.pdf'); import pypdf; n=len(pypdf.PdfReader(f).pages); pg=f"{n} page{'s' if n!=1 else ''} · "
    except Exception: pg=''
    sz=f"{kb/1024:.1f} MB" if kb>=1000 else f"{kb:.0f} KB"
    return pg+sz+(' · '+extra if extra else '')
def doc(title,sub,href,extra='',more=()):
    btns=f'<a href="{href}" target="_blank" rel="noopener" style="{BTN_LIGHT}">'+('Download spreadsheet' if href.endswith('.xlsx') else 'Open PDF')+'</a>'+''.join(
        f'<a href="{h}" target="_blank" rel="noopener" style="{BTN_LIGHT}">{E(l)}</a>' for l,h in more)
    return f'''<article style="flex:1 1 280px;background:#FFFFFF;border:1px solid #D8DDE4;border-radius:10px;padding:18px;display:flex;flex-direction:column;gap:8px">
<h3 style="margin:0;font-size:16px;line-height:1.3;font-weight:600">{E(title)}</h3>
<p style="margin:0;font-size:13px;line-height:1.5;color:#4A5565">{E(sub)}</p>
<p style="margin:0;font-family:'IBM Plex Mono',monospace;font-size:12px;color:#4A5565">{E(pdfmeta(href,extra))}</p>
<div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:auto;padding-top:4px">{btns}</div>
</article>'''
def sdoc(*a,**k): return doc(*a,**k).replace('flex:1 1 280px;','',1)
def soon(title,sub):
    return f'''<article style="background:#FFFFFF;border:1px dashed #B7C0CC;border-radius:10px;padding:18px;display:flex;flex-direction:column;gap:8px">
<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:10px"><h3 style="margin:0;font-size:16px;line-height:1.3;font-weight:600">{E(title)}</h3><span style="flex:none;font-size:12px;font-weight:600;padding:3px 8px;border-radius:99px;{TAGS["gray"]}">Coming soon</span></div>
<p style="margin:0;font-size:13px;line-height:1.5;color:#4A5565">{E(sub)}</p>
</article>'''
def h2(id_,icon_svg,name,top=True):
    return f'<h2 id="{id_}" style="margin:{"16px" if top else "0"} 0 0;display:flex;align-items:center;gap:10px;font-size:14px;font-weight:700;letter-spacing:0.1em;text-transform:uppercase;color:{ACC}"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{icon_svg}</svg>{E(name)}</h2>'
CONDUIT_SHEET="https://docs.google.com/spreadsheets/d/e/2PACX-1vTxPsNBIpc_reeEO_k1Y82GMlkLErurZ1_n4S_iM6yVl-OIbFhKw6V1MDacuRL2NTWhVv6m0oFfiKYg/pubhtml"
KO_SHEET="https://docs.google.com/spreadsheets/d/e/2PACX-1vRZpZEat_sW0cD58KfKQUvd0WtsY_c8dbI8crlt0JJLHMIclhRKboLEiOOwj2hcalPnInMGSKFSTdKP/pubhtml"
def sheet(title,sub,href):
    return f'''<article style="background:#FFFFFF;border:1px solid #D8DDE4;border-radius:10px;padding:18px;display:flex;flex-direction:column;gap:8px">
<h3 style="margin:0;font-size:16px;line-height:1.3;font-weight:600">{E(title)}</h3>
<p style="margin:0;font-size:13px;line-height:1.5;color:#4A5565">{E(sub)}</p>
<p style="margin:0;font-family:'IBM Plex Mono',monospace;font-size:12px;color:#4A5565">Google Sheets · view only</p>
<div style="padding-top:4px"><a href="{E(href)}" target="_blank" rel="noopener" style="{BTN_LIGHT}">Open sheet</a></div>
</article>'''
HB0=guide("Conduit Bending: Theory, Layouts & Problems","Measure, mark, bend, check: offsets, saddles, kicks and layouts, with worked problems. Code references checked against the 2025 California Electrical Code (2023 NEC).","Draft",pdfmeta("guides/conduit-bending.pdf","CC BY-NC-SA 4.0"),"guides/conduit-bending.pdf")
HB1=guide("E/I Technician Binder: Electrical & Instrumentation","Instrumentation reference and exam binder for CWEA E/I Grades 1–2 and ISA CCST Levels 1–2: safety and codes, measurement and calibration, process control and tuning, final control elements, motors and drives.","Complete",pdfmeta("guides/ei-technician-binder.pdf"),"guides/ei-technician-binder.pdf")
HB2=guide("ELEC 54A Industrial Electronics","Jim Uranga's Mt. SAC course, compiled as a textbook from his lecture decks with my supplements: sensors, thyristors, PID, relay logic, motors, starters, VFDs.","Complete","242 pages · 4.3 MB · posted with the instructor's permission","guides/elec54a-industrial-electronics.pdf")
HB3=guide("Lessons In Electric Circuits, Vol. III: Semiconductors","Completed and condensed edition of Tony R. Kuphaldt's text: rewritten short, every pending section written new, dated material updated, figures redrawn, and worked examples and practice problems added with every number computed.","Complete",pdfmeta("guides/liec-vol3-semiconductors.pdf","CC BY 4.0"),"guides/liec-vol3-semiconductors.pdf")
HB4=guide("Drinking Water Operations: A Study Textbook","For the California treatment and distribution exams. Built from Ty Whitman's Water Sifu Companion Study Guide (2012): reorganized by subject, corrected, updated through 2026, and expanded with water math, current regulations, cross-connection control, pumps and review questions with answers.","Complete",pdfmeta("guides/drinking-water-operations.pdf","after Whitman, 2012"),"guides/drinking-water-operations.pdf")
HB5=guide("HVACR Basics: A Field Handbook","For the new technician: theory, gauges, charging, recovery, evacuation, troubleshooting and pull-out field cards.","Complete","56 pages · 2.4 MB","guides/hvacr-basics-field-handbook.pdf")
HB6=guide('Welding Symbols: Reading the AWS A2.4 System','Every welding symbol from the class deck redrawn and explained, plus what the deck leaves out: finishing letters, sequence of operations, unequal-leg fillets and NDE symbols.',"Complete",pdfmeta('guides/welding-symbols-guide.pdf'),'guides/welding-symbols-guide.pdf')
HB7=guide("Where the Numbers Come From: Pipe Fabricator's Blue Book & Pipefitters Handbook","Theory companion to Graves' Blue Book and Lindsey's Pipefitters Handbook. Part I derives Graves' ordinate tables (tees, laterals, dummy legs, miters, elbow cuts, plate holes); Part II covers Lindsey's bending, offsets, crossovers, brackets, branches and reducers. Every number checked against both books. Ends with a formula card, the route-surveying curve that underlies both trades, a surveying–pipefitting–conduit glossary and a conduit comparison.","Complete",pdfmeta('guides/pipe-fabricators-blue-book-companion.pdf'),'guides/pipe-fabricators-blue-book-companion.pdf')
HB12=guide("Medium-Voltage Cable: A Complete Guide","15 kV class cable from the inside out: the six layers, sizing a feeder and picking its fuse, ampacity, Burndy dies and crimping, ducts and trenches, pulling, splices and terminations, soldering, knife work, choosing a kit, system grounding and surge arresters, old lead cable, finding phases, electrically safe work, outages, DC hipot vs. VLF testing, locating and repairing a cable fault, and the test records an inspector asks for. Twenty practice problems and five pull-out sheets. Clickable contents and bookmarks.","First Edition",pdfmeta("guides/medium-voltage-cable-guide.pdf"),"guides/medium-voltage-cable-guide.pdf")
HB13=guide("Protective Relaying from the Ground Up","How the power system finds a fault, decides and trips: phasors, per unit, symmetrical components, CTs, overcurrent and coordination, directional, distance, differential and pilot schemes, then transformers, buses, motors, generators, drawings and testing. A novice's companion to Blackburn & Domin. Volume 2, the workbook, adds 480 V trip units and ground-fault protection, arc-flash reduction and motor starters, a drawing-reading workout, and practice problems with full solutions for every chapter.","Complete",pdfmeta("guides/protective-relaying.pdf","workbook "+pdfmeta("guides/protective-relaying-workbook.pdf").split(" · ")[0]),"guides/protective-relaying.pdf",[("Volume 2: Workbook","guides/protective-relaying-workbook.pdf")])
HB8=guide("Backflow Assemblies Guide: Cross-Connection Control","The four testable assemblies (RP, DC, PVB and SVB): how backflow happens, which assembly suits which hazard, how each one works inside, and the field test step by step with what the gauge shows and why. Five-needle and three-needle kits, diagnostics, and every test on one page.","Complete",pdfmeta("guides/backflow-assemblies-guide.pdf"),"guides/backflow-assemblies-guide.pdf")
HB9=guide("Total Lighting Controls Guide","In seven parts: lighting basics, Title 24 and how control systems are built; 277 V work, control drawings and tools; brand systems, emergency and outdoor controls; wireless, DALI, DMX, networking, PoE lighting and BMS; legacy systems and troubleshooting; demand response and commissioning; and device tables, a glossary and a part-number index. The companion spreadsheet lists all 626 devices with setup tool, failure symptom and source.","First Edition",pdfmeta("guides/total-lighting-controls-guide.pdf"),"guides/total-lighting-controls-guide.pdf",[("Device database (Excel)","guides/device-database-companion.xlsx")])
HB10=guide('Measurement Uncertainty: Methods & Worked Examples',"31 techniques from Possolo & Meija's Measurement Uncertainty: A Reintroduction, each worked on the book's own data: propagation, Monte Carlo, calibration curves, comparisons, Bayesian and consensus methods.","Complete",pdfmeta('guides/measurement-uncertainty.pdf','CC BY-SA 4.0'),'guides/measurement-uncertainty.pdf')
HB11=guide("The Fundamentals of Control Theory: Study Guide","Companion to Brian Douglas's book: the control problem, open vs. closed loop, transfer functions from impulse response and Laplace, and block diagram algebra.","Complete",pdfmeta("guides/control-theory-study-guide.pdf"),"guides/control-theory-study-guide.pdf")
SEARCH_STYLE="width:100%;max-width:520px;min-height:44px;box-sizing:border-box;padding:0 14px;border-radius:6px;border:1px solid #6B7A8F;background:#FFFFFF;color:#1C2430;font:inherit;font-size:15px"
SEARCH_FORM=f'<form action="notes.html" method="get" role="search" style="margin-top:8px"><label for="q" style="position:absolute;left:-9999px">Search the library</label><input id="q" name="q" type="search" placeholder="Search the library: e.g. conduit, chlorine, Laplace" style="{SEARCH_STYLE}"></form>'
SEARCH_BOX=f'<div role="search" style="margin-top:8px"><label for="q" style="position:absolute;left:-9999px">Search guides</label><input id="q" type="search" autocomplete="off" placeholder="Search guides: e.g. conduit, chlorine, Laplace" style="{SEARCH_STYLE}"><p id="qcount" aria-live="polite" style="margin:8px 0 0;font-size:13px;color:#C9D3E0"></p></div>'
SEARCH_JS="""<script>
(function(){var q=document.getElementById('q'),c=document.getElementById('qcount');if(!q)return;document.head.insertAdjacentHTML('beforeend','<style>.qh{display:none!important}</style>');
var secs=[].slice.call(document.querySelectorAll('main section'));
function run(){var t=q.value.toLowerCase().trim().split(/\\s+/).filter(Boolean),n=0,tot=0;
secs.forEach(function(s){var v=0;[].slice.call(s.querySelectorAll('article')).forEach(function(a){tot++;var x=(a.textContent+' '+(a.getAttribute('data-k')||'')).toLowerCase();var ok=t.every(function(w){return x.indexOf(w)>=0});a.classList.toggle('qh',!ok);if(ok)v++});n+=v;s.classList.toggle('qh',!v)});
c.textContent=t.length?(n?n+' of '+tot+' guides match':'No guides match \\u201c'+q.value+'\\u201d'):'';}
try{var u=new URLSearchParams(location.search).get('q');if(u){q.value=u}}catch(e){}
q.addEventListener('input',run);run();})();
</script>"""

SIDE=f'''<aside id="guides" style="flex:1 1 280px;display:flex;flex-direction:column;gap:16px;align-self:flex-start">
<h2 style="margin:0;display:flex;align-items:center;gap:10px;font-size:14px;font-weight:700;letter-spacing:0.1em;text-transform:uppercase;color:{ACC}"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 21V5M8 7h7"/></svg>Books &amp; field guides</h2>
<p style="margin:0;font-size:13px;line-height:1.5;color:#4A5565">Books I have compiled from my coursework and credentials. Licenses are listed on each book.</p>
{HB0}
{HB1}
{HB2}
{HB3}
{HB4}
{HB5}
{HB6}
{HB7}
{HB12}
{HB8}
{HB9}
<p style="margin:8px 0 0;font-size:13px;font-weight:600;color:#1C2430">Study companions I'm working from</p>
{HB10}
{HB11}
<article style="background:#1C2430;color:#FFFFFF;border-radius:10px;padding:18px;display:flex;flex-direction:column;gap:8px">
<h3 style="margin:0;font-size:16px;line-height:1.3;font-weight:600">Full field library</h3>
<p style="margin:0;font-size:13px;line-height:1.5;color:#DCE3EC">More trade books and quick-reference sheets, jobsite field notes, and study guides in math, science and languages.</p>
<div style="padding-top:4px"><a href="notes.html" style="{BTN_LIGHT};background:#FFFFFF;border-color:#FFFFFF">Open field library</a></div>
</article>
<h2 id="cards" style="margin:16px 0 0;display:flex;align-items:center;gap:10px;font-size:14px;font-weight:700;letter-spacing:0.1em;text-transform:uppercase;color:{ACC}"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/></svg>Wallet field cards</h2>
<article style="background:#FFFFFF;border:1px solid #D8DDE4;border-radius:10px;padding:18px;display:flex;flex-direction:column;gap:8px">
<h3 style="margin:0;font-size:16px;line-height:1.3;font-weight:600">Printed reference cards</h3>
<p style="margin:0;font-size:13px;line-height:1.5;color:#4A5565">Credit-card-size field references I designed, printed to order through my Zazzle store.</p>
<div style="padding-top:4px"><a href="https://www.zazzle.com/collections/119301960236133640" target="_blank" rel="noopener" style="{BTN_LIGHT}">Shop on Zazzle</a></div>
</article>
<h2 id="stickers" style="margin:16px 0 0;display:flex;align-items:center;gap:10px;font-size:14px;font-weight:700;letter-spacing:0.1em;text-transform:uppercase;color:{ACC}"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 12V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h6z"/><path d="M20 12h-6a2 2 0 0 0-2 2v6"/></svg>Bender handle stickers</h2>
<article style="background:#FFFFFF;border:1px solid #D8DDE4;border-radius:10px;padding:18px;display:flex;flex-direction:column;gap:8px">
<h3 style="margin:0;font-size:16px;line-height:1.3;font-weight:600">Printed stickers</h3>
<p style="margin:0;font-size:13px;line-height:1.5;color:#4A5565">Bender handle stickers I designed, printed to order through my Sticker Mule store.</p>
<div style="padding-top:4px"><a href="https://www.stickermule.com/truegain" target="_blank" rel="noopener" style="{BTN_LIGHT}">Shop on Sticker Mule</a></div>
</article>
<article style="background:#FFFFFF;border:1px solid #D8DDE4;border-radius:10px;padding:18px;display:flex;flex-direction:column;gap:8px">
<h3 style="margin:0;font-size:16px;line-height:1.3;font-weight:600">Print your own</h3>
<p style="margin:0;font-size:13px;line-height:1.5;color:#4A5565">Offset tables for the handle of a 3/4 in. or 1 in. EMT hand bender: offset, distance between bends (B2B) and shrink. Sticker 1 covers 30° and 45°. Sticker 2 covers 22.5° plus fractions to decimals.</p>
<p style="margin:0;font-size:13px;line-height:1.5;color:#4A5565">Send both print files and the instructions to a sticker shop. Each is 2.75 × 7 in., white and black ink on clear vinyl. The art is white on a clear background, so the files can look blank on screen, and most home printers can't print white.</p>
<div style="display:flex;flex-wrap:wrap;gap:8px;padding-top:4px"><a href="guides/bender-sticker-1-print-file.pdf" target="_blank" rel="noopener" style="{BTN_LIGHT}">Sticker 1</a><a href="guides/bender-sticker-2-print-file.pdf" target="_blank" rel="noopener" style="{BTN_LIGHT}">Sticker 2</a><a href="guides/bender-sticker-printing-instructions.pdf" target="_blank" rel="noopener" style="{BTN_LIGHT}">Instructions</a></div>
</article>
<h2 id="tables" style="margin:16px 0 0;display:flex;align-items:center;gap:10px;font-size:14px;font-weight:700;letter-spacing:0.1em;text-transform:uppercase;color:{ACC}"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M3 15h18M9 4v16"/></svg>Tables &amp; calculators</h2>
<p style="margin:0;font-size:13px;line-height:1.5;color:#4A5565">Field reference tables I keep in Google Sheets. They open read-only in your browser.</p>
{sheet("Conduit Offset Bending Table","Offset bending reference for laying out and checking conduit offsets.",CONDUIT_SHEET)}
{sheet("KO Spacing and Center-to-Center Spacing","Knockout spacing and center-to-center distances for laying out conduits into boxes and enclosures.",KO_SHEET)}
<article style="background:#FFFFFF;border:1px solid #D8DDE4;border-radius:10px;padding:18px;display:flex;flex-direction:column;gap:8px">
<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:10px"><h3 style="margin:0;font-size:16px;line-height:1.3;font-weight:600">NEC Calculator</h3><span style="flex:none;font-size:12px;font-weight:600;padding:3px 8px;border-radius:99px;{TAGS["gray"]}">Coming soon</span></div>
<p style="margin:0;font-size:13px;line-height:1.5;color:#4A5565">Google Sheets calculator for everyday NEC calculations, annotated with code references.</p>
</article>
</aside>'''

BTNH="display:inline-flex;align-items:center;min-height:44px;padding:0 20px;border-radius:6px;font-weight:600;font-size:15px;text-decoration:none"
page=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Allen Quach — Certifications</title>
<meta name="description" content="Professional certifications of Allen Quach, commercial and industrial electrician.">
<meta name="robots" content="noindex, nofollow, noarchive, noimageindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&amp;family=IBM+Plex+Mono:wght@500&amp;display=swap" rel="stylesheet">
<style>body{{margin:0}} a:focus-visible{{outline:3px solid #7FB0F0;outline-offset:2px}}</style>
</head>
<body>
<div style="background:#F4F5F7;font-family:'IBM Plex Sans',system-ui,sans-serif;color:#1C2430;padding:0 0 48px;min-height:100vh">
<header style="background:#1C2430;color:#FFFFFF;padding:48px 24px 40px">
<div style="max-width:1120px;margin:0 auto;display:flex;flex-direction:column;gap:12px">
<div style="font-size:13px;font-weight:600;letter-spacing:0.12em;text-transform:uppercase;color:#C9D3E0">Professional certifications</div>
<h1 style="margin:0;font-size:40px;line-height:1.1;font-weight:700">Allen Quach</h1>
<p style="margin:0;font-size:17px;line-height:1.5;color:#DCE3EC">Certified journeyman electrician · IBEW Local 11 inside wireman<br>Instrumentation · D2/T2 water operator · Covina, California</p>
<div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:12px">
<a href="#guides" style="{BTNH};background:#FFFFFF;color:#1C2430">Books &amp; field guides</a>
<a href="#tables" style="{BTNH};border:1px solid #6B7A8F;color:#FFFFFF">Tables &amp; calculators</a>
<a href="#cards" style="{BTNH};border:1px solid #6B7A8F;color:#FFFFFF">Wallet field cards</a>
<a href="notes.html" style="{BTNH};border:1px solid #6B7A8F;color:#FFFFFF">Field library</a>
<a href="https://www.linkedin.com/in/allen-quach-95131b432/" target="_blank" rel="noopener" style="{BTNH};border:1px solid #6B7A8F;color:#FFFFFF">LinkedIn</a>
<a href="guides/allen-quach-resume.pdf" target="_blank" rel="noopener" style="{BTNH};border:1px solid #6B7A8F;color:#FFFFFF">Résumé</a>
</div>
{SEARCH_FORM}
</div>
</header>
<div style="max-width:1120px;margin:0 auto;padding:40px 24px 0;display:flex;flex-wrap:wrap;gap:40px 32px;align-items:flex-start">
<main style="flex:999 1 560px;min-width:0;display:flex;flex-direction:column;gap:40px">
{"".join(S)}
</main>
{SIDE}
<footer style="flex:1 1 100%;border-top:1px solid #D8DDE4;padding-top:20px;font-size:13px;line-height:1.5;color:#4A5565">Last updated January 2027. Use the “Verify” links to check a certification directly with the issuing agency.</footer>
</div>
</div>
</body>
</html>
'''
if __name__=='__main__':
    open(os.path.join(OUT,'index.html'),'w').write(page)
    print(len(page))

BOOK='<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 21V5M8 7h7"/>'
FLASK='<path d="M9 3h6M10 3v6L4 19a1.5 1.5 0 0 0 1.3 2h13.4A1.5 1.5 0 0 0 20 19l-6-10V3"/><path d="M7 15h10"/>'
GLOBE='<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>'
PEN='<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>'
BULB='<path d="M9 18h6M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z"/>'
def flex(card): return card.replace('<article style="','<article style="flex:1 1 280px;',1)
KNIFE='<path d="M3 15 15 3c3 3 3 7 0 10l-3 3-3-3"/><path d="M9 13 3 19l2 2 6-6"/>'
SHEET='<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/>'
def nsec(id_,icon,name,intro,cards):
    return f"""<section style="display:flex;flex-direction:column;gap:16px">{h2(id_,icon,name,False)}
<p style="margin:0;font-size:14px;line-height:1.5;color:#4A5565">{E(intro)}</p>
<div style="display:flex;flex-wrap:wrap;gap:16px">{"".join(cards)}{'<div aria-hidden="true" style="flex:1 1 280px"></div>'*(3-len(cards)%3 if len(cards)%3 else 0)}</div></section>"""
def pdfkw(href):
    """Search keywords for a card: the PDF's bookmark titles, plus opening text when it has few."""
    import pypdf,re as _re
    try:
        r=pypdf.PdfReader(os.path.join(ROOT,href)); out=[]
        def walk(o):
            for x in o:
                if isinstance(x,list): walk(x)
                else: out.append(str(getattr(x,'title','')))
        walk(r.outline)
        k=' '.join(out)
        if len(k)<300:
            k+=' '+' '.join((r.pages[i].extract_text() or '') for i in range(min(2,len(r.pages))))
        # Some PDFs yield null/control characters between letters and joined letters (ligatures); both break search.
        k=_re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]','',k)
        for x,y in (('\ufb00','ff'),('\ufb01','fi'),('\ufb02','fl'),('\ufb03','ffi'),('\ufb04','ffl')): k=k.replace(x,y)
        return _re.sub(r'\s+',' ',k).strip()[:3000]
    except Exception: return ''
def addkw(html):
    import re as _re
    def f(m):
        a=m.group(0); h=_re.search(r'href="((?:guides|notes)/[^"]+\.pdf)"',a)
        return a if not h else a.replace('<article ','<article data-k="'+E(pdfkw(h.group(1)))+'" ',1)
    return _re.sub(r'<article\b.*?</article>',f,html,flags=_re.S)
SIGMA='<path d="M18 4H6l6 8-6 8h12"/>'
BOLT='<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>'
DUMBBELL='<path d="M6 6v12M3 9v6M18 6v12M21 9v6M6 12h12"/>'
SHOVEL='<path d="M14 3l7 7M17.5 6.5l-8 8"/><path d="M9.5 14.5l-4 1-2.5 5.5 5.5-2.5 1-4"/>'
HAT='<path d="M3 18h18M5 18v-3a7 7 0 0 1 14 0v3"/><path d="M10 8V5h4v3"/>'
HOOK='<path d="M12 2v9"/><path d="M12 11a4 4 0 1 1-4 4"/><path d="M9 2h6"/>'
ROOM='<path d="M4 21V4h16v17M2 21h20"/><path d="M12 7l-2 4h4l-2 4"/>'
WAVE='<path d="M3 3v18h18"/><path d="M6 13c2-8 4-8 6 0s4 6 7-3"/>'
DROP='<path d="M12 3s7 7 7 12a7 7 0 0 1-14 0c0-5 7-12 7-12z"/>'
SPARK='<path d="M12 2v5M12 17v5M2 12h5M17 12h5M5 5l3.5 3.5M15.5 15.5L19 19M19 5l-3.5 3.5M8.5 15.5L5 19"/>'
LEVEL='<rect x="6" y="4" width="12" height="5" rx="1"/><path d="M12 9v3M12 12l-6 9M12 12l6 9M12 12v9"/>'
GEAR='<circle cx="12" cy="12" r="3"/><circle cx="12" cy="12" r="7"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3"/>'
PLANT='<path d="M3 21h18"/><path d="M5 21V9h4v12M9 21v-7h5v7"/><path d="M17 21V4M20 21V4M17 4h3"/>'
SIGNAL='<circle cx="12" cy="12" r="2"/><path d="M8.5 15.5a5 5 0 0 1 0-7M15.5 8.5a5 5 0 0 1 0 7M5.6 18.4a9 9 0 0 1 0-12.8M18.4 5.6a9 9 0 0 1 0 12.8"/>'
TOWER='<path d="M12 2 7 22M12 2l5 20M5 8h14M4 13h16M9.5 13l6 9M14.5 13l-6 9"/>'
NS=[
nsec("electrical",BOLT,"Electrical & power","Conduit, strut, grounding, circuits and loads, and standby power.",[
 flex(HB0),
 flex(guide("What You Can Build With Unistrut","1-5/8 in. strut for the field: channel, fittings, nuts, bolts and torque, joining and splicing members, knockout spacing for conduit on strut, beam loads and full conduit racks, anchors, hanging trapezes, seismic bracing and hard limits, then a build list for electrical, plumbing and HVAC with six worked builds, including a rolling shop cage. Unistrut and B-Line tables, a cross-reference and a part number index. Values still to confirm are marked and listed.","Complete",pdfmeta("guides/unistrut-guide.pdf"),"guides/unistrut-guide.pdf")),
 doc("Bender Handle Stickers: Print Files","Offset tables to stick on a 3/4 in. or 1 in. EMT hand bender. Sticker 1: 30° and 45°. Sticker 2: 22.5° and fractions to decimals. 2.75 × 7 in., white and black on clear vinyl, with a sheet of instructions for the print shop.","guides/bender-sticker-printing-instructions.pdf",more=[("Sticker 1","guides/bender-sticker-1-print-file.pdf"),("Sticker 2","guides/bender-sticker-2-print-file.pdf")]),
 flex(guide("Field Guide: Which Phase or Leg Is This Circuit On?","Two quick methods for finding a panel circuit's phase without dividing: the digit-sum method for 3-phase panels (with a speed drill for circuits 43–84) and the last-digit flip for 120/240 V split-phase panels.","Complete",pdfmeta("guides/panel-phase-field-guide.pdf"),"guides/panel-phase-field-guide.pdf")),
 doc("Grounding Electrode System","Grounding and bonding at the main service and a separately derived system, per 2023 NEC / 2025 CEC. Redrawn as a clean landscape sheet.","guides/grounding-electrode-system.pdf","11 × 8.5 in"),
 doc("Driving Ground Rods: Four Methods","Sledge, battery rotary hammer, corded rotary on a generator, and a 90 lb pneumatic: force, energy, heat and when each one times out.","notes/ground-rod-driving.pdf"),
 doc("Household Cooking Loads: CEC Table 220.55, Reordered","The table as a decision path: what you're sizing, the nameplate, the count. Columns A, B and C, the over-12 kW adder, and worked examples. 2025 California Electrical Code.","notes/table-220-55-cooking-loads.pdf"),
 doc("ATS Operating Instructions","Running an automatic transfer switch with a standby generator: normal, test and emergency operation.","notes/ats-operating-instructions.pdf"),
]),
nsec("high-voltage",TOWER,"High voltage & transformers","Transformer connections, grounding and neutrals, medium-voltage cable, protective relaying and substations.",[
 flex(guide("Transformer Grounding and Bonding","How to ground and bond a dry-type transformer, 480 V delta to 208Y/120 V: a color drawing of every grounding and bonding conductor, what each one does and where it lands, where the neutral belongs, and the 25 ft secondary rule. Sizes worked out for 30 to 300 kVA, with the grounding, ampacity and breaker tables and a 75 kVA example. 2025 California Electrical Code (2023 NEC).","Complete",pdfmeta("guides/transformer-grounding-and-bonding.pdf","11 × 8.5 in"),"guides/transformer-grounding-and-bonding.pdf")),
 flex(guide("Transformers: Review Key Explained & Bank Connections","26 review questions answered from the ground up (grounding, delta/wye, harmonics, K-rated, autotransformers, buck-boost, control transformers, PTs, CTs, Variacs), then reading a bank drawing as delta or wye and making each connection safely.","Complete",pdfmeta("guides/transformer-review-and-bank-connections.pdf"),"guides/transformer-review-and-bank-connections.pdf")),
 flex(guide("Delta, Wye, and the Hot Neutral","Transformer connections and the overloaded neutral, from reading the drawing to proving the fix: delta and wye, root three, triplen harmonics, measuring and naming the cause, then whether to carry, tolerate or cancel the current (neutral sizing, K-rated and harmonic-mitigating transformers, filters). Also 480Y/277 V, generators and UPS, EV and solar, grounding, a full job, a practice set and pull-out cards.","Draft",pdfmeta("guides/delta-wye-hot-neutral.pdf"),"guides/delta-wye-hot-neutral.pdf")),
 doc("Delta vs. Wye Transformers","The same three windings connected end to end or to a neutral, and what each connection means for voltages and loads.","notes/delta-wye-transformers.pdf"),
 flex(HB12),
 flex(HB13),
 doc("How an Electrical Substation Works","From the dead-end to the feeders, one topic per page: reading a one-line, bus layouts, transformers, breakers and disconnects, CTs and PTs, lightning and insulators, protection zones, the control house and battery, grounding, building and testing. Includes a one-line to practice on, the Mesa Substation case study, a worked load and fault check, hazards and notes for trades.","notes/electrical-substation.pdf"),
]),
nsec("low-voltage",SIGNAL,"Low Voltage","Access control, fire alarm and lighting controls: the devices, cable and panels.",[
 flex(guide("Low-Voltage Access Controls and the Modern Door","For California electricians and installers, in six parts: the opening, the devices, the rules, building it, the doors and gates, and proving it. Starts with the door as a system, from hinges and latches to the controller. Strikes, maglocks, electrified locks and latch retraction, door contacts, readers (OSDP and Wiegand), cable and voltage drop, power supplies and batteries, egress rules from the 2025 California Building Code, lockdown and fire alarm release. The access cabinet board by board (Mercury, Genetec, Software House), adding access control to an old door, and a rough-in chapter for the crew that sets the boxes and pipe. Eight example doors wired and tested, then gates, barrier arms and turnstiles, troubleshooting and pull-out references. Items still to confirm are listed at the back.","Complete",pdfmeta("guides/low-voltage-access-controls.pdf"),"guides/low-voltage-access-controls.pdf")),
 flex(guide("Fire Alarm Field Guide: Chapters 1 to 11","For California electricians on new construction, built on NFPA 72-2025 and the 2025 California codes: how a system fits together, circuits and supervision, cable and raceway, a rough-in guide with box sizes and heights, pull stations, heat and smoke detectors, duct detectors, sprinkler monitoring, relays, doors, fans and elevators, batteries, horn and strobe voltage drop, addressable loops and isolators, and monitor, control and zone modules. Real wiring diagrams and worked examples. The first 11 of 21 planned chapters; items still to confirm are listed at the back.","Draft",pdfmeta("guides/fire-alarm-field-guide.pdf"),"guides/fire-alarm-field-guide.pdf")),
 flex(HB9),
]),
nsec("rooms",ROOM,"Electrical rooms, block walls & inspections","City of Los Angeles room requirements and inspections, and getting conduit and boxes into masonry.",[
 flex(guide("LADBS Best Practices: Pre-Inspection Walk & Six Hold Points","A rough-in walk before the inspector arrives (raceways, fill, boxes, branch circuits, feeders, grounding, fire alarm), then six hold points from underground to final, built from the 2023 LADBS correction list.","Complete",pdfmeta("guides/ladbs-pre-inspection-and-hold-points.pdf"),"guides/ladbs-pre-inspection-and-hold-points.pdf")),
 doc("Generator & Transfer Switch Rooms (Los Angeles)","The electrician's side of a generator room in the City of Los Angeles: agencies, room rules, fuel and air-quality permits.","notes/generator-transfer-switch-rooms-la.pdf"),
 doc("Fire Riser & Fire Pump Rooms (Los Angeles)","What the electrician runs to a fire riser or fire pump room, where it goes and what inspectors look for.","notes/fire-riser-fire-pump-rooms-la.pdf"),
 doc("Elevator Machine Room Electrical (Los Angeles)","Power, lights, shunt trip and fire alarm for an elevator machine room, and who signs off inside and outside the city.","notes/elevator-machine-room-la.pdf"),
 doc("Stub-Up Layout for Block Walls","Setting conduit in the slab before the first block goes down, so every stub lands in a cell.","notes/stub-up-layout-block-walls.pdf"),
 doc("Conduit in Block Walls","From under the slab, up the cells and past the horizontal rebar.","notes/conduit-in-block-walls.pdf"),
 doc("Boxes in Block Walls","Box depth, cutting, grout and course lines.","notes/boxes-in-block-walls.pdf"),
]),
nsec("instrumentation",WAVE,"Instrumentation, controls & electronics","Measurement, tubing, control theory, semiconductors and industrial electronics.",[
 flex(HB1),
 doc("Bending Instrument Tubing","From one bent piece to a finished instrument line. The lever bender's L, R and 45 marks, offsets, gain, saddles and rolling offsets; parallel runs and measuring a real run; making up tube fittings, choosing wall thickness for pressure, slope, supports, manifolds, leak and pressure testing, and troubleshooting. Uses the RIDGID 600 Series, with an appendix comparing it to a conduit bender.","guides/bending-instrument-tubing.pdf"),
 flex(HB2),
 flex(HB3),
 flex(guide("Air, Wire, Air: An Audio Companion (Outline)","A working outline for a companion to LIEC Vol. III that follows one sound the whole way: string, pickup, preamp, converter, power amplifier, speaker, eardrum. Fifteen planned chapters with their worked examples and sources, including class D and the TPA3255, radio, hi-fi and Fender. The chapters are not written yet.","Outline",pdfmeta("notes/air-wire-air-outline.pdf"),"notes/air-wire-air-outline.pdf")),
 flex(guide("Electronic Devices: Course Notes","My study notes for the Floyd-based electronic devices course: diodes, BJTs, FETs, amplifiers, op-amps, filters, oscillators, regulators.","Draft","137 pages · 1.0 MB · sources credited inside","guides/electronic-devices-course-notes.pdf")),
 flex(HB11),
 flex(guide("Why the Loop Hunts: A Field Companion to Feedback Control","Starts from zero with a supply fan holding duct pressure: why loops hunt, lag and dead time, sensors, signal wiring and scaling, PID conventions across five brands, reset, the BMS, commissioning, reading trends and troubleshooting, and the signal chain across fourteen electrical systems. Then the theory: stability, margins, compensation, state space, digital control, Kalman filters and H-infinity. Appendices on op-amps and the math, 18 practice problems with answers, a glossary and an index. Not yet field-verified.","Complete",pdfmeta("guides/why-the-loop-hunts.pdf"),"guides/why-the-loop-hunts.pdf")),
 flex(HB10),
 doc("Pressure Conversion Card","PSI, bar, kPa, inH₂O, inHg and atm: multiply the row you have to get the column you want.","guides/pressure-reference-card.pdf","11 × 8.5 in"),
]),
nsec("water",DROP,"Water & HVACR","Drinking water operations, backflow, refrigeration, HVAC terms, brazing and soldering.",[
 flex(HB4),
 flex(HB8),
 flex(HB5),
 flex(guide("HVAC Terminology by Sector","The words of the trade in plain terms, for electricians and instrument techs: the refrigeration cycle, superheat and subcooling, then residential, commercial and industrial systems. Thermostat terminals, the gas furnace sequence, VAV and chilled water, BAS points and protocols, 4–20 mA and PID, nameplate terms (MCA, MOCP, RLA), and an acronym index.","Complete",pdfmeta("guides/hvac-terminology.pdf"),"guides/hvac-terminology.pdf")),
 doc("Furnace & Condenser Wiring","Wiring a gas furnace to a split-system condenser: the three circuits as one ladder, wire-by-wire lists, thermostat terminals and the C wire, meter checks, sequence of operation, troubleshooting and 30 review questions answered.","notes/furnace-condenser-wiring.pdf"),
 flex(guide("Soldering, Brazing and Oxyacetylene Welding","Joining copper tube, refrigerant lines and steel with a torch: joint prep, nitrogen purge, brazing and soldering step by step, reading the heat, choosing filler, setting up the rig, tip charts, welding and cutting torches, and running a bead. Then why each fuel burns as hot as it does, what flux is made of, troubleshooting and safety.","Complete",pdfmeta("guides/soldering-brazing-oxyacetylene.pdf"),"guides/soldering-brazing-oxyacetylene.pdf")),
]),
nsec("plants",PLANT,"Industrial Plants","How big process plants work, unit by unit, and what they are called in the field.",[
 doc("How an Oil Refinery Works","Crude to gasoline, jet and diesel, one unit per page: crude and vacuum towers, coker, cat cracker, alky, hydrotreaters, hydrocracker, reformer, gas plants, hydrogen and sulfur, tanks and blending, octane vs. cetane, power, relief and flare. Also a skyline chart for naming units, 100 barrels traced through the plant, corrosion, molecule drawings, hazards and notes for trades.","notes/refinery-operations.pdf"),
 doc("How a Water Treatment Plant Works","River water to drinking water, one step per page: clay and alum, jar tests, rapid mix, flocculation, clarifiers, ballasted flocculation, filters and backwash, chlorine and CT, byproducts, corrosion control, sludge, controls. Federal and California rules side by side, worked examples, hazards and notes for trades.","notes/water-treatment-plant.pdf"),
 doc("How a Wastewater Plant Works","Sewage to clean water and biosolids, one step per page: lift stations, headworks, clarifiers, activated sludge, blowers, nitrogen removal, permits, then digesters inside and out: chemistry, daily numbers, sour digesters, gas, dewatering. One 5 MGD example plant worked all the way through, plus area classification, hazards and notes for trades.","notes/wastewater-treatment-plant.pdf"),
 doc("How a Steel Mill Works","Both routes to liquid steel, then one road to the coil: coke, blast furnace, oxygen furnace, electric arc furnace and its power supply, ladle work, casting, hot and cold rolling, galvanizing. Two heats worked out, mill drives, cranes, hazards and notes for trades.","notes/steel-mill.pdf"),
 doc("How a Pulp and Paper Mill Works","A chemical plant and a paper plant on one site: wood yard, digester, recovery boiler and lime kiln, bleaching, recycled fiber, forming, press, dryers, tissue and winding. One mill worked all the way through, steam and power, drives and instruments, hazards and notes for trades.","notes/pulp-paper-mill.pdf"),
 doc("How a Pork Plant Works","From the barns to the loading dock: harvest line, inspection, food safety, chilling, cutting floor, bacon and ham, cold storage, rendering, the ammonia plant, wastewater and the night cleanup shift. One day of production worked out, power and controls, hazards and notes for trades.","notes/pork-processing-plant.pdf"),
]),
nsec("welding",SPARK,"Welding, pipe & sheet metal","Metals, weld symbols and settings, pipe layout tables and sheet metal pattern cutting.",[
 flex(HB6),
 flex(guide("Passing the D1.1 Welder Test","For the written exam and the test plate, from AWS D1.1:2020 in plain words: the parts of a weld, prequalified procedures, electrodes, preheat, fit-up, acceptance limits, symbols, which test covers which work, the bend test, a 30-question practice exam and an open-book tab sheet. Also covers what the Los Angeles (LADBS) exam asks for.","Complete",pdfmeta("guides/d1-1-welder-test.pdf"),"guides/d1-1-welder-test.pdf")),
 flex(guide("Basic Metallurgy for the Trades","What metals are, why they behave the way they do and what heat does to them: steel names, crystals and hardness, heat treatment, spring and tool steel, casting and mill defects, corrosion, cracks, wear and galling, welding and weldability, coatings, cutting, drilling and fasteners, and which tube and pipe bends best. Eleven metal cards, rigging hardware, reading a mill certificate, California conditions, field failure cases and practice problems. Sources are cited; unconfirmed values are marked. The rigging chapter is not for lifting until a qualified rigger has checked it.","Complete",pdfmeta("guides/basic-metallurgy.pdf"),"guides/basic-metallurgy.pdf")),
 doc("Welding Settings: Stick, MIG, Flux Core & TIG","Starting amps, volts, wire speed, gas flow and AC balance for all eight plate positions: 3/8 in. steel plate, and 16 gauge steel, stainless and aluminum. Plus filler rods, the parts of a weld, a MIG rule for going from thickness to amps to wire speed, which knob to turn, and a settings log.","notes/welding-settings.pdf"),
 doc("Suitcase Flux Core on a Stick Machine","How to hook a Miller SuitCase or Lincoln LN-25 wire feeder to a DC stick welder: the four connections, polarity, loading wire, feeder switches, the LN-25 dial formula, starting settings, troubleshooting, and when a stick machine is not acceptable.","notes/suitcase-wire-feeder-setup.pdf"),
 doc("Flux Core Tips and Tricks","How self-shielded flux core differs from MIG: reading the slag, stick-out, drag angle, which way to point the gun uphill, bad fit-up and wire poke-through, starts and stops, heat and gloves, a fix-the-bead table, and practice drills.","notes/flux-core-tips.pdf"),
 flex(HB7),
 flex(guide("Geometrical Problems for Sheet Metal Pattern Work","Kittredge's 1917 Chapter IV, complete: rewritten and every figure redrawn. Lines, angles, arcs and circles; regular polygons by compass, triangle and protractor; true and approximate ellipses, arch joints, volutes, spirals and scrolls. Problems 1–85, every number checked by calculation.","Complete",pdfmeta("guides/geometrical-problems-chapter-iv.pdf","after Kittredge, 1917"),"guides/geometrical-problems-chapter-iv.pdf")),
 flex(guide("Principles of Pattern Cutting","Kittredge's 1917 Chapter V, rewritten with every figure redrawn: why patterns are cut the way they are, through parallel-line, radial-line and triangulation development. Follows Chapter IV's geometry; every number checked by calculation.","Complete",pdfmeta("guides/principles-of-pattern-cutting-chapter-v.pdf","after Kittredge, 1917"),"guides/principles-of-pattern-cutting-chapter-v.pdf")),
 flex(guide("Pattern Problems: Field Essentials, Part A","The patterns a sheet metal or HVAC worker still lays out, from Kittredge's 1917 Chapter VI: roof jacks, elbows, tees, laterals, breeches, hoppers, cones and reducers. 18 worked problems, every pattern computed. Part B covers triangulated transitions.","Complete",pdfmeta("guides/pattern-problems-chapter-vi-part-a.pdf","after Kittredge, 1917"),"guides/pattern-problems-chapter-vi-part-a.pdf")),
 flex(guide("Pattern Problems: Field Essentials, Part B","The second half of the selection from Kittredge's 1917 Chapter VI: roof flashing, square-to-rounds, eccentric reducers, offsets, tapering Y's, round-to-rectangular elbows, boots, rectangular elbows and a blower connection. 25 worked problems by triangulation and combined methods, every true length computed.","Complete",pdfmeta("guides/pattern-problems-chapter-vi-part-b.pdf","after Kittredge, 1917"),"guides/pattern-problems-chapter-vi-part-b.pdf")),
]),
nsec("surveying",LEVEL,"Surveying & layout","Levels, rods, string lines and squaring, with parcel areas and the math and conversions behind them.",[
 doc("Differential Leveling","Carrying and setting up a level, leveling the three-screw head, then backsight, foresight, grade, and cut or fill.","notes/differential-leveling.pdf"),
 doc("Reading the Grade Rod","The rod face decoded, tenths to inches, holding the rod and laser receivers. Then direct reading (Lenker) rods for elevation and cut/fill, and bar code rods. With quizzes.","notes/grade-rod-reading.pdf"),
 doc("String Layout with Batter Boards","Building stakeout the standard surveying way: locate from the lot lines, offset hubs, batter boards at elevation, corners and line nails set by instrument, diagonal checks. Tape and 3-4-5 method for small work.","notes/string-layout-batter-boards.pdf"),
 doc("3-4-5 Layout","Squaring a corner with the 3-4-5 triangle, and why marks, string and tape make it feel off.","notes/three-four-five-layout.pdf"),
 doc("Decimal Feet to Inches","Dial chart: hundredths of a foot on the outer ring, inches on the inner ring. 0.01 ft ≈ 1/8 in.","guides/decimal-feet-to-inches.pdf"),
 doc("Surveying Conversion Factors & Constants","Length, area, volume, angle, mass and speed conversions, plus GPS and ellipsoid constants.","guides/surveying-conversions-constants.pdf"),
 doc("Trigonometric Formulas for Solving Triangles","Right and oblique triangle formulas, trig functions as lengths on the unit circle, and the trig-identity hexagon. After Wolf & Ghilani, Appendix E.","guides/surveying-triangle-formulas.pdf"),
 doc("Traverse Computations: Study Packet","Two pages of formulas (azimuths and bearings, angle closure, misclosure and precision, compass and transit rules, coordinates and inverse), then worked loop, link, deflection-angle and parallel cut-off traverses, and ten practice problems with answers.","notes/traverse-computations.pdf"),
 doc("Area by Coordinates & DMD","Traverse area for the surveying exam: latitudes and departures to coordinates, the shoelace method, double meridian distance, the checks that catch mistakes, Casio fx-115ES key sequences, and turning adjusted values back into lengths and azimuths. One-page quick reference.","notes/area-by-coordinates-dmd.pdf"),
 doc("Area by Offsets: Simpson's 1/3 Rule","Irregular boundaries from offsets at a constant interval: the 1-4-2-4-1 weights, where they come from, and what to do with an odd number of intervals.","notes/simpsons-rule-area-by-offsets.pdf"),
 doc("Heron's Formula & the Semiperimeter","Triangle areas and angles from three measured sides: splitting a parcel into triangles, trilateration and half-angle formulas, with worked examples and practice problems.","notes/herons-formula.pdf"),
 doc("Circular Segments in Surveying","Sector minus triangle equals segment: areas of parcels with curved boundaries, with worked examples.","guides/circular-segments-surveying.pdf"),
]),
nsec("site",SHOVEL,"Site work, concrete & masonry","Trenching, digging, rebar, block, vaults and framing cuts.",[
 doc("Trench Shoring","When a trench needs protection and how to give it. Telling Type A, B and C soil apart by eye and by hand, slopes, hydraulic shore spacing, cylinders and sheeting, setting and pulling shores, short trenches and corners, how far to keep equipment back, road plates, inspection, and why walls fail. California rules first (Title 8, Caltrans), with Trench Shoring Company's 2025 tables and a one-page numbers card.","notes/trench-shoring.pdf"),
 doc("Shoveling: Dig, Move & Snow","Moving loose material all day with small bites and the thigh fulcrum. Digging a hole the laborer's way: one cavity to finished depth, collapse the walls into it, clear the spoils. Also back-thigh drive, swinging instead of carrying, potholing around utilities, and pushing snow.","notes/shoveling-all-day.pdf"),
 doc("The Digging Bar","Lift, drop, and let the weight break the ground. Which end to use, drop stroke, prying, tamping and other uses, and staying off buried lines.","notes/digging-bar.pdf"),
 doc("The Wheelbarrow, End to End","Choosing, assembling and loading by weight, then lifting, pushing, slopes and dumping, plus what rides on it for each job.","notes/wheelbarrow.pdf"),
 doc("Tying Rebar","Reading the bar, then the snap, saddle and figure-eight ties hand by hand with the wire path drawn. Plus the steel fixing nipper method, plier setup, which crossings to tie, and building rhythm.","notes/rebar-tying.pdf"),
 doc("Laying Block (Los Angeles)","From bare footing to a grouted, tooled wall, with trowel grip and practice, setting the corner block, City of Los Angeles requirements, and QR codes to videos worth watching.","notes/laying-block-la.pdf"),
 doc("Laying Out Vaults & Manholes","Corners and offsets, spray, shooting grade, EMT reference pins, bedding rock, and dropping the structure on its strings.","notes/vault-manhole-layout.pdf"),
 doc("Finishing the Vault Interior","Clean, ground rod, dry pack the entries, pull and dress conductors, rack on strut with ceramic insulators, and bond everything, lid included. With a labeled photo of a finished 480 V vault.","notes/vault-finishing.pdf"),
 doc("The Speed Square & Rafter Cuts","One triangle, five scales and a pitch number, then the plumb and seat cuts.","notes/speed-square-rafter-cuts.pdf"),
]),
nsec("plans",HAT,"Plans, contracts & scheduling","Drawings, general conditions and the critical path.",[
 doc("Reading Blueprints","How a drawing set is organized, then how to read the sheets, symbols and schedules an electrician needs.","notes/blueprint-guide.pdf"),
 doc("AIA A201: General Conditions, A Field Guide","The 2017 general conditions in plain words: who does what, changes, claims, payment and closeout. A study aid, not legal advice.","notes/aia-a201-guide.pdf"),
 doc("Scheduling & the Critical Path","The longest chain of work sets the finish date; everything else has float. How to find it and read a schedule.","notes/scheduling-critical-path.pdf"),
]),
nsec("rigging",HOOK,"Rigging & material handling","Moving heavy gear, hoists and slings, hand signals, knots, straps and forklifts.",[
 flex(guide("Come-Alongs, Hoists, Jacks and Slings","Manual rigging for pulling, lifting, tilting and setting heavy equipment: finding the weight and balance point, what you can hook to, sling hitches and angles, shackles and eyebolts, cable pullers, grip hoists, lever and chain hoists, jacks and cribbing, then real jobs in equipment, pipe and site work. Worked examples, a field card and practice problems with answers.","Complete",pdfmeta("guides/come-alongs-hoists-slings.pdf"),"guides/come-alongs-hoists-slings.pdf")),
 doc("Rigging and Moving Switchgear into Tight Rooms","Getting heavy, top-heavy gear from the truck to the pad with no crane, forklift or spare floor: planning, floor tools, cribbing, overhead rigging, the tilt-in, the corner and getting up onto the housekeeping pad, hanging a small transformer, plus a one-page lift plan.","notes/rigging-switchgear-tight-rooms.pdf"),
 doc("Rigger & Crane Hand Signals","The standard signals on one sheet, per OSHA 1926 Subpart CC and ASME B30.5.","notes/rigger-hand-signals.pdf"),
 doc("Six Knots","Six working knots and when to use each. The right knot is the one whose failure you can live with.","notes/six-knots.pdf"),
 doc("Ratchet Straps","How to use them, then every trick worth knowing.","notes/ratchet-straps.pdf"),
 doc("Sit-Down Forklift, Clutch Included","Controls, pre-use checks and driving a sit-down forklift, including clutch models.","notes/forklift-with-clutch.pdf"),
]),
nsec("engines",GEAR,"Engines & vehicles","Small engines on the jobsite, and the truck that gets you there.",[
 doc("First Pull: Small Gas Engines","Starting, running and looking after generators, plate compactors, demo saws and rammers: 2-stroke vs. 4-stroke, fuel mix, choke, flooding, troubleshooting and storage, with a quick card.","notes/first-pull-small-gas-engines.pdf"),
 doc("Driving Stick Shift","Pedals first, then starting, shifting, hills and stopping.","notes/driving-stick-shift.pdf"),
 doc("Jump-Starting a Battery","The cable sequence, then the checks before and after.","notes/jump-start-battery.pdf"),
]),
nsec("math",SIGMA,"Mathematics","Engineering math guides with worked examples and common traps.",[
 doc("Linear Algebra: A Deep Dive","Picture first, then vocabulary, procedure and boxed worked examples, with the usual traps.","notes/linear-algebra-deep-dive.pdf"),
 doc("Linear Algebra, Made Physical","Linear algebra taught through quantum mechanics and the experiments that confirmed it: bases, projections, eigenvalues, Hermitian and unitary matrices.","notes/linear-algebra-made-physical.pdf"),
 doc("Vector Calculus: A Working Guide","What each operator measures, the equation sheet, worked problems and traps; the big theorems as one idea.","notes/vector-calculus.pdf","color"),
 doc("The Circle, the Triangle, and the Derivative","Why the area of a circle is a triangle and its derivative is the circumference, one idea and one picture per page. Starts with Calculus I, repeats it in vector calculus, then goes past round shapes: insulation on duct, filling tanks, drops and bubbles, light spreading out, and scaling. Nine problems with answers. The white version saves ink.","notes/circle-triangle-derivative.pdf","color",[("White paper version","notes/circle-triangle-derivative-white.pdf")]),
 doc("Lagrange Multipliers in the Trades","Getting the best result under a limit, and what the multiplier tells you: budgets, the fastest route, parallel circuits, loading two chillers, tank shape, survey adjustment, crashing a schedule and forces in mechanics. Seven practice problems with answers.","notes/lagrange-multipliers.pdf"),
 doc("Differential Equations: A Deep Dive","Methods, pictures and worked examples, starting from the capacitor equation, and where people lose points.","notes/differential-equations.pdf"),
 doc("Laplace and Inverse Laplace Transforms","Turn a function of time into algebra in s, solve there and come back, with RLC, RC and RL circuit sections.","notes/laplace-transforms.pdf","duplex color"),
 doc("SVD & QM Eigenvectors","Singular value decomposition step by step, the same eigenvector machinery in quantum mechanics, and 12 practice problems with an answer key.","notes/svd-qm-eigenvectors.pdf"),
 doc("Powers Become Frequencies: Trigonometric Power Reduction","Why squaring a wave gives a constant plus a wave at twice the frequency, and what follows from it: the identities, integrals, RMS, dimmers, real and reactive power, three-phase, hot neutrals, rectifiers, stadia and Mohr's circle. Sixteen practice problems with worked answers and a formula sheet.","notes/trig-power-reduction.pdf","3rd edition · color"),
 doc("Integration by Parts","The formula, choosing u, the DI (tabular) method and the other shortcuts.","notes/integration-by-parts.pdf"),
 doc("Alternative Methods in Mathematics","Shortcuts classrooms often skip, from Algebra II through multivariable calculus.","notes/alternative-math-methods.pdf"),
]),
nsec("physics",'<circle cx="12" cy="12" r="2"/><ellipse cx="12" cy="12" rx="10" ry="4"/><ellipse cx="12" cy="12" rx="4" ry="10"/>',"Physics & programming","Constants, estimating habits and object-oriented Java.",[
 doc("Approximations, Constants & Conversions","Estimating habits (small angles, first-order expansions, dimensional analysis, propagating uncertainties), then physical constants, unit conversions, SI prefixes and derived units.","notes/approximations-constants-conversions.pdf"),
 doc("Object-Oriented Programming in Java: A Mechanical Guide","What classes, objects, inheritance and interfaces do in memory, with tanks, breakers and motors as the examples. The companion appendix has two complete sample programs: a panel of branch circuits, and GFCI, AFCI and dual-function breakers. The web app runs every example one line at a time and shows what changes in memory.","notes/oop-java-guide.pdf",more=[("Open web app","notes/oop-java-app.html"),("Appendix A: Panel programs","notes/oop-java-panel-programs.pdf")]),
]),
nsec("bio",FLASK,"Chemistry & biochemistry","Pre-med and organic chemistry memorization sheets.",[
 doc("Periodic Table (Short Form)","Name, symbol and mass for every element on one sheet.","notes/periodic-table-a3.pdf","A3 landscape"),
 doc("Acid Strength & pKa","A dozen anchor pKa values that let you predict organic mechanisms instead of memorizing them.","notes/pka-field-guide.pdf"),
 doc("Organic Chemistry: Short Guides","Nine short guides in teaching order: pKa, solvents, carbocations and radicals, SN1/SN2/E1/E2, spectroscopy, aromaticity, EAS, the carbonyl ladder and a reagent table.","notes/organic-chemistry-short-guides.pdf","duplex"),
 doc("Modern Organic Synthesis","What working chemists use now, and why: the classics that survived, cross-coupling, metathesis, asymmetric and organocatalysis, C–H functionalization, photoredox and electrochemistry, click chemistry, enzymes, flow and skeletal editing. Drawn reaction schemes, a guide to choosing a method, a comparison table and a 16-question quiz with answers.","notes/modern-organic-synthesis.pdf"),
 doc("Amino Acids: The 20 Structures","Letter, code, name and side chain for all 20, drawn as at pH 7.","notes/amino-acids.pdf"),
 doc("Biochemistry: Short Guides","Six short guides: side-chain pKas, enzyme inhibition, coenzymes, energy currency, committed steps and the genetic code.","notes/biochemistry-short-guides.pdf","duplex"),
 doc("Metabolic Pathways","Structure after every step: glycolysis, citric acid cycle and more, with enzyme, cofactors and reaction type on each card.","notes/metabolic-pathways.pdf"),
 doc("More Metabolic Pathways","The rest of a Lehninger-style course, plus pathways that come back in physiology, pharmacology and boards.","notes/more-metabolic-pathways.pdf"),
 doc("Oxidative Phosphorylation","How the electron transport chain pumps protons and ATP synthase spends them.","notes/oxidative-phosphorylation.pdf"),
]),
nsec("lang",GLOBE,"Languages","Characters, idioms, grammar and etiquette across East Asian and European languages.",[
 doc("Chinese Character Components","74 meaning parts and 105 sound families from the ~2,000 most common characters, simplified with traditional.","notes/chinese-components-jyutping.pdf","pinyin + Jyutping",[("Pinyin-only version","notes/chinese-components.pdf")]),
 doc("Chinese Character Components, Sheet 2","Components Sheet 1 left out, plus meaning parts and sound families for characters ranked 2,001–4,000.","notes/chinese-components-sheet-2.pdf"),
 doc("600 Common Chinese Characters","Simplified and traditional, pinyin and Jyutping, how each is built, plus 400 common words and the sound families.","notes/600-common-chinese-characters.pdf"),
 doc("1,000 Chinese Idioms (Chengyu)","Ranked by how often they appear in Chinese: simplified and traditional, pinyin and Jyutping, literal meaning, English gloss, origin story and an example sentence, plus whether Japanese, Korean and Vietnamese share each one. A Method sheet explains the scores.","notes/chinese-idioms-1000.xlsx","Excel workbook"),
 doc("Mandarin & Cantonese Word Order","The sentence template built up slot by slot in both languages, and where Cantonese order differs from Mandarin.","notes/mandarin-cantonese-word-order.pdf"),
 doc("Japanese & Korean Sentence Structure","Side-by-side sentence patterns in polite forms: verb last, postpositions, head-final clauses.","notes/japanese-korean-sentence-structure.pdf"),
 doc("Forms of Address","Cut-out cards on honorifics, kinship terms and diminutives: Japanese, Korean, Vietnamese, Cantonese, Turkish, Spanish, Portuguese, Slavic, French and British English.","notes/forms-of-address-cards.pdf"),
]),
nsec("writing",PEN,"Writing & rhetoric","How classical and French schooling teach sentences, paragraphs and arguments.",[
 doc("The Cicero Method","How Europe learned to build a sentence, a paragraph and an argument, explained in plain modern English.","notes/cicero-method.pdf","2nd edition"),
 doc("The English Ciceronians: Study Guide","How Johnson, Gibbon, Burke, Addison, Swift, Hume, Smith and Goldsmith built their prose.","notes/english-ciceronians-guide.pdf"),
 doc("The English Ciceronians: A Reader","Thirty-four passages from the 18th-century masters, set out for reading aloud and marking up.","notes/english-ciceronians-reader.pdf"),
 doc("From Choppy to Polished","Writing formal French for English speakers: long sentences, nominalization and connectors.","notes/from-choppy-to-polished-french.pdf"),
 doc("French School Essay Methods, Translated","Dissertation, commentaire, explication linéaire and contraction, from Eduscol guidance and teacher handouts.","notes/french-school-essay-methods.pdf","2nd edition"),
]),
nsec("kitchen",KNIFE,"Kitchen & butchery","Breaking big, cheaper cuts down at home, joint by joint and seam by seam.",[
 doc("Breaking Down a Whole Chicken","Three ways to cut one bird: French off the frame, American at the joints, and the Cantonese bone-in chop rebuilt on the platter. Every cut drawn, with French names, Chinese characters and Jyutping.","notes/chicken-breakdown.pdf"),
 doc("Breaking Down Five Big Cuts","Pork loin, pork belly, bottom sirloin butt, pork shoulder and beef chuck roll, from the vacuum bag to labeled packages: finding seams, reading the grain, wrapping, cooking temperatures and a yield sheet.","notes/meat-cutting-five-big-cuts.pdf"),
]),
nsec("fitness",DUMBBELL,"Fitness","Strength training and back care, with drawings of every move.",[
 doc("Kettlebell Field Guide","Core, posture and shoulder strength for overhead work, redrawn with step-by-step figures that shade the working muscles: 15 kettlebell moves ranked, 8 bodyweight moves, a chart of which move works what, safety notes for the back and rotator cuff, and a 3-day week with a log. After disc surgery, get cleared by your surgeon or physical therapist first.","notes/kettlebell-field-guide.pdf"),
 doc("Barbell Field Guide","Six big lifts step by step: back squat, deadlift, bench press, barbell row, overhead press and pull-up. Muscles shaded on every figure, common faults and fixes, easier versions, three add-ons, rack safety, plate-loading and warm-up tables, and a two-workout plan with a back-friendly version. After disc surgery, get cleared by your surgeon or physical therapist first.","notes/barbell-field-guide.pdf"),
 doc("Lower Back Exercise Package","Exercises for the lower back and spine: a neurosurgeon's handout redrawn, with what each move is for, then Stuart McGill's Big Three step by step, hip stretches, nerve flossing, walking, what to leave out, a combined program and a four-week log. A prevention section adds kettlebells and weights: lift-by-lift steps, starting weights, a twelve-week plan and a lifting log. General education, not a prescription: after disc surgery, get your surgeon's approval first, especially before lifting.","notes/lower-back-exercises.pdf"),
]),
nsec("misc",BULB,"Games, art, sayings & memory aids","Table games, paint mixing, sayings, story tropes and mnemonics.",[
 doc("Table Games of the World","Rules and beginner strategy for 19 games, in pull-out chapters. Cards: Scopa, Durak, Big Two, cribbage, Truco, Belote, Tysiacha, piquet and gin rummy. Tiles and dice: dominoes, mahjong and liar's dice. Boards: Ludo, backgammon, Tavli, Oware (mancala), Go, Xiangqi and carrom. Opens with how to choose a game, what to buy and the skills that carry over.","notes/table-games-of-the-world.pdf"),
 doc("Hong Kong Mahjong: A Complete Guide","The Cantonese game from the tiles up: setup, play, faan scoring with worked hands, strategy, card-game equivalents, history and table talk with Jyutping, plus practice problems, a quick reference and a score sheet.","notes/hong-kong-mahjong.pdf"),
 doc("Oil Paint Palettes for Skin Tones","A seven-tube starter palette and the four-tube Zorn palette: each paint from the tube and mixed with white, with pigment codes, plus light, mid-tone and shadow mixes for fair to deep skin.","notes/oil-paint-skin-tones.pdf"),
 doc("Sacred Sayings in Everyday Speech","Christian, Islamic, Hindu, Buddhist and Chinese sayings that live on in everyday speech, compared by region, by shared idea and across ten topics such as luck, money and guests, with a chapter on Kant and top-50 lists for four religions. Clickable contents and bookmarks. A companion to What the Idioms Say.","notes/sacred-sayings-everyday-speech.pdf"),
 doc("Romance Tropes Around the World","The familiar love-story patterns and which ones each region leans on: how couples meet, what keeps them apart, the few real counts that exist, ratings for 17 regions from Korea to Latin America, and a typical story and example titles for each. The ratings are an AI's judgment of popular fiction, not measured data.","notes/romance-tropes.pdf"),
 doc("Morse Code Cards","Cut-out flash cards in Koch order for learning by sound.","notes/morse-code-cards.pdf"),
 doc("NATO Phonetic Alphabet","A four-scene story mnemonic for Alfa through Zulu.","notes/nato-alphabet-story.pdf"),
 doc("Misleading Names","Terms in math, statistics, physics, electricity, chemistry, biology and earth science whose names point the wrong way.","notes/misleading-names.pdf"),
]),
]
JUMP='<nav aria-label="Sections" style="display:flex;flex-wrap:wrap;gap:8px">'+''.join('<a href="#%s" style="display:inline-flex;align-items:center;min-height:36px;padding:0 12px;border-radius:99px;border:1px solid #B7C0CC;background:#FFFFFF;color:#1C2430;font-size:13px;font-weight:600;text-decoration:none">%s</a>'%re.search(r'<h2 id="([^"]+)".*?</svg>(.*?)</h2>',x,re.S).groups() for x in NS)+'</nav>'
NS=[addkw(x) for x in NS]
npage=page.split('<header',1)[0].replace('<title>Allen Quach — Certifications</title>','<title>Allen Quach — Field Library</title>')+f"""<header style="background:#1C2430;color:#FFFFFF;padding:40px 24px 32px">
<div style="max-width:1120px;margin:0 auto;display:flex;flex-direction:column;gap:12px">
<div style="font-size:13px;font-weight:600;letter-spacing:0.12em;text-transform:uppercase;color:#C9D3E0">Field library</div>
<h1 style="margin:0;font-size:36px;line-height:1.1;font-weight:700">Allen Quach</h1>
<p style="margin:0;font-size:17px;line-height:1.5;color:#DCE3EC">Trade books, quick-reference sheets and jobsite field notes, plus study guides in math, science, languages and writing.</p>
<div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:12px">
<a href="index.html" style="{BTNH};background:#FFFFFF;color:#1C2430">← Certifications</a>
</div>
{SEARCH_BOX}</div></header>
<main style="max-width:1120px;margin:0 auto;padding:40px 24px 0;display:flex;flex-direction:column;gap:40px">
{JUMP}
{"".join(NS)}
<footer style="border-top:1px solid #D8DDE4;padding-top:20px;font-size:13px;line-height:1.5;color:#4A5565">Made for my own study; check against your course materials. Last updated January 2027.</footer>
</main>{SEARCH_JS}</div></body></html>
"""
if __name__=='__main__':
    open(os.path.join(OUT,'notes.html'),'w').write(npage)
