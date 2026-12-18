#!/usr/bin/env python3
"""Writes the wedding guides for couples (Taglish under guides/<slug>/, English under guides/en/<slug>/).
Run from the repo root:  python3 tools/wedding_guides.py && python3 tools/dunong_bar.py . agapay
Every page carries a shared sub-navigation of the 8 guides, inline reference marks like [1], and a
"Mga sanggunian / Sources" list of the official sources behind each claim. Checked: 15 December 2026."""
import json, os, re

B = 'https://agapay.dunong.org'
CHECKED_TL = 'Disyembre 15, 2026'
CHECKED_EN = 'December 15, 2026'

FAM = re.search(r'<!-- dunong-family -->.*?<!-- /dunong-family -->', open('id/index.html', encoding='utf-8').read(), re.S).group(0)
_src = open('guides/crasm-solemnizing-officer/index.html', encoding='utf-8').read()
CSS = _src[_src.index('<style>'):_src.index('</style>') + 8]
LFOOT = re.search(r'<!--lfoot-->.*?<!--/lfoot-->', _src, re.S).group(0)
LAN = re.search(r'<!--lan-->.*?<!--/lan-->', _src, re.S).group(0)

# Wide tables scroll sideways on phones instead of running off the screen (tools/parts/table-scroll.txt).
TSCROLL = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'parts', 'table-scroll.txt'), encoding='utf-8').read().strip()
def tscroll(html):
    return html.replace('<!--lan-->', TSCROLL + '\n<!--lan-->', 1) if '<table' in html and TSCROLL not in html else html

EXTRA_CSS = '''<style>
.wnav{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 22px;padding:0;list-style:none}
.wnav li a,.wnav li b{display:inline-block;padding:7px 13px;border-radius:999px;border:1px solid var(--line);background:var(--card);font-size:14.5px;font-weight:600;text-decoration:none;color:var(--ink)}
.wnav li b{background:var(--mat);border-color:var(--mat);color:#2b2414}
.wnav li a:hover{border-color:var(--acd)}
a.ref{font-size:.72em;vertical-align:super;text-decoration:none;font-weight:700;color:var(--acd);margin-left:1px}
.srcs{font-size:15px;color:var(--soft)}.srcs li{margin:6px 0}.srcs li a{word-break:break-word}
.tl{border-left:4px solid var(--mat);padding:2px 0 2px 16px;margin:18px 0}.tl h3{margin:0 0 2px;font-size:18px}.tl p{margin:0 0 6px}
table.rq{width:100%;border-collapse:collapse;font-size:15.5px;margin:12px 0}table.rq th,table.rq td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}table.rq th{background:var(--card)}
.warn{border:1px solid var(--line);border-left:4px solid var(--red);border-radius:12px;padding:12px 16px;margin:16px 0;background:var(--card)}
.dlbox{display:flex;flex-wrap:wrap;gap:10px;align-items:center;border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin:0 0 18px;background:var(--card)}.dlbox b{flex:1 1 220px}.dlbox a{display:inline-block;padding:8px 14px;border-radius:999px;background:var(--mat);color:#2b2414;text-decoration:none;font-weight:600;font-size:14.5px}
.tip{border:1px solid var(--line);border-left:4px solid var(--acd);border-radius:12px;padding:12px 16px;margin:16px 0;background:var(--card)}
</style>'''

# ---------- the official sources (one list, numbered per page in order of first use) ----------
SOURCES = {
 'fc':   ("Family Code of the Philippines (Executive Order No. 209, 1987), Title I, Articles 1–54", "https://www.officialgazette.gov.ph/1987/07/06/executive-order-no-209-s-1987/", "Official Gazette; full text also at lawphil.net", "https://lawphil.net/executive/execord/eo1987/eo_209_1987.html"),
 'lgc':  ("Local Government Code of 1991 (RA 7160), Sec. 444(b)(1)(xviii) and Sec. 455(b)(1)(xviii): mayors may solemnize marriages", "https://region5.dilg.gov.ph/camarinessur/wp-content/uploads/2018/05/LGC-Book-III.pdf", "DILG copy", None),
 'rprh': ("Responsible Parenthood and Reproductive Health Act (RA 10354), Sec. 15, Certificate of Compliance", "https://lawphil.net/statutes/repacts/ra2012/ra_10354_2012.html", "lawphil.net", None),
 'pmoc': ("PSA Memorandum Circular No. 2020-14: Supplemental guidelines to JMC No. 1, s. 2018, the Revised Pre-Marriage Orientation and Counseling (PMOC) Program Implementing Guidelines", "https://psa.gov.ph/system/files/nccrvs/MC%2520NO.%25202020-14.pdf", "psa.gov.ph", None),
 'ra11596': ("RA 11596, An Act Prohibiting the Practice of Child Marriage (2021)", "https://lawphil.net/statutes/repacts/ra2021/ra_11596_2021.html", "lawphil.net; summary at the Philippine Commission on Women", "https://pcw.gov.ph/republic-act-11596-an-act-prohibiting-the-practice-of-child-marriage-and-imposing-penalties-for-violations-thereof/"),
 'ra11909': ("RA 11909, Permanent Validity of the Certificates of Live Birth, Death, and Marriage Act (2022)", "https://lawphil.net/statutes/repacts/ra2022/ra_11909_2022.html", "lawphil.net; PSA IRR", "https://psa.gov.ph/system/files/nccrvs/IRR-of-RA-1-1909-Permanent-Validity-of-the-Certificates-of-Live-Birth-Death-and-Marriage-Act.pdf"),
 'cenomar': ("PSA: Certificate of No Marriage Record (CENOMAR), what it is and what to give when requesting", "https://psa.gov.ph/cenomar", "psa.gov.ph", None),
 'psa-appt': ("PSA Public Advisory 26CRS01-0546 (March 2026): appointment system fully implemented at all CRS outlets from 23 March 2026; booking is free at appointment.psa.gov.ph", "https://psa.gov.ph/content/public-advisory-109", "psa.gov.ph", None),
 'psa-fees': ("PSA Citizen’s Charter (civil registration services): ₱155 per copy of birth, marriage or death certificate; ₱210 per CENOMAR at CRS outlets", "http://rssoarmm.psa.gov.ph/civil-registration/citizens-charter", "psa.gov.ph (RSSO BARMM); same fees in the CRS Appointment System terms", "https://psahelpline.ph/psa-online"),
 'psa-online': ("PSAHelpline.ph (PSA-authorized online ordering and delivery): ₱365 per birth, marriage or death certificate; ₱420 per CENOMAR, delivered", "https://psahelpline.ph/psa-online", "psahelpline.ph", None),
 'psa-wait': ("PSA Serbilis FAQ: a marriage registered in Metro Manila is available at PSA after at least 2–4 months; outside Metro Manila, at least 6 months", "https://psaserbilis.com.ph/Census/GetFaQs", "psaserbilis.com.ph (PSA online channel)", None),
 'qc':   ("Quezon City Civil Registry Department: marriage license application requirements, ₱250 filing fee, release on the 11th day, and Certificate of Marriage registration", "https://quezoncity.gov.ph/departments/city-civil-registry-department/", "quezoncity.gov.ph (an example LGU; fees and forms differ per city or municipality)", None),
 'pasig': ("Pasig City: Requirements for Marriage License Application (example of a city asking for a CENOMAR issued within 6 months)", "https://assets.pasigcity.gov.ph/storage/downloadables/2022/10/07/633fbf87682e91665122183632bf917311f91663826199REQUIREMENTS%20FOR%20MARRIAGE%20LICENSE%20APPLICATION-converted2020105_224942.pdf", "pasigcity.gov.ph", None),
 'cathedral': ("Manila Cathedral: Wedding Requirements (Catholic)", "https://manilacathedral.com.ph/wedding_requirements", "manilacathedral.com.ph; every parish or diocese may add its own rules", None),
 'usemb': ("U.S. Embassy in the Philippines: Notarial services, Affidavit of Legal Capacity to Contract Marriage", "https://ph.usembassy.gov/services/notarials/", "ph.usembassy.gov; April 2021 notice on local notarization under PSA MC 2021-004", "https://ph.usembassy.gov/message-for-u-s-citizens-change-in-notarization-requirements-for-legal-capacity-to-contract-marriage/"),
 'dfa':  ("DFA: passport requirements for adults (married women using the spouse’s surname present the PSA marriage certificate) and the one-time reversion to the maiden name under RA 11983", "https://consular.dfa.gov.ph/adult-new/", "dfa.gov.ph", "https://dfa.gov.ph/dfa-news/statements-and-advisoriesupdate/36308-applicants-reversion-to-their-maiden-name-under-the-new-philippine-passport-act"),
 'civ':  ("Civil Code of the Philippines (RA 386), Article 370: a married woman’s surname options", "https://lawphil.net/statutes/repacts/ra1949/ra_386_1949.html", "lawphil.net", None),
 'sss':  ("SSS Form E-4, Member Data Change Request: change of civil status from single to married needs the marriage certificate", "https://www.sss.gov.ph/wp-content/uploads/2024/10/E4-Member-Data-Change-Request.pdf", "sss.gov.ph", None),
 'bir':  ("BIR: Checklist of Documentary Requirements, change in civil status (BIR Form 1905 and the marriage contract)", "https://web-services.bir.gov.ph/eappointment/files/checklist_of_documentary_requirements.pdf", "bir.gov.ph", None),
 'crasm': ("Dunong Agapay: How to get a CRASM (PSA registration of a pastor as solemnizing officer)", "/guides/crasm-solemnizing-officer/", "agapay.dunong.org", None),
}

def refs(body, lang):
    """Replace {{R:key}} marks with numbered [n] links and append the sources list."""
    order = []
    def rep(m):
        k = m.group(1)
        if k not in order: order.append(k)
        n = order.index(k) + 1
        return f'<a class="ref" href="#src-{k}" aria-label="source {n}">[{n}]</a>'
    body = re.sub(r'\{\{?R:([a-z0-9-]+)\}\}?', rep, body)
    items = []
    for k in order:
        t, u, note, u2 = SOURCES[k]
        extra = f' · <a href="{u2}" rel="noopener">{"also" if lang=="en" else "tingnan din"}</a>' if u2 else ''
        items.append(f'<li id="src-{k}"><a href="{u}" rel="noopener">{t}</a> <span>({note})</span>{extra}</li>')
    head = 'Mga sanggunian' if lang == 'fil' else 'Sources'
    intro = ('Opisyal na batas at government pages lang ang pinagbasehan. Kung may link na hindi na gumagana, i-search ang pamagat sa website ng ahensya.' if lang == 'fil'
             else 'Only the law and official government pages were used. If a link stops working, search the title on the agency’s website.')
    body += f'\n<h2 id="sources">{head}</h2><p class="note">{intro}</p><ol class="srcs">{"".join(items)}</ol>'
    return body

# ---------- the 8 guides ----------
GUIDES = [
 ('wedding-philippines-guide',       'Paano magpakasal sa Pilipinas',            'How to get married in the Philippines'),
 ('wedding-timeline',                'Timeline ng paghahanda',                   'Preparation timeline'),
 ('marriage-license-requirements',   'Requirements ng marriage license',         'Marriage license requirements'),
 ('wedding-checklist',               'Checklist',                                'Checklist'),
 ('civil-wedding-philippines',       'Civil wedding',                            'Civil wedding'),
 ('church-wedding-requirements',     'Church wedding',                           'Church wedding'),
 ('after-the-wedding',               'Pagkatapos ng kasal',                      'After the wedding'),
 ('wedding-faq-philippines',         'FAQ',                                      'FAQ'),
]

def wnav(slug, lang):
    items = []
    for s, tl, en in GUIDES:
        label = tl if lang == 'fil' else en
        href = f'/guides/{s}/' if lang == 'fil' else f'/guides/en/{s}/'
        items.append(f'<li><b>{label}</b></li>' if s == slug else f'<li><a href="{href}">{label}</a></li>')
    lab = 'Mga gabay sa kasal' if lang == 'fil' else 'Wedding guides'
    return f'<nav aria-label="{lab}"><ul class="wnav">{"".join(items)}</ul></nav>'

def g(slug, lang):
    return f'/guides/{slug}/' if lang == 'fil' else f'/guides/en/{slug}/'

HEAD = '''<!DOCTYPE html>
<!-- Made by Dunong (https://dunong.org). Free to use and share. Keep the visible "Made by Dunong" credit and do not sell it. -->
<html lang="{lang}">
<head>
<meta charset="utf-8">
<link rel="icon" href="/favicon.ico?v=dl" sizes="48x48"><link rel="icon" href="/favicon.svg?v=dl" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v=dl"><meta name="theme-color" content="#e3c786">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}"><link rel="alternate" hreflang="fil" href="{B}/guides/{SLUG}/"><link rel="alternate" hreflang="en" href="{B}/guides/en/{SLUG}/"><link rel="alternate" hreflang="x-default" href="{B}/guides/{SLUG}/">
<meta property="og:type" content="article"><meta property="og:site_name" content="Dunong Agapay">
<meta property="og:title" content="{h1}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{B}/guides/img/kasal-og.png"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&family=Lora:ital@0;1&display=swap" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&family=Lora:ital@0;1&display=swap"></noscript>
{css}
{extra}
{lan}
</head>
<body>
<header class="hero">
 <div class="nav"><a href="/guides/">‹ {guides}</a><span class="lsw">{lsw} · <a class="made" href="https://dunong.org" target="_blank" rel="noopener">Made by Dunong</a></span></div>
 <small>{kicker}</small>
 <h1>{h1}</h1>
 <p>{lead}</p>
</header>
<main>
<article class="art">
{wnav}
{body}
<p class="note">{checked}</p>
</article>
</main>
{lfoot}
{fam}
</body>
</html>
'''

def page(slug, lang, title, desc, h1, lead, body, faq=None):
    url = f'{B}/guides/{slug}/' if lang == 'fil' else f'{B}/guides/en/{slug}/'
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc, "url": url, "inLanguage": lang,
           "dateModified": "2026-12-15",
           "author": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org"}, "publisher": {"@type": "Organization", "name": "Dunong Agapay", "url": B}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Dunong Agapay", "item": B + '/'}, {"@type": "ListItem", "position": 2, "name": "Guides" if lang == 'en' else "Mga gabay", "item": B + '/guides/'}, {"@type": "ListItem", "position": 3, "name": h1, "item": url}]}]
    if faq:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in faq]})
    lsw = (f'<b>Tagalog</b> · <a href="/guides/en/{slug}/" hreflang="en" lang="en">English</a>' if lang == 'fil'
           else f'<a href="/guides/{slug}/" hreflang="fil" lang="fil">Tagalog</a> · <b>English</b>')
    checked = (f'Huling na-check sa mga opisyal na source: {CHECKED_TL}. General na gabay ito, hindi legal advice. Magkaiba-iba ang bayad at forms ng bawat city o municipality, kaya kumpirmahin sa inyong Local Civil Registrar.' if lang == 'fil'
               else f'Last checked against the official sources: {CHECKED_EN}. This is a general guide, not legal advice. Fees and forms differ per city or municipality, so confirm with your Local Civil Registrar.')
    return tscroll(HEAD.format(lang=lang, title=title, desc=desc, url=url, B=B, SLUG=slug, h1=h1, ld=json.dumps(ld, ensure_ascii=False), css=CSS, extra=EXTRA_CSS, lan=LAN,
                       guides='Mga gabay' if lang == 'fil' else 'Guides', lsw=lsw, kicker='Gabay · Kasal sa Pilipinas' if lang == 'fil' else 'Guide · Weddings in the Philippines',
                       lead=lead, wnav=wnav(slug, lang), body=refs(body, lang), checked=checked, lfoot=LFOOT, fam=FAM))

def faq_html(faq):
    return ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in faq)

def write(slug, tl, en):
    os.makedirs(f'guides/{slug}', exist_ok=True); os.makedirs(f'guides/en/{slug}', exist_ok=True)
    open(f'guides/{slug}/index.html', 'w', encoding='utf-8').write(page(slug, 'fil', *tl))
    open(f'guides/en/{slug}/index.html', 'w', encoding='utf-8').write(page(slug, 'en', *en))
    print('wrote', slug)

