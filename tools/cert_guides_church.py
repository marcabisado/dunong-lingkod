"""Certificate Maker guides for church occasions: Tagalog appreciation, participation and recognition wording,
VBS and Sunday School awards, Bible study completion, Pastor Appreciation Month and ordination.
Imported by tools/cert_guides.py, which writes the pages. Verses are from the Bible (KJV); the few facts that are
not from the Bible come from DepEd and from Christian publications."""

from cert_guides_more import KJV, NOTE_TL, NOTE_EN, SRCNOTE, WORDING_TL, WORDING_EN, ex, rel, faq_free, faq_private

BIBLE = dict(tl='Ang Biblia (King James Version) ang pinagbasehan ng mga verse sa gabay na ito.',
             en='The verses in this guide are from the Bible (King James Version).')


def b(key, ref):
    """A Bible source line, the same in both languages."""
    return (key, ref + KJV, ref + KJV)


# ---------------------------------------------------------------- 1. appreciation in Tagalog
APPRECIATION_TL = dict(slug='certificate-of-appreciation-tagalog', type='certificate-of-appreciation', preset='church-thanks-tl',
sources=[b('php13', 'Philippians 1:3'), b('cor1558', '1 Corinthians 15:58')],
tl=dict(
 title='Certificate of Appreciation sa Tagalog: Wording para sa Volunteers, Sponsors at Choir | Gabay',
 desc='Sertipiko ng Pasasalamat sa Tagalog: handang wording para sa volunteers, sponsors, choir at ministry workers ng church, may Bible verse at libreng Certificate Maker.',
 small='Gabay · Pasasalamat',
 h1='Certificate of appreciation sa Tagalog: wording para sa volunteers, sponsors at choir',
 lead='Handang Tagalog na wording para sa Sertipiko ng Pasasalamat, at ang Certificate Maker mismo na Tagalog na ang laman. I-type ang pangalan at ang ministry, tapos i-download.',
 maker='Certificate Maker: Sertipiko ng Pasasalamat',
 srcnote=BIBLE['tl'],
 toc=[('gawin', 'Gumawa ngayon'), ('wording', 'Tagalog na wording'), ('para-kanino', 'Para kanino'), ('tips', 'Tips'), ('faq', 'FAQ'), ('sources', 'Sanggunian')],
 body=f'''<p>Maraming church ang gusto ng certificate na Tagalog ang wording, lalo na para sa matatandang miyembro at volunteers na mas nakakaintindi ng sariling wika. Nandito ang mga linyang puwedeng kopyahin, at ang Certificate Maker na naka-set na sa Tagalog.</p>

<h2 id="gawin">1. Gumawa ng certificate dito mismo</h2>
<ol>
<li>I-type ang pangalan, at sa katabing box ang ministry o event, gaya ng Music Ministry o Medical Mission. Isang row bawat tao.</li>
<li>Pindutin ang Susunod. Ilagay ang pangalan ng church, ang petsa at ang pipirma.</li>
<li>Tingnan ang preview, tapos i-download ang PDF o i-print.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_TL}</p>

<h2 id="wording">2. Tagalog na wording na puwedeng kopyahin</h2>
{ex('Para sa naglingkod', ['Sertipiko ng Pasasalamat', 'Ang sertipikong ito ay buong-pasasalamat na ipinagkakaloob kay', '<i>[Pangalan]</i>', 'bilang pasasalamat sa inyong tapat na paglilingkod sa [Ministry] ngayong 2026'])}
{ex('Para sa sponsor', ['Sertipiko ng Pasasalamat', 'Ang sertipikong ito ay ipinagkakaloob kay', '<i>[Pangalan]</i>', 'bilang pasasalamat sa inyong bukas-palad na suporta sa [Event]'])}
{ex('Para sa choir at music team', ['Sertipiko ng Pasasalamat', 'Ang sertipikong ito ay buong-pasasalamat na ipinagkakaloob kay', '<i>[Pangalan]</i>', 'bilang pasasalamat sa inyong oras, talento at pagmamalasakit sa Music Ministry'])}
{ex('Para sa guest speaker', ['Sertipiko ng Pasasalamat', 'Ang sertipikong ito ay ipinagkakaloob kay', '<i>[Pangalan]</i>', 'bilang pasasalamat sa pagbabahagi ng Salita ng Diyos sa aming Youth Camp 2026'])}
<p>Nasa listahan ng maker ang mga linyang ito. Ang [Ministry] o [Event] ay napapalitan ng tina-type ninyo sa tabi ng bawat pangalan, kaya iba-iba ang laman ng bawat certificate kahit isang beses lang i-type ang wording.</p>
{WORDING_TL}

<h2 id="para-kanino">3. Para kanino puwedeng ibigay</h2>
<ul class="ideas">
<li>Choir, music team at sound team</li>
<li>Sunday School at VBS teachers</li>
<li>Ushers at greeters</li>
<li>Volunteers sa medical mission, feeding program o relief</li>
<li>Sponsors at donors ng outreach</li>
<li>Guest speakers at preachers</li>
<li>Church staff at caretaker</li>
<li>Nagluto at nag-ayos para sa anniversary o Christmas program</li>
</ul>

<h2 id="tips">4. Tips para maging makahulugan</h2>
<ul>
<li><b>Banggitin ang mismong ginawa.</b> Mas tumatatak ang “sa Music Ministry” kaysa “sa church.”</li>
<li><b>Itanong ang tamang spelling ng pangalan,</b> lalo na ng sponsors at guest speakers.</li>
<li><b>Ibigay sa harap ng church,</b> sa Linggo o sa thanksgiving service, kasama ang maikling pasasalamat.</li>
<li><b>Itago ang PDF.</b> Sa susunod na taon, buksan ito sa Certificate Maker at palitan na lang ang mga pangalan.</li>
</ul>
<p>Sabi ni Pablo, “I thank my God upon every remembrance of you.”[[php13]] Paalala rin ang certificate na “your labour is not in vain in the Lord.”[[cor1558]]</p>
<p>Para sa English na wording, gamitin ang <a href="/certificate/certificate-of-appreciation/">Certificate of Appreciation Maker</a>.</p>
{rel([('/guides/volunteer-certificate-of-appreciation/', 'Certificate para sa volunteers', 'Pasasalamat sa mga naglingkod'), ('/guides/sponsor-donor-certificate-of-appreciation/', 'Certificate para sa sponsors', 'Pasasalamat sa mga nagbigay'), ('/guides/pastor-appreciation-certificate/', 'Pastor Appreciation', 'Certificate at sulat para sa pastor')])}
<p>Gusto ring bumati sa Facebook o group chat? Gamitin ang <a href="/pagbati/">Pagbati</a>.</p>
''',
 faq=[('Paano sabihin ang “Certificate of Appreciation” sa Tagalog?', '“Sertipiko ng Pasasalamat.” Puwede ring “Sertipiko ng Pagkilala” kung pagkilala sa nagawa ang punto.'),
      ('Puwede bang Tagalog ang certificate pero English ang Bible verse?', 'Oo. Puwedeng pumili ng English na verse sa listahan, o i-type ang verse mula sa Tagalog na Biblia na gamit ng church ninyo.'),
      ('Puwede bang iba-iba ang ministry sa bawat certificate?', 'Oo. I-type ang ministry o event sa tabi ng bawat pangalan, at lalabas ito sa tamang puwesto.'),
      faq_free(True), faq_private(True)]),
en=dict(
 title='Certificate of Appreciation in Tagalog: Wording for Volunteers, Sponsors and Choir | Guide',
 desc='Sertipiko ng Pasasalamat: ready Tagalog wording for church volunteers, sponsors, choir members and ministry workers, with a Bible verse and a free Certificate Maker.',
 small='Guide · Appreciation',
 h1='Certificate of appreciation in Tagalog: wording for volunteers, sponsors and choir',
 lead='Ready Tagalog wording for a Sertipiko ng Pasasalamat, and the Certificate Maker itself, already set in Tagalog. Type each name and ministry, then download.',
 maker='Certificate Maker: Sertipiko ng Pasasalamat',
 srcnote=BIBLE['en'],
 toc=[('make', 'Make it now'), ('wording', 'Tagalog wording'), ('who', 'Who to give it to'), ('tips', 'Tips'), ('faq', 'FAQ'), ('sources', 'Sources')],
 body=f'''<p>Many churches want certificates worded in Tagalog, especially for older members and volunteers who read their own language more easily. Here are lines you can copy, with an English meaning for each, and the Certificate Maker already set to Tagalog.</p>

<h2 id="make">1. Make the certificate right here</h2>
<ol>
<li>Type each name, and the ministry or event in the box beside it, such as Music Ministry or Medical Mission. One row per person.</li>
<li>Tap Next. Add the church name, the date and who will sign.</li>
<li>Check the preview, then download the PDF or print.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_EN}</p>

<h2 id="wording">2. Tagalog wording you can copy</h2>
{ex('For those who served', ['Sertipiko ng Pasasalamat', 'Ang sertipikong ito ay buong-pasasalamat na ipinagkakaloob kay', '<i>[Name]</i>', 'bilang pasasalamat sa inyong tapat na paglilingkod sa [Ministry] ngayong 2026', '<i>Meaning: “in thanks for your faithful service in [Ministry] this 2026.”</i>'])}
{ex('For a sponsor', ['Sertipiko ng Pasasalamat', 'Ang sertipikong ito ay ipinagkakaloob kay', '<i>[Name]</i>', 'bilang pasasalamat sa inyong bukas-palad na suporta sa [Event]', '<i>Meaning: “in thanks for your generous support of [Event].”</i>'])}
{ex('For the choir and music team', ['Sertipiko ng Pasasalamat', 'Ang sertipikong ito ay buong-pasasalamat na ipinagkakaloob kay', '<i>[Name]</i>', 'bilang pasasalamat sa inyong oras, talento at pagmamalasakit sa Music Ministry', '<i>Meaning: “in thanks for your time, talent and care for the Music Ministry.”</i>'])}
<p>These lines are in the maker’s lists. [Ministry] or [Event] is replaced by what you type beside each name, so each certificate is personal while you type the wording only once.</p>
{WORDING_EN}

<h2 id="who">3. Who to give it to</h2>
<ul class="ideas">
<li>Choir, music team and sound team</li>
<li>Sunday School and VBS teachers</li>
<li>Ushers and greeters</li>
<li>Medical mission, feeding program and relief volunteers</li>
<li>Outreach sponsors and donors</li>
<li>Guest speakers and preachers</li>
<li>Church staff and caretaker</li>
<li>Those who cooked and decorated for the anniversary or Christmas program</li>
</ul>

<h2 id="tips">4. Tips to make it meaningful</h2>
<ul>
<li><b>Name what they actually did.</b> “Sa Music Ministry” means more than “sa church.”</li>
<li><b>Check the spelling of each name,</b> especially for sponsors and guest speakers.</li>
<li><b>Give it in front of the church,</b> on a Sunday or at a thanksgiving service, with a short word of thanks.</li>
<li><b>Keep the PDF.</b> Next year, open it in the Certificate Maker and change only the names.</li>
</ul>
<p>Paul wrote, “I thank my God upon every remembrance of you.”[[php13]] A certificate is also a reminder that “your labour is not in vain in the Lord.”[[cor1558]]</p>
<p>For English wording, use the <a href="/certificate/certificate-of-appreciation/">Certificate of Appreciation Maker</a>.</p>
{rel([('/guides/en/volunteer-certificate-of-appreciation/', 'Certificate for volunteers', 'Thanking those who served'), ('/guides/en/sponsor-donor-certificate-of-appreciation/', 'Certificate for sponsors', 'Thanking those who gave'), ('/guides/en/pastor-appreciation-certificate/', 'Pastor Appreciation', 'A certificate and letter for your pastor')])}
<p>Want to post a greeting on Facebook or in a group chat too? Use <a href="/pagbati/">Pagbati</a>.</p>
''',
 faq=[('How do you say “Certificate of Appreciation” in Tagalog?', '“Sertipiko ng Pasasalamat.” You can also use “Sertipiko ng Pagkilala” when the point is to recognize what someone achieved.'),
      ('Can the certificate be in Tagalog with an English Bible verse?', 'Yes. Pick an English verse from the list, or type the verse from the Tagalog Bible your church uses.'),
      ('Can each certificate name a different ministry?', 'Yes. Type the ministry or event beside each name, and it appears in the right place.'),
      faq_free(False), faq_private(False)]))

