#!/usr/bin/env python3
"""Writes guides/crasm-solemnizing-officer/ (Taglish) and guides/en/crasm-solemnizing-officer/ (English).
Run it, then python3 tools/build.py (fills the footer, analytics and sitemap)."""
import json, os, re

B = 'https://agapay.dunong.org'
SLUG = 'crasm-solemnizing-officer'
FAM = re.search(r'<!-- dunong-family -->.*?<!-- /dunong-family -->', open('id/index.html', encoding='utf-8').read(), re.S).group(0)
CSS = open('guides/church-christmas-raffle/index.html', encoding='utf-8').read()
CSS = CSS[CSS.index('<style>'):CSS.index('</style>') + 8]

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
<meta property="og:image" content="{B}/crasm/og.png"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&family=Lora:ital@0;1&display=swap" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&family=Lora:ital@0;1&display=swap"></noscript>
{css}
<!--lan--><!--/lan-->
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
{body}
</article>
</main>
<!--lfoot--><!--/lfoot-->
{fam}
</body>
</html>
'''

def faq_ld(faq):
    return [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]

def page(lang, title, desc, h1, lead, kicker, body, faq):
    url = f'{B}/guides/{SLUG}/' if lang == 'fil' else f'{B}/guides/en/{SLUG}/'
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc, "url": url, "inLanguage": lang,
           "author": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org"}, "publisher": {"@type": "Organization", "name": "Dunong Agapay", "url": B}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": faq_ld(faq)},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Dunong Agapay", "item": B + '/'}, {"@type": "ListItem", "position": 2, "name": "Guides" if lang == 'en' else "Mga gabay", "item": B + '/guides/'}, {"@type": "ListItem", "position": 3, "name": h1, "item": url}]}]
    lsw = (f'<b>Tagalog</b> · <a href="/guides/en/{SLUG}/" hreflang="en" lang="en">English</a>' if lang == 'fil'
           else f'<a href="/guides/{SLUG}/" hreflang="fil" lang="fil">Tagalog</a> · <b>English</b>')
    return HEAD.format(lang=lang, title=title, desc=desc, url=url, B=B, SLUG=SLUG, h1=h1, ld=json.dumps(ld, ensure_ascii=False), css=CSS,
                       guides='Mga gabay' if lang == 'fil' else 'Guides', lsw=lsw, kicker=kicker, lead=lead, body=body, fam=FAM)

CTA_TL = '<div class="cta"><p>Gawin ang lahat ng papeles ng church sa isang form: Certificate of Appointment, Endorsement, Board Resolution, Secretary’s Certificate, cover letter at checklist.</p><a class="btn" href="/crasm/">Buksan ang CRASM Document Maker ›</a></div>'
CTA_EN = '<div class="cta"><p>Make every church paper from one form: Certificate of Appointment, Endorsement, Board Resolution, Secretary’s Certificate, cover letter and checklist.</p><a class="btn" href="/crasm/">Open the CRASM Document Maker ›</a></div>'

FAQ_TL = [
 ("Gaano katagal valid ang CRASM?", "Nakasulat sa sertipiko mismo ang period ng validity. Para sa Filipino clergy, ilang taon ang karaniwang ibinibigay; mas maikli para sa foreigner at nakatali sa visa. Mag-renew bago mag-expire, dahil hindi puwedeng magkasal kapag expired."),
 ("Kailangan bang SEC-registered ang church?", "Sa praktika, oo. Chine-check ng PSA ang registration ng religious organization sa SEC website, at hinihingi ng maraming office ang certified copies ng SEC Certificate of Registration, Articles of Incorporation, By-Laws at GIS. Kung hindi pa registered ang church, ayusin muna iyon."),
 ("Puwede bang magkasal ang pastor kahit saan sa Pilipinas?", "Kung ‘the entire Philippines’ ang nakasulat na territorial jurisdiction sa endorsement at sa CRASM, oo. Kung isang province o city lang ang nakasulat, doon lang. Isa pang kondisyon ng Family Code: kahit isa sa ikakasal ay dapat kabilang sa church ng solemnizing officer."),
 ("Magkano ang bayad?", "₱500 para sa application, at ₱100 bawat certified true copy o certification na hihingin mo sa PSA. Hiwalay pa ang notarial fee ng form at ng Secretary’s Certificate."),
 ("Saan magfa-file?", "Sa PSA Provincial Statistical Office (PSO) ng lugar ng assignment ng pastor, hindi sa Civil Registrar ng munisipyo. Ang PSO ang nagpapasa sa Regional Office na pumipirma ng CRASM."),
]
FAQ_EN = [
 ("How long is a CRASM valid?", "The validity period is printed on the certificate. Filipino clergy usually get several years; foreign clergy get a shorter period tied to their visa. Renew before it expires, because an expired CRASM cannot be used to solemnize."),
 ("Does the church have to be SEC-registered?", "In practice, yes. PSA checks the religious organization's registration on the SEC website, and many offices ask for certified copies of the SEC Certificate of Registration, Articles of Incorporation, By-Laws and GIS. If the church is not registered yet, sort that out first."),
 ("Can the pastor solemnize anywhere in the Philippines?", "If the endorsement and the CRASM say the territorial jurisdiction is the entire Philippines, yes. If only a province or city is written, only there. The Family Code adds one more condition: at least one of the couple must belong to the solemnizing officer's church."),
 ("How much does it cost?", "₱500 for the application, plus ₱100 for each certified true copy or certification you ask PSA for. Notarial fees for the form and the Secretary's Certificate are separate."),
 ("Where do I file?", "At the PSA Provincial Statistical Office (PSO) of the pastor's place of assignment, not at the municipal Civil Registrar. The PSO forwards it to the Regional Office, which signs the CRASM."),
]

def faq_html(faq):
    return ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in faq)

BODY_TL = f'''
<nav class="toc" aria-label="Laman"><b>Laman ng gabay</b><a href="#ano">Ano ang CRASM</a><a href="#sino">Sino ang puwede</a><a href="#requirements">Requirements</a><a href="#church">Papeles ng church</a><a href="#hakbang">Hakbang-hakbang</a><a href="#tips">Tips</a><a href="#checklist">Checklist</a><a href="#faq">FAQ</a></nav>
<p>Bago magkasal ang isang pastor, kailangan niya ng <b>CRASM</b> mula sa PSA. Marami ang nabibigla sa dami ng papeles, lalo na sa mga hinihingi mula sa church. Narito ang buong proseso, mula sa requirements hanggang sa pagkuha ng sertipiko, at ang libreng tool na gumagawa ng lahat ng papeles ng church sa isang form.</p>
{CTA_TL}
<h2 id="ano">1. Ano ang CRASM?</h2>
<p>Ang <b>Certificate of Registration of Authority to Solemnize Marriage (CRASM)</b> ang sertipiko ng Philippine Statistics Authority (PSA), sa pamamagitan ng Office of the Civil Registrar General, na nagpapatunay na rehistrado ang isang pastor, minister, pari, imam o rabbi bilang <b>solemnizing officer</b>. Ayon sa Article 7 ng Family Code, ang minister ng isang church ay puwedeng magkasal kung (1) awtorisado siya ng kanyang church, (2) rehistrado siya sa Civil Registrar General, (3) nasa loob ng written authority ng church ang kasal, at (4) kahit isa sa ikakasal ay kabilang sa church niya.</p>
<p>Nakasulat ang CRASM number at expiry sa bawat marriage certificate. Chine-check ito ng Local Civil Registrar bago ipasa sa PSA, kaya hindi mairerehistro ang kasal kung walang valid CRASM ang nagkasal.</p>
<h2 id="sino">2. Sino ang puwedeng mag-apply?</h2>
<ul>
<li>Pari, head, bishop, president, founder, pastor, minister, imam o rabbi ng isang religion o religious sect.</li>
<li>Dapat may <b>appointment</b> o ordination mula sa church, at <b>endorsement</b> mula sa head ng church o religious sect.</li>
<li>Sa praktika, dapat rehistrado sa SEC ang church bilang religious organization o corporation sole, dahil chine-check ito ng PSA.</li>
<li>Puwede rin ang foreigner na clergy, pero may dagdag na requirements (I-Card o ACR, at nakatali sa visa ang validity).</li>
</ul>
<h2 id="requirements">3. Requirements ng PSA</h2>
<p>Mula sa Citizen’s Charter ng mga PSA Regional Office. Maaaring may kaunting pagkakaiba bawat office, kaya kumpirmahin sa PSO ninyo.</p>
<ol>
<li><b>OCRG-SO Form No. 1</b>, napunan, <b>tatlong kopya</b>, subscribed and sworn (notarized) na may documentary stamp. Kunin sa PSA Provincial Statistical Office; may mga office na nagpapa-download nito.</li>
<li><b>Tatlong 2×2 colored ID picture</b>, puting background, kuha sa loob ng isang buwan, walang salamin, hindi computer-generated, pirmado sa likod.</li>
<li><b>Kopya ng appointment</b> bilang pastor, minister, head, bishop o founder ng church. Hinihingi rin ng ilang office ang <b>certified true copy ng Certificate of Ordination</b>.</li>
<li><b>Endorsement, designation o recommendation</b> mula sa head ng church, inilabas sa loob ng <b>tatlong buwan</b> bago mag-file, na nagsasaad ng: buong pangalan, nationality at kumpletong address ng applicant; lugar ng sambahan kung saan siya regular na nagsasagawa ng rites; at saklaw ng territorial jurisdiction.</li>
<li><b>Certified true copy ng PSA Certificate of Live Birth</b> (first-time applicants), o photocopy ng Philippine passport o PhilID na may original.</li>
<li><b>PSA Marriage Certificate</b> kung babae at kasal (hinihingi ng ilang office).</li>
<li><b>Certificate of Registration sa SEC, Articles of Incorporation, By-Laws at latest General Information Sheet</b> ng church, certified ng head ng church (hinihingi ng ilang office, batay sa Administrative Order No. 1, s. 2007).</li>
<li>Para sa foreigner: I-Card, ACR o ICR mula sa Bureau of Immigration.</li>
<li><b>Bayad:</b> ₱500 para sa application; ₱100 bawat certified true copy o certification; ₱15 kung walang documentary stamp.</li>
</ol>
<h2 id="church">4. Ang mga papeles mula sa church</h2>
<p>Dito karaniwang natatagalan ang mga small church, dahil wala pang nakahandang sulat. Pitong dokumento ang ginagawa ng <a href="/crasm/">CRASM Document Maker</a> mula sa isang form:</p>
<div class="ex"><span class="lb">1 · Certificate of Ordination and Appointment</span><p>Ang “kopya ng appointment” na hinihingi ng PSA. Nagsasaad kung kailan at saan na-ordain at na-appoint ang pastor, at na awtorisado siyang magsagawa ng rites ng church kabilang ang kasal. Pinipirmahan ng head ng church.</p></div>
<div class="ex"><span class="lb">2 · Endorsement letter</span><p>Sulat ng head ng church sa Provincial Statistical Officer, na may limang detalyeng hinihingi ng PSA: buong pangalan, nationality, kumpletong address, lugar ng sambahan, at territorial jurisdiction. Petsahan ito nang malapit sa araw ng pag-file (sa loob ng 3 buwan).</p></div>
<div class="ex"><span class="lb">3 · Board Resolution</span><p>Resolusyon ng Board of Trustees na nagde-designate sa pastor bilang solemnizing officer at nagpapahintulot sa pag-file. Pinipirmahan ng trustees at ni-certify ng Corporate Secretary.</p></div>
<div class="ex"><span class="lb">4 · Secretary’s Certificate</span><p>Sinumpaang pahayag ng Corporate Secretary na totoo ang resolution at certified true copies ang kalakip na SEC papers. <b>Pa-notaryo</b> ito, at pirmahan din ng head ng church bilang attestation.</p></div>
<div class="ex"><span class="lb">5 · Cover letter</span><p>Transmittal ng applicant sa PSO na may listahan ng lahat ng kalakip. Nakakatulong para mabilis ma-check ng SO clerk ang completeness.</p></div>
<div class="ex"><span class="lb">6 · Checklist</span><p>Para sa pastor: lahat ng requirements at hakbang sa isang pahina.</p></div>
<div class="ex"><span class="lb">7 · Sworn Statement ng head ng church</span><p>Kailangan ito kapag walang CRASM ang senior pastor at associate pastor, junior pastor o minister ang mag-a-apply: sinumpaang pahayag ng head na hindi siya nag-apply at ayaw niyang kumuha ng sariling CRASM. <b>Pa-notaryo</b>. Hindi na kailangan kung ang head mismo ang applicant o may CRASM na siya.</p></div>
<p>Mas gusto mong punan sa Word? Nasa parehong page ang <a href="/crasm/#templates">blank .docx templates</a> ng lahat ng pito.</p>
<h2 id="hakbang">5. Hakbang-hakbang</h2>
<ol>
<li><b>Ihanda ang SEC papers ng church.</b> Hanapin ang SEC Certificate of Registration, Articles of Incorporation, By-Laws at ang pinakabagong GIS. Mag-photocopy at lagyan ng “Certified true copy” at pirma ng Secretary.</li>
<li><b>Magpa-board meeting.</b> Aprubahan ang resolution na nagde-designate sa pastor bilang solemnizing officer. Isulat ang resolution number at petsa.</li>
<li><b>Gawin ang mga sulat.</b> Punan ang <a href="/crasm/">CRASM Document Maker</a>, i-print sa long bond, at ipapirma sa tamang tao: head ng church (1, 2, 4), trustees at secretary (3, 4), applicant (5).</li>
<li><b>Pa-notaryo ang Secretary’s Certificate.</b> Dalhin ng Secretary ang valid ID.</li>
<li><b>Kunin at punan ang OCRG-SO Form No. 1</b> sa PSA Provincial Statistical Office. Tatlong kopya, pa-notaryo, may documentary stamp. Maghanda ng 2×2 pictures at PSA birth certificate.</li>
<li><b>I-file sa PSO</b> ng lugar ng assignment. Che-check ng SO clerk ang completeness, magbabayad sa cashier, at kukunin ang official receipt at claim stub.</li>
<li><b>Hintayin ang tawag o SMS.</b> May mga office na nagpapa-interview, nagpapa-attend ng orientation seminar para sa Solemnizing Officers, o nagsasagawa ng field visit sa church. Pagkatapos, pipirmahan ng Regional Director ang CRASM at ipapadala sa PSO.</li>
<li><b>Kunin ang CRASM</b> at mag-photocopy. Isulat ang CRASM number at expiry sa bawat marriage certificate na pipirmahan.</li>
</ol>
<h2 id="tips">6. Tips para hindi mabalik</h2>
<ul>
<li><b>Pareho ang pangalan sa lahat.</b> Ang pangalan sa birth certificate ang gamitin sa form at sa lahat ng sulat ng church, kasama ang middle name.</li>
<li><b>Nationwide ang jurisdiction</b> kung regular na nagkakasal ang pastor sa ibang lugar. Kung “Province of X” lang ang isinulat, doon lang puwede.</li>
<li><b>Bagong endorsement.</b> Kung lumampas ng 3 buwan bago naka-file, gumawa ng bagong endorsement na may bagong petsa.</li>
<li><b>Tanungin muna ang PSO</b> kung may dagdag silang hinihingi (halimbawa, SO Request Form, seminar, o marriage certificate), para isang punta lang.</li>
<li><b>Itago ang kopya</b> ng lahat ng isinumite at ng OR. Kakailanganin ulit ang karamihan sa renewal.</li>
<li><b>Renewal:</b> mag-apply bago mag-expire. Pareho ang proseso; dalhin ang lumang CRASM.</li>
</ul>
<h2 id="checklist">7. Checklist</h2>
<ul class="chk">
<li>SEC Certificate of Registration, Articles of Incorporation, By-Laws, latest GIS (certified true copies)</li>
<li>Board Resolution (pirmado)</li>
<li>Secretary’s Certificate (notarized, attested ng head)</li>
<li>Certificate of Ordination and Appointment (pirmado ng head)</li>
<li>Endorsement letter (pirmado ng head, sa loob ng 3 buwan)</li>
<li>Cover letter (pirmado ng applicant)</li>
<li>Sworn Statement ng head ng church (notarized, kung hinihingi ng PSO)</li>
<li>OCRG-SO Form No. 1, 3 kopya, notarized, may documentary stamp</li>
<li>Tatlong 2×2 pictures, puting background, pirmado sa likod</li>
<li>PSA birth certificate (o passport / PhilID na may original)</li>
<li>PSA marriage certificate (babae at kasal, kung hinihingi)</li>
<li>Valid ID at photocopy</li>
<li>₱500 application fee (+ ₱100 bawat certified copy)</li>
</ul>
{CTA_TL}
<h2 id="faq">8. Mga madalas itanong</h2>
{faq_html(FAQ_TL)}
<p class="note">General na gabay ito batay sa mga published Citizen’s Charter ng PSA. Hindi ito legal advice; kumpirmahin ang requirements sa inyong Provincial Statistical Office.</p>
'''

BODY_EN = f'''
<nav class="toc" aria-label="Contents"><b>In this guide</b><a href="#what">What CRASM is</a><a href="#who">Who can apply</a><a href="#requirements">Requirements</a><a href="#church">Church papers</a><a href="#steps">Step by step</a><a href="#tips">Tips</a><a href="#checklist">Checklist</a><a href="#faq">FAQ</a></nav>
<p>Before a pastor can officiate a wedding, he or she needs a <b>CRASM</b> from the PSA. Many are surprised by how many papers it takes, especially the ones the church has to write. Here is the whole process, from requirements to claiming the certificate, and the free tool that makes every church paper from one form.</p>
{CTA_EN}
<h2 id="what">1. What is a CRASM?</h2>
<p>The <b>Certificate of Registration of Authority to Solemnize Marriage (CRASM)</b> is the certificate of the Philippine Statistics Authority (PSA), through the Office of the Civil Registrar General, that a pastor, minister, priest, imam or rabbi is registered as a <b>solemnizing officer</b>. Under Article 7 of the Family Code, a minister of a church may solemnize marriage if (1) the church has authorized him, (2) he is registered with the Civil Registrar General, (3) the wedding is within the written authority the church gave, and (4) at least one of the couple belongs to his church.</p>
<p>The CRASM number and expiry go on every marriage certificate. The Local Civil Registrar checks it before sending the certificate to PSA, so a wedding by a pastor without a valid CRASM cannot be registered.</p>
<h2 id="who">2. Who can apply?</h2>
<ul>
<li>A priest, head, bishop, president, founder, pastor, minister, imam or rabbi of a religion or religious sect.</li>
<li>With an <b>appointment</b> or ordination from the church, and an <b>endorsement</b> from the head of the church or sect.</li>
<li>In practice the church should be SEC-registered as a religious organization or corporation sole, because PSA checks this.</li>
<li>Foreign clergy can apply too, with extra requirements (I-Card or ACR, and validity tied to the visa).</li>
</ul>
<h2 id="requirements">3. PSA requirements</h2>
<p>From the Citizen’s Charters of PSA Regional Offices. Offices differ a little, so confirm with your PSO.</p>
<ol>
<li><b>OCRG-SO Form No. 1</b>, accomplished, in <b>three copies</b>, subscribed and sworn (notarized) with a documentary stamp. Get it from the PSA Provincial Statistical Office; some offices let you download it.</li>
<li><b>Three 2×2 colored ID pictures</b>, white background, taken within the last month, no eyeglasses, not computer-generated, signed at the back.</li>
<li><b>Copy of the appointment</b> as pastor, minister, head, bishop or founder of the church. Some offices also ask for a <b>certified true copy of the Certificate of Ordination</b>.</li>
<li><b>Endorsement, designation or recommendation</b> from the head of the church, issued within <b>three months</b> before filing, stating the applicant’s full name, nationality and complete address; the place of worship where he or she regularly performs rites; and the extent of territorial jurisdiction.</li>
<li><b>Certified true copy of the PSA Certificate of Live Birth</b> (first-time applicants), or a photocopy of the Philippine passport or PhilID with the original.</li>
<li><b>PSA Marriage Certificate</b> for married women clergy (some offices).</li>
<li>The church’s <b>SEC Certificate of Registration, Articles of Incorporation, By-Laws and latest General Information Sheet</b>, certified by the head of the church (some offices, under Administrative Order No. 1, s. 2007).</li>
<li>For foreigners: I-Card, ACR or ICR from the Bureau of Immigration.</li>
<li><b>Fees:</b> ₱500 for the application; ₱100 per certified true copy or certification; ₱15 if there is no documentary stamp.</li>
</ol>
<h2 id="church">4. The papers from the church</h2>
<p>This is where small churches usually get stuck, because nobody has a letter ready. The <a href="/crasm/">CRASM Document Maker</a> makes seven documents from one form:</p>
<div class="ex"><span class="lb">1 · Certificate of Ordination and Appointment</span><p>The “copy of appointment” PSA asks for. It states when and where the pastor was ordained and appointed, and that he or she is authorized to perform the church’s rites, including marriage. Signed by the head of the church.</p></div>
<div class="ex"><span class="lb">2 · Endorsement letter</span><p>The head of the church’s letter to the Provincial Statistical Officer, with the five details PSA requires: full name, nationality, complete address, place of worship, and territorial jurisdiction. Date it close to the filing day (within 3 months).</p></div>
<div class="ex"><span class="lb">3 · Board Resolution</span><p>The Board of Trustees’ resolution designating the pastor as a solemnizing officer and authorizing the filing. Signed by the trustees and certified by the Corporate Secretary.</p></div>
<div class="ex"><span class="lb">4 · Secretary’s Certificate</span><p>The Corporate Secretary’s sworn statement that the resolution is genuine and the attached SEC papers are certified true copies. <b>Have it notarized</b>, and have the head of the church sign it as attestation.</p></div>
<div class="ex"><span class="lb">5 · Cover letter</span><p>The applicant’s transmittal to the PSO listing everything enclosed. It helps the SO clerk check completeness quickly.</p></div>
<div class="ex"><span class="lb">6 · Checklist</span><p>For the pastor: every requirement and step on one page.</p></div>
<div class="ex"><span class="lb">7 · Head’s Sworn Statement</span><p>Needed when the senior pastor has no CRASM and an associate pastor, junior pastor or minister is the one applying: the head’s sworn statement that he or she has not applied for, and does not wish to obtain, a CRASM. <b>Have it notarized</b>. Not needed if the head is the applicant or already holds a CRASM.</p></div>
<p>Prefer to fill them in Word? The same page has <a href="/crasm/#templates">blank .docx templates</a> of all seven.</p>
<h2 id="steps">5. Step by step</h2>
<ol>
<li><b>Gather the church’s SEC papers.</b> Find the SEC Certificate of Registration, Articles of Incorporation, By-Laws and the latest GIS. Photocopy them and mark each “Certified true copy” with the Secretary’s signature.</li>
<li><b>Hold a board meeting.</b> Approve the resolution designating the pastor as a solemnizing officer. Note the resolution number and date.</li>
<li><b>Make the letters.</b> Fill in the <a href="/crasm/">CRASM Document Maker</a>, print on long bond, and have the right people sign: head of the church (1, 2, 4), trustees and secretary (3, 4), applicant (5).</li>
<li><b>Have the Secretary’s Certificate notarized.</b> The Secretary brings a valid ID.</li>
<li><b>Get and fill in OCRG-SO Form No. 1</b> at the PSA Provincial Statistical Office. Three copies, notarized, with a documentary stamp. Prepare the 2×2 pictures and the PSA birth certificate.</li>
<li><b>File at the PSO</b> of the place of assignment. The SO clerk checks completeness, you pay at the cashier, and you keep the official receipt and claim stub.</li>
<li><b>Wait for the call or SMS.</b> Some offices interview the applicant, require an orientation seminar for Solemnizing Officers, or do a field visit to the church. The Regional Director then signs the CRASM and sends it to the PSO.</li>
<li><b>Claim the CRASM</b> and photocopy it. Write the CRASM number and expiry on every marriage certificate you sign.</li>
</ol>
<h2 id="tips">6. Tips so nothing comes back</h2>
<ul>
<li><b>Same name everywhere.</b> Use the name on the birth certificate on the form and on every church letter, middle name included.</li>
<li><b>Nationwide jurisdiction</b> if the pastor regularly officiates in other places. If only “Province of X” is written, that is all it covers.</li>
<li><b>Fresh endorsement.</b> If more than 3 months pass before filing, make a new endorsement with a new date.</li>
<li><b>Ask the PSO first</b> whether they want anything extra (an SO Request Form, a seminar, a marriage certificate), so one trip is enough.</li>
<li><b>Keep copies</b> of everything submitted and of the OR. Most of it is needed again at renewal.</li>
<li><b>Renewal:</b> apply before it expires. Same process; bring the old CRASM.</li>
</ul>
<h2 id="checklist">7. Checklist</h2>
<ul class="chk">
<li>SEC Certificate of Registration, Articles of Incorporation, By-Laws, latest GIS (certified true copies)</li>
<li>Board Resolution (signed)</li>
<li>Secretary’s Certificate (notarized, attested by the head)</li>
<li>Certificate of Ordination and Appointment (signed by the head)</li>
<li>Endorsement letter (signed by the head, within 3 months)</li>
<li>Cover letter (signed by the applicant)</li>
<li>Head’s Sworn Statement (notarized, if the PSO asks for it)</li>
<li>OCRG-SO Form No. 1, 3 copies, notarized, with documentary stamp</li>
<li>Three 2×2 pictures, white background, signed at the back</li>
<li>PSA birth certificate (or passport / PhilID with the original)</li>
<li>PSA marriage certificate (married women, if asked)</li>
<li>Valid ID and photocopy</li>
<li>₱500 application fee (+ ₱100 per certified copy)</li>
</ul>
{CTA_EN}
<h2 id="faq">8. Frequently asked questions</h2>
{faq_html(FAQ_EN)}
<p class="note">A general guide based on PSA’s published Citizen’s Charters. Not legal advice; confirm the requirements with your Provincial Statistical Office.</p>
'''

os.makedirs(f'guides/{SLUG}', exist_ok=True); os.makedirs(f'guides/en/{SLUG}', exist_ok=True)
open(f'guides/{SLUG}/index.html', 'w', encoding='utf-8').write(page('fil',
    'Paano kumuha ng CRASM para makapagkasal ang pastor (PSA solemnizing officer) · Gabay',
    'Requirements, bayad, hakbang-hakbang, at ang mga papeles mula sa church: endorsement, board resolution, secretary’s certificate at certificate of appointment. May libreng document maker.',
    'Paano kumuha ng CRASM: ang gabay ng pastor sa pagiging solemnizing officer',
    'Lahat ng requirements ng PSA, ang mga sulat na dapat galing sa church, hakbang-hakbang na proseso at checklist. Para sa pastors, church secretaries at board members.',
    'Gabay · Kasal at CRASM', BODY_TL, FAQ_TL))
open(f'guides/en/{SLUG}/index.html', 'w', encoding='utf-8').write(page('en',
    'How to get a CRASM so a pastor can solemnize marriage (PSA solemnizing officer) · Guide',
    'Requirements, fees, the step-by-step process, and the papers the church must issue: endorsement, board resolution, secretary’s certificate and certificate of appointment. With a free document maker.',
    'How to get a CRASM: a pastor’s guide to becoming a solemnizing officer',
    'Every PSA requirement, the letters the church has to write, the process step by step, and a checklist. For pastors, church secretaries and board members.',
    'Guide · Weddings and CRASM', BODY_EN, FAQ_EN))
print('wrote', SLUG)