# =====================================================================================
# 1. HUB: Paano magpakasal sa Pilipinas / How to get married in the Philippines
# =====================================================================================
TL = f'''
<nav class="toc" aria-label="Laman"><b>Laman ng gabay</b><a href="#apat">Ang 4 na hakbang</a><a href="#kailangan">Ano ang kailangan sa batas</a><a href="#civil-church">Civil o church?</a><a href="#gastos">Magkano sa gobyerno</a><a href="#gabay">Ang mga gabay</a></nav>
<p>Para sa mga ikakasal: ito ang simpleng mapa ng buong proseso ng kasal sa Pilipinas, mula sa pagkuha ng PSA papers hanggang sa PSA marriage certificate pagkatapos ng kasal. Batay lahat sa Family Code at sa mga opisyal na page ng PSA, LGU at iba pang ahensya, at may link sa bawat source. Gamitin ang mga button sa itaas para tumalon sa timeline, requirements, checklist o FAQ.</p>
<h2 id="apat">1. Ang 4 na hakbang ng kasal</h2>
<div class="tl"><h3>Hakbang 1: Ihanda ang PSA documents</h3><p>PSA birth certificate at CENOMAR ng bawat isa. Kung dati nang kasal, PSA marriage certificate na may annotation o death certificate ng dating asawa.{{R:cenomar}}</p></div>
<div class="tl"><h3>Hakbang 2: Seminar at mga sertipiko</h3><p>Pre-Marriage Orientation and Counseling (PMOC) sa city o municipal hall para makuha ang Certificate of Compliance, na kailangan bago ilabas ang marriage license.{{R:rprh}}{{R:pmoc}} Kung 18–25 ang isa sa inyo, may dagdag na parental consent o advice at marriage counseling.{{R:fc}}</p></div>
<div class="tl"><h3>Hakbang 3: Marriage license sa Local Civil Registrar</h3><p>Mag-apply sa city o municipality kung saan nakatira ang kahit isa sa inyo. Ipo-post ang application nang 10 araw, saka ilalabas ang license. Valid ito nang 120 araw kahit saan sa Pilipinas.{{R:fc}}</p></div>
<div class="tl"><h3>Hakbang 4: Ang kasal at ang registration</h3><p>Ikakasal kayo ng judge, mayor, o pastor/pari na rehistrado sa PSA, sa harap ng dalawang witness na nasa legal na edad. Ipapasa ng nagkasal ang marriage certificate sa Local Civil Registrar sa loob ng 15 araw, at makukuha ninyo ang PSA copy pagkalipas ng ilang buwan.{{R:fc}}{{R:psa-wait}}</p></div>
<div class="cta"><p>Gusto mo ng buong listahan na may petsa? Nasa timeline kung kailan gagawin ang bawat hakbang.</p><a class="btn" href="{g('wedding-timeline','fil')}">Buksan ang timeline ›</a></div>
<h2 id="kailangan">2. Ano ang kailangan ayon sa batas</h2>
<p>Ayon sa Family Code, dalawa ang <b>essential requisites</b> ng kasal: (1) legal capacity ng lalaki at babae, ibig sabihin 18 taong gulang pataas at walang legal impediment, at (2) consent na malayang ibinigay sa harap ng solemnizing officer. Tatlo naman ang <b>formal requisites</b>: (1) awtoridad ng nagkakasal, (2) valid na marriage license, maliban sa ilang exemption, at (3) seremonya kung saan personal ninyong sasabihin sa harap ng nagkakasal at ng dalawang witness na tinatanggap ninyo ang isa’t isa bilang mag-asawa.{{R:fc}}</p>
<p>Kapag kulang ang alinman sa mga ito, void ang kasal mula sa simula, kaya mahalaga ang license at ang awtoridad ng nagkakasal.{{R:fc}} Kahit may pahintulot ng magulang, void ang kasal kung wala pang 18 ang isa sa ikakasal, at krimen na ang child marriage sa ilalim ng RA 11596.{{R:fc}}{{R:ra11596}}</p>
<h2 id="civil-church">3. Civil o church wedding?</h2>
<p>Pareho ang legal na bisa. Pareho ring kailangan ang marriage license mula sa Local Civil Registrar, dahil requirement ito ng batas at hindi ng simbahan.{{R:fc}} Ang pinagkaiba ay kung sino ang magkakasal at ang dagdag na requirements:</p>
<table class="rq"><tr><th></th><th>Civil wedding</th><th>Church wedding</th></tr>
<tr><td>Nagkakasal</td><td>Judge (sa loob ng jurisdiction ng court), o mayor ng city/municipality{{R:fc}}{{R:lgc}}</td><td>Pari, pastor, minister, imam o rabbi na rehistrado sa PSA (may CRASM), sa loob ng awtoridad ng kanyang church, at kahit isa sa inyo ay kabilang sa church niya{{R:fc}}</td></tr>
<tr><td>Dagdag na requirements</td><td>Karaniwang wala, maliban sa hinihingi ng LGU</td><td>Itinatakda ng church: hal. baptismal at confirmation certificate, canonical interview, Pre-Cana, banns para sa Catholic{{R:cathedral}}; pre-marital counseling at membership para sa maraming evangelical church</td></tr>
<tr><td>Saan</td><td>Office ng judge o mayor; sa ibang venue kung may notarized Affidavit of Request for Change of Venue{{R:fc}}</td><td>Church, chapel o temple; sa ibang venue kung may notarized Affidavit of Request for Change of Venue{{R:fc}}</td></tr></table>
<p>Detalye sa <a href="{g('civil-wedding-philippines','fil')}">Civil wedding</a> at <a href="{g('church-wedding-requirements','fil')}">Church wedding</a>.</p>
<h2 id="gastos">4. Magkano ang babayaran sa gobyerno</h2>
<ul>
<li><b>PSA birth certificate:</b> ₱155 bawat kopya sa PSA outlet (kailangan ng libreng appointment sa appointment.psa.gov.ph); ₱365 kung ipapadala sa bahay mula sa PSAHelpline.ph.{{R:psa-fees}}{{R:psa-appt}}{{R:psa-online}}</li>
<li><b>CENOMAR:</b> ₱210 sa outlet; ₱420 kung ipapadala.{{R:psa-fees}}{{R:psa-online}}</li>
<li><b>PMOC / Certificate of Compliance:</b> libre ayon sa batas.{{R:rprh}}</li>
<li><b>Marriage license:</b> itinatakda ng LGU; halimbawa, ₱250 sa Quezon City.{{R:qc}} Libre ang license para sa indigent.{{R:fc}}</li>
<li><b>Registration ng marriage certificate:</b> maliit na bayad sa LCR; hal. ₱30 sa Quezon City.{{R:qc}}</li>
</ul>
<p>Hiwalay ang bayad ng church, reception at iba pang gastusin ng kasal mismo.</p>
<h2 id="gabay">5. Ang mga gabay sa serye</h2>
<div class="dlbox"><b>Printable (PDF, Letter):</b><a href="/guides/downloads/kasal-timeline-tl.pdf">Timeline · Tagalog</a><a href="/guides/downloads/kasal-timeline-en.pdf">Timeline · English</a><a href="/guides/downloads/kasal-requirements-tl.pdf">Requirements · Tagalog</a><a href="/guides/downloads/kasal-requirements-en.pdf">Requirements · English</a></div>
<ul>
<li><a href="{g('wedding-timeline','fil')}"><b>Timeline ng paghahanda</b></a>: 12 buwan hanggang sa araw ng kasal, kasama kung kailan dapat mag-apply ng license para hindi mag-expire.</li>
<li><a href="{g('marriage-license-requirements','fil')}"><b>Requirements ng marriage license</b></a>: lahat ng papeles, kasama ang mga espesyal na kaso (18–25, balo, annulled, foreigner, OFW).</li>
<li><a href="{g('wedding-checklist','fil')}"><b>Checklist</b></a>: isang pahina na puwedeng i-print at tsekan.</li>
<li><a href="{g('civil-wedding-philippines','fil')}"><b>Civil wedding</b></a>: paano magpakasal sa judge o mayor.</li>
<li><a href="{g('church-wedding-requirements','fil')}"><b>Church wedding</b></a>: Catholic at evangelical/Protestant requirements, at ang CRASM ng pastor.</li>
<li><a href="{g('after-the-wedding','fil')}"><b>Pagkatapos ng kasal</b></a>: registration, PSA marriage certificate, apelyido, SSS, BIR at passport.</li>
<li><a href="{g('wedding-faq-philippines','fil')}"><b>FAQ</b></a>: mga madalas itanong.</li>
</ul>
<div class="tip"><b>Para sa pastor:</b> kung ikaw ang magkakasal, kailangan mo ng valid na CRASM mula sa PSA. Nasa <a href="/guides/crasm-solemnizing-officer/">gabay sa CRASM</a> ang proseso at may libreng document maker.{{R:crasm}}</div>
'''
EN = f'''
<nav class="toc" aria-label="Contents"><b>In this guide</b><a href="#four">The 4 steps</a><a href="#law">What the law requires</a><a href="#civil-church">Civil or church?</a><a href="#cost">Government fees</a><a href="#guides">The guides</a></nav>
<p>For couples about to marry: a simple map of the whole process in the Philippines, from getting your PSA papers to receiving the PSA marriage certificate after the wedding. Everything is based on the Family Code and the official pages of the PSA, local governments and other agencies, with a link to every source. Use the buttons above to jump to the timeline, requirements, checklist or FAQ.</p>
<h2 id="four">1. The 4 steps of getting married</h2>
<div class="tl"><h3>Step 1: Prepare your PSA documents</h3><p>A PSA birth certificate and a CENOMAR for each of you. If either was married before, the annotated PSA marriage certificate or the death certificate of the former spouse.{{R:cenomar}}</p></div>
<div class="tl"><h3>Step 2: Seminar and certificates</h3><p>Pre-Marriage Orientation and Counseling (PMOC) at the city or municipal hall, to get the Certificate of Compliance required before a marriage license can be issued.{{R:rprh}}{{R:pmoc}} If either of you is 18–25, parental consent or advice and marriage counseling are added.{{R:fc}}</p></div>
<div class="tl"><h3>Step 3: Marriage license at the Local Civil Registrar</h3><p>Apply in the city or municipality where either of you lives. The application is posted for 10 days, then the license is released. It is valid for 120 days anywhere in the Philippines.{{R:fc}}</p></div>
<div class="tl"><h3>Step 4: The wedding and the registration</h3><p>You are married by a judge, a mayor, or a priest or pastor registered with the PSA, before two witnesses of legal age. The officiant files the marriage certificate with the Local Civil Registrar within 15 days, and your PSA copy becomes available after a few months.{{R:fc}}{{R:psa-wait}}</p></div>
<div class="cta"><p>Want the full list with dates? The timeline says when to do each step.</p><a class="btn" href="{g('wedding-timeline','en')}">Open the timeline ›</a></div>
<h2 id="law">2. What the law requires</h2>
<p>Under the Family Code, marriage has two <b>essential requisites</b>: (1) the legal capacity of the man and the woman, meaning 18 or older with no legal impediment, and (2) consent freely given in the presence of the solemnizing officer. It has three <b>formal requisites</b>: (1) the authority of the solemnizing officer, (2) a valid marriage license, except in a few exempt cases, and (3) a ceremony where you personally declare before the officiant and two witnesses that you take each other as husband and wife.{{R:fc}}</p>
<p>If any of these is absent the marriage is void from the beginning, which is why the license and the officiant’s authority matter so much.{{R:fc}} Even with parental consent, a marriage is void if either party is under 18, and child marriage is now a crime under RA 11596.{{R:fc}}{{R:ra11596}}</p>
<h2 id="civil-church">3. Civil or church wedding?</h2>
<p>Both are equally valid in law. Both also need the marriage license from the Local Civil Registrar, because the license is required by the law, not by the church.{{R:fc}} The difference is who officiates and what extra requirements apply:</p>
<table class="rq"><tr><th></th><th>Civil wedding</th><th>Church wedding</th></tr>
<tr><td>Officiant</td><td>A judge (within the court’s jurisdiction) or the city or municipal mayor{{R:fc}}{{R:lgc}}</td><td>A priest, pastor, minister, imam or rabbi registered with the PSA (holding a CRASM), acting within the authority of his church, where at least one of you belongs to that church{{R:fc}}</td></tr>
<tr><td>Extra requirements</td><td>Usually none beyond what the LGU asks</td><td>Set by the church: e.g. baptismal and confirmation certificates, canonical interview, Pre-Cana and banns for Catholics{{R:cathedral}}; pre-marital counseling and membership in many evangelical churches</td></tr>
<tr><td>Where</td><td>The judge’s or mayor’s office; another venue with a notarized Affidavit of Request for Change of Venue{{R:fc}}</td><td>Church, chapel or temple; another venue with a notarized Affidavit of Request for Change of Venue{{R:fc}}</td></tr></table>
<p>Details in <a href="{g('civil-wedding-philippines','en')}">Civil wedding</a> and <a href="{g('church-wedding-requirements','en')}">Church wedding</a>.</p>
<h2 id="cost">4. What you pay the government</h2>
<ul>
<li><b>PSA birth certificate:</b> ₱155 per copy at a PSA outlet (book a free appointment at appointment.psa.gov.ph first); ₱365 delivered to your home from PSAHelpline.ph.{{R:psa-fees}}{{R:psa-appt}}{{R:psa-online}}</li>
<li><b>CENOMAR:</b> ₱210 at the outlet; ₱420 delivered.{{R:psa-fees}}{{R:psa-online}}</li>
<li><b>PMOC / Certificate of Compliance:</b> free by law.{{R:rprh}}</li>
<li><b>Marriage license:</b> set by the LGU; for example ₱250 in Quezon City.{{R:qc}} Free for indigent applicants.{{R:fc}}</li>
<li><b>Registration of the marriage certificate:</b> a small LCR fee; e.g. ₱30 in Quezon City.{{R:qc}}</li>
</ul>
<p>Church fees, the reception and the other costs of the wedding itself are separate.</p>
<h2 id="guides">5. The guides in this series</h2>
<div class="dlbox"><b>Printables (PDF, Letter):</b><a href="/guides/downloads/kasal-timeline-en.pdf">Timeline · English</a><a href="/guides/downloads/kasal-timeline-tl.pdf">Timeline · Tagalog</a><a href="/guides/downloads/kasal-requirements-en.pdf">Requirements · English</a><a href="/guides/downloads/kasal-requirements-tl.pdf">Requirements · Tagalog</a></div>
<ul>
<li><a href="{g('wedding-timeline','en')}"><b>Preparation timeline</b></a>: 12 months down to the wedding day, including when to apply for the license so it does not expire.</li>
<li><a href="{g('marriage-license-requirements','en')}"><b>Marriage license requirements</b></a>: every document, with the special cases (ages 18–25, widowed, annulled, foreigners, OFWs).</li>
<li><a href="{g('wedding-checklist','en')}"><b>Checklist</b></a>: one page to print and tick.</li>
<li><a href="{g('civil-wedding-philippines','en')}"><b>Civil wedding</b></a>: how to marry before a judge or mayor.</li>
<li><a href="{g('church-wedding-requirements','en')}"><b>Church wedding</b></a>: Catholic and evangelical/Protestant requirements, and the pastor’s CRASM.</li>
<li><a href="{g('after-the-wedding','en')}"><b>After the wedding</b></a>: registration, the PSA marriage certificate, surnames, SSS, BIR and passport.</li>
<li><a href="{g('wedding-faq-philippines','en')}"><b>FAQ</b></a>: frequently asked questions.</li>
</ul>
<div class="tip"><b>For pastors:</b> if you will officiate, you need a valid CRASM from the PSA. The <a href="/guides/en/crasm-solemnizing-officer/">CRASM guide</a> walks through the process and includes a free document maker.{{R:crasm}}</div>
'''
write('wedding-philippines-guide',
 ('Paano magpakasal sa Pilipinas: requirements, proseso at gastos (2026) · Gabay',
  'Ang buong proseso sa isang pahina: PSA papers, PMOC seminar, marriage license, civil o church wedding, at registration. May link sa bawat opisyal na source.',
  'Paano magpakasal sa Pilipinas: ang buong proseso sa isang pahina',
  'Apat na hakbang mula PSA papers hanggang PSA marriage certificate, ang hinihingi ng Family Code, civil o church, at magkano ang babayaran sa gobyerno. Para sa mga ikakasal.', TL),
 ('How to get married in the Philippines: requirements, process and fees (2026) · Guide',
  'The whole process on one page: PSA papers, the PMOC seminar, the marriage license, civil or church wedding, and registration. Linked to every official source.',
  'How to get married in the Philippines: the whole process on one page',
  'Four steps from PSA papers to the PSA marriage certificate, what the Family Code requires, civil or church, and what you pay the government. For couples about to marry.', EN))