# ---------------------------------------------------------------- 2. participation in Tagalog
PARTICIPATION_TL = dict(slug='certificate-of-participation-tagalog', type='seminar-certificate', preset='participation-tl',
sources=[b('heb1024', 'Hebrews 10:24–25')],
tl=dict(
 title='Certificate of Participation sa Tagalog: Sample Wording para sa Seminar, Outreach at Program | Gabay',
 desc='Sertipiko ng Pakikilahok sa Tagalog: sample wording para sa seminar, outreach, youth camp at church program, at libreng Certificate Maker na gumagawa ng certificate para sa bawat participant.',
 small='Gabay · Seminar at event',
 h1='Certificate of participation sa Tagalog: sample wording para sa seminar, outreach at program',
 lead='Para sa church, school o organization na may seminar, outreach o program. I-paste ang listahan ng participants at may sariling Sertipiko ng Pakikilahok ang bawat isa.',
 maker='Certificate Maker: Sertipiko ng Pakikilahok',
 srcnote=BIBLE['tl'],
 toc=[('gawin', 'Gumawa ngayon'), ('wording', 'Sample wording'), ('pakikilahok', 'Participation o attendance?'), ('listahan', 'Mabilis na listahan'), ('faq', 'FAQ'), ('sources', 'Sanggunian')],
 body=f'''<p>Pagkatapos ng seminar o outreach, kadalasang hinahanap ng participants ang certificate nila, lalo na ng teachers, youth at volunteers na nagtatabi nito. Nandito ang Tagalog na wording at ang maker na kayang gumawa ng daan-daang certificate nang sabay.</p>

<h2 id="gawin">1. Gumawa ng certificate dito mismo</h2>
<ol>
<li>I-paste ang mga pangalan ng participants, isa bawat linya.</li>
<li>Pindutin ang Susunod. Ilagay ang pamagat ng seminar o event, ang host (church, school o organization), ang petsa at ang pipirma.</li>
<li>Tingnan ang preview, tapos i-download lahat bilang isang PDF.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_TL}</p>

<h2 id="wording">2. Sample wording na puwedeng kopyahin</h2>
{ex('Para sa seminar', ['Sertipiko ng Pakikilahok', 'Ang sertipikong ito ay ipinagkakaloob kay', '<i>[Pangalan]</i>', 'bilang pagkilala sa aktibong pakikilahok sa', '<b>Seminar sa Pagpapatibay ng Pamilya 2026</b>'])}
{ex('Para sa outreach', ['Sertipiko ng Pakikilahok', 'Ang sertipikong ito ay ipinagkakaloob kay', '<i>[Pangalan]</i>', 'bilang pasasalamat sa pakikilahok bilang volunteer sa', '<b>Community Outreach at Feeding Program 2026</b>'])}
{ex('Para sa youth camp', ['Sertipiko ng Pagdalo', 'Ito ay nagpapatunay na si', '<i>[Pangalan]</i>', 'ay dumalo at buong-pusong nakilahok sa', '<b>Youth Camp 2026</b>'])}
<p>Ang pamagat ng seminar o event ay nasa sariling linya, kaya puwedeng palakihin o kulayan sa buong Certificate Maker.</p>
{WORDING_TL}

<h2 id="pakikilahok">3. Participation o attendance?</h2>
<ul>
<li><b>Sertipiko ng Pakikilahok (Participation):</b> para sa sumali sa mga gawain, workshop o outreach.</li>
<li><b>Sertipiko ng Pagdalo (Attendance):</b> para sa dumalo lang, gaya ng lecture o forum.</li>
<li><b>Sertipiko ng Pagtatapos (Completion):</b> para sa natapos ang buong training na may ilang session.</li>
</ul>
<p>Kung may participants na hindi umabot hanggang dulo, piliin ang wording na totoo para sa kanila. Ang certificate ay patunay, kaya dapat tugma ito sa nangyari.</p>

<h2 id="listahan">4. Mabilis na listahan ng participants</h2>
<p>Kung online registration ang gamit ninyo, kopyahin ang column ng pangalan mula sa Google Sheets at i-paste sa maker. Tingnan ang <a href="/guides/online-registration/">gabay sa online registration</a> at ang <a href="/templates/">libreng registration templates</a>.</p>
<p>Para sa certificate ng speakers, gamitin ang <a href="/guides/resource-speaker-certificate/">gabay para sa resource speaker</a>. Sabi ng Hebrews 10:24–25, “let us consider one another to provoke unto love and to good works: Not forsaking the assembling of ourselves together.”[[heb1024]] Magandang paalala ito sa bawat participant na bumalik at sumali ulit.</p>
{rel([('/guides/certificate-of-appreciation-tagalog/', 'Sertipiko ng Pasasalamat', 'Tagalog na wording para sa naglingkod'), ('/guides/resource-speaker-certificate/', 'Certificate para sa resource speaker', 'Pasasalamat sa speaker')])}
''',
 faq=[('Ano ang Tagalog ng “Certificate of Participation”?', '“Sertipiko ng Pakikilahok.” Para sa attendance lang, “Sertipiko ng Pagdalo.”'),
      ('Paano gumawa ng certificate para sa 200 participants?', 'I-paste ang 200 pangalan, isa bawat linya, o mag-import ng Excel file sa buong Certificate Maker. Lalabas lahat sa iisang PDF.'),
      ('Puwede ba sa school o barangay event?', 'Oo. Ilagay ang pangalan ng school, barangay o organization bilang host, at palitan ang pipirma.'),
      faq_free(True), faq_private(True)]),
en=dict(
 title='Certificate of Participation in Tagalog: Sample Wording for Seminars, Outreach and Programs | Guide',
 desc='Sertipiko ng Pakikilahok: sample Tagalog wording for seminars, outreach, youth camps and church programs, and a free Certificate Maker that makes one certificate per participant.',
 small='Guide · Seminars and events',
 h1='Certificate of participation in Tagalog: sample wording for seminars, outreach and programs',
 lead='For churches, schools and organizations that hold seminars, outreach and programs. Paste the list of participants and each one gets a Sertipiko ng Pakikilahok.',
 maker='Certificate Maker: Sertipiko ng Pakikilahok',
 srcnote=BIBLE['en'],
 toc=[('make', 'Make it now'), ('wording', 'Sample wording'), ('which', 'Participation or attendance?'), ('list', 'A quick list'), ('faq', 'FAQ'), ('sources', 'Sources')],
 body=f'''<p>After a seminar or outreach, participants often ask for their certificate, especially teachers, youth and volunteers who keep them. Here is Tagalog wording, with the English meaning, and a maker that can make hundreds of certificates at once.</p>

<h2 id="make">1. Make the certificate right here</h2>
<ol>
<li>Paste the participants’ names, one per line.</li>
<li>Tap Next. Add the seminar or event title, the host (church, school or organization), the date and who will sign.</li>
<li>Check the preview, then download them all as one PDF.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_EN}</p>

<h2 id="wording">2. Sample wording you can copy</h2>
{ex('For a seminar', ['Sertipiko ng Pakikilahok', 'Ang sertipikong ito ay ipinagkakaloob kay', '<i>[Name]</i>', 'bilang pagkilala sa aktibong pakikilahok sa', '<b>Seminar sa Pagpapatibay ng Pamilya 2026</b>', '<i>Meaning: “in recognition of active participation in the Family Enrichment Seminar 2026.”</i>'])}
{ex('For outreach', ['Sertipiko ng Pakikilahok', 'Ang sertipikong ito ay ipinagkakaloob kay', '<i>[Name]</i>', 'bilang pasasalamat sa pakikilahok bilang volunteer sa', '<b>Community Outreach at Feeding Program 2026</b>', '<i>Meaning: “in thanks for taking part as a volunteer in the Community Outreach and Feeding Program 2026.”</i>'])}
{ex('For a youth camp', ['Sertipiko ng Pagdalo', 'Ito ay nagpapatunay na si', '<i>[Name]</i>', 'ay dumalo at buong-pusong nakilahok sa', '<b>Youth Camp 2026</b>', '<i>Meaning: “This certifies that [Name] attended and took part wholeheartedly in Youth Camp 2026.”</i>'])}
<p>The seminar or event title has its own line, so you can make it bigger or change its color in the full Certificate Maker.</p>
{WORDING_EN}

<h2 id="which">3. Participation or attendance?</h2>
<ul>
<li><b>Sertipiko ng Pakikilahok (Participation):</b> for those who took part in activities, workshops or outreach.</li>
<li><b>Sertipiko ng Pagdalo (Attendance):</b> for those who attended, such as a lecture or forum.</li>
<li><b>Sertipiko ng Pagtatapos (Completion):</b> for those who finished a whole training with several sessions.</li>
</ul>
<p>If some participants did not stay to the end, pick wording that is true for them. A certificate is a record, so it should match what happened.</p>

<h2 id="list">4. A quick list of participants</h2>
<p>If you used online registration, copy the name column from Google Sheets and paste it into the maker. See the <a href="/guides/en/online-registration/">online registration guide</a> and the <a href="/templates/">free registration templates</a>.</p>
<p>For speakers’ certificates, use the <a href="/guides/en/resource-speaker-certificate/">resource speaker guide</a>. Hebrews 10:24–25 says, “let us consider one another to provoke unto love and to good works: Not forsaking the assembling of ourselves together.”[[heb1024]] It is a good reminder for every participant to come back and join again.</p>
{rel([('/guides/en/certificate-of-appreciation-tagalog/', 'Sertipiko ng Pasasalamat', 'Tagalog wording for those who served'), ('/guides/en/resource-speaker-certificate/', 'Certificate for a resource speaker', 'Thanking the speaker')])}
''',
 faq=[('What is “Certificate of Participation” in Tagalog?', '“Sertipiko ng Pakikilahok.” For attendance only, “Sertipiko ng Pagdalo.”'),
      ('How do I make certificates for 200 participants?', 'Paste the 200 names, one per line, or import an Excel file in the full Certificate Maker. They all come out in one PDF.'),
      ('Can I use it for a school or barangay event?', 'Yes. Put the school, barangay or organization as the host, and change the signers.'),
      faq_free(False), faq_private(False)]))

