#!/usr/bin/env python3
"""Print-ready wedding sheets (PDF, Letter 8.5x11): Timeline and Marriage License Requirements, Tagalog and English.
Run from the repo root:  python3 tools/wedding_printables.py
Writes guides/downloads/kasal-timeline-{tl,en}.pdf and kasal-requirements-{tl,en}.pdf (and the .html they were rendered from).
Content mirrors the guides; sources are the same official pages (checked 15 December 2026)."""
import os, functools, http.server, threading
from playwright.sync_api import sync_playwright

OUT = 'guides/downloads'; os.makedirs(OUT, exist_ok=True)
CSS = '''
@page{size:Letter;margin:0}
*{box-sizing:border-box}html,body{margin:0}
body{font-family:Inter,"DejaVu Sans",Arial,sans-serif;color:#1c1a14;font-size:9.3pt;line-height:1.3;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:8.5in;min-height:11in;padding:.45in .55in .45in;position:relative;page-break-after:always}
.page:last-child{page-break-after:auto}
.bar{height:7px;background:linear-gradient(90deg,#e3c786,#c9a85a);margin:-.45in -.55in .22in;}
header{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:2px solid #1c1a14;padding-bottom:7px;margin-bottom:12px}
header h1{margin:0;font-size:19pt;letter-spacing:-.01em;line-height:1.1}
header .k{font-size:8.5pt;text-transform:uppercase;letter-spacing:.08em;color:#8a6516;font-weight:700;margin-bottom:3px}
header .br{text-align:right;font-size:8.5pt;color:#6b655a;line-height:1.3}
header .br b{display:block;color:#1c1a14;font-size:10pt}
h2{font-size:10.6pt;margin:8px 0 3px;padding:2px 8px;background:#f5ecd6;border-left:4px solid #c9a85a;border-radius:3px}
h2 small{font-weight:500;color:#6b655a;font-size:8.5pt;margin-left:6px}
ul{margin:0;padding:0;list-style:none}
li.c{position:relative;padding-left:18px;margin:1.6px 0;break-inside:avoid}
li.c:before{content:"";position:absolute;left:2px;top:3px;width:10px;height:10px;border:1.5px solid #1c1a14;border-radius:2px}
li.c b{font-weight:600}
.n{font-size:8.3pt;color:#6b655a;margin:4px 0 0}
.box{border:1.5px solid #c9a85a;border-radius:8px;padding:6px 10px;margin:0 0 6px;background:#fffdf7}
.box h3{margin:0 0 4px;font-size:10.5pt}
.two{display:grid;grid-template-columns:1fr 1fr;gap:0 18px}
table{width:100%;border-collapse:collapse;font-size:8.7pt;margin:3px 0 4px}
th,td{border:1px solid #d9d2c0;padding:3px 6px;text-align:left;vertical-align:top}th{background:#f5ecd6;font-size:8.8pt}
.src{font-size:7.6pt;color:#6b655a;line-height:1.3;border-top:1px solid #d9d2c0;padding-top:6px;margin-top:10px}
.foot{position:absolute;left:.55in;right:.55in;bottom:.25in;display:flex;justify-content:space-between;font-size:7.8pt;color:#8a8273}
.foot b{color:#1c1a14}
.warn{border-left:4px solid #b8432f;background:#fdf1ee;padding:4px 8px;margin:4px 0;font-size:8.9pt;border-radius:3px}
.tip{border-left:4px solid #2d6a4f;background:#eef7f1;padding:4px 8px;margin:5px 0;font-size:8.9pt;border-radius:3px}
.sm{font-size:8.9pt}
'''

def page(lang, kicker, title, sub, body, foot_l, pagenum, total):
    return f'''<section class="page"><div class="bar"></div>
<header><div><div class="k">{kicker}</div><h1>{title}</h1><div class="n" style="margin-top:3px">{sub}</div></div>
<div class="br"><b>Dunong Agapay</b>agapay.dunong.org/guides<br>{"Libreng gabay · Made by Dunong" if lang=="tl" else "Free guide · Made by Dunong"}</div></header>
{body}
<div class="foot"><span>{foot_l}</span><span>{"Pahina" if lang=="tl" else "Page"} {pagenum}/{total}</span></div></section>'''