# =====================================================================================
# 2. TIMELINE
# =====================================================================================
TL = f'''
<nav class="toc" aria-label="Laman"><b>Laman ng gabay</b><a href="#bakit">Bakit may timeline</a><a href="#12">9–12 buwan</a><a href="#6">4–6 buwan</a><a href="#3">2–3 buwan</a><a href="#1">1 buwan</a><a href="#araw">Araw ng kasal</a><a href="#after">Pagkatapos</a></nav>
<p>Tatlong petsa ang nagdidikta ng timeline ng kasal sa Pilipinas: <b>120 araw</b> lang ang validity ng marriage license{{R:fc}}, <b>10 araw</b> ang posting bago ito ilabas{{R:fc}}, at <b>6 na buwan</b> ang karaniwang hinihinging “freshness” ng CENOMAR sa maraming LCR{{R:pasig}}. Kaya ang license ang huli mong kukunin, hindi ang una. Narito ang timeline na umaayon sa mga petsang ito.</p>
<div class="dlbox"><b>I-print o i-download ang timeline (isang pahina, Letter):</b><a href="/guides/downloads/kasal-timeline-tl.pdf">PDF · Tagalog</a><a href="/guides/downloads/kasal-timeline-en.pdf">PDF · English</a></div>
<h2 id="bakit">Ang tatlong petsa na dapat tandaan</h2>
<ul>
<li><b>Huwag mag-apply ng license nang mas maaga sa 120 araw bago ang kasal.</b> Kapag lumipas ang 120 araw na hindi nagamit, automatic na kanselado ang license at uulitin ang lahat, kasama ang bayad.{{R:fc}}</li>
<li><b>Mag-apply nang hindi bababa sa 3–4 na linggo bago ang kasal.</b> Sampung araw ang posting, at sa ika-11 araw karaniwang inilalabas ang license.{{R:fc}}{{R:qc}} Kung 18–25 ang isa sa inyo at walang parental advice o counseling certificate, hindi ilalabas ang license hanggang 3 buwan pagkatapos ng posting.{{R:fc}}</li>
<li><b>Kunin ang CENOMAR nang malapit sa application.</b> Walang expiry sa batas ang PSA birth, marriage at death certificate dahil sa RA 11909{{R:ra11909}}, pero hindi sakop ng batas na iyon ang CENOMAR, at maraming LCR ang humihingi ng CENOMAR na issued sa loob ng 6 na buwan.{{R:pasig}}</li>
</ul>
<h2 id="12">9–12 buwan bago ang kasal</h2>
<ul class="chk">
<li>Pagkasunduan ang petsa, budget at kung civil o church wedding. Maagang nagkakaubusan ng schedule ang mga sikat na church.</li>
<li>Kumuha ng kopya ng PSA birth certificate ninyong dalawa at <b>basahing mabuti</b>: pangalan, spelling, petsa ng kapanganakan, pangalan ng magulang. Kapag may mali, ngayon pa lang ayusin, dahil buwan ang aabutin ng correction sa LCR.</li>
<li>Kung Catholic: humingi sa parish ng listahan ng requirements at i-reserve ang church. Kailangan ng bagong baptismal at confirmation certificate na may “For Marriage Purposes”, canonical interview, Pre-Cana at banns.{{R:cathedral}}</li>
<li>Kung evangelical o ibang church: makipag-usap sa pastor tungkol sa pre-marital counseling, membership at kung may valid CRASM siya.{{R:fc}}{{R:crasm}}</li>
<li>Kung foreigner ang isa sa inyo: tanungin ang embassy niya kung paano kumuha ng certificate of legal capacity o affidavit.{{R:fc}}{{R:usemb}}</li>
</ul>
<h2 id="6">4–6 na buwan bago</h2>
<ul class="chk">
<li>Mag-book ng appointment sa PSA (libre, sa appointment.psa.gov.ph) o mag-order online, para sa PSA birth certificate ng bawat isa.{{R:psa-appt}}{{R:psa-online}}</li>
<li>Kung dati nang kasal: kunin ang annotated PSA marriage certificate at ang court decision na may certificate of finality, o ang PSA death certificate ng dating asawa.{{R:fc}}{{R:qc}}</li>
<li>Catholic: simulan ang canonical interview at Pre-Cana; tandaang 6 na buwan ang validity ng baptismal at confirmation certificates sa maraming parish, kaya huwag masyadong maaga kunin.{{R:cathedral}}</li>
<li>Itanong sa city o municipal hall ang schedule ng PMOC seminar at kung ano ang dala.{{R:pmoc}}</li>
</ul>
<h2 id="3">2–3 buwan bago (sa loob ng 120 araw)</h2>
<ul class="chk">
<li>Kunin ang CENOMAR ng bawat isa (₱210 sa outlet, ₱420 kung ipapadala).{{R:psa-fees}}{{R:psa-online}}</li>
<li>Dumalo sa PMOC at kunin ang Certificate of Compliance (libre).{{R:rprh}} Kung 18–25 ang isa sa inyo, kunin din ang Certificate of Marriage Counseling.{{R:fc}}{{R:qc}}</li>
<li>18–21: ihanda ang parental consent; 21–25: ang parental advice. Personal na pupunta ang magulang o magpapa-notaryo ng affidavit.{{R:fc}}</li>
<li>Foreigner: kunin ang certificate of legal capacity o notarized affidavit.{{R:fc}}{{R:usemb}}</li>
<li><b>Mag-apply ng marriage license</b> sa LCR ng city o municipality kung saan nakatira ang isa sa inyo. Parehong personal na pupunta at pipirma sa sworn application.{{R:fc}}{{R:qc}}</li>
<li>Catholic: ipa-post ang banns sa parish ng bawat isa nang tatlong sunod na Linggo.{{R:cathedral}}</li>
</ul>
<h2 id="1">1 buwan bago</h2>
<ul class="chk">
<li>Kunin ang marriage license sa ika-11 araw o pagkatapos. Tingnan ang expiry na nakatatak dito.{{R:fc}}{{R:qc}}</li>
<li>Ibigay ang license sa judge, mayor o pastor/pari na magkakasal, kasama ang ibang papeles na hinihingi niya.</li>
<li>Pumili ng dalawang witness na nasa legal na edad (18 pataas).{{R:fc}}</li>
<li>Kung sa labas ng court, office ng mayor o church ang kasal (garden, hotel, bahay, venue): gumawa at pa-notaryo ang <b>Affidavit of Request for Change of Venue</b> na pirmado ninyong dalawa, at ibigay sa nagkakasal. Hihingin din ito ng LCR sa registration.{{R:fc}}{{R:qc}} Detalye sa <a href="{g('marriage-license-requirements','fil')}#venue">requirements</a>; may <a href="/change-of-venue/">libreng maker</a>.</li>
</ul>
<h2 id="araw">Araw ng kasal</h2>
<ul class="chk">
<li>Dalhin ang marriage license at valid IDs.</li>
<li>Pipirmahan ninyo, ng dalawang witness at ng nagkasal ang Certificate of Marriage (karaniwang 4 na kopya).{{R:fc}}{{R:qc}}</li>
<li>Itanong sa nagkasal kung kailan niya isusumite ang certificate sa LCR; obligasyon niyang gawin ito sa loob ng 15 araw.{{R:fc}}</li>
</ul>
<h2 id="after">Pagkatapos ng kasal</h2>
<ul class="chk">
<li>Pagkalipas ng 2–4 na linggo, kumuha ng certified copy ng marriage certificate sa LCR, para may magamit habang hinihintay ang PSA copy.</li>
<li>Pagkalipas ng 2–4 na buwan (Metro Manila) o 6 na buwan pataas (probinsya), mag-request ng PSA marriage certificate.{{R:psa-wait}}</li>
<li>I-update ang SSS, BIR, PhilHealth, Pag-IBIG, bangko at passport kung magpapalit ng apelyido ang babae.{{R:sss}}{{R:bir}}{{R:dfa}} Detalye sa <a href="{g('after-the-wedding','fil')}">Pagkatapos ng kasal</a>.</li>
</ul>
<div class="cta"><p>Nasa isang pahina ang lahat ng papeles na dadalhin sa LCR.</p><a class="btn" href="{g('marriage-license-requirements','fil')}">Requirements ng marriage license ›</a></div>
'''
EN = f'''
<nav class="toc" aria-label="Contents"><b>In this guide</b><a href="#why">Why a timeline</a><a href="#12">9–12 months</a><a href="#6">4–6 months</a><a href="#3">2–3 months</a><a href="#1">1 month</a><a href="#day">Wedding day</a><a href="#after">After</a></nav>
<p>Three dates shape a Philippine wedding timeline: the marriage license is valid for only <b>120 days</b>{{R:fc}}, it is posted for <b>10 days</b> before release{{R:fc}}, and many Local Civil Registrars want a CENOMAR issued within the last <b>6 months</b>{{R:pasig}}. So the license is the last thing you get, not the first. Here is a timeline built around those dates.</p>
<div class="dlbox"><b>Print or download the timeline (one page, Letter):</b><a href="/guides/downloads/kasal-timeline-en.pdf">PDF · English</a><a href="/guides/downloads/kasal-timeline-tl.pdf">PDF · Tagalog</a></div>
<h2 id="why">The three dates to remember</h2>
<ul>
<li><b>Do not apply for the license earlier than 120 days before the wedding.</b> An unused license is automatically cancelled after 120 days and you start over, fees included.{{R:fc}}</li>
<li><b>Apply at least 3–4 weeks before the wedding.</b> Posting takes 10 days and the license is usually released on the 11th day.{{R:fc}}{{R:qc}} If either of you is 18–25 and there is no parental advice or counseling certificate, the license is withheld until 3 months after the posting.{{R:fc}}</li>
<li><b>Get the CENOMAR close to the application.</b> PSA birth, marriage and death certificates no longer expire under RA 11909{{R:ra11909}}, but that law does not cover the CENOMAR, and many LCRs ask for one issued within 6 months.{{R:pasig}}</li>
</ul>
<h2 id="12">9–12 months before</h2>
<ul class="chk">
<li>Agree on the date, the budget and civil or church. Popular churches fill up early.</li>
<li>Get a copy of both PSA birth certificates and <b>read them carefully</b>: names, spelling, birth dates, parents’ names. Fix any error now, because a correction at the LCR takes months.</li>
<li>Catholic: ask the parish for its requirements and reserve the church. You will need fresh baptismal and confirmation certificates marked “For Marriage Purposes”, a canonical interview, Pre-Cana and banns.{{R:cathedral}}</li>
<li>Evangelical or another church: talk to the pastor about pre-marital counseling, membership, and whether he holds a valid CRASM.{{R:fc}}{{R:crasm}}</li>
<li>If one of you is a foreigner: ask that embassy how to get a certificate of legal capacity or affidavit.{{R:fc}}{{R:usemb}}</li>
</ul>
<h2 id="6">4–6 months before</h2>
<ul class="chk">
<li>Book a free PSA appointment (appointment.psa.gov.ph) or order online, for each PSA birth certificate.{{R:psa-appt}}{{R:psa-online}}</li>
<li>If previously married: get the annotated PSA marriage certificate and the court decision with certificate of finality, or the PSA death certificate of the former spouse.{{R:fc}}{{R:qc}}</li>
<li>Catholic: start the canonical interview and Pre-Cana; baptismal and confirmation certificates are valid for 6 months in many parishes, so do not get them too early.{{R:cathedral}}</li>
<li>Ask the city or municipal hall for the PMOC seminar schedule and what to bring.{{R:pmoc}}</li>
</ul>
<h2 id="3">2–3 months before (within 120 days)</h2>
<ul class="chk">
<li>Get each CENOMAR (₱210 at the outlet, ₱420 delivered).{{R:psa-fees}}{{R:psa-online}}</li>
<li>Attend the PMOC and get the Certificate of Compliance (free).{{R:rprh}} If either of you is 18–25, also get the Certificate of Marriage Counseling.{{R:fc}}{{R:qc}}</li>
<li>Ages 18–21: prepare the parental consent; 21–25: the parental advice. The parent appears in person or signs a notarized affidavit.{{R:fc}}</li>
<li>Foreigner: get the certificate of legal capacity or notarized affidavit.{{R:fc}}{{R:usemb}}</li>
<li><b>Apply for the marriage license</b> at the LCR of the city or municipality where either of you lives. Both appear in person and sign the sworn application.{{R:fc}}{{R:qc}}</li>
<li>Catholic: have the banns posted at each of your parishes for three consecutive Sundays.{{R:cathedral}}</li>
</ul>
<h2 id="1">1 month before</h2>
<ul class="chk">
<li>Claim the marriage license on or after the 11th day. Check the expiry stamped on it.{{R:fc}}{{R:qc}}</li>
<li>Give the license to the judge, mayor or pastor/priest who will officiate, with any other papers they ask for.</li>
<li>Choose two witnesses of legal age (18 and above).{{R:fc}}</li>
<li>If the wedding is outside the court, the mayor’s office or the church (garden, hotel, home, venue): prepare and notarize the <b>Affidavit of Request for Change of Venue</b> signed by both of you, and give it to the officiant. The LCR asks for it at registration too.{{R:fc}}{{R:qc}} Details in the <a href="{g('marriage-license-requirements','en')}#venue">requirements</a>; there is a <a href="/change-of-venue/">free maker</a>.</li>
</ul>
<h2 id="day">Wedding day</h2>
<ul class="chk">
<li>Bring the marriage license and valid IDs.</li>
<li>You, the two witnesses and the officiant sign the Certificate of Marriage (usually 4 copies).{{R:fc}}{{R:qc}}</li>
<li>Ask the officiant when they will file the certificate with the LCR; the law gives them 15 days.{{R:fc}}</li>
</ul>
<h2 id="after">After the wedding</h2>
<ul class="chk">
<li>After 2–4 weeks, get a certified copy of the marriage certificate from the LCR to use while waiting for the PSA copy.</li>
<li>After 2–4 months (Metro Manila) or 6 months and up (provinces), request the PSA marriage certificate.{{R:psa-wait}}</li>
<li>Update SSS, BIR, PhilHealth, Pag-IBIG, banks and the passport if the wife changes her surname.{{R:sss}}{{R:bir}}{{R:dfa}} Details in <a href="{g('after-the-wedding','en')}">After the wedding</a>.</li>
</ul>
<div class="cta"><p>Every paper to bring to the LCR, on one page.</p><a class="btn" href="{g('marriage-license-requirements','en')}">Marriage license requirements ›</a></div>
'''
write('wedding-timeline',
 ('Timeline ng paghahanda sa kasal sa Pilipinas: 12 buwan hanggang sa araw ng kasal · Gabay',
  'Kailan kukunin ang PSA papers, CENOMAR, PMOC certificate at marriage license para hindi mag-expire. Timeline na batay sa 120-araw na validity ng license at 10-araw na posting.',
  'Timeline ng paghahanda sa kasal: 12 buwan hanggang sa araw ng kasal',
  'Ang tatlong petsang nagdidikta ng lahat (120 araw, 10 araw, 6 na buwan) at kung ano ang gagawin bawat buwan, mula sa pag-book ng church hanggang sa PSA marriage certificate.', TL),
 ('Wedding preparation timeline in the Philippines: 12 months to the wedding day · Guide',
  'When to get PSA papers, the CENOMAR, the PMOC certificate and the marriage license so nothing expires. A timeline built on the license’s 120-day validity and 10-day posting.',
  'Wedding preparation timeline: 12 months to the wedding day',
  'The three dates that decide everything (120 days, 10 days, 6 months) and what to do each month, from booking the church to the PSA marriage certificate.', EN))