# ---------------------------------------------------------------- 3. recognition in Tagalog
DEPED_TL = ('<a href="https://deped.gov.ph/?p=4873" rel="noopener">DepEd Order No. 36, s. 2016</a>, “Policy Guidelines on Awards and Recognition for the K to 12 Basic Education Program,” Hunyo 7, 2016')
DEPED_EN = ('<a href="https://deped.gov.ph/?p=4873" rel="noopener">DepEd Order No. 36, s. 2016</a>, “Policy Guidelines on Awards and Recognition for the K to 12 Basic Education Program,” June 7, 2016')
RECOGNITION_TL = dict(slug='certificate-of-recognition-tagalog', type='certificate-of-recognition', preset='recognition-tl',
sources=[('deped36', DEPED_TL, DEPED_EN), b('col323', 'Colossians 3:23'), b('rom137', 'Romans 13:7')],
tl=dict(
 title='Certificate of Recognition sa Tagalog: Wording para sa Recognition Day at Honors | Gabay',
 desc='Sertipiko ng Pagkilala sa Tagalog para sa Recognition Day, honor students at awardees: handang wording, award ng bawat estudyante, at libreng Certificate Maker.',
 small='Gabay · Recognition Day',
 h1='Certificate of recognition sa Tagalog: wording para sa Recognition Day at honors',
 lead='Para sa Christian schools, tutorial centers at church learning programs. I-type ang estudyante at ang award niya, at may sariling Sertipiko ng Pagkilala ang bawat isa.',
 maker='Certificate Maker: Sertipiko ng Pagkilala',
 srcnote=SRCNOTE['tl'],
 toc=[('gawin', 'Gumawa ngayon'), ('wording', 'Tagalog na wording'), ('awards', 'Anong awards'), ('tips', 'Tips'), ('faq', 'FAQ'), ('sources', 'Sanggunian')],
 body=f'''<p>Tuwing katapusan ng markahan o ng taon, maraming certificate ang kailangang ihanda nang sabay, at iba-iba ang award ng bawat estudyante. Sa maker na ito, isang beses lang ita-type ang wording, at ang award ng bawat isa ang napapalitan.</p>

<h2 id="gawin">1. Gumawa ng certificate dito mismo</h2>
<ol>
<li>I-type ang pangalan ng estudyante, at sa katabing box ang award, gaya ng With High Honors. Isang row bawat estudyante.</li>
<li>Pindutin ang Susunod. Ilagay ang pangalan ng paaralan, ang petsa, ang class adviser at ang principal.</li>
<li>Tingnan ang preview, tapos i-download ang PDF o i-print lahat.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_TL}</p>

<h2 id="wording">2. Tagalog na wording na puwedeng kopyahin</h2>
{ex('Para sa honors', ['Sertipiko ng Pagkilala', 'Ang sertipikong ito ay ipinagkakaloob kay', '<i>[Pangalan]</i>', 'bilang pagkilala sa pagkamit ng [Award] sa Ikalawang Markahan ng Taong Panuruan 2026–2027'])}
{ex('Para sa special award', ['Sertipiko ng Pagkilala', 'Ang sertipikong ito ay buong-pagmamalaking iginagawad kay', '<i>[Pangalan]</i>', 'bilang pagkilala sa natatanging husay sa [Award]'])}
{ex('Para sa reading program', ['Sertipiko ng Pagkilala', 'Ang sertipikong ito ay ipinagkakaloob kay', '<i>[Pangalan]</i>', 'bilang pagkilala sa pinakamalaking pag-unlad sa pagbasa'])}
<p>Ang [Award] ay napapalitan ng award na tina-type ninyo sa tabi ng bawat pangalan.</p>
{WORDING_TL}

<h2 id="awards">3. Anong awards ang puwedeng ibigay</h2>
<p>Sa DepEd schools, ang <b>DepEd Order No. 36, s. 2016</b> ang patakaran sa awards at recognition. Kinikilala nito ang husay at nagawa ng estudyante sa academics, leadership at social responsibility.[[deped36]] Para sa eksaktong pangalan ng award at mga pamantayan, sundin ang pinakabagong patakaran ng DepEd at ng paaralan ninyo.</p>
<p>Para sa church tutorial o learning program, puwede ring kilalanin ang hindi nasusukat sa grades:</p>
<ul class="ideas">
<li>Pinakamalaking pag-unlad sa pagbasa</li>
<li>Perfect attendance</li>
<li>Pinakamasipag sa assignment</li>
<li>Pinakamatulungin sa kaklase</li>
<li>Pinakamaraming memory verse</li>
<li>Pinakamagalang</li>
</ul>

<h2 id="tips">4. Tips bago mag-print</h2>
<ul>
<li><b>I-double check ang spelling</b> ng bawat pangalan at award bago i-print lahat.</li>
<li><b>Iisang PDF lahat,</b> kaya madaling ipa-print sa computer shop.</li>
<li><b>Ipapirma nang maaga</b> sa adviser at principal.</li>
</ul>
<p>Ang paalala ng Colossians 3:23 ay “whatsoever ye do, do it heartily, as to the Lord.”[[col323]] At sabi ng Romans 13:7, “honour to whom honour.”[[rom137]]</p>
<p>Para sa English na wording, gamitin ang <a href="/certificate/certificate-of-recognition/">Recognition Day Certificate Maker</a>.</p>
{rel([('/guides/congratulations-messages-board-exam-graduation/', 'Congratulations messages', 'Pagbati sa graduates at honor students'), ('/guides/sunday-school-year-end-awards/', 'Sunday School awards', 'Pagkilala sa mga bata sa church')])}
''',
 faq=[('Ano ang Tagalog ng “Certificate of Recognition”?', '“Sertipiko ng Pagkilala.” Para sa mas pormal na parangal, puwede ring “Sertipiko ng Karangalan.”'),
      ('Ano ang “School Year” sa Tagalog?', '“Taong Panuruan.” Ang “Quarter” naman ay “Markahan,” gaya ng “Ikalawang Markahan.”'),
      ('Puwede bang Tagalog ang wording pero English ang award?', 'Oo. Karaniwan itong ginagawa, gaya ng “bilang pagkilala sa pagkamit ng With High Honors.”'),
      faq_free(True), faq_private(True)]),
en=dict(
 title='Certificate of Recognition in Tagalog: Wording for Recognition Day and Honors | Guide',
 desc='Sertipiko ng Pagkilala for Recognition Day, honor students and awardees: ready Tagalog wording, each student’s award filled in, and a free Certificate Maker.',
 small='Guide · Recognition Day',
 h1='Certificate of recognition in Tagalog: wording for Recognition Day and honors',
 lead='For Christian schools, tutorial centers and church learning programs. Type each student and their award, and each one gets a Sertipiko ng Pagkilala.',
 maker='Certificate Maker: Sertipiko ng Pagkilala',
 srcnote=SRCNOTE['en'],
 toc=[('make', 'Make it now'), ('wording', 'Tagalog wording'), ('awards', 'Which awards'), ('tips', 'Tips'), ('faq', 'FAQ'), ('sources', 'Sources')],
 body=f'''<p>At the end of a quarter or a school year, many certificates have to be ready at once, each with a different award. With this maker you type the wording once, and only each student’s award changes.</p>

<h2 id="make">1. Make the certificate right here</h2>
<ol>
<li>Type each student’s name, and the award in the box beside it, such as With High Honors. One row per student.</li>
<li>Tap Next. Add the school name, the date, the class adviser and the principal.</li>
<li>Check the preview, then download the PDF or print them all.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_EN}</p>

<h2 id="wording">2. Tagalog wording you can copy</h2>
{ex('For honors', ['Sertipiko ng Pagkilala', 'Ang sertipikong ito ay ipinagkakaloob kay', '<i>[Name]</i>', 'bilang pagkilala sa pagkamit ng [Award] sa Ikalawang Markahan ng Taong Panuruan 2026–2027', '<i>Meaning: “in recognition of earning [Award] in the Second Quarter of School Year 2026–2027.”</i>'])}
{ex('For a special award', ['Sertipiko ng Pagkilala', 'Ang sertipikong ito ay buong-pagmamalaking iginagawad kay', '<i>[Name]</i>', 'bilang pagkilala sa natatanging husay sa [Award]', '<i>Meaning: “in recognition of outstanding skill in [Award].”</i>'])}
{ex('For a reading program', ['Sertipiko ng Pagkilala', 'Ang sertipikong ito ay ipinagkakaloob kay', '<i>[Name]</i>', 'bilang pagkilala sa pinakamalaking pag-unlad sa pagbasa', '<i>Meaning: “in recognition of the most improvement in reading.”</i>'])}
<p>[Award] is replaced by the award you type beside each name.</p>
{WORDING_EN}

<h2 id="awards">3. Which awards to give</h2>
<p>In DepEd schools, <b>DepEd Order No. 36, s. 2016</b> sets the policy on awards and recognition. It recognizes students’ performance and achievement in academics, leadership and social responsibility.[[deped36]] For the exact award names and standards, follow the latest policy of DepEd and your school.</p>
<p>A church tutorial or learning program can also recognize things grades do not measure:</p>
<ul class="ideas">
<li>Most improved in reading</li>
<li>Perfect attendance</li>
<li>Most diligent with homework</li>
<li>Most helpful to classmates</li>
<li>Most memory verses</li>
<li>Most respectful</li>
</ul>

<h2 id="tips">4. Tips before printing</h2>
<ul>
<li><b>Double-check the spelling</b> of every name and award before printing them all.</li>
<li><b>They come out in one PDF,</b> so they are easy to print at a computer shop.</li>
<li><b>Have the adviser and principal sign early.</b></li>
</ul>
<p>Colossians 3:23 reminds us, “whatsoever ye do, do it heartily, as to the Lord.”[[col323]] And Romans 13:7 says, “honour to whom honour.”[[rom137]]</p>
<p>For English wording, use the <a href="/certificate/certificate-of-recognition/">Recognition Day Certificate Maker</a>.</p>
{rel([('/guides/en/congratulations-messages-board-exam-graduation/', 'Congratulations messages', 'Greetings for graduates and honor students'), ('/guides/en/sunday-school-year-end-awards/', 'Sunday School awards', 'Recognizing the children at church')])}
''',
 faq=[('What is “Certificate of Recognition” in Tagalog?', '“Sertipiko ng Pagkilala.” For a more formal honor, “Sertipiko ng Karangalan” also works.'),
      ('What is “School Year” in Tagalog?', '“Taong Panuruan.” “Quarter” is “Markahan,” as in “Ikalawang Markahan.”'),
      ('Can the wording be in Tagalog while the award stays in English?', 'Yes. This is common, as in “bilang pagkilala sa pagkamit ng With High Honors.”'),
      faq_free(False), faq_private(False)]))