SRC_TL = ('<div class="src"><b>Mga sanggunian (opisyal):</b> Family Code of the Philippines (EO 209), Arts. 2–8, 9–23, 27–34 · RA 10354 Sec. 15 · RA 11596 · RA 11909 · PSA: psa.gov.ph/cenomar, Public Advisory 26CRS01-0546 (appointment), Citizen’s Charter (₱155/₱210), PSAHelpline.ph (₱365/₱420), PSA Serbilis FAQ · Quezon City Civil Registry Department (halimbawa ng LGU) · Pasig City LCR · Manila Cathedral (Catholic) · US Embassy Manila · DFA · SSS · BIR. '
          'Huling na-check: Disyembre 15, 2026. General na gabay, hindi legal advice; iba-iba ang forms at bayad bawat city o municipality. Buong gabay na may link sa bawat source: <b>agapay.dunong.org/guides/wedding-philippines-guide/</b></div>')
SRC_EN = ('<div class="src"><b>Sources (official):</b> Family Code of the Philippines (EO 209), Arts. 2–8, 9–23, 27–34 · RA 10354 Sec. 15 · RA 11596 · RA 11909 · PSA: psa.gov.ph/cenomar, Public Advisory 26CRS01-0546 (appointments), Citizen’s Charter (₱155/₱210), PSAHelpline.ph (₱365/₱420), PSA Serbilis FAQ · Quezon City Civil Registry Department (example LGU) · Pasig City LCR · Manila Cathedral (Catholic) · US Embassy Manila · DFA · SSS · BIR. '
          'Last checked: December 15, 2026. General guide, not legal advice; forms and fees differ per city or municipality. Full guide with a link to every source: <b>agapay.dunong.org/guides/en/wedding-philippines-guide/</b></div>')