# =====================================================================================
# 3. MARRIAGE LICENSE REQUIREMENTS
# =====================================================================================
TL = f'''
<nav class="toc" aria-label="Laman"><b>Laman ng gabay</b><a href="#saan">Saan mag-apply</a><a href="#lahat">Para sa lahat</a><a href="#edad">18–25</a><a href="#kaso">Espesyal na kaso</a><a href="#psa">Paano kumuha ng PSA papers</a><a href="#proseso">Proseso at bayad</a><a href="#exempt">Walang license?</a><a href="#venue">Affidavit of Change of Venue</a></nav>
<p>Ang marriage license ang papeles na nagsasabing malaya kayong magpakasal. Ang Local Civil Registrar (LCR) ang naglalabas nito, at ang Family Code ang nagtatakda ng pangunahing requirements; ang LGU ang nagdadagdag ng forms at bayad.{{R:fc}} Nasa ibaba ang kumpletong listahan, na may halimbawa mula sa Quezon City.{{R:qc}}</p>
<div class="dlbox"><b>I-print o i-download ang requirements (2 pahina, Letter):</b><a href="/guides/downloads/kasal-requirements-tl.pdf">PDF · Tagalog</a><a href="/guides/downloads/kasal-requirements-en.pdf">PDF · English</a></div>
<h2 id="saan">1. Saan mag-apply</h2>
<p>Sa LCR ng city o municipality kung saan <b>karaniwang nakatira</b> ang kahit isa sa inyo.{{R:fc}} Magkahiwalay na sworn application ang pipirmahan ng bawat isa, kaya parehong personal na pupunta.{{R:fc}} Kahit saan sa Pilipinas puwedeng gamitin ang license kapag nailabas na.{{R:fc}}</p>
<h2 id="lahat">2. Requirements para sa lahat</h2>
<table class="rq"><tr><th>Dokumento</th><th>Saan kukunin</th><th>Tandaan</th></tr>
<tr><td>Application for Marriage License (Municipal Form 90), karaniwang 2 kopya{{R:qc}}</td><td>LCR; may LGU na nagpapa-download</td><td>Sworn, kaya personal na pipirmahan sa LCR{{R:fc}}</td></tr>
<tr><td>PSA birth certificate ng bawat isa{{R:fc}}{{R:qc}}</td><td>PSA outlet (₱155, may appointment) o online delivery (₱365){{R:psa-fees}}{{R:psa-online}}</td><td>Tinatanggap din ng batas ang baptismal certificate kung wala, pero PSA ang hinihingi ng karamihan{{R:fc}}{{R:qc}}</td></tr>
<tr><td>CENOMAR ng bawat isa{{R:qc}}</td><td>PSA (₱210 sa outlet, ₱420 online){{R:psa-fees}}{{R:psa-online}}</td><td>Maraming LCR ang humihingi ng issued sa loob ng 6 na buwan{{R:pasig}}; kung may dating kasal, Advisory on Marriages ang ibibigay ng PSA sa halip na CENOMAR{{R:psa-appt}}</td></tr>
<tr><td>Certificate of Compliance (PMOC / family planning seminar){{R:rprh}}</td><td>City/Municipal Population Office o Health Office; libre{{R:rprh}}</td><td>Hindi maglalabas ng license ang LCR kung wala nito{{R:rprh}}</td></tr>
<tr><td>Valid ID at 2×2 picture{{R:qc}}</td><td>—</td><td>Depende sa LGU</td></tr>
<tr><td>Community Tax Certificate (cedula) o barangay certificate</td><td>Barangay o treasurer{{R:qc}}{{R:pasig}}</td><td>Hinihingi ng ilang LGU</td></tr></table>
<h2 id="edad">3. Kung 18–25 ang isa sa inyo</h2>
<ul>
<li><b>18 hanggang bago mag-21: parental consent.</b> Nakasulat na pahintulot ng ama, ina, guardian o taong may legal na pangangalaga, na ibibigay nang personal sa LCR o sa pamamagitan ng notarized affidavit. Kung wala, hindi ilalabas ang license.{{R:fc}}</li>
<li><b>21 hanggang bago mag-25: parental advice.</b> Hihingi kayo ng payo ng magulang. Kung hindi pabor o hindi nakuha, hindi ilalabas ang license hanggang 3 buwan pagkatapos ng 10-araw na posting, at kailangan ng sworn statement na humingi kayo ng advice.{{R:fc}}</li>
<li><b>Certificate of Marriage Counseling.</b> Kapag kailangan ang consent o advice, kailangan din ng sertipiko ng marriage counseling mula sa pari o minister ng church ninyo, o sa marriage counselor na accredited ng DSWD. Kung wala, 3 buwan din ang suspensyon ng license.{{R:fc}} Sa Quezon City, mula sa Social Services Development Department ito para sa 18–25.{{R:qc}}</li>
</ul>
<div class="warn"><b>Wala pang 18?</b> Void ang kasal kahit may consent ng magulang, at krimen ang child marriage sa ilalim ng RA 11596.{{R:fc}}{{R:ra11596}}</div>
<h2 id="kaso">4. Mga espesyal na kaso</h2>
<h3>Balo (widowed)</h3><p>PSA death certificate ng dating asawa, kasama ang PSA marriage certificate ninyo. Kung hindi makuha ang death certificate, tinatanggap ng Family Code ang affidavit na nagsasaad ng kamatayan at mga pangyayari.{{R:fc}}</p>
<h3>Annulled o declared void ang dating kasal</h3><p>Court decision at certificate of finality, at ang PSA marriage certificate na may annotation ng desisyon.{{R:fc}}{{R:qc}} Sa halip na CENOMAR, Advisory on Marriages ang ibibigay ng PSA, kasama ang annotated certificate.</p>
<h3>Divorce sa ibang bansa</h3><p>Kung Filipino ka at ang dating asawa mong foreigner ang kumuha ng divorce sa ibang bansa, ang divorce ay kailangan munang kilalanin ng korte sa Pilipinas (judicial recognition) bago ka makapag-asawa muli.{{R:fc}} Dalhin ang court decision, certificate of finality at annotated PSA marriage certificate.{{R:qc}}</p>
<h3>Foreigner ang isa sa inyo</h3><p>Kailangan niya ng <b>certificate of legal capacity to contract marriage</b> mula sa embassy o consulate ng bansa niya.{{R:fc}} May mga bansa na hindi naglalabas ng ganitong certificate; ang US, halimbawa, ay affidavit ang tinatanggap, at mula 2021 puwede na itong ipa-notaryo sa Pilipinas sa ilalim ng PSA Memorandum Circular 2021-004.{{R:usemb}} Dalhin din ang passport at, kung dati nang kasal, ang divorce decree o death certificate.{{R:pasig}} Stateless o refugee: affidavit sa halip na certificate.{{R:fc}}</p>
<h3>OFW o nasa ibang bansa</h3><p>Personal na pipirmahan ang sworn application, kaya umuwi para sa application; itanong sa LCR kung may paraan silang tinatanggap para sa nasa abroad. Kung sa Philippine consulate abroad kayo magpapakasal (parehong Filipino), ang consul ang gaganap na LCR at solemnizing officer.{{R:fc}}</p>
<h3>Mga Muslim at katutubong pamayanan</h3><p>Hindi kailangan ng license kung isasagawa ang kasal ayon sa kanilang customs, rites o practices.{{R:fc}} Para sa mga Muslim, ang Code of Muslim Personal Laws (PD 1083) ang sinusunod.</p>
<h2 id="psa">5. Paano kumuha ng PSA papers</h2>
<ol>
<li><b>Sa PSA outlet:</b> mula 23 Marso 2026, kailangan na ng appointment sa lahat ng CRS outlet. Libre ang pag-book sa appointment.psa.gov.ph; magbabayad lang sa outlet: ₱155 bawat birth certificate, ₱210 bawat CENOMAR.{{R:psa-appt}}{{R:psa-fees}}</li>
<li><b>Online na may delivery:</b> PSAHelpline.ph, ₱365 bawat birth certificate at ₱420 bawat CENOMAR, kasama na ang delivery.{{R:psa-online}}</li>
<li>Para sa CENOMAR, ihanda ang buong pangalan, pangalan ng ama, maiden name ng ina, petsa at lugar ng kapanganakan, at ang layunin (“marriage license”).{{R:cenomar}}</li>
</ol>
<h2 id="proseso">6. Proseso at bayad</h2>
<ol>
<li>Isumite ang forms at requirements sa LCR; iche-check ang completeness.</li>
<li>Magbayad sa treasurer. Itinatakda ng LGU ang halaga; hal. ₱250 ang filing fee sa Quezon City.{{R:qc}} Libre para sa indigent, at walang ibang bayad na puwedeng singilin bukod sa itinakda.{{R:fc}}</li>
<li>Ipo-post ng LCR ang notice ng application nang 10 sunod na araw sa bulletin board ng office, para may pagkakataong mag-report ang sinumang nakakaalam ng impediment.{{R:fc}}</li>
<li>Kunin ang license sa ika-11 araw o pagkatapos.{{R:qc}} Nakatatak dito ang expiry: 120 araw mula sa issue.{{R:fc}}</li>
</ol>
<h2 id="exempt">7. Kailan hindi kailangan ng license</h2>
<p>Iilan lang ang exemption sa Family Code: kasal kapag nasa bingit ng kamatayan ang isa (articulo mortis); kapag walang transportasyon papunta sa LCR mula sa tinitirhan; kasal ng mga Muslim at katutubo ayon sa kanilang kaugalian; at ang mag-asawang <b>limang taon nang nagsasama</b> bilang mag-asawa nang walang legal impediment, na pipirma ng affidavit at ang nagkasal ay magpapatunay na walang impediment.{{R:fc}} Sa lahat ng iba pang kaso, void ang kasal na walang license.{{R:fc}}</p>
<h2 id="venue">8. Affidavit of Request for Change of Venue: kung sa labas ng church o court ang kasal</h2>
<p>Ayon sa Article 8 ng Family Code, ang kasal ay isinasagawa nang pampubliko sa chambers ng judge o sa open court, sa church, chapel o temple, o sa office ng consul-general, <b>at hindi sa ibang lugar</b>. Tatlo lang ang exception: kasal sa bingit ng kamatayan, kasal sa liblib na lugar, at <b>kapag parehong hiniling ng ikakasal sa nagkakasal, nang nakasulat</b>, na sa bahay o sa lugar na itinalaga nila ang kasal, na nakasaad sa isang <b>sworn statement</b>.{{R:fc}} Ang sworn statement na ito ang karaniwang tinatawag na <b>Affidavit of Request for Change of Venue</b> (o “Request for the Celebration of Marriage in a place other than those authorized by law”).</p>
<ul>
<li><b>Kailan kailangan:</b> garden wedding, hotel, resort, beach, reception venue, bahay, o kahit event hall na hindi church, chapel o temple, at hindi court o office ng mayor. Kahit pastor ang magkakasal, kailangan ito kapag sa labas ng lugar ng sambahan ang kasal.{{R:fc}}</li>
<li><b>Sino ang gagawa:</b> kayong dalawa ang affiant; nakasaad ang buong pangalan ninyo, ang eksaktong address ng venue, ang petsa, at ang pangalan ng solemnizing officer na hinihilingan. <b>Pa-notaryo.</b>{{R:fc}}</li>
<li><b>Kailan ibibigay:</b> bago ang kasal, sa nagkakasal. Hinihingi rin ito ng LCR sa registration ng Certificate of Marriage kapag hindi sa church, court o office ng mayor ang kasal; sa Quezon City nakalista ito bilang “notarized request for celebration of marriage in a place other than those authorized by law.”{{R:qc}}</li>
<li><b>Tandaan:</b> hindi ito pumapalit sa marriage license, at hindi nito pinapalawak ang territorial jurisdiction ng nagkakasal: dapat nasa loob pa rin ng jurisdiction ng judge, ng city o municipality ng mayor, o ng CRASM ng pastor ang venue.{{R:fc}}{{R:lgc}}</li>
</ul>
<div class="cta"><p>Gawin ang affidavit sa isang form: punan ang ikakasal, ang magkakasal at ang venue, i-print, pa-notaryo. May blangkong Word template din.</p><a class="btn" href="/change-of-venue/">Buksan ang Affidavit Maker ›</a></div>
<div class="cta"><p>I-print ang lahat ng ito bilang checklist.</p><a class="btn" href="{g('wedding-checklist','fil')}">Buksan ang checklist ›</a></div>
'''
EN = f'''
<nav class="toc" aria-label="Contents"><b>In this guide</b><a href="#where">Where to apply</a><a href="#all">For everyone</a><a href="#age">Ages 18–25</a><a href="#cases">Special cases</a><a href="#psa">Getting PSA papers</a><a href="#process">Process and fees</a><a href="#exempt">No license?</a><a href="#venue">Affidavit of Change of Venue</a></nav>
<p>The marriage license is the paper that says you are free to marry. The Local Civil Registrar (LCR) issues it, the Family Code sets the core requirements, and the LGU adds its own forms and fees.{{R:fc}} Below is the complete list, with Quezon City as a worked example.{{R:qc}}</p>
<div class="dlbox"><b>Print or download the requirements (2 pages, Letter):</b><a href="/guides/downloads/kasal-requirements-en.pdf">PDF · English</a><a href="/guides/downloads/kasal-requirements-tl.pdf">PDF · Tagalog</a></div>
<h2 id="where">1. Where to apply</h2>
<p>At the LCR of the city or municipality where either of you <b>habitually resides</b>.{{R:fc}} Each of you signs a separate sworn application, so both appear in person.{{R:fc}} Once issued, the license can be used anywhere in the Philippines.{{R:fc}}</p>
<h2 id="all">2. Requirements for everyone</h2>
<table class="rq"><tr><th>Document</th><th>Where to get it</th><th>Notes</th></tr>
<tr><td>Application for Marriage License (Municipal Form 90), usually 2 copies{{R:qc}}</td><td>LCR; some LGUs offer a download</td><td>Sworn, so signed in person at the LCR{{R:fc}}</td></tr>
<tr><td>PSA birth certificate of each party{{R:fc}}{{R:qc}}</td><td>PSA outlet (₱155, by appointment) or online delivery (₱365){{R:psa-fees}}{{R:psa-online}}</td><td>The law also accepts a baptismal certificate, but most LCRs ask for the PSA copy{{R:fc}}{{R:qc}}</td></tr>
<tr><td>CENOMAR of each party{{R:qc}}</td><td>PSA (₱210 at the outlet, ₱420 online){{R:psa-fees}}{{R:psa-online}}</td><td>Many LCRs want one issued within 6 months{{R:pasig}}; if there was a previous marriage, PSA issues an Advisory on Marriages instead{{R:psa-appt}}</td></tr>
<tr><td>Certificate of Compliance (PMOC / family planning seminar){{R:rprh}}</td><td>City/Municipal Population Office or Health Office; free{{R:rprh}}</td><td>The LCR cannot issue the license without it{{R:rprh}}</td></tr>
<tr><td>Valid ID and 2×2 photo{{R:qc}}</td><td>—</td><td>Varies per LGU</td></tr>
<tr><td>Community Tax Certificate (cedula) or barangay certificate</td><td>Barangay or treasurer{{R:qc}}{{R:pasig}}</td><td>Asked by some LGUs</td></tr></table>
<h2 id="age">3. If either of you is 18–25</h2>
<ul>
<li><b>18 to under 21: parental consent.</b> Written consent of the father, mother, guardian or person having legal charge, given in person at the LCR or by notarized affidavit. Without it, no license.{{R:fc}}</li>
<li><b>21 to under 25: parental advice.</b> You ask your parents for advice. If it is unfavorable or not obtained, the license is withheld until 3 months after the 10-day posting, and you file a sworn statement that advice was sought.{{R:fc}}</li>
<li><b>Certificate of Marriage Counseling.</b> Whenever consent or advice is required, you also need a certificate of marriage counseling from the priest or minister of your church, or a marriage counselor accredited by the DSWD. Without it, the license is likewise suspended for 3 months.{{R:fc}} In Quezon City it comes from the Social Services Development Department for ages 18–25.{{R:qc}}</li>
</ul>
<div class="warn"><b>Under 18?</b> The marriage is void even with parental consent, and child marriage is a crime under RA 11596.{{R:fc}}{{R:ra11596}}</div>
<h2 id="cases">4. Special cases</h2>
<h3>Widowed</h3><p>The PSA death certificate of the former spouse, with your PSA marriage certificate. If the death certificate cannot be obtained, the Family Code accepts an affidavit stating the death and its circumstances.{{R:fc}}</p>
<h3>Previous marriage annulled or declared void</h3><p>The court decision and certificate of finality, and the PSA marriage certificate annotated with the decision.{{R:fc}}{{R:qc}} Instead of a CENOMAR, PSA issues an Advisory on Marriages, which goes with the annotated certificate.</p>
<h3>Divorce abroad</h3><p>If you are Filipino and your foreign former spouse obtained a divorce abroad, that divorce must first be recognized by a Philippine court (judicial recognition) before you can remarry.{{R:fc}} Bring the court decision, certificate of finality and annotated PSA marriage certificate.{{R:qc}}</p>
<h3>One of you is a foreigner</h3><p>The foreign party needs a <b>certificate of legal capacity to contract marriage</b> from his or her embassy or consulate.{{R:fc}} Some countries do not issue such a certificate; the United States, for example, accepts an affidavit instead, and since 2021 it may be notarized in the Philippines under PSA Memorandum Circular 2021-004.{{R:usemb}} Bring the passport too and, if previously married, the divorce decree or death certificate.{{R:pasig}} Stateless persons and refugees submit an affidavit instead of the certificate.{{R:fc}}</p>
<h3>OFW or living abroad</h3><p>The sworn application is signed in person, so plan a trip home for the application; ask the LCR whether it accepts any arrangement for applicants abroad. If both of you are Filipino and marrying at a Philippine consulate abroad, the consul acts as both LCR and solemnizing officer.{{R:fc}}</p>
<h3>Muslims and indigenous cultural communities</h3><p>No license is needed if the marriage is performed under their customs, rites or practices.{{R:fc}} For Muslims, the Code of Muslim Personal Laws (PD 1083) applies.</p>
<h2 id="psa">5. Getting the PSA papers</h2>
<ol>
<li><b>At a PSA outlet:</b> since 23 March 2026 every CRS outlet requires an appointment. Booking is free at appointment.psa.gov.ph; you pay only at the outlet: ₱155 per birth certificate, ₱210 per CENOMAR.{{R:psa-appt}}{{R:psa-fees}}</li>
<li><b>Online with delivery:</b> PSAHelpline.ph, ₱365 per birth certificate and ₱420 per CENOMAR, delivery included.{{R:psa-online}}</li>
<li>For the CENOMAR, have ready the full name, father’s name, mother’s maiden name, date and place of birth, and the purpose (“marriage license”).{{R:cenomar}}</li>
</ol>
<h2 id="process">6. Process and fees</h2>
<ol>
<li>Submit the forms and requirements at the LCR; they check completeness.</li>
<li>Pay at the treasurer. The LGU sets the amount; e.g. the filing fee is ₱250 in Quezon City.{{R:qc}} It is free for indigent applicants, and nothing may be charged beyond the set fee.{{R:fc}}</li>
<li>The LCR posts a notice of your application for 10 consecutive days on the office bulletin board, so anyone who knows of an impediment can report it.{{R:fc}}</li>
<li>Claim the license on or after the 11th day.{{R:qc}} The expiry is stamped on it: 120 days from issue.{{R:fc}}</li>
</ol>
<h2 id="exempt">7. When no license is needed</h2>
<p>The Family Code has only a few exemptions: a marriage when one party is at the point of death (articulo mortis); when there is no means of transportation from the residence to the LCR; marriages of Muslims and indigenous peoples under their customs; and a couple who have <b>lived together for at least five years</b> as husband and wife without legal impediment, who sign an affidavit while the officiant certifies that no impediment exists.{{R:fc}} In every other case, a marriage without a license is void.{{R:fc}}</p>
<h2 id="venue">8. Affidavit of Request for Change of Venue: when the wedding is outside a church or court</h2>
<p>Under Article 8 of the Family Code, a marriage is solemnized publicly in the judge’s chambers or in open court, in a church, chapel or temple, or at the consul-general’s office, <b>and not elsewhere</b>. There are only three exceptions: a marriage at the point of death, a marriage in a remote place, and <b>when both parties ask the officiant in writing</b> that the marriage be held at a house or place they designate, stated in a <b>sworn statement</b>.{{R:fc}} That sworn statement is what is commonly called the <b>Affidavit of Request for Change of Venue</b> (or “Request for the Celebration of Marriage in a place other than those authorized by law”).</p>
<ul>
<li><b>When it is needed:</b> a garden wedding, hotel, resort, beach, reception venue, a home, or any event hall that is not a church, chapel or temple and not a court or the mayor’s office. Even when a pastor officiates, it is needed whenever the wedding is outside the place of worship.{{R:fc}}</li>
<li><b>Who makes it:</b> both of you are the affiants; it states your full names, the exact address of the venue, the date, and the name of the solemnizing officer being asked. <b>Have it notarized.</b>{{R:fc}}</li>
<li><b>When to give it:</b> before the wedding, to the officiant. The LCR also asks for it when registering the Certificate of Marriage for a wedding held outside a church, court or mayor’s office; Quezon City lists it as a “notarized request for celebration of marriage in a place other than those authorized by law.”{{R:qc}}</li>
<li><b>Remember:</b> it does not replace the marriage license, and it does not widen the officiant’s territorial jurisdiction: the venue must still be within the judge’s jurisdiction, the mayor’s city or municipality, or the pastor’s CRASM.{{R:fc}}{{R:lgc}}</li>
</ul>
<div class="cta"><p>Make the affidavit from one form: fill in the couple, the officiant and the venue, print, notarize. A blank Word template is included.</p><a class="btn" href="/change-of-venue/">Open the Affidavit Maker ›</a></div>
<div class="cta"><p>Print all of this as a checklist.</p><a class="btn" href="{g('wedding-checklist','en')}">Open the checklist ›</a></div>
'''
write('marriage-license-requirements',
 ('Requirements sa marriage license sa Pilipinas: kumpletong listahan (2026) · Gabay',
  'PSA birth certificate, CENOMAR, PMOC certificate, parental consent o advice para sa 18–25, at ang dagdag para sa balo, annulled, foreigner at OFW.',
  'Requirements ng marriage license sa Pilipinas: ang kumpletong listahan',
  'Saan mag-apply, ano ang dadalhin, ano ang dagdag kung 18–25, balo, annulled, foreigner o OFW, magkano, kailan hindi kailangan ng license, at ang Affidavit of Change of Venue. Batay sa Family Code at sa mga opisyal na page.', TL),
 ('Marriage license requirements in the Philippines: the complete list (2026) · Guide',
  'PSA birth certificate, CENOMAR, PMOC certificate, parental consent or advice for ages 18–25, and the extras for widowed, annulled, foreign and OFW applicants.',
  'Marriage license requirements in the Philippines: the complete list',
  'Where to apply, what to bring, what is added for ages 18–25, widowed, annulled, foreigners or OFWs, what it costs, when no license is needed, and the Affidavit of Change of Venue. Based on the Family Code and official pages.', EN))