# ---------------------------------------------------------------- 4. VBS awards
VBS = dict(slug='vbs-awards-certificate', type='vbs-certificate', preset='vbs-awards',
sources=[b('ps11911', 'Psalm 119:11'), b('mk1014', 'Mark 10:14'), b('pr226', 'Proverbs 22:6')],
tl=dict(
 title='VBS Awards: Award Ideas at Certificate para sa Bawat Bata | Gabay',
 desc='Award ideas para sa Vacation Bible School, paano bigyan ng award ang bawat bata, wording para sa certificate, at libreng VBS Certificate Maker na may sariling linya para sa VBS theme.',
 small='Gabay · VBS',
 h1='VBS awards: award ideas at certificate para sa bawat bata',
 lead='Para sa VBS director at teachers. Pumili ng award ideas, i-type ang bawat bata at ang award niya, at gawin ang certificates dito mismo, kasama ang VBS theme ninyo.',
 maker='Certificate Maker: VBS awards',
 srcnote=BIBLE['tl'],
 toc=[('gawin', 'Gumawa ngayon'), ('ideas', 'Award ideas'), ('bawat-bata', 'Award para sa bawat bata'), ('wording', 'Wording'), ('faq', 'FAQ'), ('sources', 'Sanggunian')],
 body=f'''<p>Sa huling araw ng VBS, gustong-gusto ng mga bata na matawag ang pangalan nila. Maganda kung bawat bata ay may maiuuwing certificate, hindi lang ang mga nanalo. Nandito ang award ideas at ang maker na naka-set na para sa VBS.</p>

<h2 id="gawin">1. Gumawa ng certificate dito mismo</h2>
<ol>
<li>I-type ang pangalan ng bata, at sa katabing box ang award niya. Isang row bawat bata.</li>
<li>Pindutin ang Susunod. Ilagay ang VBS theme, ang pangalan ng church, ang petsa, at ang VBS director at pastor.</li>
<li>Tingnan ang preview, tapos i-download ang PDF. Half short bond ang laki, kaya dalawa sa isang papel.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_TL}</p>

<h2 id="ideas">2. Award ideas para sa VBS</h2>
<ul class="ideas">
<li>Memory Verse Champion</li>
<li>Perfect Attendance Awardee</li>
<li>Most Helpful Camper</li>
<li>Best in Bible Story Recall</li>
<li>Most Joyful Singer</li>
<li>Best in Arts and Crafts</li>
<li>Most Friendly</li>
<li>Most Behaved</li>
<li>Bravest to Pray Aloud</li>
<li>Best Listener</li>
<li>Most Generous Sharer</li>
<li>Early Bird</li>
<li>Best Team Player</li>
<li>Most Improved Reader</li>
<li>Kindness Award</li>
<li>Best Invite (nagdala ng kaibigan)</li>
</ul>

<h2 id="bawat-bata">3. Paano magkaroon ng award ang bawat bata</h2>
<ul>
<li><b>Obserbahan ang bawat bata</b> sa buong linggo. Ipalista sa bawat teacher ang isang magandang nakita nila sa bawat bata sa klase nila.</li>
<li><b>Iba-iba ang award,</b> para hindi pare-pareho ang tawag sa lahat.</li>
<li><b>Bigyan din ng Certificate of Completion</b> ang lahat ng nakatapos. Piliin ito sa listahan ng title sa maker.</li>
<li><b>Huwag kalimutan ang teachers at helpers.</b> Gamitin ang Certificate of Appreciation para sa kanila.</li>
</ul>
<p>Sabi ni Hesus, “Suffer the little children to come unto me, and forbid them not.”[[mk1014]] Paraan ang award para maalala ng bata ang natutunan niya, lalo na ang memory verse: “Thy word have I hid in mine heart.”[[ps11911]]</p>

<h2 id="wording">4. Wording na puwedeng kopyahin</h2>
{ex('Para sa award', ['Certificate of Achievement', 'This certificate is proudly presented to', '<i>[Pangalan]</i>', 'as our [Award] in Vacation Bible School 2027', '<b>[VBS theme]</b>'])}
{ex('Tagalog', ['Sertipiko ng Parangal', 'Ang sertipikong ito ay buong-galak na iginagawad kay', '<i>[Pangalan]</i>', 'bilang [Award] sa aming Vacation Bible School 2027'])}
{WORDING_TL}
<p>Gagawa rin ng name tags? Gamitin ang <a href="/guides/id-maker/">ID Maker para sa VBS</a>. Para sa registration ng mga bata, tingnan ang <a href="/guides/online-registration/">gabay sa online registration para sa VBS</a>.</p>
{rel([('/certificate/vbs-certificate/', 'VBS Certificate Maker', 'Completion at appreciation certificates'), ('/guides/sunday-school-year-end-awards/', 'Sunday School awards', 'Year-end na pagkilala sa mga bata')])}
''',
 faq=[('Dapat bang may award ang bawat bata sa VBS?', 'Hindi kailangan, pero maraming church ang ginagawa ito para walang batang umuwing walang certificate. Puwedeng Certificate of Completion para sa lahat, at special award para sa ilan.'),
      ('Puwede bang palitan ang kulay at font ng VBS theme?', 'Oo. Sariling linya ang VBS theme. Sa buong Certificate Maker, palitan ang font, laki at kulay nito.'),
      ('Ilang certificate ang kasya sa isang papel?', 'Half short bond ang laki ng VBS certificate dito, kaya dalawa sa isang short bond, handang gupitin.'),
      faq_free(True), faq_private(True)]),
en=dict(
 title='VBS Awards: Award Ideas and a Certificate for Every Child | Guide',
 desc='Vacation Bible School award ideas, how to give every child an award, certificate wording, and a free VBS Certificate Maker with its own line for your VBS theme.',
 small='Guide · VBS',
 h1='VBS awards: award ideas and a certificate for every child',
 lead='For VBS directors and teachers. Pick award ideas, type each child and their award, and make the certificates right here with your VBS theme.',
 maker='Certificate Maker: VBS awards',
 srcnote=BIBLE['en'],
 toc=[('make', 'Make it now'), ('ideas', 'Award ideas'), ('every-child', 'An award for every child'), ('wording', 'Wording'), ('faq', 'FAQ'), ('sources', 'Sources')],
 body=f'''<p>On the last day of VBS, children love to hear their names called. It is good when every child takes home a certificate, not only the winners. Here are award ideas and a maker already set up for VBS.</p>

<h2 id="make">1. Make the certificate right here</h2>
<ol>
<li>Type each child’s name, and their award in the box beside it. One row per child.</li>
<li>Tap Next. Add the VBS theme, the church name, the date, and the VBS director and pastor.</li>
<li>Check the preview, then download the PDF. They are half short bond size, so two fit on one sheet.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_EN}</p>

<h2 id="ideas">2. VBS award ideas</h2>
<ul class="ideas">
<li>Memory Verse Champion</li>
<li>Perfect Attendance Awardee</li>
<li>Most Helpful Camper</li>
<li>Best in Bible Story Recall</li>
<li>Most Joyful Singer</li>
<li>Best in Arts and Crafts</li>
<li>Most Friendly</li>
<li>Most Behaved</li>
<li>Bravest to Pray Aloud</li>
<li>Best Listener</li>
<li>Most Generous Sharer</li>
<li>Early Bird</li>
<li>Best Team Player</li>
<li>Most Improved Reader</li>
<li>Kindness Award</li>
<li>Best Invite (brought a friend)</li>
</ul>

<h2 id="every-child">3. How to give every child an award</h2>
<ul>
<li><b>Watch each child</b> through the week. Ask each teacher to note one good thing they saw in every child in their class.</li>
<li><b>Vary the awards,</b> so not everyone is called the same thing.</li>
<li><b>Give a Certificate of Completion</b> to everyone who finished. Pick it from the title list in the maker.</li>
<li><b>Remember the teachers and helpers.</b> Use a Certificate of Appreciation for them.</li>
</ul>
<p>Jesus said, “Suffer the little children to come unto me, and forbid them not.”[[mk1014]] An award helps a child remember what they learned, especially the memory verse: “Thy word have I hid in mine heart.”[[ps11911]]</p>

<h2 id="wording">4. Wording you can copy</h2>
{ex('For an award', ['Certificate of Achievement', 'This certificate is proudly presented to', '<i>[Name]</i>', 'as our [Award] in Vacation Bible School 2027', '<b>[VBS theme]</b>'])}
{ex('For completion', ['Certificate of Completion', 'This certificate is proudly presented to', '<i>[Name]</i>', 'for joyfully completing Vacation Bible School 2027', '<b>[VBS theme]</b>'])}
{WORDING_EN}
<p>Making name tags too? Use the <a href="/guides/en/id-maker/">ID Maker for VBS</a>. For registering the children, see the <a href="/guides/en/online-registration/">online registration guide for VBS</a>.</p>
{rel([('/certificate/vbs-certificate/', 'VBS Certificate Maker', 'Completion and appreciation certificates'), ('/guides/en/sunday-school-year-end-awards/', 'Sunday School awards', 'Year-end recognition for the children')])}
''',
 faq=[('Should every child get an award at VBS?', 'It is not required, but many churches do it so no child goes home without a certificate. Give a Certificate of Completion to all, and special awards to some.'),
      ('Can I change the font and color of the VBS theme?', 'Yes. The VBS theme has its own line. In the full Certificate Maker, change its font, size and color.'),
      ('How many certificates fit on one sheet?', 'The VBS certificate here is half short bond size, so two fit on one short bond sheet, ready to cut.'),
      faq_free(False), faq_private(False)]))