# ------------------------------------------------------------------ TIMELINE
TIMELINE = {
'tl': dict(kicker='Gabay sa kasal · Printable', title='Timeline ng paghahanda sa kasal', sub='12 buwan hanggang sa araw ng kasal · Isulat ang petsa ng kasal: ____________________', foot='Timeline ng Kasal · Tagalog', body=f'''
<div class="box"><h3>Tatlong petsang nagdidikta ng lahat</h3>
<div class="two"><div><b>120 araw</b>: validity ng marriage license mula sa issue. Kapag hindi nagamit, automatic na kanselado. Kaya ang license ang <b>huli</b> mong kukunin, hindi ang una.</div>
<div><b>10 araw</b>: posting ng application sa LCR bago ilabas ang license (karaniwang ika-11 araw). Kung 18–25 at walang parental advice o counseling certificate: 3 buwan ang suspensyon.</div></div>
<div style="margin-top:4px"><b>6 na buwan</b>: karaniwang hinihinging “freshness” ng CENOMAR sa maraming LCR. Walang expiry ang PSA birth/marriage/death certificate (RA 11909), pero hindi kasama rito ang CENOMAR.</div></div>
<div class="two">
<div>
<h2>9–12 buwan bago</h2><ul>
<li class="c">Petsa, budget, civil o church: napagkasunduan</li>
<li class="c">PSA birth certificate ninyong dalawa: nakuha at <b>nabasa</b> (pangalan, spelling, petsa, magulang). Kung may mali, ipaayos na sa LCR (buwan ang aabutin)</li>
<li class="c">Catholic: church na-reserve; listahan ng parish requirements, nakuha</li>
<li class="c">Evangelical/ibang church: nakausap ang pastor tungkol sa counseling, membership at <b>valid na CRASM</b> niya</li>
<li class="c">Kung foreigner ang isa: natanong ang embassy niya tungkol sa certificate of legal capacity o affidavit</li>
</ul>
<h2>4–6 na buwan bago</h2><ul>
<li class="c">PSA appointment na-book (libre, appointment.psa.gov.ph) o order sa PSAHelpline.ph</li>
<li class="c">Kung dati nang kasal: annotated PSA marriage certificate + court decision at certificate of finality, o PSA death certificate ng dating asawa</li>
<li class="c">Catholic: canonical interview at Pre-Cana nasimulan (6 na buwan lang ang validity ng baptismal/confirmation certificates)</li>
<li class="c">Schedule ng PMOC seminar sa city/municipal hall: natanong</li>
</ul>
<h2>2–3 buwan bago <small>(sa loob ng 120 araw)</small></h2><ul>
<li class="c">CENOMAR ng bawat isa (₱210 sa outlet / ₱420 ipapadala)</li>
<li class="c">PMOC na-attend; <b>Certificate of Compliance</b> nakuha (libre)</li>
<li class="c">Kung 18–25: Certificate of Marriage Counseling</li>
<li class="c">18–20: parental consent · 21–24: parental advice + sworn statement</li>
<li class="c">Foreigner: certificate of legal capacity o notarized affidavit</li>
<li class="c"><b>Marriage license na-apply</b> sa LCR ng tinitirhan ng isa sa inyo; parehong personal na pumirma</li>
<li class="c">Catholic: banns sa parish ng bawat isa, 3 sunod na Linggo</li>
</ul>
</div>
<div>
<h2>1 buwan bago</h2><ul>
<li class="c">License nakuha sa ika-11 araw pataas; <b>expiry nabasa</b>: ________</li>
<li class="c">License naibigay sa judge, mayor o pastor/pari</li>
<li class="c">Dalawang witness na 18 pataas: ____________ at ____________</li>
<li class="c">Kung sa garden, hotel, bahay o venue ang kasal: notarized <b>Affidavit of Request for Change of Venue</b> (pirmado ninyong dalawa), naibigay sa magkakasal. Libreng maker: agapay.dunong.org/change-of-venue</li>
</ul>
<h2>Araw ng kasal</h2><ul>
<li class="c">Marriage license at valid IDs, dala</li>
<li class="c">Certificate of Marriage napirmahan ninyo, ng witnesses at ng nagkasal (karaniwang 4 na kopya); sarili ninyong kopya, nakuha</li>
<li class="c">Natanong sa nagkasal kung kailan isusumite sa LCR (obligasyon niya: 15 araw)</li>
</ul>
<h2>Pagkatapos ng kasal</h2><ul>
<li class="c">2–4 na linggo: certified copy ng marriage certificate mula sa LCR</li>
<li class="c">2–4 na buwan (Metro Manila) / 6+ buwan (probinsya): PSA marriage certificate, 2–3 kopya</li>
<li class="c">Apelyido ng babae napagdesisyunan (opsyon lang; puwedeng manatili ang maiden name)</li>
<li class="c">SSS (E-4), BIR (1905), PhilHealth, Pag-IBIG, bangko, employer: na-update</li>
<li class="c">Passport na-renew kung gagamitin ang apelyido ng asawa</li>
</ul>
<div class="tip"><b>Magkano sa gobyerno (dalawa):</b> PSA birth cert ₱155 bawat isa (₱365 ipapadala) · CENOMAR ₱210 (₱420) · PMOC libre · marriage license itinatakda ng LGU (hal. ₱250 sa QC; libre sa indigent) · registration maliit na bayad (hal. ₱30). Karaniwang ₱1,000–1,500 lahat.</div>
</div></div>
{SRC_TL}'''),
'en': dict(kicker='Wedding guide · Printable', title='Wedding preparation timeline', sub='12 months to the wedding day · Write your wedding date: ____________________', foot='Wedding Timeline · English', body=f'''
<div class="box"><h3>The three dates that decide everything</h3>
<div class="two"><div><b>120 days</b>: validity of the marriage license from issue. Unused, it is automatically cancelled. So the license is the <b>last</b> thing you get, not the first.</div>
<div><b>10 days</b>: posting of the application at the LCR before the license is released (usually the 11th day). If either of you is 18–25 without parental advice or a counseling certificate: a 3-month suspension.</div></div>
<div style="margin-top:4px"><b>6 months</b>: the usual “freshness” many LCRs want for the CENOMAR. PSA birth/marriage/death certificates no longer expire (RA 11909), but that does not cover the CENOMAR.</div></div>
<div class="two">
<div>
<h2>9–12 months before</h2><ul>
<li class="c">Date, budget, civil or church: agreed</li>
<li class="c">Both PSA birth certificates obtained and <b>read</b> (names, spelling, dates, parents). Any error: start the LCR correction now (it takes months)</li>
<li class="c">Catholic: church reserved; parish requirements list obtained</li>
<li class="c">Evangelical/other church: talked to the pastor about counseling, membership and his <b>valid CRASM</b></li>
<li class="c">If one of you is a foreigner: asked that embassy about the certificate of legal capacity or affidavit</li>
</ul>
<h2>4–6 months before</h2><ul>
<li class="c">PSA appointment booked (free, appointment.psa.gov.ph) or ordered from PSAHelpline.ph</li>
<li class="c">If previously married: annotated PSA marriage certificate + court decision and certificate of finality, or the PSA death certificate of the former spouse</li>
<li class="c">Catholic: canonical interview and Pre-Cana started (baptismal/confirmation certificates are valid only 6 months)</li>
<li class="c">PMOC seminar schedule at the city/municipal hall: asked</li>
</ul>
<h2>2–3 months before <small>(within 120 days)</small></h2><ul>
<li class="c">CENOMAR for each (₱210 at the outlet / ₱420 delivered)</li>
<li class="c">PMOC attended; <b>Certificate of Compliance</b> received (free)</li>
<li class="c">If 18–25: Certificate of Marriage Counseling</li>
<li class="c">18–20: parental consent · 21–24: parental advice + sworn statement</li>
<li class="c">Foreigner: certificate of legal capacity or notarized affidavit</li>
<li class="c"><b>Marriage license applied for</b> at the LCR where either of you lives; both signed in person</li>
<li class="c">Catholic: banns at each parish, 3 consecutive Sundays</li>
</ul>
</div>
<div>
<h2>1 month before</h2><ul>
<li class="c">License claimed on or after the 11th day; <b>expiry read</b>: ________</li>
<li class="c">License given to the judge, mayor or pastor/priest</li>
<li class="c">Two witnesses aged 18+: ____________ and ____________</li>
<li class="c">If the wedding is at a garden, hotel, home or venue: notarized <b>Affidavit of Request for Change of Venue</b> (signed by both), given to the officiant. Free maker: agapay.dunong.org/change-of-venue</li>
</ul>
<h2>Wedding day</h2><ul>
<li class="c">Marriage license and valid IDs brought</li>
<li class="c">Certificate of Marriage signed by you, the witnesses and the officiant (usually 4 copies); your own copy received</li>
<li class="c">Asked the officiant when it will be filed with the LCR (the law gives 15 days)</li>
</ul>
<h2>After the wedding</h2><ul>
<li class="c">2–4 weeks: certified copy of the marriage certificate from the LCR</li>
<li class="c">2–4 months (Metro Manila) / 6+ months (provinces): PSA marriage certificate, 2–3 copies</li>
<li class="c">Wife’s surname decided (an option only; keeping the maiden name is allowed)</li>
<li class="c">SSS (E-4), BIR (1905), PhilHealth, Pag-IBIG, banks, employer: updated</li>
<li class="c">Passport renewed if using the husband’s surname</li>
</ul>
<div class="tip"><b>Government fees (both of you):</b> PSA birth cert ₱155 each (₱365 delivered) · CENOMAR ₱210 (₱420) · PMOC free · marriage license set by the LGU (e.g. ₱250 in QC; free for indigents) · registration small fee (e.g. ₱30). Usually ₱1,000–1,500 in all.</div>
</div></div>
{SRC_EN}'''),
}