# =====================================================================================
# 4. CHECKLIST
# =====================================================================================
TL = f'''
<nav class="toc" aria-label="Laman"><b>Laman ng gabay</b><a href="#psa">A. PSA papers</a><a href="#seminar">B. Seminar at sertipiko</a><a href="#lcr">C. Sa LCR</a><a href="#church">D. Church</a><a href="#araw">E. Araw ng kasal</a><a href="#after">F. Pagkatapos</a></nav>
<p>Lahat ng papeles at hakbang sa isang pahina. I-print (Ctrl+P) at tsekan habang nag-aasikaso. Ang bawat item ay may numero ng source sa dulo; nasa ibaba ang listahan ng mga opisyal na sanggunian.</p>
<h2 id="psa">A. PSA papers (bawat isa sa inyo)</h2>
<ul class="chk">
<li>PSA birth certificate, nabasa at walang mali{{R:fc}}{{R:qc}}</li>
<li>CENOMAR, issued nang malapit sa application (madalas sa loob ng 6 na buwan){{R:qc}}{{R:pasig}}</li>
<li>Kung dati nang kasal: annotated PSA marriage certificate + court decision at certificate of finality, o PSA death certificate ng dating asawa{{R:fc}}{{R:qc}}</li>
<li>PSA appointment na-book sa appointment.psa.gov.ph (libre), o order sa PSAHelpline.ph{{R:psa-appt}}{{R:psa-online}}</li>
</ul>
<h2 id="seminar">B. Seminar at mga sertipiko</h2>
<ul class="chk">
<li>Pre-Marriage Orientation and Counseling (PMOC) na-attend{{R:pmoc}}</li>
<li>Certificate of Compliance (libre) nakuha{{R:rprh}}</li>
<li>Kung 18–25 ang isa: Certificate of Marriage Counseling{{R:fc}}{{R:qc}}</li>
<li>Kung 18–20: parental consent (personal o notarized affidavit){{R:fc}}</li>
<li>Kung 21–24: parental advice at sworn statement na humingi ng advice{{R:fc}}</li>
<li>Kung foreigner ang isa: certificate of legal capacity o notarized affidavit mula sa embassy niya, at passport{{R:fc}}{{R:usemb}}</li>
</ul>
<h2 id="lcr">C. Sa Local Civil Registrar</h2>
<ul class="chk">
<li>Application form (hal. Municipal Form 90), 2 kopya, pinirmahan nang personal{{R:fc}}{{R:qc}}</li>
<li>Valid ID at 2×2 picture ng bawat isa{{R:qc}}</li>
<li>Cedula o barangay certificate kung hinihingi ng LGU{{R:qc}}{{R:pasig}}</li>
<li>Bayad sa treasurer (hal. ₱250 sa QC; libre para sa indigent){{R:qc}}{{R:fc}}</li>
<li>Naghintay ng 10-araw na posting{{R:fc}}</li>
<li>Nakuha ang license sa ika-11 araw pataas; nabasa ang expiry (120 araw){{R:qc}}{{R:fc}}</li>
<li>Petsa ng kasal ay nasa loob ng 120 araw mula sa issue ng license{{R:fc}}</li>
</ul>
<h2 id="church">D. Kung church wedding</h2>
<ul class="chk">
<li>Catholic: baptismal at confirmation certificate na “For Marriage Purposes” (6-buwan validity sa maraming parish){{R:cathedral}}</li>
<li>Catholic: canonical interview, Pre-Cana seminar, banns sa parish ng bawat isa nang 3 sunod na Linggo{{R:cathedral}}</li>
<li>Catholic, kung balo/annulled/foreigner: Chancery clearance at dagdag na papeles{{R:cathedral}}</li>
<li>Evangelical/Protestant: natapos ang pre-marital counseling at requirements ng church</li>
<li>May valid na CRASM ang pastor o pari, at kahit isa sa inyo ay kabilang sa church niya{{R:fc}}{{R:crasm}}</li>
<li>Kung sa labas ng church/court/office ng mayor ang kasal (garden, hotel, bahay, venue): notarized <b>Affidavit of Request for Change of Venue</b>, pirmado ninyong dalawa, ibinigay sa nagkakasal bago ang kasal (<a href="/change-of-venue/">libreng maker</a>){{R:fc}}{{R:qc}}</li>
</ul>
<h2 id="araw">E. Araw ng kasal</h2>
<ul class="chk">
<li>Marriage license at valid IDs, dala{{R:fc}}</li>
<li>Dalawang witness na 18 pataas{{R:fc}}</li>
<li>Certificate of Marriage napirmahan ninyo, ng witnesses at ng nagkasal (karaniwang 4 na kopya){{R:fc}}{{R:qc}}</li>
<li>Kinuha ang sarili ninyong kopya ng Certificate of Marriage{{R:fc}}</li>
</ul>
<h2 id="after">F. Pagkatapos ng kasal</h2>
<ul class="chk">
<li>Naisumite ng nagkasal ang certificate sa LCR sa loob ng 15 araw (30 araw kung Article 34), kasama ang Affidavit of Change of Venue kung sa labas ng church o court ang kasal{{R:fc}}{{R:qc}}</li>
<li>Certified copy mula sa LCR, nakuha{{R:qc}}</li>
<li>PSA marriage certificate, ni-request pagkalipas ng 2–4 na buwan (Metro Manila) o 6+ buwan (probinsya){{R:psa-wait}}</li>
<li>Napagdesisyunan ang apelyido ng babae (puwedeng manatili ang maiden name){{R:civ}}</li>
<li>SSS E-4, BIR 1905, PhilHealth, Pag-IBIG, bangko, employer, na-update{{R:sss}}{{R:bir}}</li>
<li>Passport na-renew kung gagamitin ang apelyido ng asawa{{R:dfa}}</li>
</ul>
<div class="cta"><p>Nasa FAQ ang mga tanong na madalas sumulpot habang nag-aasikaso.</p><a class="btn" href="{g('wedding-faq-philippines','fil')}">Basahin ang FAQ ›</a></div>
'''
EN = f'''
<nav class="toc" aria-label="Contents"><b>In this guide</b><a href="#psa">A. PSA papers</a><a href="#seminar">B. Seminar and certificates</a><a href="#lcr">C. At the LCR</a><a href="#church">D. Church</a><a href="#day">E. Wedding day</a><a href="#after">F. After</a></nav>
<p>Every paper and step on one page. Print it (Ctrl+P) and tick as you go. Each item ends with a source number; the official sources are listed at the bottom.</p>
<h2 id="psa">A. PSA papers (each of you)</h2>
<ul class="chk">
<li>PSA birth certificate, read and error-free{{R:fc}}{{R:qc}}</li>
<li>CENOMAR, issued close to the application (often within 6 months){{R:qc}}{{R:pasig}}</li>
<li>If previously married: annotated PSA marriage certificate + court decision and certificate of finality, or the PSA death certificate of the former spouse{{R:fc}}{{R:qc}}</li>
<li>PSA appointment booked at appointment.psa.gov.ph (free), or ordered from PSAHelpline.ph{{R:psa-appt}}{{R:psa-online}}</li>
</ul>
<h2 id="seminar">B. Seminar and certificates</h2>
<ul class="chk">
<li>Pre-Marriage Orientation and Counseling (PMOC) attended{{R:pmoc}}</li>
<li>Certificate of Compliance (free) received{{R:rprh}}</li>
<li>If either is 18–25: Certificate of Marriage Counseling{{R:fc}}{{R:qc}}</li>
<li>If 18–20: parental consent (in person or notarized affidavit){{R:fc}}</li>
<li>If 21–24: parental advice and sworn statement that advice was sought{{R:fc}}</li>
<li>If one is a foreigner: certificate of legal capacity or notarized affidavit from his or her embassy, and passport{{R:fc}}{{R:usemb}}</li>
</ul>
<h2 id="lcr">C. At the Local Civil Registrar</h2>
<ul class="chk">
<li>Application form (e.g. Municipal Form 90), 2 copies, signed in person{{R:fc}}{{R:qc}}</li>
<li>Valid ID and 2×2 photo of each party{{R:qc}}</li>
<li>Cedula or barangay certificate if the LGU asks{{R:qc}}{{R:pasig}}</li>
<li>Fee paid at the treasurer (e.g. ₱250 in QC; free for indigents){{R:qc}}{{R:fc}}</li>
<li>10-day posting completed{{R:fc}}</li>
<li>License claimed on or after the 11th day; expiry read (120 days){{R:qc}}{{R:fc}}</li>
<li>Wedding date falls within 120 days of the license issue{{R:fc}}</li>
</ul>
<h2 id="church">D. If church wedding</h2>
<ul class="chk">
<li>Catholic: baptismal and confirmation certificates “For Marriage Purposes” (6-month validity in many parishes){{R:cathedral}}</li>
<li>Catholic: canonical interview, Pre-Cana seminar, banns at each parish for 3 consecutive Sundays{{R:cathedral}}</li>
<li>Catholic, if widowed/annulled/foreigner: Chancery clearance and extra papers{{R:cathedral}}</li>
<li>Evangelical/Protestant: pre-marital counseling and church requirements completed</li>
<li>The pastor or priest holds a valid CRASM, and at least one of you belongs to his church{{R:fc}}{{R:crasm}}</li>
<li>If marrying outside the church/court/mayor’s office (garden, hotel, home, venue): notarized <b>Affidavit of Request for Change of Venue</b>, signed by both of you, given to the officiant before the wedding (<a href="/change-of-venue/">free maker</a>){{R:fc}}{{R:qc}}</li>
</ul>
<h2 id="day">E. Wedding day</h2>
<ul class="chk">
<li>Marriage license and valid IDs brought{{R:fc}}</li>
<li>Two witnesses aged 18 and above{{R:fc}}</li>
<li>Certificate of Marriage signed by you, the witnesses and the officiant (usually 4 copies){{R:fc}}{{R:qc}}</li>
<li>Your own copy of the Certificate of Marriage received{{R:fc}}</li>
</ul>
<h2 id="after">F. After the wedding</h2>
<ul class="chk">
<li>Officiant filed the certificate with the LCR within 15 days (30 days under Article 34), with the Affidavit of Change of Venue if the wedding was outside a church or court{{R:fc}}{{R:qc}}</li>
<li>Certified copy from the LCR received{{R:qc}}</li>
<li>PSA marriage certificate requested after 2–4 months (Metro Manila) or 6+ months (provinces){{R:psa-wait}}</li>
<li>Wife’s surname decided (keeping the maiden name is allowed){{R:civ}}</li>
<li>SSS E-4, BIR 1905, PhilHealth, Pag-IBIG, banks, employer updated{{R:sss}}{{R:bir}}</li>
<li>Passport renewed if using the husband’s surname{{R:dfa}}</li>
</ul>
<div class="cta"><p>The FAQ answers the questions that come up while you process everything.</p><a class="btn" href="{g('wedding-faq-philippines','en')}">Read the FAQ ›</a></div>
'''
write('wedding-checklist',
 ('Checklist ng kasal sa Pilipinas: papeles, seminar, license, church at pagkatapos · Gabay',
  'Isang pahinang checklist na puwedeng i-print: PSA papers, PMOC certificate, marriage license, church requirements, araw ng kasal, at ang gagawin pagkatapos. May source bawat item.',
  'Checklist ng kasal sa Pilipinas: i‑print at tsekan',
  'PSA papers, seminar, LCR, church, araw ng kasal at pagkatapos, sa isang pahina. Bawat item ay may numero ng opisyal na sanggunian.', TL),
 ('Wedding checklist for the Philippines: papers, seminar, license, church and after · Guide',
  'A one-page printable checklist: PSA papers, the PMOC certificate, the marriage license, church requirements, the wedding day, and what to do after. Every item is sourced.',
  'Wedding checklist for the Philippines: print and tick',
  'PSA papers, seminar, LCR, church, wedding day and after, on one page. Each item carries the number of its official source.', EN))