# ---------------------------------------------------------------- 5. Sunday School year-end
SUNDAY = dict(slug='sunday-school-year-end-awards', type='sunday-school-certificate', preset='sunday-school-awards',
sources=[b('tim315', '2 Timothy 3:15'), b('ps11911', 'Psalm 119:11'), b('ps1221', 'Psalm 122:1')],
tl=dict(
 title='Sunday School Year-End Recognition: Perfect Attendance, Memory Verse at Iba pang Awards | Gabay',
 desc='Paano maghanda ng year-end recognition sa Sunday School: award ideas gaya ng perfect attendance at memory verse, wording, at libreng Certificate Maker para sa bawat bata.',
 small='Gabay · Sunday School',
 h1='Sunday School year-end recognition: perfect attendance, memory verse at iba pang awards',
 lead='Para sa Sunday School superintendent at teachers. I-type ang bawat bata at ang dahilan ng award niya, at gawin ang certificates dito mismo.',
 maker='Certificate Maker: Sunday School awards',
 srcnote=BIBLE['tl'],
 toc=[('gawin', 'Gumawa ngayon'), ('awards', 'Award ideas'), ('bilang', 'Paano magbilang'), ('programa', 'Ang programa'), ('faq', 'FAQ'), ('sources', 'Sanggunian')],
 body=f'''<p>Ang year-end recognition ay pagkakataong ipakita sa mga bata at magulang na nakikita ng church ang katapatan nila buong taon. Madalas itong ginagawa kasabay ng Promotion Sunday. Nandito ang award ideas at ang maker.</p>

<h2 id="gawin">1. Gumawa ng certificate dito mismo</h2>
<ol>
<li>I-type ang pangalan ng bata, at sa katabing box kung para saan ang award, gaya ng “perfect attendance” o “memorizing 52 Bible verses.”</li>
<li>Pindutin ang Susunod. Ilagay ang pangalan ng church, ang petsa, ang superintendent at ang pastor.</li>
<li>Tingnan ang preview, tapos i-download ang PDF o i-print lahat.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_TL}</p>

<h2 id="awards">2. Award ideas para sa year-end</h2>
<ul class="ideas">
<li>Perfect attendance</li>
<li>Faithful attendance (halos kumpleto)</li>
<li>Pinakamaraming memory verse</li>
<li>Natapos basahin ang isang aklat ng Biblia</li>
<li>Laging may dalang Bible</li>
<li>Pinakamaraming naimbitang kaibigan</li>
<li>Faithful class helper</li>
<li>Most improved</li>
<li>Pinakamasipag sa activity</li>
<li>Outstanding Sunday School pupil</li>
</ul>
<p>Puwede ring bigyan ng Certificate of Promotion ang bawat bata na lilipat sa susunod na klase. Gamitin ang <a href="/certificate/sunday-school-certificate/">Sunday School Certificate Maker</a> para doon, at ang <a href="/certificate/perfect-attendance-certificate/">Perfect Attendance Certificate Maker</a> kung attendance lang ang award.</p>

<h2 id="bilang">3. Paano magbilang nang patas</h2>
<ul>
<li><b>Magtala linggo-linggo.</b> Isang attendance sheet bawat klase, at isang column para sa memory verse.</li>
<li><b>Itakda ang patakaran sa simula ng taon,</b> gaya ng kung binibilang ang lumiban dahil may sakit.</li>
<li><b>Isama ang teachers sa pagpili</b> ng mga award na hindi nabibilang, gaya ng class helper.</li>
</ul>

<h2 id="programa">4. Simpleng programa sa Linggo</h2>
<ol>
<li>Pag-awit ng mga bata</li>
<li>Pagbigkas ng memory verse ng bawat klase</li>
<li>Pagtawag sa bawat bata at pagbibigay ng certificate</li>
<li>Panalangin ng pastor para sa mga bata at teachers</li>
</ol>
<p>Kay Timoteo isinulat, “from a child thou hast known the holy scriptures.”[[tim315]] Iyan ang layunin ng Sunday School, at ang award ay pagdiriwang lang nito. Para sa memory verse awards, magandang paalala ang “Thy word have I hid in mine heart,”[[ps11911]] at para sa attendance, “I was glad when they said unto me, Let us go into the house of the LORD.”[[ps1221]]</p>
{rel([('/guides/vbs-awards-certificate/', 'VBS awards', 'Award ideas para sa bawat bata'), ('/guides/certificate-of-recognition-tagalog/', 'Sertipiko ng Pagkilala', 'Tagalog na wording para sa recognition')])}
''',
 faq=[('Ano ang karaniwang awards sa Sunday School?', 'Perfect attendance, memory verse, outstanding pupil at faithful class helper ang karaniwan. Puwedeng magdagdag ng sarili ninyong award.'),
      ('Puwede bang iba-iba ang award sa bawat certificate?', 'Oo. I-type ang award sa tabi ng bawat pangalan, at lalabas ito sa tamang puwesto.'),
      ('Kailan karaniwang ginagawa ang year-end recognition?', 'Depende sa church. Marami ang gumagawa nito sa huling Linggo ng Sunday School year o kasabay ng Promotion Sunday.'),
      faq_free(True), faq_private(True)]),
en=dict(
 title='Sunday School Year-End Recognition: Perfect Attendance, Memory Verse and Other Awards | Guide',
 desc='How to prepare a Sunday School year-end recognition: award ideas such as perfect attendance and memory verse, wording, and a free Certificate Maker for every child.',
 small='Guide · Sunday School',
 h1='Sunday School year-end recognition: perfect attendance, memory verse and other awards',
 lead='For Sunday School superintendents and teachers. Type each child and what the award is for, and make the certificates right here.',
 maker='Certificate Maker: Sunday School awards',
 srcnote=BIBLE['en'],
 toc=[('make', 'Make it now'), ('awards', 'Award ideas'), ('count', 'Counting fairly'), ('program', 'The program'), ('faq', 'FAQ'), ('sources', 'Sources')],
 body=f'''<p>A year-end recognition shows children and parents that the church sees their faithfulness all year. It is often held with Promotion Sunday. Here are award ideas and the maker.</p>

<h2 id="make">1. Make the certificate right here</h2>
<ol>
<li>Type each child’s name, and what the award is for in the box beside it, such as “perfect attendance” or “memorizing 52 Bible verses.”</li>
<li>Tap Next. Add the church name, the date, the superintendent and the pastor.</li>
<li>Check the preview, then download the PDF or print them all.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_EN}</p>

<h2 id="awards">2. Year-end award ideas</h2>
<ul class="ideas">
<li>Perfect attendance</li>
<li>Faithful attendance (nearly complete)</li>
<li>Most memory verses</li>
<li>Read a whole book of the Bible</li>
<li>Always brought a Bible</li>
<li>Invited the most friends</li>
<li>Faithful class helper</li>
<li>Most improved</li>
<li>Most diligent in activities</li>
<li>Outstanding Sunday School pupil</li>
</ul>
<p>You can also give each child moving up a Certificate of Promotion. Use the <a href="/certificate/sunday-school-certificate/">Sunday School Certificate Maker</a> for that, and the <a href="/certificate/perfect-attendance-certificate/">Perfect Attendance Certificate Maker</a> when attendance is the only award.</p>

<h2 id="count">3. Counting fairly</h2>
<ul>
<li><b>Keep a record every week.</b> One attendance sheet per class, with a column for memory verses.</li>
<li><b>Set the rules at the start of the year,</b> such as whether an absence for sickness counts.</li>
<li><b>Ask the teachers to help choose</b> awards that cannot be counted, such as class helper.</li>
</ul>

<h2 id="program">4. A simple Sunday program</h2>
<ol>
<li>Children’s song</li>
<li>Each class recites its memory verse</li>
<li>Calling each child and giving the certificate</li>
<li>The pastor prays for the children and teachers</li>
</ol>
<p>Paul wrote to Timothy, “from a child thou hast known the holy scriptures.”[[tim315]] That is the aim of Sunday School, and an award only celebrates it. For memory verse awards, “Thy word have I hid in mine heart”[[ps11911]] is a fitting reminder, and for attendance, “I was glad when they said unto me, Let us go into the house of the LORD.”[[ps1221]]</p>
{rel([('/guides/en/vbs-awards-certificate/', 'VBS awards', 'Award ideas for every child'), ('/guides/en/certificate-of-recognition-tagalog/', 'Sertipiko ng Pagkilala', 'Tagalog wording for recognition')])}
''',
 faq=[('What are common Sunday School awards?', 'Perfect attendance, memory verse, outstanding pupil and faithful class helper are common. You can add your own.'),
      ('Can each certificate show a different award?', 'Yes. Type the award beside each name, and it appears in the right place.'),
      ('When is the year-end recognition usually held?', 'It depends on the church. Many hold it on the last Sunday of the Sunday School year or with Promotion Sunday.'),
      faq_free(False), faq_private(False)]))