# ------------------------------------------------------------------ REQUIREMENTS
REQ = {
'tl': dict(kicker='Gabay sa kasal · Printable', title='Requirements ng marriage license', sub='Kumpletong listahan para sa Local Civil Registrar · Pangalan: ____________________ at ____________________', foot='Requirements ng Marriage License · Tagalog', p1=f'''
<h2>1. Saan mag-apply</h2>
<p class="sm" style="margin:2px 0 4px">Sa LCR ng city o municipality kung saan <b>karaniwang nakatira</b> ang kahit isa sa inyo. Magkahiwalay na sworn application ang pipirmahan, kaya <b>parehong personal na pupunta</b>. Kapag nailabas, puwedeng gamitin ang license kahit saan sa Pilipinas sa loob ng 120 araw.</p>
<h2>2. Para sa lahat <small>bawat isa sa inyo</small></h2>
<table><tr><th style="width:38%">Dokumento</th><th>Saan kukunin</th><th style="width:30%">Tandaan</th></tr>
<tr><td>☐ Application for Marriage License (hal. Municipal Form 90), 2 kopya</td><td>LCR</td><td>Sworn; pipirmahan sa LCR</td></tr>
<tr><td>☐ PSA birth certificate</td><td>PSA outlet ₱155 (may appointment) o PSAHelpline.ph ₱365</td><td>Basahin kung may mali</td></tr>
<tr><td>☐ CENOMAR</td><td>PSA ₱210 / online ₱420</td><td>Madalas hinihinging issued sa loob ng 6 na buwan; kung may dating kasal, Advisory on Marriages ang ibibigay</td></tr>
<tr><td>☐ Certificate of Compliance (PMOC / family planning seminar)</td><td>City/Municipal Population o Health Office; libre</td><td>Walang license kung wala nito (RA 10354)</td></tr>
<tr><td>☐ Valid ID at 2×2 picture</td><td>—</td><td>Depende sa LGU</td></tr>
<tr><td>☐ Cedula o barangay certificate</td><td>Barangay / treasurer</td><td>Hinihingi ng ilang LGU</td></tr></table>
<h2>3. Kung 18–25 ang isa sa inyo</h2>
<ul><li class="c"><b>18 hanggang bago mag-21: parental consent</b> ng ama, ina o guardian, personal sa LCR o notarized affidavit. Kung wala, walang license.</li>
<li class="c"><b>21 hanggang bago mag-25: parental advice.</b> Kung hindi pabor o wala: 3 buwan ang suspensyon ng license pagkatapos ng posting, at sworn statement na humingi kayo.</li>
<li class="c"><b>Certificate of Marriage Counseling</b> mula sa pari/minister ninyo o DSWD-accredited counselor, kapag kailangan ang consent o advice. Kung wala: 3 buwan ding suspensyon.</li></ul>
<div class="warn"><b>Wala pang 18?</b> Void ang kasal kahit may consent ng magulang; krimen ang child marriage (RA 11596).</div>
<h2>4. Mga espesyal na kaso</h2>
<table><tr><th style="width:24%">Kaso</th><th>Dagdag na dadalhin</th></tr>
<tr><td>Balo</td><td>☐ PSA death certificate ng dating asawa + PSA marriage certificate ninyo (affidavit kung talagang hindi makuha)</td></tr>
<tr><td>Annulled / declared void</td><td>☐ Court decision ☐ Certificate of finality ☐ Annotated PSA marriage certificate (Advisory on Marriages sa halip na CENOMAR)</td></tr>
<tr><td>Divorce sa ibang bansa (ng dating asawang foreigner)</td><td>☐ Judicial recognition muna ng korte sa Pilipinas, saka ang court decision, finality at annotated PSA marriage certificate</td></tr>
<tr><td>Foreigner ang isa</td><td>☐ Certificate of legal capacity to contract marriage mula sa embassy niya (US: notarized affidavit, puwede sa Pilipinas mula 2021) ☐ Passport ☐ Divorce decree o death certificate kung dati nang kasal</td></tr>
<tr><td>OFW / nasa abroad</td><td>Personal na pipirma sa LCR; itanong sa LCR kung may tinatanggap na paraan. Sa Philippine consulate abroad (parehong Filipino): ang consul ang LCR at magkakasal</td></tr>
<tr><td>Muslim / katutubong pamayanan</td><td>Walang license kung ayon sa kanilang customs (PD 1083 para sa mga Muslim)</td></tr></table>
''', p2=f'''
<h2>5. Proseso at bayad</h2>
<ul><li class="c">Isumite ang forms at requirements sa LCR</li>
<li class="c">Magbayad sa treasurer: itinatakda ng LGU (hal. ₱250 sa Quezon City); libre sa indigent; walang ibang bayad bukod sa itinakda</li>
<li class="c">10 sunod na araw na posting sa bulletin board ng LCR</li>
<li class="c">Kunin ang license sa ika-11 araw pataas; <b>120 araw</b> ang validity mula sa issue</li></ul>
<h2>6. Paano kumuha ng PSA papers</h2>
<ul><li class="c"><b>Sa PSA outlet:</b> mula 23 Marso 2026, kailangan ng appointment sa lahat ng CRS outlet. Libre ang pag-book sa <b>appointment.psa.gov.ph</b>; bayad sa outlet: ₱155 birth cert, ₱210 CENOMAR</li>
<li class="c"><b>Online na may delivery:</b> <b>PSAHelpline.ph</b>: ₱365 birth cert, ₱420 CENOMAR</li>
<li class="c">Para sa CENOMAR ihanda: buong pangalan, pangalan ng ama, maiden name ng ina, petsa at lugar ng kapanganakan, layunin (“marriage license”)</li></ul>
<h2>7. Kailan hindi kailangan ng license</h2>
<p class="sm" style="margin:2px 0 4px">Iilan lang: kasal sa bingit ng kamatayan (articulo mortis); walang transportasyon papunta sa LCR; kasal ng mga Muslim at katutubo ayon sa kaugalian; mag-asawang <b>5 taon nang nagsasama</b> nang walang legal impediment (affidavit + certification ng nagkasal). Sa lahat ng iba, <b>void</b> ang kasal na walang license.</p>
<h2>8. Kung sa labas ng church, court o office ng mayor ang kasal</h2>
<p class="sm" style="margin:2px 0 4px">Ayon sa Article 8 ng Family Code, sa chambers ng judge o open court, church/chapel/temple, o office ng consul ang kasal, <b>at hindi sa ibang lugar</b>, maliban kung parehong hihiling kayo sa nagkakasal nang nakasulat sa isang <b>sworn statement</b>. Para sa garden, hotel, resort, bahay o venue:</p>
<ul><li class="c">Notarized <b>Affidavit of Request for Change of Venue</b>, pirmado ninyong dalawa (buong pangalan, eksaktong address ng venue, petsa, pangalan ng magkakasal)</li>
<li class="c">Ibigay sa judge, mayor o pastor/pari <b>bago</b> ang kasal; magtago ng photocopy para sa LCR (hinihingi sa registration)</li>
<li class="c">Hindi ito pumapalit sa license; dapat nasa loob pa rin ng jurisdiction ng magkakasal ang venue (court, city/municipality ng mayor, o CRASM ng pastor)</li>
<li class="c">Libreng maker na may Word template: <b>agapay.dunong.org/change-of-venue</b></li></ul>
<h2>9. Sa araw ng kasal at pagkatapos</h2>
<ul><li class="c">Marriage license, valid IDs, dalawang witness na 18 pataas</li>
<li class="c">Certificate of Marriage: pipirmahan ninyo, ng witnesses at ng nagkasal; kunin ang sarili ninyong kopya</li>
<li class="c">Isusumite ng nagkasal sa LCR sa loob ng 15 araw (30 araw kung Article 34); maliit na registration fee (hal. ₱30 sa QC)</li>
<li class="c">PSA marriage certificate: 2–4 na buwan (Metro Manila) o 6+ buwan (probinsya) pagkatapos ng kasal; walang expiry (RA 11909)</li></ul>
<div class="tip"><b>Ang hinihingi ng batas sa kasal (Family Code):</b> 18 pataas ang dalawa at walang impediment · consent sa harap ng nagkakasal · awtoridad ng nagkakasal (judge sa jurisdiction niya, mayor sa LGU niya, pari/pastor na may CRASM at kahit isa sa inyo ay kabilang sa church niya) · valid na marriage license · seremonya sa harap ng 2 witness kung saan personal ninyong tinatanggap ang isa’t isa bilang mag-asawa. Kulang ang isa: void ang kasal.</div>
{SRC_TL}'''),
'en': dict(kicker='Wedding guide · Printable', title='Marriage license requirements', sub='The complete list for the Local Civil Registrar · Names: ____________________ and ____________________', foot='Marriage License Requirements · English', p1=f'''
<h2>1. Where to apply</h2>
<p class="sm" style="margin:2px 0 4px">At the LCR of the city or municipality where either of you <b>habitually resides</b>. Each signs a separate sworn application, so <b>both appear in person</b>. Once issued, the license can be used anywhere in the Philippines within 120 days.</p>
<h2>2. For everyone <small>each of you</small></h2>
<table><tr><th style="width:38%">Document</th><th>Where to get it</th><th style="width:30%">Notes</th></tr>
<tr><td>☐ Application for Marriage License (e.g. Municipal Form 90), 2 copies</td><td>LCR</td><td>Sworn; signed at the LCR</td></tr>
<tr><td>☐ PSA birth certificate</td><td>PSA outlet ₱155 (by appointment) or PSAHelpline.ph ₱365</td><td>Read it for errors</td></tr>
<tr><td>☐ CENOMAR</td><td>PSA ₱210 / online ₱420</td><td>Often required within 6 months of issue; with a previous marriage, PSA issues an Advisory on Marriages</td></tr>
<tr><td>☐ Certificate of Compliance (PMOC / family planning seminar)</td><td>City/Municipal Population or Health Office; free</td><td>No license without it (RA 10354)</td></tr>
<tr><td>☐ Valid ID and 2×2 photo</td><td>—</td><td>Varies per LGU</td></tr>
<tr><td>☐ Cedula or barangay certificate</td><td>Barangay / treasurer</td><td>Asked by some LGUs</td></tr></table>
<h2>3. If either of you is 18–25</h2>
<ul><li class="c"><b>18 to under 21: parental consent</b> of the father, mother or guardian, in person at the LCR or by notarized affidavit. Without it, no license.</li>
<li class="c"><b>21 to under 25: parental advice.</b> If unfavorable or not obtained: the license is withheld 3 months after the posting, with a sworn statement that advice was sought.</li>
<li class="c"><b>Certificate of Marriage Counseling</b> from your priest/minister or a DSWD-accredited counselor, whenever consent or advice is required. Without it: likewise a 3-month suspension.</li></ul>
<div class="warn"><b>Under 18?</b> The marriage is void even with parental consent; child marriage is a crime (RA 11596).</div>
<h2>4. Special cases</h2>
<table><tr><th style="width:24%">Case</th><th>Extra documents</th></tr>
<tr><td>Widowed</td><td>☐ PSA death certificate of the former spouse + your PSA marriage certificate (affidavit if it truly cannot be obtained)</td></tr>
<tr><td>Annulled / declared void</td><td>☐ Court decision ☐ Certificate of finality ☐ Annotated PSA marriage certificate (Advisory on Marriages instead of a CENOMAR)</td></tr>
<tr><td>Divorce abroad (obtained by the foreign former spouse)</td><td>☐ Judicial recognition by a Philippine court first, then the court decision, finality and annotated PSA marriage certificate</td></tr>
<tr><td>One of you is a foreigner</td><td>☐ Certificate of legal capacity to contract marriage from his or her embassy (US: notarized affidavit, allowed in the Philippines since 2021) ☐ Passport ☐ Divorce decree or death certificate if previously married</td></tr>
<tr><td>OFW / living abroad</td><td>Signs in person at the LCR; ask the LCR whether it accepts any arrangement. At a Philippine consulate abroad (both Filipino): the consul is both LCR and officiant</td></tr>
<tr><td>Muslim / indigenous community</td><td>No license if married under their customs (PD 1083 for Muslims)</td></tr></table>
''', p2=f'''
<h2>5. Process and fees</h2>
<ul><li class="c">Submit the forms and requirements at the LCR</li>
<li class="c">Pay at the treasurer: set by the LGU (e.g. ₱250 in Quezon City); free for indigents; nothing may be charged beyond the set fee</li>
<li class="c">10 consecutive days of posting on the LCR bulletin board</li>
<li class="c">Claim the license on or after the 11th day; valid <b>120 days</b> from issue</li></ul>
<h2>6. Getting the PSA papers</h2>
<ul><li class="c"><b>At a PSA outlet:</b> since 23 March 2026 every CRS outlet requires an appointment. Booking is free at <b>appointment.psa.gov.ph</b>; pay at the outlet: ₱155 birth cert, ₱210 CENOMAR</li>
<li class="c"><b>Online with delivery:</b> <b>PSAHelpline.ph</b>: ₱365 birth cert, ₱420 CENOMAR</li>
<li class="c">For the CENOMAR have ready: full name, father’s name, mother’s maiden name, date and place of birth, purpose (“marriage license”)</li></ul>
<h2>7. When no license is needed</h2>
<p class="sm" style="margin:2px 0 4px">Only a few cases: a marriage at the point of death (articulo mortis); no transportation to the LCR; marriages of Muslims and indigenous peoples under their customs; a couple who have <b>lived together 5 years</b> without legal impediment (affidavit + the officiant’s certification). In every other case a marriage without a license is <b>void</b>.</p>
<h2>8. If the wedding is outside a church, court or the mayor’s office</h2>
<p class="sm" style="margin:2px 0 4px">Under Article 8 of the Family Code the wedding is held in the judge’s chambers or open court, a church/chapel/temple, or the consul’s office, <b>and not elsewhere</b>, unless both of you ask the officiant in writing in a <b>sworn statement</b>. For a garden, hotel, resort, home or venue:</p>
<ul><li class="c">Notarized <b>Affidavit of Request for Change of Venue</b>, signed by both of you (full names, exact venue address, date, officiant’s name)</li>
<li class="c">Give it to the judge, mayor or pastor/priest <b>before</b> the wedding; keep a photocopy for the LCR (asked at registration)</li>
<li class="c">It does not replace the license; the venue must still be within the officiant’s jurisdiction (the court, the mayor’s city/municipality, or the pastor’s CRASM)</li>
<li class="c">Free maker with a Word template: <b>agapay.dunong.org/change-of-venue</b></li></ul>
<h2>9. On the wedding day and after</h2>
<ul><li class="c">Marriage license, valid IDs, two witnesses aged 18+</li>
<li class="c">Certificate of Marriage: signed by you, the witnesses and the officiant; get your own copy</li>
<li class="c">The officiant files it with the LCR within 15 days (30 days under Article 34); small registration fee (e.g. ₱30 in QC)</li>
<li class="c">PSA marriage certificate: 2–4 months (Metro Manila) or 6+ months (provinces) after the wedding; it does not expire (RA 11909)</li></ul>
<div class="tip"><b>What the law requires of a marriage (Family Code):</b> both 18+ with no impediment · consent before the officiant · the officiant’s authority (a judge within jurisdiction, a mayor in his LGU, a priest/pastor with a CRASM where at least one of you belongs to his church) · a valid marriage license · a ceremony before 2 witnesses where you personally take each other as husband and wife. One missing: the marriage is void.</div>
{SRC_EN}'''),
}