# =====================================================================================
# 5. CIVIL WEDDING
# =====================================================================================
FAQ_C_TL = [
 ("Kailangan pa ba ng seminar kung civil wedding lang?", "Oo. Ang PMOC at ang Certificate of Compliance ay requirement ng marriage license, hindi ng simbahan, kaya kailangan ito sa civil at church wedding."),
 ("Puwede bang sa bahay o sa venue ang civil wedding?", "Ayon sa Family Code, sa office ng judge o ng mayor ang kasal, pero puwede sa ibang lugar kung parehong hihiling ang ikakasal sa pamamagitan ng notarized Affidavit of Request for Change of Venue na ibibigay sa nagkakasal bago ang kasal."),
 ("Magkano ang civil wedding?", "Ang marriage license ang pangunahing bayad sa gobyerno (hal. ₱250 sa Quezon City) at maliit na registration fee pagkatapos. Ang bayad para sa mismong seremonya, kung mayroon, ay itinatakda ng LGU o ng korte; itanong sa office ng mayor o sa court."),
 ("Puwede bang magpakasal sa mayor ng ibang city?", "Ang mayor ay nagkakasal sa loob ng teritoryo ng city o municipality niya. Ang license naman ay puwedeng gamitin kahit saan sa Pilipinas, kaya puwede kayong mag-apply ng license sa tinitirhan ninyo at magpakasal sa ibang LGU."),
]
FAQ_C_EN = [
 ("Do we still need the seminar for a civil wedding?", "Yes. The PMOC and the Certificate of Compliance are requirements of the marriage license, not of the church, so they apply to civil and church weddings alike."),
 ("Can a civil wedding be held at home or at a venue?", "Under the Family Code the wedding is held at the judge’s or mayor’s office, but it may be held elsewhere if both parties ask for it through a notarized Affidavit of Request for Change of Venue given to the officiant before the wedding."),
 ("How much does a civil wedding cost?", "The marriage license is the main government fee (e.g. ₱250 in Quezon City) plus a small registration fee afterwards. Any fee for the ceremony itself is set by the LGU or the court; ask the mayor’s office or the court."),
 ("Can we be married by the mayor of another city?", "A mayor solemnizes marriages within his or her own city or municipality. The license, however, is valid anywhere in the Philippines, so you can apply where you live and marry in another LGU."),
]
TL = f'''
<nav class="toc" aria-label="Laman"><b>Laman ng gabay</b><a href="#sino">Sino ang nagkakasal</a><a href="#requirements">Requirements</a><a href="#hakbang">Hakbang-hakbang</a><a href="#saan">Saan puwede</a><a href="#faq">FAQ</a></nav>
<p>Ang civil wedding ay kasal sa harap ng judge o mayor, walang relihiyosong seremonya. Pareho ang legal na bisa nito sa church wedding, at pareho ang requirements sa marriage license.{{R:fc}} Mas simple lang ang araw mismo.</p>
<h2 id="sino">1. Sino ang puwedeng magkasal sa civil wedding</h2>
<ul>
<li><b>Sinumang incumbent na miyembro ng judiciary</b> (judge), sa loob ng jurisdiction ng kanyang court.{{R:fc}}</li>
<li><b>City o municipal mayor</b>, ayon sa Local Government Code.{{R:lgc}}</li>
<li>Sa ibang bansa: ang <b>consul-general, consul o vice-consul</b> ng Pilipinas, para sa dalawang Filipino.{{R:fc}}</li>
</ul>
<h2 id="requirements">2. Requirements</h2>
<p>Pareho sa anumang kasal: <b>valid na marriage license</b> (maliban sa ilang exemption), <b>dalawang witness</b> na nasa legal na edad, at ang personal ninyong pagsasabi sa harap ng nagkakasal na tinatanggap ninyo ang isa’t isa bilang mag-asawa.{{R:fc}} Ang buong listahan para makuha ang license ay nasa <a href="{g('marriage-license-requirements','fil')}">Requirements ng marriage license</a>. May LGU na humihingi din ng valid IDs ng witnesses at ng request letter para sa schedule; itanong sa office ng mayor o sa court.</p>
<h2 id="hakbang">3. Hakbang-hakbang</h2>
<ol>
<li><b>Kunin ang marriage license</b> sa LCR ng tinitirhan ninyo (10-araw na posting, 120-araw na validity).{{R:fc}}</li>
<li><b>Mag-set ng schedule</b> sa office ng mayor o sa court. Dalhin ang license at IDs; may mga LGU na may sariling form at bayad para sa seremonya.</li>
<li><b>Sa araw ng kasal:</b> dalhin ang license, valid IDs, at dalawang witness na 18 pataas. Pipirmahan ninyo, ng witnesses at ng nagkasal ang Certificate of Marriage.{{R:fc}}</li>
<li><b>Pagkatapos:</b> ipapasa ng nagkasal ang certificate sa LCR sa loob ng 15 araw; kayo ang may hawak ng original.{{R:fc}} Mag-request ng PSA copy pagkalipas ng ilang buwan.{{R:psa-wait}}</li>
</ol>
<h2 id="saan">4. Saan puwedeng ganapin</h2>
<p>Sa chambers ng judge o sa open court, o sa office ng mayor. Puwede sa ibang lugar kung may kasal na nasa bingit ng kamatayan o sa liblib na lugar, o <b>kung parehong hihiling ang ikakasal sa pamamagitan ng written request</b> sa nagkakasal.{{R:fc}} Kaya posible ang garden o reception venue, basta may notarized <b>Affidavit of Request for Change of Venue</b> na pirmado ninyong dalawa, pumayag ang judge o mayor, at nasa loob pa rin ng jurisdiction niya ang venue. Ibinibigay ito sa nagkakasal bago ang kasal at isinasama sa registration sa LCR.{{R:qc}} Detalye sa <a href="{g('marriage-license-requirements','fil')}#venue">requirements</a>; may <a href="/change-of-venue/">libreng maker</a>.</p>
<div class="tip">Walang mas “mababa” ang civil wedding sa mata ng batas. Maraming couple ang nagpapakasal muna sa civil at nagpapa-church wedding sa ibang petsa; dalhin lang sa church ang PSA copy ng marriage certificate.{{R:cathedral}}</div>
<h2 id="faq">5. Mga madalas itanong</h2>
{faq_html(FAQ_C_TL)}
'''
EN = f'''
<nav class="toc" aria-label="Contents"><b>In this guide</b><a href="#who">Who officiates</a><a href="#requirements">Requirements</a><a href="#steps">Step by step</a><a href="#where">Where it can be held</a><a href="#faq">FAQ</a></nav>
<p>A civil wedding is a marriage before a judge or mayor, with no religious ceremony. It is exactly as valid as a church wedding, and the marriage license requirements are the same.{{R:fc}} Only the day itself is simpler.</p>
<h2 id="who">1. Who can officiate a civil wedding</h2>
<ul>
<li><b>Any incumbent member of the judiciary</b> (a judge), within the jurisdiction of his or her court.{{R:fc}}</li>
<li><b>The city or municipal mayor</b>, under the Local Government Code.{{R:lgc}}</li>
<li>Abroad: a Philippine <b>consul-general, consul or vice-consul</b>, for two Filipino citizens.{{R:fc}}</li>
</ul>
<h2 id="requirements">2. Requirements</h2>
<p>The same as for any marriage: a <b>valid marriage license</b> (except in the few exempt cases), <b>two witnesses</b> of legal age, and your personal declaration before the officiant that you take each other as husband and wife.{{R:fc}} The full list for getting the license is in <a href="{g('marriage-license-requirements','en')}">Marriage license requirements</a>. Some LGUs also ask for the witnesses’ valid IDs and a request letter for the schedule; ask the mayor’s office or the court.</p>
<h2 id="steps">3. Step by step</h2>
<ol>
<li><b>Get the marriage license</b> at the LCR where you live (10-day posting, 120-day validity).{{R:fc}}</li>
<li><b>Set a schedule</b> at the mayor’s office or the court. Bring the license and IDs; some LGUs have their own form and fee for the ceremony.</li>
<li><b>On the day:</b> bring the license, valid IDs and two witnesses aged 18 and up. You, the witnesses and the officiant sign the Certificate of Marriage.{{R:fc}}</li>
<li><b>After:</b> the officiant sends the certificate to the LCR within 15 days; you keep the original.{{R:fc}} Request the PSA copy after a few months.{{R:psa-wait}}</li>
</ol>
<h2 id="where">4. Where it can be held</h2>
<p>In the judge’s chambers or in open court, or at the mayor’s office. It may be held elsewhere for a marriage at the point of death or in a remote place, or <b>when both parties ask for it in a written request</b> to the officiant.{{R:fc}} So a garden or reception venue is possible, as long as there is a notarized <b>Affidavit of Request for Change of Venue</b> signed by both of you, the judge or mayor agrees, and the venue is still within his or her jurisdiction. It is given to the officiant before the wedding and filed with the registration at the LCR.{{R:qc}} Details in the <a href="{g('marriage-license-requirements','en')}#venue">requirements</a>; there is a <a href="/change-of-venue/">free maker</a>.</p>
<div class="tip">A civil wedding is in no way “lesser” in the eyes of the law. Many couples marry civilly first and hold a church wedding on another date; the church then simply asks for the PSA copy of the marriage certificate.{{R:cathedral}}</div>
<h2 id="faq">5. Frequently asked questions</h2>
{faq_html(FAQ_C_EN)}
'''
write('civil-wedding-philippines',
 ('Civil wedding sa Pilipinas: paano magpakasal sa judge o mayor · Gabay',
  'Sino ang puwedeng magkasal, requirements, hakbang-hakbang, saan puwedeng ganapin, at ang mga madalas itanong tungkol sa civil wedding. Batay sa Family Code at Local Government Code.',
  'Civil wedding sa Pilipinas: paano magpakasal sa judge o mayor',
  'Pareho ang bisa ng civil at church wedding. Narito kung sino ang nagkakasal, ano ang dadalhin, at paano ang araw mismo.', TL, FAQ_C_TL),
 ('Civil wedding in the Philippines: how to marry before a judge or mayor · Guide',
  'Who can officiate, the requirements, the steps, where it can be held, and frequently asked questions about civil weddings. Based on the Family Code and the Local Government Code.',
  'Civil wedding in the Philippines: how to marry before a judge or mayor',
  'Civil and church weddings are equally valid. Here is who officiates, what to bring, and how the day itself goes.', EN, FAQ_C_EN))