# ---------------------------------------------------------------- 6. Bible study completion
BIBLE_STUDY = dict(slug='bible-study-certificate-of-completion', type='bible-class-graduation-certificate', preset='bible-study-completion',
sources=[b('tim215', '2 Timothy 2:15'), b('act1711', 'Acts 17:11'), b('col316', 'Colossians 3:16')],
tl=dict(
 title='Certificate of Completion para sa Bible Study at Discipleship Class | Gabay',
 desc='Certificate of completion para sa Bible study, discipleship course at new believers’ class: ano ang isusulat, wording sa English at Tagalog, at libreng Certificate Maker.',
 small='Gabay · Bible study',
 h1='Certificate of completion para sa Bible study at discipleship class',
 lead='Para sa Bible study leaders at discipleship teachers. I-type ang mga nakatapos at ang pangalan ng course, at gawin ang certificates para sa graduation dito mismo.',
 maker='Certificate Maker: Bible study completion',
 srcnote=BIBLE['tl'],
 toc=[('gawin', 'Gumawa ngayon'), ('laman', 'Ano ang isusulat'), ('wording', 'Wording'), ('graduation', 'Ang graduation'), ('faq', 'FAQ'), ('sources', 'Sanggunian')],
 body=f'''<p>Ang pagtatapos ng Bible study o discipleship course ay mahalagang hakbang sa paglago ng isang mananampalataya. Ang certificate ay paalala ng natutunan niya at pampalakas-loob na magpatuloy. Nandito ang wording at ang maker.</p>

<h2 id="gawin">1. Gumawa ng certificate dito mismo</h2>
<ol>
<li>I-type ang mga pangalan ng nakatapos, isa bawat linya.</li>
<li>Pindutin ang Susunod. Piliin o i-type ang pangalan ng course, ilagay ang pangalan ng church, ang petsa, ang leader at ang pastor.</li>
<li>Tingnan ang preview, tapos i-download ang PDF o i-print.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_TL}</p>

<h2 id="laman">2. Ano ang dapat nakasulat</h2>
<ul>
<li><b>Pamagat:</b> “Certificate of Completion” o “Sertipiko ng Pagtatapos.”</li>
<li><b>Pangalan ng nakatapos.</b></li>
<li><b>Pangalan ng course o pinag-aralan,</b> gaya ng “12-week Bible study on the Gospel of John” o “Discipleship Course.” Kung may ilang lesson, puwedeng isulat ang bilang.</li>
<li><b>Bible verse,</b> gaya ng 2 Timothy 2:15.</li>
<li><b>Petsa at lugar ng graduation.</b></li>
<li><b>Pipirma:</b> ang Bible study leader o teacher, at ang pastor.</li>
</ul>

<h2 id="wording">3. Wording na puwedeng kopyahin</h2>
{ex('Para sa Bible study', ['Certificate of Completion', 'This certificate is proudly presented to', '<i>[Pangalan]</i>', 'for faithfully completing the 12-week Bible study on the Gospel of John'])}
{ex('Para sa discipleship', ['Certificate of Completion', 'This is to certify that', '<i>[Pangalan]</i>', 'for completing the 13 lessons of our Discipleship Course'])}
{ex('Tagalog', ['Sertipiko ng Pagtatapos', 'Ang sertipikong ito ay ipinagkakaloob kay', '<i>[Pangalan]</i>', 'sa tapat na pagtatapos ng 12-linggong Bible study sa Ebanghelyo ni Juan'])}
{WORDING_TL}

<h2 id="graduation">4. Paano gawing makahulugan ang graduation</h2>
<ul>
<li><b>Ibigay sa harap ng church</b> sa Sunday service, para makita ng buong church ang paglago nila.</li>
<li><b>Hayaang magbahagi ang isa o dalawa</b> ng natutunan nila sa maikling testimony.</li>
<li><b>Ipanalangin sila ng pastor,</b> at imbitahan sa susunod na class o sa paglilingkod.</li>
</ul>
<p>Ang paalala ng 2 Timothy 2:15 ay “Study to shew thyself approved unto God.”[[tim215]] Gaya ng mga taga-Berea na “searched the scriptures daily,”[[act1711]] hindi natatapos sa certificate ang pag-aaral. “Let the word of Christ dwell in you richly in all wisdom.”[[col316]]</p>
<p>Para sa slides ng Bible class ninyo, tingnan ang <a href="/guides/lecture-bible-class-slides/">gabay sa slides para sa Bible class</a>.</p>
{rel([('/certificate/bible-class-graduation-certificate/', 'Bible Class Graduation Certificate Maker', 'Para sa Bible class graduation'), ('/guides/certificate-of-appreciation-tagalog/', 'Sertipiko ng Pasasalamat', 'Para sa Bible study leaders')])}
''',
 faq=[('Anong title ang gagamitin: Completion o Graduation?', '“Certificate of Completion” ang karaniwan para sa Bible study at discipleship. “Certificate of Graduation” kung may pormal na graduation service ang course.'),
      ('Puwede bang ilagay ang bilang ng lessons?', 'Oo. I-type ito sa linya ng course, gaya ng “for completing the 13 lessons of our Discipleship Course.”'),
      ('Puwede ba sa new believers’ class?', 'Oo. Piliin ang linya para sa New Believers’ Class sa listahan ng maker.'),
      faq_free(True), faq_private(True)]),
en=dict(
 title='Certificate of Completion for a Bible Study or Discipleship Class | Guide',
 desc='A certificate of completion for a Bible study, discipleship course or new believers’ class: what to include, wording in English and Tagalog, and a free Certificate Maker.',
 small='Guide · Bible study',
 h1='Certificate of completion for a Bible study or discipleship class',
 lead='For Bible study leaders and discipleship teachers. Type the names of those who finished and the course name, and make the graduation certificates right here.',
 maker='Certificate Maker: Bible study completion',
 srcnote=BIBLE['en'],
 toc=[('make', 'Make it now'), ('include', 'What to include'), ('wording', 'Wording'), ('graduation', 'The graduation'), ('faq', 'FAQ'), ('sources', 'Sources')],
 body=f'''<p>Finishing a Bible study or discipleship course is an important step in a believer’s growth. A certificate is a reminder of what they learned and an encouragement to keep going. Here is the wording and the maker.</p>

<h2 id="make">1. Make the certificate right here</h2>
<ol>
<li>Type the names of those who finished, one per line.</li>
<li>Tap Next. Pick or type the course name, then add the church name, the date, the leader and the pastor.</li>
<li>Check the preview, then download the PDF or print.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_EN}</p>

<h2 id="include">2. What to include</h2>
<ul>
<li><b>Title:</b> “Certificate of Completion” or “Sertipiko ng Pagtatapos.”</li>
<li><b>The graduate’s name.</b></li>
<li><b>The course or study,</b> such as “12-week Bible study on the Gospel of John” or “Discipleship Course.” If it has several lessons, you can write the number.</li>
<li><b>A Bible verse,</b> such as 2 Timothy 2:15.</li>
<li><b>The date and place of the graduation.</b></li>
<li><b>Signers:</b> the Bible study leader or teacher, and the pastor.</li>
</ul>

<h2 id="wording">3. Wording you can copy</h2>
{ex('For a Bible study', ['Certificate of Completion', 'This certificate is proudly presented to', '<i>[Name]</i>', 'for faithfully completing the 12-week Bible study on the Gospel of John'])}
{ex('For discipleship', ['Certificate of Completion', 'This is to certify that', '<i>[Name]</i>', 'for completing the 13 lessons of our Discipleship Course'])}
{ex('Tagalog', ['Sertipiko ng Pagtatapos', 'Ang sertipikong ito ay ipinagkakaloob kay', '<i>[Name]</i>', 'sa tapat na pagtatapos ng 12-linggong Bible study sa Ebanghelyo ni Juan'])}
{WORDING_EN}

<h2 id="graduation">4. Making the graduation meaningful</h2>
<ul>
<li><b>Give the certificates in front of the church</b> at the Sunday service, so everyone sees their growth.</li>
<li><b>Let one or two share</b> what they learned in a short testimony.</li>
<li><b>Have the pastor pray for them,</b> and invite them to the next class or to serve.</li>
</ul>
<p>2 Timothy 2:15 says, “Study to shew thyself approved unto God.”[[tim215]] Like the Bereans who “searched the scriptures daily,”[[act1711]] the study does not end with a certificate. “Let the word of Christ dwell in you richly in all wisdom.”[[col316]]</p>
<p>For your Bible class slides, see the <a href="/guides/en/lecture-bible-class-slides/">Bible class slides guide</a>.</p>
{rel([('/certificate/bible-class-graduation-certificate/', 'Bible Class Graduation Certificate Maker', 'For a Bible class graduation'), ('/guides/en/certificate-of-appreciation-tagalog/', 'Sertipiko ng Pasasalamat', 'For Bible study leaders')])}
''',
 faq=[('Which title should I use: Completion or Graduation?', '“Certificate of Completion” is usual for Bible studies and discipleship. Use “Certificate of Graduation” when the course has a formal graduation service.'),
      ('Can I write the number of lessons?', 'Yes. Type it in the course line, such as “for completing the 13 lessons of our Discipleship Course.”'),
      ('Can I use it for a new believers’ class?', 'Yes. Pick the New Believers’ Class line in the maker’s list.'),
      faq_free(False), faq_private(False)]))