def build():
    docs = {}
    for lang, d in TIMELINE.items():
        docs[f'kasal-timeline-{lang}'] = page(lang, d['kicker'], d['title'], d['sub'], d['body'], d['foot'], 1, 1)
    for lang, d in REQ.items():
        docs[f'kasal-requirements-{lang}'] = page(lang, d['kicker'], d['title'], d['sub'], d['p1'], d['foot'], 1, 2) + page(lang, d['kicker'], d['title'], ('Ipagpatuloy' if lang=='tl' else 'Continued'), d['p2'], d['foot'], 2, 2)
    for name, body in docs.items():
        open(f'{OUT}/{name}.html', 'w', encoding='utf-8').write(f'<!DOCTYPE html><html lang="{ "fil" if name.endswith("tl") else "en"}"><head><meta charset="utf-8"><title>{name}</title><style>{CSS}</style></head><body>{body}</body></html>')
    H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=os.getcwd()); H.log_message = lambda *a: None
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8791), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for name in docs:
            pg.goto(f'http://127.0.0.1:8791/{OUT}/{name}.html'); pg.wait_for_timeout(300)
            pg.pdf(path=f'{OUT}/{name}.pdf', format='Letter', print_background=True, prefer_css_page_size=True)
            os.remove(f'{OUT}/{name}.html'); print('wrote', name, os.path.getsize(f'{OUT}/{name}.pdf'))
        b.close()
    srv.shutdown()

if __name__ == '__main__':
    build()