# =====================================================================================
# 6. CHURCH WEDDING
# =====================================================================================
FAQ_CH_TL = [
 ("Kailangan pa ba ng marriage license kung sa church magpapakasal?", "Oo. Requirement ng Family Code ang license sa lahat ng kasal maliban sa iilang exemption. Hinihingi rin ito ng mga church, tulad ng Manila Cathedral, bago ang kasal."),
 ("Paano kung hindi pala rehistrado sa PSA ang pastor na nagkasal?", "Void ang kasal kung walang awtoridad ang nagkasal, maliban kung ang isa sa inyo ay naniwala nang may good faith na may awtoridad siya. Para hindi umabot doon, hingin sa pastor ang kopya ng kanyang valid na CRASM bago ang kasal."),
 ("Puwede bang magpakasal sa church kahit hindi kami member?", "Ayon sa Family Code, kahit isa sa ikakasal ay dapat kabilang sa church o religious sect ng nagkakasal. Ang church mismo ang nagtatakda kung paano ito patunayan."),
 ("Kasal na kami sa civil. Puwede pa bang mag-church wedding?", "Oo. Hihingin ng church ang PSA copy ng inyong marriage certificate at ang sarili nitong requirements. Hindi na kailangan ng bagong marriage license dahil kasal na kayo sa batas."),
]
FAQ_CH_EN = [
 ("Do we still need a marriage license for a church wedding?", "Yes. The Family Code requires the license for every marriage except a few exempt cases. Churches such as the Manila Cathedral also require it before the wedding."),
 ("What if the pastor who married us was not registered with the PSA?", "A marriage is void when the officiant had no authority, unless either of you believed in good faith that he had it. To avoid that situation, ask the pastor for a copy of his valid CRASM before the wedding."),
 ("Can we marry in a church where we are not members?", "Under the Family Code at least one of the couple must belong to the church or religious sect of the officiant. The church itself decides how that is shown."),
 ("We are already civilly married. Can we still have a church wedding?", "Yes. The church will ask for the PSA copy of your marriage certificate and its own requirements. No new marriage license is needed, because you are already married in law."),
]
TL = f'''
<nav class="toc" aria-label="Laman"><b>Laman ng gabay</b><a href="#batas">Ang hinihingi ng batas</a><a href="#catholic">Catholic</a><a href="#evangelical">Evangelical at Protestant</a><a href="#pastor">Para sa pastor</a><a href="#faq">FAQ</a></nav>
<p>Sa church wedding, ang pari, pastor o minister ang nagkakasal, kaya dalawa ang set ng requirements: ang hinihingi ng <b>batas</b> (pareho sa lahat) at ang hinihingi ng <b>church</b> (iba-iba bawat denominasyon at parish). Narito ang dalawa.</p>
<h2 id="batas">1. Ang hinihingi ng batas sa church wedding</h2>
<ul>
<li><b>Valid na marriage license</b> mula sa LCR, tulad ng sa civil wedding.{{R:fc}} Nasa <a href="{g('marriage-license-requirements','fil')}">Requirements ng marriage license</a> ang listahan.</li>
<li><b>Awtoridad ng nagkakasal.</b> Ang pari, pastor, minister, imam o rabbi ay dapat (1) awtorisado ng kanyang church, (2) rehistrado sa Civil Registrar General (ang CRASM mula sa PSA), (3) kumikilos sa loob ng written authority ng church, at (4) kahit isa sa ikakasal ay kabilang sa church niya.{{R:fc}}</li>
<li><b>Dalawang witness</b> na nasa legal na edad, at ang personal ninyong pagsasabing tinatanggap ninyo ang isa’t isa bilang mag-asawa.{{R:fc}}</li>
<li><b>Lugar:</b> church, chapel o temple. Kung sa garden, hotel, resort, bahay o ibang venue ang kasal, kailangan ng notarized <b>Affidavit of Request for Change of Venue</b> na pirmado ninyong dalawa, na ibibigay sa pari o pastor bago ang kasal at isasama sa registration sa LCR.{{R:fc}}{{R:qc}} Detalye sa <a href="{g('marriage-license-requirements','fil')}#venue">requirements</a>; may <a href="/change-of-venue/">libreng maker</a>.</li>
<li><b>Pagkatapos:</b> ipapasa ng nagkasal ang Certificate of Marriage sa LCR sa loob ng 15 araw.{{R:fc}}</li>
</ul>
<h2 id="catholic">2. Catholic church wedding</h2>
<p>Iba-iba ang detalye bawat parish at diocese, pero pareho ang balangkas. Narito ang listahan ng Manila Cathedral bilang halimbawa:{{R:cathedral}}</p>
<ul>
<li>Bagong <b>baptismal at confirmation certificate</b> ng bawat isa na may “For Marriage Purposes”, valid nang 6 na buwan.</li>
<li><b>Marriage banns</b> na ipo-post sa parish ng bawat isa nang tatlong sunod na Linggo. Kung higit 6 na buwan kayong nakatira sa ibang lugar, banns mula roon; kung nasa abroad, Certificate of Freedom to Marry mula sa parish doon o Affidavit of Free Status.</li>
<li><b>CENOMAR</b> (para sa Filipino).</li>
<li><b>Canonical interview</b> ng pari.</li>
<li><b>Pre-Cana seminar.</b></li>
<li><b>Marriage license</b> mula sa LCR, valid nang 120 araw.</li>
<li>Dagdag kung may dating kasal: PSA death certificate ng dating asawa (balo); Chancery clearance at Final Declaration of Nullity mula sa Matrimonial Tribunal (annulled sa church); Chancery clearance at divorce decree (divorced). Kung foreigner: Chancery clearance, certificate of legal capacity mula sa embassy, at Certificate of Freedom to Marry mula sa parish sa sariling bansa. Kung mixed marriage: promissory note na aprubado ng bishop.</li>
<li>Kung kasal na sa civil: PSA copy ng marriage certificate.</li>
</ul>
<p>Mag-reserve nang maaga at humingi ng sariling listahan ng parish ninyo, dahil may mga parish na may dagdag na seminar, orientation o reservation fee.{{R:cathedral}}</p>
<h2 id="evangelical">3. Evangelical, Baptist, Pentecostal at iba pang Protestant church</h2>
<p>Walang iisang listahan para sa mga evangelical at Protestant church; ang bawat church ang nagtatakda ng sarili nitong requirements. Karaniwang hinihingi:</p>
<ul>
<li><b>Pre-marital counseling</b> kasama ang pastor, madalas ilang session sa loob ng ilang linggo o buwan.</li>
<li><b>Membership o pagdalo</b> sa church ng kahit isa sa inyo, dahil kondisyon ito ng Family Code sa awtoridad ng pastor.{{R:fc}}</li>
<li><b>Marriage license</b> at PSA papers, at kung 18–25: ang Certificate of Marriage Counseling na puwedeng pirmahan ng pastor ninyo bilang minister ng church.{{R:fc}}</li>
<li>Ang <b>wedding ceremony</b> mismo: vows, exchange of rings, pronouncement, at ang pagpirma sa Certificate of Marriage sa harap ng dalawang witness.{{R:fc}}</li>
</ul>
<h2 id="pastor">4. Para sa pastor na magkakasal</h2>
<p>Bago ka magkasal, kailangan mo ng valid na <b>CRASM</b> (Certificate of Registration of Authority to Solemnize Marriage) mula sa PSA, at dapat nasa loob ng validity at territorial jurisdiction nito ang kasal.{{R:fc}} Isusulat mo ang CRASM number sa Certificate of Marriage at ikaw ang magpapasa nito sa LCR sa loob ng 15 araw.{{R:fc}} Nasa <a href="/guides/crasm-solemnizing-officer/">gabay sa CRASM</a> ang buong proseso ng application at renewal, at may libreng document maker para sa mga sulat ng church.{{R:crasm}}</p>
<div class="cta"><p>Para sa pastor: ang requirements ng PSA, ang mga sulat ng church, at ang document maker.</p><a class="btn" href="/guides/crasm-solemnizing-officer/">Gabay sa CRASM ›</a></div>
<h2 id="faq">5. Mga madalas itanong</h2>
{faq_html(FAQ_CH_TL)}
'''
EN = f'''
<nav class="toc" aria-label="Contents"><b>In this guide</b><a href="#law">What the law requires</a><a href="#catholic">Catholic</a><a href="#evangelical">Evangelical and Protestant</a><a href="#pastor">For the pastor</a><a href="#faq">FAQ</a></nav>
<p>In a church wedding the priest, pastor or minister officiates, so there are two sets of requirements: what the <b>law</b> requires (the same for everyone) and what the <b>church</b> requires (different for each denomination and parish). Here are both.</p>
<h2 id="law">1. What the law requires of a church wedding</h2>
<ul>
<li>A <b>valid marriage license</b> from the LCR, just as for a civil wedding.{{R:fc}} The list is in <a href="{g('marriage-license-requirements','en')}">Marriage license requirements</a>.</li>
<li><b>The officiant’s authority.</b> The priest, pastor, minister, imam or rabbi must be (1) authorized by his church, (2) registered with the Civil Registrar General (the CRASM from the PSA), (3) acting within the written authority of the church, and (4) at least one of the couple must belong to his church.{{R:fc}}</li>
<li><b>Two witnesses</b> of legal age, and your personal declaration that you take each other as husband and wife.{{R:fc}}</li>
<li><b>Place:</b> a church, chapel or temple. For a garden, hotel, resort, home or other venue, you need a notarized <b>Affidavit of Request for Change of Venue</b> signed by both of you, given to the priest or pastor before the wedding and filed with the registration at the LCR.{{R:fc}}{{R:qc}} Details in the <a href="{g('marriage-license-requirements','en')}#venue">requirements</a>; there is a <a href="/change-of-venue/">free maker</a>.</li>
<li><b>Afterwards:</b> the officiant sends the Certificate of Marriage to the LCR within 15 days.{{R:fc}}</li>
</ul>
<h2 id="catholic">2. Catholic church wedding</h2>
<p>Details differ per parish and diocese, but the structure is the same. Here is the Manila Cathedral’s list as an example:{{R:cathedral}}</p>
<ul>
<li>Fresh <b>baptismal and confirmation certificates</b> of each party marked “For Marriage Purposes”, valid for 6 months.</li>
<li><b>Marriage banns</b> posted at each party’s parish for three consecutive Sundays. If you lived elsewhere for more than 6 months, banns from there; if abroad, a Certificate of Freedom to Marry from that parish or an Affidavit of Free Status.</li>
<li><b>CENOMAR</b> (for Filipinos).</li>
<li><b>Canonical interview</b> with the priest.</li>
<li><b>Pre-Cana seminar.</b></li>
<li><b>Marriage license</b> from the LCR, valid for 120 days.</li>
<li>Extra if previously married: the PSA death certificate of the former spouse (widowed); Chancery clearance and the Final Declaration of Nullity from the Matrimonial Tribunal (church annulment); Chancery clearance and the divorce decree (divorced). Foreigners: Chancery clearance, a certificate of legal capacity from the embassy, and a Certificate of Freedom to Marry from the home parish. Mixed marriages: a promissory note approved by the bishop.</li>
<li>If already civilly married: the PSA copy of the marriage certificate.</li>
</ul>
<p>Reserve early and ask your own parish for its list, since some parishes add a seminar, an orientation or a reservation fee.{{R:cathedral}}</p>
<h2 id="evangelical">3. Evangelical, Baptist, Pentecostal and other Protestant churches</h2>
<p>There is no single list for evangelical and Protestant churches; each church sets its own requirements. Commonly asked:</p>
<ul>
<li><b>Pre-marital counseling</b> with the pastor, often several sessions over weeks or months.</li>
<li><b>Membership or attendance</b> of at least one of you, because the Family Code makes it a condition of the pastor’s authority.{{R:fc}}</li>
<li>The <b>marriage license</b> and PSA papers, and for ages 18–25 the Certificate of Marriage Counseling, which your pastor may sign as minister of the church.{{R:fc}}</li>
<li>The <b>wedding ceremony</b> itself: vows, the exchange of rings, the pronouncement, and the signing of the Certificate of Marriage before two witnesses.{{R:fc}}</li>
</ul>
<h2 id="pastor">4. For the pastor who will officiate</h2>
<p>Before you solemnize a marriage you need a valid <b>CRASM</b> (Certificate of Registration of Authority to Solemnize Marriage) from the PSA, and the wedding must fall within its validity and territorial jurisdiction.{{R:fc}} You write the CRASM number on the Certificate of Marriage and you file it with the LCR within 15 days.{{R:fc}} The <a href="/guides/en/crasm-solemnizing-officer/">CRASM guide</a> covers the whole application and renewal, with a free document maker for the church’s letters.{{R:crasm}}</p>
<div class="cta"><p>For pastors: the PSA requirements, the church letters, and the document maker.</p><a class="btn" href="/guides/en/crasm-solemnizing-officer/">CRASM guide ›</a></div>
<h2 id="faq">5. Frequently asked questions</h2>
{faq_html(FAQ_CH_EN)}
'''
write('church-wedding-requirements',
 ('Church wedding requirements sa Pilipinas: Catholic, evangelical at ang CRASM ng pastor · Gabay',
  'Ang hinihingi ng batas (license, CRASM ng pastor o pari, witnesses) at ng church: baptismal at confirmation certificates, canonical interview, Pre-Cana, banns.',
  'Church wedding sa Pilipinas: ang hinihingi ng batas at ng church',
  'Catholic at evangelical/Protestant requirements, ang kondisyon ng Family Code sa pari o pastor na magkakasal, at ang CRASM.', TL, FAQ_CH_TL),
 ('Church wedding requirements in the Philippines: Catholic, evangelical and the pastor’s CRASM · Guide',
  'What the law requires (license, the officiant’s CRASM, witnesses) and what the church asks: baptismal and confirmation certificates, interview, Pre-Cana, banns.',
  'Church wedding in the Philippines: what the law and the church require',
  'Catholic and evangelical/Protestant requirements, the Family Code’s conditions on the priest or pastor who officiates, and the CRASM.', EN, FAQ_CH_EN))

# =====================================================================================
# 7. AFTER THE WEDDING
# =====================================================================================
TL = f'''
<nav class="toc" aria-label="Laman"><b>Laman ng gabay</b><a href="#reg">Registration</a><a href="#psa">PSA marriage certificate</a><a href="#apelyido">Apelyido ng babae</a><a href="#update">SSS, BIR, passport at iba pa</a><a href="#tandaan">Tandaan</a></nav>
<p>Hindi natatapos sa “I do” ang proseso. Kailangang mairehistro ang kasal, makuha ang PSA marriage certificate, at ma-update ang mga record ninyo. Narito ang pagkakasunod-sunod at kung gaano katagal.</p>
<h2 id="reg">1. Registration ng kasal</h2>
<ul>
<li>Ang <b>nagkasal</b> ang obligadong magpasa ng duplicate at triplicate ng Certificate of Marriage sa LCR ng lugar ng kasal sa loob ng <b>15 araw</b> (30 araw kung kasal na walang license sa ilalim ng Article 34).{{R:fc}}{{R:qc}} Ang original ay sa inyo.{{R:fc}}</li>
<li>May maliit na registration fee sa LCR; hal. ₱30 sa Quezon City.{{R:qc}}</li>
<li>Pagkalipas ng ilang linggo, puwede na kayong kumuha ng <b>certified copy mula sa LCR</b>. Tinatanggap ito ng maraming ahensya habang wala pa ang PSA copy; tinatanggap ito ng DFA kung wala pa o hindi mabasa ang PSA copy.{{R:dfa}}</li>
</ul>
<h2 id="psa">2. Kailan makukuha ang PSA marriage certificate</h2>
<p>Ipapadala ng LCR ang record sa PSA, at kailangan pang i-verify at i-digitize bago ito makuha. Ayon sa PSA Serbilis: hindi bababa sa <b>2–4 na buwan</b> pagkatapos ng kasal kung sa Metro Manila, at hindi bababa sa <b>6 na buwan</b> kung sa probinsya.{{R:psa-wait}} Kapag masyadong maaga nag-request, “no record” ang lalabas, kaya maghintay muna.</p>
<p>Pag-order: ₱155 bawat kopya sa PSA outlet (may appointment) o ₱365 kung ipapadala.{{R:psa-fees}}{{R:psa-online}} Kumuha ng 2–3 kopya; kakailanganin sa SSS, PhilHealth, bangko, passport at iba pa. Dahil sa RA 11909, <b>walang expiry</b> ang PSA marriage certificate, kaya hindi na kailangang kumuha ng bago tuwing may transaksyon.{{R:ra11909}}</p>
<h2 id="apelyido">3. Apelyido ng babae: ano ang pagpipilian</h2>
<p>Ayon sa Civil Code, <b>puwedeng</b> gamitin ng babaeng may asawa ang (1) kanyang first name at maiden surname na idadagdag ang apelyido ng asawa, (2) kanyang first name at ang apelyido ng asawa, o (3) ang buong pangalan ng asawa na may “Mrs.”{{R:civ}} Ang salita ng batas ay “may use”, kaya opsyon ito, hindi obligasyon: puwedeng manatili ang maiden name. Kinukumpirma ito ng DFA: kung mananatili sa maiden name, hindi na kailangan ng marriage certificate sa passport.{{R:dfa}}</p>
<div class="warn"><b>Bago magdesisyon:</b> kapag ginamit na ang apelyido ng asawa sa passport, <b>isang beses lang</b> puwedeng bumalik sa maiden name sa ilalim ng New Philippine Passport Act (RA 11983), at dapat nakabalik na rin ang ibang IDs.{{R:dfa}} Pag-isipang mabuti kung magpapalit, dahil lahat ng IDs, bank accounts, licenses at records ay kailangang i-update nang sabay-sabay.</div>
<h2 id="update">4. Ano ang i-update pagkatapos ng kasal</h2>
<table class="rq"><tr><th>Ahensya</th><th>Form at requirement</th></tr>
<tr><td>SSS</td><td>Member Data Change Request (Form E-4), change of civil status mula single to married; kalakip ang marriage certificate (LCR-registered o PSA).{{R:sss}}</td></tr>
<tr><td>BIR</td><td>Form 1905, change in civil status; kalakip ang photocopy ng marriage contract. Sa RDO kung saan ka rehistrado.{{R:bir}}</td></tr>
<tr><td>DFA passport</td><td>Kung gagamitin ng babae ang apelyido ng asawa: mag-renew na may PSA marriage certificate (original at photocopy). Kung mananatili sa maiden name, walang kailangang gawin.{{R:dfa}}</td></tr>
<tr><td>PhilHealth, Pag-IBIG, GSIS</td><td>May kani-kaniyang member data update form; dalhin ang marriage certificate. Para madeklara ang asawa bilang dependent o beneficiary.</td></tr>
<tr><td>Employer, bangko, insurance, PRC, LTO, PhilSys</td><td>Ipaalam ang bagong civil status at, kung nagpalit, ang bagong apelyido, na may kopya ng marriage certificate.</td></tr></table>
<h2 id="tandaan">5. Tandaan</h2>
<ul>
<li>I-update muna ang SSS at BIR kahit hindi magpapalit ng apelyido, dahil nakakaapekto ang civil status sa benefits at beneficiaries.{{R:sss}}{{R:bir}}</li>
<li>Itago ang original na Certificate of Marriage sa ligtas na lugar; isa itong lifetime document.{{R:ra11909}}</li>
<li>Kung may mali sa marriage certificate (spelling, petsa), ipaayos sa LCR sa lalong madaling panahon; may hiwalay na proseso at bayad ang correction.</li>
</ul>
<div class="cta"><p>Balikan ang buong proseso mula simula.</p><a class="btn" href="{g('wedding-philippines-guide','fil')}">Paano magpakasal sa Pilipinas ›</a></div>
'''
EN = f'''
<nav class="toc" aria-label="Contents"><b>In this guide</b><a href="#reg">Registration</a><a href="#psa">PSA marriage certificate</a><a href="#surname">The wife’s surname</a><a href="#update">SSS, BIR, passport and more</a><a href="#remember">Remember</a></nav>
<p>The process does not end at “I do”. The marriage has to be registered, the PSA marriage certificate obtained, and your records updated. Here is the order and how long each takes.</p>
<h2 id="reg">1. Registering the marriage</h2>
<ul>
<li>The <b>officiant</b> must send the duplicate and triplicate of the Certificate of Marriage to the LCR of the place of the wedding within <b>15 days</b> (30 days for a license-exempt marriage under Article 34).{{R:fc}}{{R:qc}} The original is yours.{{R:fc}}</li>
<li>The LCR charges a small registration fee; e.g. ₱30 in Quezon City.{{R:qc}}</li>
<li>After a few weeks you can get a <b>certified copy from the LCR</b>. Many agencies accept it while the PSA copy is not yet available; the DFA accepts it when the PSA copy is unavailable or unreadable.{{R:dfa}}</li>
</ul>
<h2 id="psa">2. When the PSA marriage certificate becomes available</h2>
<p>The LCR transmits the record to the PSA, which verifies and digitizes it before copies can be issued. According to PSA Serbilis: at least <b>2–4 months</b> after the wedding for Metro Manila, and at least <b>6 months</b> for the provinces.{{R:psa-wait}} Requesting too early returns “no record”, so wait it out.</p>
<p>Ordering: ₱155 per copy at a PSA outlet (by appointment) or ₱365 delivered.{{R:psa-fees}}{{R:psa-online}} Get 2–3 copies; you will need them for SSS, PhilHealth, banks, the passport and more. Under RA 11909 the PSA marriage certificate <b>does not expire</b>, so you need not get a new one for every transaction.{{R:ra11909}}</p>
<h2 id="surname">3. The wife’s surname: the options</h2>
<p>Under the Civil Code, a married woman <b>may</b> use (1) her first name and maiden surname with her husband’s surname added, (2) her first name and her husband’s surname, or (3) her husband’s full name with “Mrs.”{{R:civ}} The law says “may use”, so it is an option, not an obligation: keeping the maiden name is allowed. The DFA confirms this: a woman who keeps her maiden name needs no marriage certificate for her passport.{{R:dfa}}</p>
<div class="warn"><b>Before deciding:</b> once the husband’s surname is used on the passport, reverting to the maiden name is allowed <b>only once</b> under the New Philippine Passport Act (RA 11983), and the other IDs must already have been reverted too.{{R:dfa}} Think it through, because every ID, bank account, license and record would need updating at the same time.</div>
<h2 id="update">4. What to update after the wedding</h2>
<table class="rq"><tr><th>Agency</th><th>Form and requirement</th></tr>
<tr><td>SSS</td><td>Member Data Change Request (Form E-4), change of civil status from single to married; attach the marriage certificate (LCR-registered or PSA).{{R:sss}}</td></tr>
<tr><td>BIR</td><td>Form 1905, change in civil status; attach a photocopy of the marriage contract. File at the RDO where you are registered.{{R:bir}}</td></tr>
<tr><td>DFA passport</td><td>If the wife will use the husband’s surname: renew with the PSA marriage certificate (original and photocopy). If she keeps her maiden name, nothing needs to be done.{{R:dfa}}</td></tr>
<tr><td>PhilHealth, Pag-IBIG, GSIS</td><td>Each has its own member data update form; bring the marriage certificate, so the spouse can be declared as dependent or beneficiary.</td></tr>
<tr><td>Employer, banks, insurance, PRC, LTO, PhilSys</td><td>Report the new civil status and, if changed, the new surname, with a copy of the marriage certificate.</td></tr></table>
<h2 id="remember">5. Remember</h2>
<ul>
<li>Update SSS and BIR even if no surname changes, because civil status affects benefits and beneficiaries.{{R:sss}}{{R:bir}}</li>
<li>Keep the original Certificate of Marriage somewhere safe; it is a lifetime document.{{R:ra11909}}</li>
<li>If the marriage certificate has an error (spelling, date), have it corrected at the LCR as soon as possible; corrections have their own process and fee.</li>
</ul>
<div class="cta"><p>Back to the whole process from the start.</p><a class="btn" href="{g('wedding-philippines-guide','en')}">How to get married in the Philippines ›</a></div>
'''
write('after-the-wedding',
 ('Pagkatapos ng kasal: registration, PSA marriage certificate, apelyido, SSS, BIR at passport · Gabay',
  'Kailan makukuha ang PSA marriage certificate, ano ang pagpipilian sa apelyido ng babae, at ano ang i-update sa SSS, BIR, DFA, PhilHealth at Pag-IBIG. Batay sa mga opisyal na page.',
  'Pagkatapos ng kasal: registration, PSA marriage certificate, apelyido at mga i-update',
  'Ang 15-araw na registration, ang 2–6 na buwang paghihintay sa PSA copy, ang opsyon sa apelyido ng babae, at ang forms ng SSS, BIR at DFA.', TL),
 ('After the wedding: registration, PSA marriage certificate, surname, SSS, BIR and passport · Guide',
  'When the PSA marriage certificate becomes available, the wife’s surname options, and what to update at SSS, BIR, DFA, PhilHealth and Pag-IBIG. Based on official pages.',
  'After the wedding: registration, the PSA marriage certificate, surnames and what to update',
  'The 15-day registration, the 2–6 month wait for the PSA copy, the wife’s surname options, and the SSS, BIR and DFA forms.', EN))