# ---------------------------------------------------------------- 7. Pastor Appreciation Month
FOTF = ('<a href="https://www.focusonthefamily.ca/content/celebrating-pastor-appreciation-month" rel="noopener">“Celebrating Pastor Appreciation Month”</a>, Focus on the Family Canada')
PASTOR_GUIDE = dict(slug='pastor-appreciation-certificate', type='certificate-of-appreciation', preset='pastor-appreciation',
sources=[b('th512', '1 Thessalonians 5:12–13'), b('tim517', '1 Timothy 5:17'), b('heb137', 'Hebrews 13:7'), ('fotf', FOTF, FOTF)],
tl=dict(
 title='Pastor Appreciation Month: Certificate at Sulat ng Pasasalamat sa Pastor | Gabay',
 desc='Paano pasalamatan ang pastor tuwing Pastor Appreciation Month: certificate of appreciation, sample na sulat sa Taglish at English, at libreng Certificate Maker.',
 small='Gabay · Pastor Appreciation',
 h1='Pastor Appreciation Month: certificate at sulat ng pasasalamat sa pastor',
 lead='Para sa church council, deacons o members na gustong magpasalamat sa pastor. Gawin ang certificate dito mismo, at kopyahin ang sample na sulat.',
 maker='Certificate Maker: Pastor Appreciation',
 srcnote='Ang Biblia (King James Version) at isang artikulo ng Focus on the Family Canada ang pinagbasehan ng gabay na ito.',
 toc=[('kailan', 'Kailan'), ('gawin', 'Gumawa ngayon'), ('wording', 'Wording'), ('sulat', 'Sample na sulat'), ('ideas', 'Iba pang paraan'), ('faq', 'FAQ'), ('sources', 'Sanggunian')],
 body=f'''<p>Madalas ang pastor ang nagpapasalamat sa lahat, pero bihira siyang mapasalamatan. Isang simpleng certificate at sulat mula sa church ay malaking pampalakas-loob sa kanya at sa pamilya niya.</p>

<h2 id="kailan">1. Kailan ang Pastor Appreciation Month</h2>
<p>Ayon sa Focus on the Family Canada, karaniwang Oktubre ito, at sinimulan itong itaguyod ng Focus on the Family noong 1994. Puwede rin itong gawin sa ibang buwan na mas akma sa church ninyo, gaya ng anibersaryo ng pastor.[[fotf]]</p>
<p>Hindi bago ang ideya. Sinulat ni Pablo, “know them which labour among you, and are over you in the Lord… And to esteem them very highly in love for their work’s sake.”[[th512]] At sabi rin niya, “Let the elders that rule well be counted worthy of double honour, especially they who labour in the word and doctrine.”[[tim517]]</p>

<h2 id="gawin">2. Gumawa ng certificate dito mismo</h2>
<ol>
<li>I-type ang pangalan ng pastor. Puwedeng idagdag ang asawa niya sa parehong linya, gaya ng “Ptr. Antonio and Mrs. Grace Cruz.”</li>
<li>Pindutin ang Susunod. Ilagay ang pangalan ng church, ang petsa, at ang pipirma para sa church, gaya ng chairman ng council at church secretary.</li>
<li>Tingnan ang preview, tapos i-download ang PDF at ipa-frame.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_TL}</p>

<h2 id="wording">3. Wording na puwedeng kopyahin</h2>
{ex('English', ['Certificate of Appreciation', 'This certificate is lovingly presented to', '<i>[Pangalan ng pastor]</i>', 'in grateful appreciation of your faithful preaching of the Word, your prayers, and your loving care for our church family'])}
{ex('Tagalog', ['Sertipiko ng Pasasalamat', 'Ang sertipikong ito ay buong-pagmamahal na ipinagkakaloob kay', '<i>[Pangalan ng pastor]</i>', 'bilang pasasalamat sa inyong tapat na pangangaral ng Salita ng Diyos, sa inyong mga panalangin, at sa inyong pag-aalaga sa aming church family'])}
{ex('Para sa ilang taon ng paglilingkod', ['Certificate of Appreciation', 'With love and gratitude, this is presented to', '<i>[Pangalan ng pastor]</i>', 'for twelve years of faithful service as our pastor and shepherd'])}
{WORDING_TL}

<h2 id="sulat">4. Sample na sulat ng pasasalamat</h2>
{ex('Taglish', ['Dear Ptr. Antonio,', 'Salamat po sa tapat ninyong pangangaral ng Salita ng Diyos linggo-linggo, sa mga panalangin ninyo para sa bawat pamilya, at sa pagdalaw ninyo sa amin sa panahon ng sakit at lungkot. Nakikita po namin ang pagod at sakripisyo ninyo at ng pamilya ninyo.', 'Ipinapanalangin po namin kayo, at nagpapasalamat kami sa Diyos dahil kayo ang pastor namin.', 'Nagmamahal,', 'Ang inyong church family'])}
<p>Mas tumatatak kung may isa o dalawang tiyak na alaala, gaya ng isang sermon na tumulong sa inyo o ng pagbisita niya noong may sakit ang isang miyembro.</p>

<h2 id="ideas">5. Iba pang paraan ng pasasalamat</h2>
<ul>
<li><b>Ipanalangin siya</b> nang sama-sama sa service.</li>
<li><b>Mga sulat mula sa members,</b> pati mula sa mga bata ng Sunday School.</li>
<li><b>Isang araw ng pahinga</b> para sa pastor at pamilya niya, habang ibang tagapagsalita ang mangangaral.</li>
<li><b>Video ng mga pagbati</b> mula sa members.</li>
<li><b>Simpleng salu-salo</b> pagkatapos ng service.</li>
</ul>
<p>“Remember them which have the rule over you, who have spoken unto you the word of God.”[[heb137]]</p>
<p>Para sa pagbati sa Facebook o group chat, gamitin ang <a href="/pagbati/">Pagbati</a>. Para sa anibersaryo ng kasal ng pastor, tingnan ang <a href="/guides/anniversary-greetings-bible-verses/">anniversary greetings at Bible verses</a>.</p>
{rel([('/guides/certificate-of-appreciation-tagalog/', 'Sertipiko ng Pasasalamat', 'Tagalog na wording para sa naglingkod'), ('/guides/ordination-certificate-guide/', 'Ordination certificate', 'Para sa bagong ordained na pastor')])}
''',
 faq=[('Kailan ang Pastor Appreciation Month?', 'Karaniwang Oktubre, pero puwedeng gawin sa ibang buwan na akma sa church ninyo.'),
      ('Sino ang pipirma sa certificate para sa pastor?', 'Ang church ang nagpapasalamat, kaya karaniwang ang chairman ng church council o deacon board at ang church secretary ang pumipirma.'),
      ('Puwede bang isama ang asawa ng pastor?', 'Oo. I-type ang dalawang pangalan sa parehong linya, gaya ng “Ptr. Antonio and Mrs. Grace Cruz.”'),
      faq_free(True), faq_private(True)]),
en=dict(
 title='Pastor Appreciation Month: A Certificate and Thank-You Letter for Your Pastor | Guide',
 desc='How to thank your pastor during Pastor Appreciation Month: a certificate of appreciation, a sample thank-you letter, and a free Certificate Maker.',
 small='Guide · Pastor Appreciation',
 h1='Pastor Appreciation Month: a certificate and thank-you letter for your pastor',
 lead='For church councils, deacons and members who want to thank their pastor. Make the certificate right here, and copy the sample letter.',
 maker='Certificate Maker: Pastor Appreciation',
 srcnote='This guide is based on the Bible (King James Version) and an article by Focus on the Family Canada.',
 toc=[('when', 'When'), ('make', 'Make it now'), ('wording', 'Wording'), ('letter', 'Sample letter'), ('ideas', 'Other ways'), ('faq', 'FAQ'), ('sources', 'Sources')],
 body=f'''<p>The pastor is often the one thanking everyone, and is seldom thanked. A simple certificate and letter from the church is a great encouragement to them and their family.</p>

<h2 id="when">1. When Pastor Appreciation Month is</h2>
<p>According to Focus on the Family Canada, it is usually held in October, and Focus on the Family began promoting it in 1994. You can also hold it in another month that suits your church better, such as the pastor’s anniversary.[[fotf]]</p>
<p>The idea is not new. Paul wrote, “know them which labour among you, and are over you in the Lord… And to esteem them very highly in love for their work’s sake.”[[th512]] He also wrote, “Let the elders that rule well be counted worthy of double honour, especially they who labour in the word and doctrine.”[[tim517]]</p>

<h2 id="make">2. Make the certificate right here</h2>
<ol>
<li>Type the pastor’s name. You can add their spouse on the same line, such as “Ptr. Antonio and Mrs. Grace Cruz.”</li>
<li>Tap Next. Add the church name, the date, and who signs for the church, such as the council chairman and the church secretary.</li>
<li>Check the preview, then download the PDF and have it framed.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_EN}</p>

<h2 id="wording">3. Wording you can copy</h2>
{ex('English', ['Certificate of Appreciation', 'This certificate is lovingly presented to', '<i>[Pastor’s name]</i>', 'in grateful appreciation of your faithful preaching of the Word, your prayers, and your loving care for our church family'])}
{ex('For years of service', ['Certificate of Appreciation', 'With love and gratitude, this is presented to', '<i>[Pastor’s name]</i>', 'for twelve years of faithful service as our pastor and shepherd'])}
{ex('Tagalog', ['Sertipiko ng Pasasalamat', 'Ang sertipikong ito ay buong-pagmamahal na ipinagkakaloob kay', '<i>[Pastor’s name]</i>', 'bilang pasasalamat sa inyong tapat na pangangaral ng Salita ng Diyos, sa inyong mga panalangin, at sa inyong pag-aalaga sa aming church family'])}
{WORDING_EN}

<h2 id="letter">4. A sample thank-you letter</h2>
{ex('English', ['Dear Pastor Antonio,', 'Thank you for faithfully preaching God’s Word to us week after week, for your prayers for every family, and for visiting us in times of sickness and sorrow. We see the work and sacrifice of you and your family.', 'We are praying for you, and we thank God that you are our pastor.', 'With love,', 'Your church family'])}
<p>It means more with one or two specific memories, such as a sermon that helped you or their visit when a member was sick.</p>

<h2 id="ideas">5. Other ways to say thank you</h2>
<ul>
<li><b>Pray for them</b> together during the service.</li>
<li><b>Letters from members,</b> including the Sunday School children.</li>
<li><b>A day of rest</b> for the pastor and family, while a guest speaker preaches.</li>
<li><b>A video of greetings</b> from members.</li>
<li><b>A simple meal together</b> after the service.</li>
</ul>
<p>“Remember them which have the rule over you, who have spoken unto you the word of God.”[[heb137]]</p>
<p>For greetings on Facebook or in a group chat, use <a href="/pagbati/">Pagbati</a>. For the pastor’s wedding anniversary, see the <a href="/guides/en/anniversary-greetings-bible-verses/">anniversary greetings and Bible verses</a>.</p>
{rel([('/guides/en/certificate-of-appreciation-tagalog/', 'Sertipiko ng Pasasalamat', 'Tagalog wording for those who served'), ('/guides/en/ordination-certificate-guide/', 'Ordination certificate', 'For a newly ordained pastor')])}
''',
 faq=[('When is Pastor Appreciation Month?', 'Usually October, but you can hold it in another month that suits your church.'),
      ('Who signs a certificate for the pastor?', 'The church is the one giving thanks, so usually the chairman of the church council or deacon board and the church secretary sign.'),
      ('Can I include the pastor’s spouse?', 'Yes. Type both names on the same line, such as “Ptr. Antonio and Mrs. Grace Cruz.”'),
      faq_free(False), faq_private(False)]))