# =====================================================================================
# 8. FAQ
# =====================================================================================
FAQ_TL = [
 ("Ilang taon dapat para makapagpakasal sa Pilipinas?", "18 pataas ang dalawa. Void ang kasal kung wala pang 18 ang isa, kahit pumayag ang magulang, at krimen ang child marriage sa ilalim ng RA 11596. Kung 18–20, kailangan ng parental consent; kung 21–24, parental advice; at sa parehong kaso, certificate of marriage counseling.{{R:fc}}{{R:ra11596}}"),
 ("Saan kami mag-a-apply ng marriage license?", "Sa Local Civil Registrar ng city o municipality kung saan karaniwang nakatira ang kahit isa sa inyo. Kapag nailabas, puwedeng gamitin ang license kahit saan sa Pilipinas.{{R:fc}}"),
 ("Gaano katagal bago makuha ang license at gaano katagal ito valid?", "Ipo-post ang application nang 10 sunod na araw, at karaniwang inilalabas ang license sa ika-11 araw. Valid ito nang 120 araw mula sa issue; pagkatapos nito, automatic na kanselado.{{R:fc}}{{R:qc}}"),
 ("Kailangan ba talaga ang seminar?", "Oo. Ayon sa RA 10354, hindi maglalabas ng marriage license ang LCR kung walang Certificate of Compliance mula sa local Family Planning Office, na nagpapatunay na nakatanggap kayo ng instruction sa responsible parenthood, family planning, breastfeeding at infant nutrition. Libre ito. Tinatawag itong PMOC sa karamihan ng LGU.{{R:rprh}}{{R:pmoc}}"),
 ("Magkano lahat ang bayad sa gobyerno?", "Karaniwang nasa ₱1,000 hanggang ₱1,500 para sa dalawa: ₱155 bawat PSA birth certificate at ₱210 bawat CENOMAR sa outlet (mas mahal kung ipapadala), ang marriage license fee na itinatakda ng LGU (hal. ₱250 sa Quezon City), at maliit na registration fee pagkatapos. Libre ang PMOC at libre ang license para sa indigent.{{R:psa-fees}}{{R:psa-online}}{{R:qc}}{{R:rprh}}{{R:fc}}"),
 ("May expiry ba ang CENOMAR at PSA birth certificate?", "Walang expiry sa batas ang PSA birth, marriage at death certificate dahil sa RA 11909. Hindi sakop nito ang CENOMAR, at maraming LCR ang humihingi ng CENOMAR na issued sa loob ng 6 na buwan, kaya kunin ito nang malapit sa application.{{R:ra11909}}{{R:pasig}}"),
 ("Kailangan ba ng appointment sa PSA?", "Oo. Mula 23 Marso 2026, kailangan ng appointment sa lahat ng PSA CRS outlet, kasama ang may National ID. Libre ang pag-book sa appointment.psa.gov.ph. Puwede ring mag-order online sa PSAHelpline.ph at ipadala sa bahay.{{R:psa-appt}}{{R:psa-online}}"),
 ("Puwede bang magpakasal nang walang license?", "Sa iilang kaso lang: kasal kapag nasa bingit ng kamatayan ang isa, kapag walang transportasyon papunta sa LCR, kasal ng mga Muslim at katutubo ayon sa kanilang kaugalian, at ang mag-asawang limang taon nang nagsasama nang walang legal impediment, na pipirma ng affidavit. Sa lahat ng iba, void ang kasal na walang license.{{R:fc}}"),
 ("Paano kung foreigner ang mapapangasawa ko?", "Kailangan niya ng certificate of legal capacity to contract marriage mula sa embassy o consulate niya. May mga bansa na affidavit ang ibinibigay; ang US citizens, halimbawa, ay nagpapa-notaryo ng affidavit, at puwede na ito sa Pilipinas mula 2021. Itanong sa embassy niya at sa LCR ninyo kung ano ang tinatanggap.{{R:fc}}{{R:usemb}}"),
 ("Dati akong kasal. Ano ang dadalhin ko?", "Kung balo: PSA death certificate ng dating asawa. Kung annulled o declared void: court decision, certificate of finality at annotated PSA marriage certificate. Kung foreign divorce ang kinuha ng dating asawang foreigner: kailangan munang kilalanin ng korte sa Pilipinas ang divorce. Sa lahat ng kasong ito, Advisory on Marriages ang ibibigay ng PSA sa halip na CENOMAR.{{R:fc}}{{R:qc}}"),
 ("Civil wedding muna, church wedding sa susunod: puwede ba?", "Oo, karaniwan ito. Isang beses lang kayo ikakasal sa batas (sa civil); sa church wedding, hihingin ng church ang PSA copy ng inyong marriage certificate at ang sarili nitong requirements.{{R:cathedral}}"),
 ("Paano ko malalaman kung awtorisadong magkasal ang pastor o pari?", "Hingin ang kopya ng kanyang CRASM mula sa PSA at tingnan ang validity at territorial jurisdiction. Kailangan ding kahit isa sa inyo ay kabilang sa church niya. Void ang kasal kung walang awtoridad ang nagkasal, maliban kung good faith na naniwala ang isa sa inyo na mayroon.{{R:fc}}{{R:crasm}}"),
 ("Kailan namin makukuha ang PSA marriage certificate?", "Hindi bababa sa 2–4 na buwan pagkatapos ng kasal kung sa Metro Manila, at hindi bababa sa 6 na buwan kung sa probinsya, dahil ipapadala pa ng LCR sa PSA at ide-digitize. Habang wala pa, kumuha ng certified copy sa LCR.{{R:psa-wait}}"),
 ("Obligado bang gamitin ng babae ang apelyido ng asawa?", "Hindi. Opsyon ito ayon sa Civil Code, at puwedeng manatili ang maiden name; sinasabi rin ng DFA na hindi kailangan ng marriage certificate sa passport kung mananatili sa maiden name. Kapag nagpalit na, isang beses lang puwedeng bumalik sa maiden name sa passport.{{R:civ}}{{R:dfa}}"),
 ("Puwede bang sa reception venue o sa bahay ang kasal?", "Oo, kung parehong hihiling ang ikakasal sa nagkakasal sa pamamagitan ng notarized Affidavit of Request for Change of Venue (sworn statement na nagtatalaga ng lugar). Kung wala, sa court o office ng mayor, o sa church, chapel o temple ang kasal. Hinihingi rin ng LCR ang affidavit sa registration. May libreng maker sa agapay.dunong.org/change-of-venue/.{{R:fc}}{{R:qc}}"),
 ("Kailangan ba ng wedding coordinator o fixer para sa papeles?", "Hindi. Lahat ng hakbang sa seryeng ito ay puwedeng gawin ninyo mismo sa PSA, LCR at church. Huwag magbayad sa mga nag-aalok ng “express” na license o PSA papers; libre ang PSA appointment at itinatakda ng LGU ang bayad sa license.{{R:psa-appt}}{{R:fc}}"),
]
FAQ_EN = [
 ("How old must we be to marry in the Philippines?", "Both must be 18 or older. A marriage is void if either is under 18, even with parental consent, and child marriage is a crime under RA 11596. At 18–20 you need parental consent; at 21–24, parental advice; and in both cases a certificate of marriage counseling.{{R:fc}}{{R:ra11596}}"),
 ("Where do we apply for the marriage license?", "At the Local Civil Registrar of the city or municipality where either of you habitually resides. Once issued, the license can be used anywhere in the Philippines.{{R:fc}}"),
 ("How long does the license take and how long is it valid?", "The application is posted for 10 consecutive days, and the license is usually released on the 11th day. It is valid for 120 days from issue; after that it is automatically cancelled.{{R:fc}}{{R:qc}}"),
 ("Is the seminar really required?", "Yes. Under RA 10354 the LCR cannot issue a marriage license without the Certificate of Compliance from the local Family Planning Office, certifying that you received instruction on responsible parenthood, family planning, breastfeeding and infant nutrition. It is free. Most LGUs call it the PMOC.{{R:rprh}}{{R:pmoc}}"),
 ("How much are all the government fees?", "Usually around ₱1,000 to ₱1,500 for both of you: ₱155 per PSA birth certificate and ₱210 per CENOMAR at the outlet (more if delivered), the marriage license fee set by the LGU (e.g. ₱250 in Quezon City), and a small registration fee afterwards. The PMOC is free and the license is free for indigent applicants.{{R:psa-fees}}{{R:psa-online}}{{R:qc}}{{R:rprh}}{{R:fc}}"),
 ("Do the CENOMAR and PSA birth certificate expire?", "PSA birth, marriage and death certificates no longer expire under RA 11909. That law does not cover the CENOMAR, and many LCRs want a CENOMAR issued within 6 months, so get it close to the application.{{R:ra11909}}{{R:pasig}}"),
 ("Do I need an appointment at the PSA?", "Yes. Since 23 March 2026 every PSA CRS outlet requires an appointment, National ID holders included. Booking is free at appointment.psa.gov.ph. You can also order online at PSAHelpline.ph for home delivery.{{R:psa-appt}}{{R:psa-online}}"),
 ("Can we marry without a license?", "Only in a few cases: a marriage when one party is at the point of death, when there is no transportation to the LCR, marriages of Muslims and indigenous peoples under their customs, and a couple who have lived together for five years without legal impediment and sign an affidavit. In every other case a marriage without a license is void.{{R:fc}}"),
 ("What if my fiancé or fiancée is a foreigner?", "He or she needs a certificate of legal capacity to contract marriage from his or her embassy or consulate. Some countries issue an affidavit instead; U.S. citizens, for example, sign a notarized affidavit, which since 2021 may be notarized in the Philippines. Ask the embassy and your LCR what they accept.{{R:fc}}{{R:usemb}}"),
 ("I was married before. What do I bring?", "If widowed: the PSA death certificate of the former spouse. If annulled or declared void: the court decision, certificate of finality and annotated PSA marriage certificate. If your foreign former spouse obtained a divorce abroad: a Philippine court must first recognize the divorce. In all these cases PSA issues an Advisory on Marriages instead of a CENOMAR.{{R:fc}}{{R:qc}}"),
 ("Civil wedding now, church wedding later: is that allowed?", "Yes, it is common. You are married in law only once (at the civil wedding); for the church wedding the church asks for the PSA copy of your marriage certificate and its own requirements.{{R:cathedral}}"),
 ("How do I know the pastor or priest is authorized to marry us?", "Ask for a copy of his CRASM from the PSA and check its validity and territorial jurisdiction. At least one of you must also belong to his church. A marriage is void when the officiant lacked authority, unless either of you believed in good faith that he had it.{{R:fc}}{{R:crasm}}"),
 ("When will we get the PSA marriage certificate?", "At least 2–4 months after the wedding in Metro Manila, and at least 6 months in the provinces, because the LCR still transmits the record to the PSA for digitizing. Meanwhile, get a certified copy from the LCR.{{R:psa-wait}}"),
 ("Must the wife take her husband’s surname?", "No. Under the Civil Code it is an option, and she may keep her maiden name; the DFA also says no marriage certificate is needed for the passport if she keeps it. Once changed, reverting to the maiden name on the passport is allowed only once.{{R:civ}}{{R:dfa}}"),
 ("Can the wedding be held at the reception venue or at home?", "Yes, if both of you ask the officiant through a notarized Affidavit of Request for Change of Venue (a sworn statement designating the place). Otherwise the wedding is held in court or at the mayor’s office, or in a church, chapel or temple. The LCR asks for the affidavit at registration too. There is a free maker at agapay.dunong.org/change-of-venue/.{{R:fc}}{{R:qc}}"),
 ("Do we need a wedding coordinator or a fixer for the papers?", "No. Every step in this series can be done by you at the PSA, the LCR and the church. Do not pay anyone offering “express” licenses or PSA papers; PSA appointments are free and the license fee is set by the LGU.{{R:psa-appt}}{{R:fc}}"),
]
TL = f'''
<p>Ang mga tanong na madalas itanong ng mga ikakasal, na may maikling sagot at link sa opisyal na source. Para sa buong proseso, basahin ang <a href="{g('wedding-philippines-guide','fil')}">Paano magpakasal sa Pilipinas</a>.</p>
{faq_html(FAQ_TL)}
<div class="cta"><p>May tanong na wala rito? Sabihin sa amin at idadagdag namin.</p><a class="btn" href="https://dunong.org/feedback/?page=https%3A%2F%2Fagapay.dunong.org%2Fguides%2Fwedding-faq-philippines%2F">Magtanong ›</a></div>
'''
EN = f'''
<p>The questions couples ask most, with short answers and a link to the official source. For the whole process, read <a href="{g('wedding-philippines-guide','en')}">How to get married in the Philippines</a>.</p>
{faq_html(FAQ_EN)}
<div class="cta"><p>A question not answered here? Tell us and we will add it.</p><a class="btn" href="https://dunong.org/en/feedback/?page=https%3A%2F%2Fagapay.dunong.org%2Fguides%2Fen%2Fwedding-faq-philippines%2F">Ask a question ›</a></div>
'''
# FAQ JSON-LD needs plain answers without the {R:...} marks
strip = lambda faq: [(q, re.sub(r'\{\{?R:[a-z0-9-]+\}\}?', '', a)) for q, a in faq]
write('wedding-faq-philippines',
 ('Mga madalas itanong tungkol sa kasal sa Pilipinas (edad, license, seminar, bayad, foreigner) · Gabay',
  '16 na tanong ng mga ikakasal: edad, saan mag-apply, validity ng license, seminar, bayad, CENOMAR, PSA appointment, foreigner, dating kasal at apelyido.',
  'Mga madalas itanong tungkol sa kasal sa Pilipinas',
  'Maiikling sagot sa 16 na tanong ng mga ikakasal, bawat isa ay may link sa batas o opisyal na page.', TL, strip(FAQ_TL)),
 ('Getting married in the Philippines: frequently asked questions (age, license, seminar, fees) · Guide',
  '16 questions couples ask: age, where to apply, license validity, the seminar, fees, CENOMAR, PSA appointments, foreigners, previous marriages and surnames.',
  'Frequently asked questions about getting married in the Philippines',
  'Short answers to 16 questions couples ask, each linked to the law or an official page.', EN, strip(FAQ_EN)))