# ---------------------------------------------------------------- 8. Ordination certificate
SBC = ('<a href="https://www.baptistpress.com/resource-library/sbc-life-articles/churches-declare-their-stance-on-pastorship-through-ordination/" rel="noopener">“Churches declare their stance on pastorship through ordination”</a>, <i>SBC Life</i>, Baptist Press')
ORDINATION_GUIDE = dict(slug='ordination-certificate-guide', type='ordination-certificate', preset='ordination',
sources=[b('tim414', '1 Timothy 4:14'), b('act132', 'Acts 13:2–3'), b('tim31', '1 Timothy 3:1–7'), b('tim522', '1 Timothy 5:22'), ('sbc', SBC, SBC)],
tl=dict(
 title='Ordination Certificate ng Pastor: Ano ang Nakasulat at Sino ang Pipirma | Gabay',
 desc='Ano ang nakasulat sa ordination certificate ng pastor o deacon, sino ang karaniwang pumipirma, sample wording, at libreng Ordination Certificate Maker.',
 small='Gabay · Ordination',
 h1='Ordination certificate ng pastor: ano ang nakasulat at sino ang pipirma',
 lead='Para sa church na mag-oordena ng pastor o deacon. Alamin kung ano ang karaniwang laman ng certificate, at gawin ito dito mismo.',
 maker='Certificate Maker: Ordination',
 srcnote='Ang Biblia (King James Version) at isang artikulo ng Baptist Press ang pinagbasehan ng gabay na ito.',
 toc=[('gawin', 'Gumawa ngayon'), ('laman', 'Ano ang nakasulat'), ('pipirma', 'Sino ang pipirma'), ('wording', 'Wording'), ('crasm', 'Ordination at CRASM'), ('faq', 'FAQ'), ('sources', 'Sanggunian')],
 body=f'''<p>Ang ordination ay pagtatalaga ng church sa taong tinawag ng Diyos sa ministeryo. Ang certificate ang nakasulat na patunay na ibinibigay sa kanya sa ordination service, at madalas itong ifa-frame at itatago habambuhay.</p>

<h2 id="gawin">1. Gumawa ng certificate dito mismo</h2>
<ol>
<li>I-type ang buong pangalan ng inoordenahan.</li>
<li>Pindutin ang Susunod. Piliin ang wording at verse, ilagay ang pangalan ng church, ang petsa at lugar, at ang mga pipirma.</li>
<li>Tingnan ang preview, tapos i-download ang PDF at ipa-print sa makapal na papel.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_TL}</p>

<h2 id="laman">2. Ano ang karaniwang nakasulat</h2>
<ul>
<li><b>Pamagat:</b> “Certificate of Ordination.”</li>
<li><b>Buong pangalan</b> ng inoordenahan.</li>
<li><b>Ang pahayag</b> na siya ay sinuri, napatunayang karapat-dapat, at itinalaga sa Gospel Ministry (o bilang deacon) sa pamamagitan ng panalangin at pagpapatong ng mga kamay.</li>
<li><b>Pangalan ng church</b> na nag-ordena, at ng fellowship o denomination kung mayroon.</li>
<li><b>Petsa at lugar</b> ng ordination service.</li>
<li><b>Bible verse,</b> gaya ng 1 Timothy 4:14.</li>
<li><b>Mga pirma.</b></li>
</ul>
<p>Makikita sa Biblia ang pinagmulan ng mga linyang ito. Sa Antioquia, “when they had fasted and prayed, and laid their hands on them, they sent them away.”[[act132]] Pinaalalahanan si Timoteo, “Neglect not the gift that is in thee… with the laying on of the hands of the presbytery.”[[tim414]] Ang “examined and found qualified” ay galing sa mga katangiang nakalista sa 1 Timothy 3:1–7,[[tim31]] at sa babala, “Lay hands suddenly on no man.”[[tim522]]</p>

<h2 id="pipirma">3. Sino ang pipirma</h2>
<p>Depende ito sa church o fellowship ninyo. Sa maraming Baptist church, sinusuri muna ng isang council ang kandidato, at ang church mismo ang nagpapasya na siya ay ordenahan.[[sbc]] Kaya karaniwang pumipirma ang:</p>
<ul>
<li><b>Chairman ng ordaining council</b> (o presbytery)</li>
<li><b>Senior pastor</b> ng church na nag-oordena</li>
<li><b>Church clerk o secretary,</b> bilang patunay ng desisyon ng church</li>
<li><b>Head ng fellowship o denomination,</b> kung bahagi kayo ng isa at ito ang patakaran ninyo</li>
</ul>
<p>Hanggang apat na pipirma ang kasya sa maker.</p>

<h2 id="wording">4. Wording na puwedeng kopyahin</h2>
{ex('Para sa pastor', ['Certificate of Ordination', 'This is to certify that', '<i>[Pangalan]</i>', 'having been examined and found qualified, was set apart and ordained to the Gospel Ministry by prayer and the laying on of hands'])}
{ex('Para sa deacon', ['Certificate of Ordination', 'This is to certify that', '<i>[Pangalan]</i>', 'was ordained as Deacon of this church by prayer and the laying on of hands'])}
{ex('Tagalog', ['Sertipiko ng Ordinasyon', 'Ito ay nagpapatunay na si', '<i>[Pangalan]</i>', 'matapos suriin at mapatunayang karapat-dapat, ay itinalaga at inordenahan sa Ministeryo ng Ebanghelyo sa pamamagitan ng panalangin at pagpapatong ng mga kamay'])}
<p>Palitan ang wording ayon sa ordination statement ng church o fellowship ninyo.</p>
{WORDING_TL}

<h2 id="crasm">5. Ordination certificate at ang CRASM</h2>
<p>Ang certificate na ito ay para sa ordination service. Kung magpaparehistro ang pastor bilang solemnizing officer, may sariling listahan ng papeles ang PSA, kasama ang Certificate of Ordination and Appointment na nagsasaad din ng appointment niya at ng awtoridad niyang magkasal. Basahin ang <a href="/guides/crasm-solemnizing-officer/">gabay sa CRASM para sa solemnizing officer</a>, at gamitin ang <a href="/crasm/">CRASM Document Maker</a> para ihanda ang mga papeles.</p>
{rel([('/guides/church-wedding-requirements/', 'Church wedding requirements', 'Para sa pastor na magkakasal'), ('/certificate/church-wedding-certificate/', 'Church Wedding Certificate Maker', 'Keepsake para sa ikinasal'), ('/guides/pastor-appreciation-certificate/', 'Pastor Appreciation', 'Pasasalamat sa pastor')])}
''',
 faq=[('Ano ang nakasulat sa ordination certificate?', 'Ang pangalan ng inoordenahan, na siya ay sinuri at itinalaga sa ministeryo sa pamamagitan ng panalangin at pagpapatong ng mga kamay, ang church, ang petsa at lugar, isang Bible verse at ang mga pirma.'),
      ('Ito ba ang hinihingi ng PSA para sa CRASM?', 'Hindi ito ang buong hinihingi. May sariling mga papeles ang PSA para sa solemnizing officer. Tingnan ang gabay sa CRASM sa site na ito.'),
      ('Puwede ba ito sa ordination ng deacon?', 'Oo. Piliin ang linya para sa deacon sa listahan ng wording.'),
      faq_free(True), faq_private(True)]),
en=dict(
 title='Pastor Ordination Certificate: What It Says and Who Signs | Guide',
 desc='What goes on an ordination certificate for a pastor or deacon, who usually signs it, sample wording, and a free Ordination Certificate Maker.',
 small='Guide · Ordination',
 h1='Pastor ordination certificate: what it says and who signs',
 lead='For churches about to ordain a pastor or deacon. See what the certificate usually includes, and make it right here.',
 maker='Certificate Maker: Ordination',
 srcnote='This guide is based on the Bible (King James Version) and an article from Baptist Press.',
 toc=[('make', 'Make it now'), ('include', 'What it says'), ('signers', 'Who signs'), ('wording', 'Wording'), ('crasm', 'Ordination and CRASM'), ('faq', 'FAQ'), ('sources', 'Sources')],
 body=f'''<p>Ordination is the church setting apart someone God has called to the ministry. The certificate is the written record given to them at the ordination service, and it is often framed and kept for life.</p>

<h2 id="make">1. Make the certificate right here</h2>
<ol>
<li>Type the full name of the person being ordained.</li>
<li>Tap Next. Pick the wording and verse, then add the church name, the date and place, and the signers.</li>
<li>Check the preview, then download the PDF and print it on thick paper.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_EN}</p>

<h2 id="include">2. What it usually says</h2>
<ul>
<li><b>Title:</b> “Certificate of Ordination.”</li>
<li><b>The full name</b> of the person ordained.</li>
<li><b>The statement</b> that they were examined, found qualified, and set apart to the Gospel Ministry (or as a deacon) by prayer and the laying on of hands.</li>
<li><b>The ordaining church,</b> and the fellowship or denomination if any.</li>
<li><b>The date and place</b> of the ordination service.</li>
<li><b>A Bible verse,</b> such as 1 Timothy 4:14.</li>
<li><b>The signatures.</b></li>
</ul>
<p>These lines come from the Bible. At Antioch, “when they had fasted and prayed, and laid their hands on them, they sent them away.”[[act132]] Timothy was reminded, “Neglect not the gift that is in thee… with the laying on of the hands of the presbytery.”[[tim414]] “Examined and found qualified” comes from the qualities listed in 1 Timothy 3:1–7,[[tim31]] and from the warning, “Lay hands suddenly on no man.”[[tim522]]</p>

<h2 id="signers">3. Who signs</h2>
<p>It depends on your church or fellowship. In many Baptist churches, a council examines the candidate first, and the church itself decides to ordain them.[[sbc]] So the usual signers are:</p>
<ul>
<li><b>The chairman of the ordaining council</b> (or presbytery)</li>
<li><b>The senior pastor</b> of the ordaining church</li>
<li><b>The church clerk or secretary,</b> as a record of the church’s decision</li>
<li><b>The head of the fellowship or denomination,</b> if you belong to one and that is your practice</li>
</ul>
<p>The maker fits up to four signers.</p>

<h2 id="wording">4. Wording you can copy</h2>
{ex('For a pastor', ['Certificate of Ordination', 'This is to certify that', '<i>[Name]</i>', 'having been examined and found qualified, was set apart and ordained to the Gospel Ministry by prayer and the laying on of hands'])}
{ex('For a deacon', ['Certificate of Ordination', 'This is to certify that', '<i>[Name]</i>', 'was ordained as Deacon of this church by prayer and the laying on of hands'])}
{ex('Tagalog', ['Sertipiko ng Ordinasyon', 'Ito ay nagpapatunay na si', '<i>[Name]</i>', 'matapos suriin at mapatunayang karapat-dapat, ay itinalaga at inordenahan sa Ministeryo ng Ebanghelyo sa pamamagitan ng panalangin at pagpapatong ng mga kamay'])}
<p>Change the wording to match your church’s or fellowship’s ordination statement.</p>
{WORDING_EN}

<h2 id="crasm">5. The ordination certificate and CRASM</h2>
<p>This certificate is for the ordination service. If the pastor will register as a solemnizing officer, the PSA has its own list of papers, including a Certificate of Ordination and Appointment that also states their appointment and their authority to officiate weddings. Read the <a href="/guides/en/crasm-solemnizing-officer/">CRASM guide for solemnizing officers</a>, and use the <a href="/crasm/">CRASM Document Maker</a> to prepare the papers.</p>
{rel([('/guides/en/church-wedding-requirements/', 'Church wedding requirements', 'For the pastor who will officiate'), ('/certificate/church-wedding-certificate/', 'Church Wedding Certificate Maker', 'A keepsake for the couple'), ('/guides/en/pastor-appreciation-certificate/', 'Pastor Appreciation', 'Thanking your pastor')])}
''',
 faq=[('What goes on an ordination certificate?', 'The name of the person ordained, that they were examined and set apart to the ministry by prayer and the laying on of hands, the church, the date and place, a Bible verse and the signatures.'),
      ('Is this what the PSA asks for CRASM?', 'Not by itself. The PSA has its own list of papers for solemnizing officers. See the CRASM guide on this site.'),
      ('Can I use it for a deacon’s ordination?', 'Yes. Pick the deacon line in the wording list.'),
      faq_free(False), faq_private(False)]))

CHURCH = [APPRECIATION_TL, PARTICIPATION_TL, RECOGNITION_TL, VBS, SUNDAY, BIBLE_STUDY, PASTOR_GUIDE, ORDINATION_GUIDE]
