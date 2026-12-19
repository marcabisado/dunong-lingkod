"""Certificate Maker guides for the Participation and Completion maker pages: participation certificates for
contests, sports fests, school events and webinars, and completion certificates for courses, tutorials and programs.
Imported by tools/cert_guides.py, which writes the pages. The one fact that is not from the Bible comes from TESDA."""

from cert_guides_more import KJV, FOOT, NOTE_TL, NOTE_EN, SRCNOTE, WORDING_TL, WORDING_EN, ex, rel, faq_free, faq_private

BIBLE = dict(tl='Ang Biblia (King James Version) ang pinagbasehan ng mga verse sa gabay na ito.',
             en='The verses in this guide are from the Bible (King James Version).')


def b(key, ref):
    """A Bible source line, the same in both languages."""
    return (key, ref + KJV, ref + KJV)


# ---------------------------------------------------------------- 1. participation: contests, sports fests, school events
PARTICIPATION_EVENTS = dict(slug='certificate-of-participation-sample', type='certificate-of-participation', preset='participation-events',
sources=[b('cor924', '1 Corinthians 9:24'), b('ecc910', 'Ecclesiastes 9:10')],
tl=dict(
 title='Certificate of Participation: Sample Wording para sa Contest, Sports Fest, Webinar at School Event | Gabay',
 desc='Sample wording ng Certificate of Participation para sa quiz bee, sports fest, intramurals, webinar at school o barangay event, kung kailan participation at kailan award, at libreng maker na may sariling certificate ang bawat participant.',
 small='Gabay · Contest at event',
 h1='Certificate of participation: sample wording para sa contest, sports fest, webinar at school event',
 lead='Para sa teachers, event committee, SK at organizers. I-type ang bawat participant at ang contest na sinalihan niya, at gawin ang certificates dito mismo.',
 maker='Certificate Maker: Certificate of Participation',
 srcnote=BIBLE['tl'], foot=FOOT['tl'],
 toc=[('gawin', 'Gumawa ngayon'), ('award', 'Participation o award?'), ('wording', 'Sample wording'), ('online', 'Webinar at online event'), ('tips', 'Mabilis na tips'), ('faq', 'FAQ'), ('sources', 'Sanggunian')],
 body=f'''<p>Sa foundation day, intramurals o quiz bee, iilan lang ang nananalo, pero lahat ay nag-practice, pumunta at nagbigay ng best nila. Ang Certificate of Participation ang paraan para makauwi ang bawat isa na may patunay na sumali sila. Nandito ang wording na puwedeng kopyahin at ang maker na kayang gumawa ng certificate para sa buong school nang sabay.</p>

<h2 id="gawin">1. Gumawa ng certificate dito mismo</h2>
<ol>
<li>I-type ang pangalan ng participant, at sa katabing box ang contest o aktibidad na sinalihan niya. Isang row bawat participant.</li>
<li>Pindutin ang Susunod. Ilagay ang event, gaya ng “Foundation Day 2027,” ang pangalan ng school o organisasyon, ang petsa at ang pipirma.</li>
<li>Tingnan ang preview, tapos i-download lahat bilang isang PDF.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_TL}</p>

<h2 id="award">2. Participation o award?</h2>
<ul>
<li><b>Certificate of Participation:</b> para sa lahat ng sumali, nanalo man o hindi. Patunay ito na sumali sila, hindi na nanalo sila.</li>
<li><b>Certificate of Award o Recognition:</b> para sa mga nanalo, gaya ng “1st Place” o “Champion.” Gamitin ang <a href="/certificate/certificate-of-recognition/">Certificate of Recognition maker</a> para dito.</li>
<li><b>Certificate of Attendance:</b> para sa dumalo lang, gaya ng nanood ng program o nakinig sa talk.</li>
</ul>
<p>Puwedeng bigyan ng parehong participation at award ang nanalo, pero huwag isulat ang “winner” o “champion” sa participation certificate. Mas malinaw kung hiwalay ang dalawa.</p>
<p>Sabi ng 1 Corinthians 9:24, “they which run in a race run all, but one receiveth the prize.”[[cor924]] Isa lang ang nakakakuha ng premyo, pero lahat ay tumakbo. Iyon ang kinikilala ng participation certificate.</p>

<h2 id="wording">3. Sample wording na puwedeng kopyahin</h2>
{ex('Para sa contest', ['Certificate of Participation', 'This certificate is presented to', '<i>[Pangalan]</i>', 'for participating in the Quiz Bee during the', '<b>Science and Math Month 2027</b>'])}
{ex('Para sa sports fest', ['Certificate of Participation', 'This certificate is awarded to', '<i>[Pangalan]</i>', 'for joining the 100-Meter Dash and showing excellent sportsmanship during the', '<b>Intramurals 2027</b>'])}
{ex('Tagalog', ['Sertipiko ng Pakikilahok', 'Ang sertipikong ito ay iginagawad kay', '<i>[Pangalan]</i>', 'bilang pagkilala sa kanyang pakikilahok sa Sabayang Pagbigkas sa', '<b>Buwan ng Wika 2027</b>'])}
{ex('Para sa barangay event', ['Certificate of Participation', 'This is to certify that', '<i>[Pangalan]</i>', 'has actively participated in the Basketball Tournament held during the', '<b>Barangay Sports Fest 2027</b>'])}
<p>Nasa sariling linya ang pangalan ng event, kaya puwedeng palakihin o kulayan sa buong Certificate Maker. Ang contest ng bawat tao ay nasa katabing box ng pangalan niya, kaya iba-iba ito sa bawat certificate.</p>
{WORDING_TL}

<h2 id="online">4. Para sa webinar o online event</h2>
<p>Sa webinar, kadalasang e-certificate ang hinihintay ng participants. Kopyahin ang listahan ng pangalan mula sa registration o attendance sheet, i-paste sa maker, at i-download lahat bilang isang PDF para sa records ninyo.</p>
<p>Para sa isang tao lang, pumunta sa huling step, pindutin ang ‹ o › hanggang lumabas ang pangalan niya, at pindutin ang “I-download ang isang ito (PDF).” Ang file na iyon ang ise-send ninyo sa email o chat niya. Kung picture ang kailangan, may “Ito lang (larawan, PNG)” sa buong Certificate Maker.</p>
<p>Isulat lang ang pangalan ng dumalo talaga. Kung may attendance check kayo, gamitin ito bago gumawa ng certificates.</p>

<h2 id="tips">5. Mabilis na tips bago mag-print</h2>
<ul>
<li>Ipa-check sa adviser o coach ang spelling ng bawat pangalan bago mag-print.</li>
<li>Para makatipid sa papel, piliin ang “Kalahating short bond” sa huling step, tapos ang “Dalawa sa isang short bond, tapos gupitin sa gitna.”</li>
<li>Pirmahan na bago ang awarding para maibigay agad.</li>
<li>Itago ang PDF. Sa susunod na taon, buksan ito sa Certificate Maker para pareho ang design at palitan na lang ang names.</li>
</ul>
<p>Sabi ng Ecclesiastes 9:10, “Whatsoever thy hand findeth to do, do it with thy might.”[[ecc910]] Magandang paalala ito sa bawat participant, nanalo man o hindi.</p>
<p>Para sa seminar, outreach at church program na Tagalog ang wording, basahin ang <a href="/guides/certificate-of-participation-tagalog/">gabay sa Sertipiko ng Pakikilahok</a>.</p>
{rel([('/guides/certificate-of-participation-tagalog/', 'Sertipiko ng Pakikilahok', 'Tagalog na wording para sa seminar at outreach'), ('/guides/certificate-of-recognition-tagalog/', 'Certificate of recognition', 'Para sa mga nanalo at may honors')])}
''',
 faq=[('Ano ang isusulat sa Certificate of Participation?', 'Ang pangalan ng participant, ang contest o aktibidad na sinalihan niya, ang pangalan ng event, ang petsa, ang pangalan ng school o organisasyon, at ang pirma ng event chairperson o principal.'),
      ('Puwede bang iba-iba ang contest sa bawat certificate?', 'Oo. I-type ang contest sa katabing box ng bawat pangalan. Sa buong Certificate Maker, i-type ito bilang “Pangalan | Contest,” halimbawa “Ana Reyes | Quiz Bee.”'),
      ('Dapat bang bigyan ng participation certificate ang mga nanalo?', 'Kayo ang bahala. Maraming school ang nagbibigay sa lahat ng sumali, at may hiwalay na award certificate ang mga nanalo.'),
      faq_free(True), faq_private(True)]),
en=dict(
 title='Certificate of Participation: Sample Wording for Contests, Sports Fests, Webinars and School Events | Guide',
 desc='Sample Certificate of Participation wording for quiz bees, sports fests, intramurals, webinars and school or barangay events, when to give participation or an award, and a free maker with one certificate per participant.',
 small='Guide · Contests and events',
 h1='Certificate of participation: sample wording for contests, sports fests, webinars and school events',
 lead='For teachers, event committees, youth councils and organizers. Type each participant and the contest they joined, and make the certificates right here.',
 maker='Certificate Maker: Certificate of Participation',
 srcnote=BIBLE['en'], foot=FOOT['en'],
 toc=[('make', 'Make it now'), ('award', 'Participation or award?'), ('wording', 'Sample wording'), ('online', 'Webinars and online events'), ('tips', 'Quick tips'), ('faq', 'FAQ'), ('sources', 'Sources')],
 body=f'''<p>At a foundation day, intramurals or quiz bee, only a few win, but everyone practiced, showed up and gave their best. A Certificate of Participation lets each of them go home with proof that they took part. Here is wording you can copy and a maker that can make certificates for a whole school at once.</p>

<h2 id="make">1. Make the certificates right here</h2>
<ol>
<li>Type each participant’s name, and in the box beside it the contest or activity they joined. One row per participant.</li>
<li>Tap Next. Add the event, such as “Foundation Day 2027,” the name of your school or organization, the date and who will sign.</li>
<li>Check the preview, then download them all as one PDF.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_EN}</p>

<h2 id="award">2. Participation or award?</h2>
<ul>
<li><b>Certificate of Participation:</b> for everyone who joined, whether they won or not. It shows they took part, not that they won.</li>
<li><b>Certificate of Award or Recognition:</b> for the winners, such as “1st Place” or “Champion.” Use the <a href="/certificate/certificate-of-recognition/">Certificate of Recognition maker</a> for these.</li>
<li><b>Certificate of Attendance:</b> for those who only attended, such as the audience of a program or talk.</li>
</ul>
<p>Winners can get both a participation and an award certificate, but don’t write “winner” or “champion” on the participation certificate. It is clearer to keep the two apart.</p>
<p>1 Corinthians 9:24 says, “they which run in a race run all, but one receiveth the prize.”[[cor924]] Only one gets the prize, but everyone ran. That is what a participation certificate honors.</p>

<h2 id="wording">3. Sample wording you can copy</h2>
{ex('For a contest', ['Certificate of Participation', 'This certificate is presented to', '<i>[Name]</i>', 'for participating in the Quiz Bee during the', '<b>Science and Math Month 2027</b>'])}
{ex('For a sports fest', ['Certificate of Participation', 'This certificate is awarded to', '<i>[Name]</i>', 'for joining the 100-Meter Dash and showing excellent sportsmanship during the', '<b>Intramurals 2027</b>'])}
{ex('Tagalog', ['Sertipiko ng Pakikilahok', 'Ang sertipikong ito ay iginagawad kay', '<i>[Name]</i>', 'bilang pagkilala sa kanyang pakikilahok sa Sabayang Pagbigkas sa', '<b>Buwan ng Wika 2027</b>', '<i>Meaning: “in recognition of taking part in the choral recitation during Buwan ng Wika 2027.”</i>'])}
{ex('For a barangay event', ['Certificate of Participation', 'This is to certify that', '<i>[Name]</i>', 'has actively participated in the Basketball Tournament held during the', '<b>Barangay Sports Fest 2027</b>'])}
<p>The event name has its own line, so you can make it bigger or change its color in the full Certificate Maker. Each person’s contest goes in the box beside their name, so it can be different on every certificate.</p>
{WORDING_EN}

<h2 id="online">4. For a webinar or online event</h2>
<p>After a webinar, participants usually wait for an e-certificate. Copy the list of names from your registration or attendance sheet, paste it into the maker, and download them all as one PDF for your records.</p>
<p>For one person only, go to the last step, tap ‹ or › until their name shows, and tap “Download this one (PDF).” That is the file you send to their email or chat. If you need a picture instead, the full Certificate Maker has “This one (picture, PNG).”</p>
<p>Only list people who actually attended. If you took attendance, check it before you make the certificates.</p>

<h2 id="tips">5. Quick tips before printing</h2>
<ul>
<li>Have the adviser or coach check the spelling of every name before printing.</li>
<li>To save paper, choose “Half short bond” in the last step, then “Print 2 on one short bond sheet, then cut in half.”</li>
<li>Get the signatures before the awarding so you can hand them out right away.</li>
<li>Keep the PDF. Next year, open it in the Certificate Maker to get the same design and just change the names.</li>
</ul>
<p>Ecclesiastes 9:10 says, “Whatsoever thy hand findeth to do, do it with thy might.”[[ecc910]] It is a good word for every participant, whether they won or not.</p>
<p>For seminars, outreach and church programs with Tagalog wording, read the <a href="/guides/en/certificate-of-participation-tagalog/">Sertipiko ng Pakikilahok guide</a>.</p>
{rel([('/guides/en/certificate-of-participation-tagalog/', 'Sertipiko ng Pakikilahok', 'Tagalog wording for seminars and outreach'), ('/guides/en/certificate-of-recognition-tagalog/', 'Certificate of recognition', 'For winners and honor students')])}
''',
 faq=[('What do you write on a Certificate of Participation?', 'The participant’s name, the contest or activity they joined, the event name, the date, the name of your school or organization, and the signature of the event chairperson or principal.'),
      ('Can each certificate name a different contest?', 'Yes. Type the contest in the box beside each name. In the full Certificate Maker, type it as “Name | Contest,” for example “Ana Reyes | Quiz Bee.”'),
      ('Should winners also get a participation certificate?', 'That is up to you. Many schools give one to everyone who joined, and a separate award certificate to the winners.'),
      faq_free(False), faq_private(False)]))

# ---------------------------------------------------------------- 2. completion: courses, tutorials, programs
TESDA_PTQCS = ('<a href="https://tesda.gov.ph/About/TESDA/127" rel="noopener">“What is the PTQCS?”</a>, Technical Education and Skills Development Authority (TESDA)')
COMPLETION_SAMPLE = dict(slug='certificate-of-completion-sample', type='certificate-of-completion', preset='completion-program',
sources=[('tesda', TESDA_PTQCS, TESDA_PTQCS), b('pr111', 'Proverbs 11:1'), b('ecc78', 'Ecclesiastes 7:8')],
tl=dict(
 title='Certificate of Completion: Ano ang Isusulat, Sample Wording at Libreng Maker | Gabay',
 desc='Ano ang isusulat sa Certificate of Completion para sa course, training, tutorial o reading program: bilang ng oras, petsa, pipirma at certificate number. May sample wording sa English at Tagalog at libreng maker.',
 small='Gabay · Course at training',
 h1='Certificate of completion: ano ang isusulat, sample wording at libreng maker',
 lead='Para sa teachers, tutors, NGO, LGU at church na may course o programa. I-paste ang listahan ng nakatapos at may sariling certificate ang bawat isa.',
 maker='Certificate Maker: Certificate of Completion',
 srcnote=SRCNOTE['tl'], foot=FOOT['tl'],
 toc=[('gawin', 'Gumawa ngayon'), ('laman', 'Ano ang isusulat'), ('wording', 'Sample wording'), ('sino', 'Sino ang bibigyan'), ('numero', 'Certificate number'), ('tesda', 'Hindi ito TESDA NC'), ('faq', 'FAQ'), ('sources', 'Sanggunian')],
 body=f'''<p>Computer class man sa barangay, summer reading program, tutorial, baking training o financial literacy seminar, ang Certificate of Completion ang patunay na tinapos ng tao ang buong programa. Madalas itong itinatabi, inilalagay sa portfolio o ipinapakita sa trabaho, kaya dapat malinaw at tama ang nakasulat.</p>

<h2 id="gawin">1. Gumawa ng certificate dito mismo</h2>
<ol>
<li>I-paste ang pangalan ng lahat ng nakatapos, isa bawat linya.</li>
<li>Pindutin ang Susunod. Ilagay ang pangalan ng course o programa, ang pangalan ng school o organisasyon, ang petsa at ang pipirma.</li>
<li>Tingnan ang preview, tapos i-download lahat bilang isang PDF.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_TL}</p>

<h2 id="laman">2. Ano ang dapat nakasulat</h2>
<ul>
<li><b>Pamagat:</b> “Certificate of Completion” o “Sertipiko ng Pagtatapos.”</li>
<li><b>Buong pangalan</b> ng nakatapos, ayon sa registration.</li>
<li><b>Pangalan ng course o programa,</b> at ang bilang ng oras o session kung binibilang ninyo, gaya ng “24-hour” o “ten (10) sessions.”</li>
<li><b>Petsa at lugar.</b> Kung ilang linggo ang programa, puwedeng isulat ang petsa ng huling session.</li>
<li><b>Pangalan at logo</b> ng school, NGO, LGU o church na nagpatakbo ng programa.</li>
<li><b>Pipirma:</b> ang facilitator, teacher o trainer, at ang program director, principal o pastor.</li>
<li><b>Certificate number,</b> kung gusto ninyong may record ng bawat certificate (tingnan ang ika-5 bahagi).</li>
</ul>

<h2 id="wording">3. Sample wording na puwedeng kopyahin</h2>
{ex('May bilang ng oras', ['Certificate of Completion', 'This is to certify that', '<i>[Pangalan]</i>', 'has successfully completed the 24-hour', '<b>Basic Computer Literacy Course</b>'])}
{ex('Para sa reading program', ['Certificate of Completion', 'This is to certify that', '<i>[Pangalan]</i>', 'has completed ten (10) sessions of the', '<b>Summer Reading Program 2027</b>'])}
{ex('Tagalog', ['Sertipiko ng Pagtatapos', 'Ito ay nagpapatunay na si', '<i>[Pangalan]</i>', 'ay matagumpay na nakatapos ng', '<b>Basic Baking and Pastry Training</b>'])}
{ex('May requirements', ['Certificate of Completion', 'This is to certify that', '<i>[Pangalan]</i>', 'has satisfactorily completed all the requirements of the', '<b>Financial Literacy Seminar Series</b>'])}
<p>Nasa sariling linya ang pangalan ng course, kaya puwedeng palakihin o kulayan sa buong Certificate Maker.</p>
{WORDING_TL}

<h2 id="sino">4. Sino ang bibigyan ng completion certificate</h2>
<p>Ibigay lang ito sa mga nakatapos talaga ng programa ayon sa requirement ninyo, gaya ng bilang ng session na dapat nadaluhan o ang final output. Para sa hindi nakaabot pero sumali, mas tapat ang Certificate of Participation o Attendance.</p>
<p>Sabi ng Proverbs 11:1, “A false balance is abomination to the LORD: but a just weight is his delight.”[[pr111]] Ang certificate ay patunay, kaya dapat tugma ito sa totoong nangyari. Mas pinahahalagahan din ito ng mga nakatapos kapag alam nilang pinaghirapan ito.</p>
<p>Sabi naman ng Ecclesiastes 7:8, “Better is the end of a thing than the beginning thereof.”[[ecc78]] Magandang ilagay ang verse na ito sa graduation program o sa mensahe ninyo sa awarding.</p>

<h2 id="numero">5. Lagyan ng certificate number</h2>
<p>Sa huling step, i-check ang “Lagyan ng numero ang bawat certificate” para may sariling numero ang bawat isa. Pagkatapos, pindutin ang “I-download ang listahan (Excel),” isang listahan na may numero, pangalan, petsa at pipirma ng bawat certificate.</p>
<p>Kapag may nagtanong kung totoo ang isang certificate, hanapin lang ang numero sa listahang iyon. Sa susunod na batch, gamitin ang “Ituloy mula sa register file” para tuloy-tuloy ang numbering.</p>

<h2 id="tesda">6. Hindi ito kapalit ng TESDA National Certificate</h2>
<p>Patunay ang certificate ninyo na natapos ng tao ang sarili ninyong programa. Iba ang TESDA National Certificate (NC): ayon sa TESDA, ibinibigay ito kapag napatunayan ng tao sa assessment na kaya niya ang lahat ng units of competency ng isang qualification.[[tesda]] Kaya huwag isulat ang “National Certificate” o “NC II” sa certificate ninyo. Para sa training ng staff ng kumpanya, basahin ang <a href="/guides/company-training-certificate/">gabay sa certificate of training</a>.</p>
{rel([('/guides/company-training-certificate/', 'Certificate of training', 'Para sa in-house training ng kumpanya'), ('/guides/bible-study-certificate-of-completion/', 'Certificate para sa Bible study', 'Completion certificate para sa discipleship class')])}
''',
 faq=[('Ano ang Tagalog ng “Certificate of Completion”?', '“Sertipiko ng Pagtatapos.” Puwede ring “Katibayan ng Pagtatapos.”'),
      ('Kailangan bang isulat ang bilang ng oras?', 'Hindi palagi. Pero kung binibilang ng programa ninyo ang oras o session, makakatulong ito sa magpapakita ng certificate sa school o trabaho.'),
      ('Puwede bang lagyan ng sariling numero ang bawat certificate?', 'Oo. Sa huling step, i-check ang “Lagyan ng numero ang bawat certificate,” at i-download ang listahan para sa records ninyo.'),
      ('Ano ang pagkakaiba ng completion at participation?', 'Ang completion ay para sa nakatapos ng buong course o programa. Ang participation ay para sa sumali sa isang event o aktibidad.'),
      faq_free(True), faq_private(True)]),
en=dict(
 title='Certificate of Completion: What to Include, Sample Wording and a Free Maker | Guide',
 desc='What to put on a Certificate of Completion for a course, training, tutorial or reading program: hours, dates, signers and certificate numbers. Sample wording in English and Tagalog, and a free maker.',
 small='Guide · Courses and training',
 h1='Certificate of completion: what to include, sample wording and a free maker',
 lead='For teachers, tutors, NGOs, LGUs and churches that run a course or program. Paste the list of those who finished and each one gets a certificate.',
 maker='Certificate Maker: Certificate of Completion',
 srcnote=SRCNOTE['en'], foot=FOOT['en'],
 toc=[('make', 'Make it now'), ('include', 'What to include'), ('wording', 'Sample wording'), ('who', 'Who gets one'), ('number', 'Certificate numbers'), ('tesda', 'Not a TESDA NC'), ('faq', 'FAQ'), ('sources', 'Sources')],
 body=f'''<p>Whether it is a barangay computer class, a summer reading program, a tutorial, a baking training or a financial literacy seminar, a Certificate of Completion shows that a person finished the whole program. People keep it, add it to a portfolio or show it at work, so what it says should be clear and correct.</p>

<h2 id="make">1. Make the certificates right here</h2>
<ol>
<li>Paste the names of everyone who finished, one per line.</li>
<li>Tap Next. Add the course or program name, the name of your school or organization, the date and who will sign.</li>
<li>Check the preview, then download them all as one PDF.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_EN}</p>

<h2 id="include">2. What to include</h2>
<ul>
<li><b>Title:</b> “Certificate of Completion” or, in Tagalog, “Sertipiko ng Pagtatapos.”</li>
<li><b>Full name</b> of the person, as in your registration.</li>
<li><b>Course or program name,</b> and the number of hours or sessions if you count them, such as “24-hour” or “ten (10) sessions.”</li>
<li><b>Date and place.</b> For a program that ran for weeks, you can use the date of the last session.</li>
<li><b>Name and logo</b> of the school, NGO, LGU or church that ran the program.</li>
<li><b>Signers:</b> the facilitator, teacher or trainer, and the program director, principal or pastor.</li>
<li><b>Certificate number,</b> if you want a record of every certificate (see section 5).</li>
</ul>

<h2 id="wording">3. Sample wording you can copy</h2>
{ex('With hours', ['Certificate of Completion', 'This is to certify that', '<i>[Name]</i>', 'has successfully completed the 24-hour', '<b>Basic Computer Literacy Course</b>'])}
{ex('For a reading program', ['Certificate of Completion', 'This is to certify that', '<i>[Name]</i>', 'has completed ten (10) sessions of the', '<b>Summer Reading Program 2027</b>'])}
{ex('Tagalog', ['Sertipiko ng Pagtatapos', 'Ito ay nagpapatunay na si', '<i>[Name]</i>', 'ay matagumpay na nakatapos ng', '<b>Basic Baking and Pastry Training</b>', '<i>Meaning: “This certifies that [Name] has successfully completed the Basic Baking and Pastry Training.”</i>'])}
{ex('With requirements', ['Certificate of Completion', 'This is to certify that', '<i>[Name]</i>', 'has satisfactorily completed all the requirements of the', '<b>Financial Literacy Seminar Series</b>'])}
<p>The course name has its own line, so you can make it bigger or change its color in the full Certificate Maker.</p>
{WORDING_EN}

<h2 id="who">4. Who should get a completion certificate</h2>
<p>Give it only to those who really finished the program by your own requirement, such as the number of sessions attended or a final output. For those who joined but did not finish, a Certificate of Participation or Attendance is the honest choice.</p>
<p>Proverbs 11:1 says, “A false balance is abomination to the LORD: but a just weight is his delight.”[[pr111]] A certificate is a record, so it should match what happened. Those who finished also value it more when they know it was earned.</p>
<p>Ecclesiastes 7:8 says, “Better is the end of a thing than the beginning thereof.”[[ecc78]] It is a good verse for the closing program or your message at the awarding.</p>

<h2 id="number">5. Add certificate numbers</h2>
<p>In the last step, tick “Put a certificate number on each certificate” so every certificate gets its own number. Then tap “Download register (Excel),” a list with the number, name, date and signers of every certificate.</p>
<p>If someone asks whether a certificate is real, look up its number in the register. For the next batch, use “Continue from a register file” so the numbers carry on.</p>

<h2 id="tesda">6. It is not a TESDA National Certificate</h2>
<p>Your certificate shows that a person finished your own program. A TESDA National Certificate (NC) is different: TESDA says it is issued when a person shows, through assessment, competence in all the units of competency of a qualification.[[tesda]] So don’t write “National Certificate” or “NC II” on your certificate. For staff training at a company, read the <a href="/guides/en/company-training-certificate/">certificate of training guide</a>.</p>
{rel([('/guides/en/company-training-certificate/', 'Certificate of training', 'For a company’s in-house training'), ('/guides/en/bible-study-certificate-of-completion/', 'Certificate for a Bible study', 'A completion certificate for discipleship classes')])}
''',
 faq=[('What is “Certificate of Completion” in Tagalog?', '“Sertipiko ng Pagtatapos.” You can also use “Katibayan ng Pagtatapos.”'),
      ('Do I have to write the number of hours?', 'Not always. But if your program counts hours or sessions, it helps whoever shows the certificate to a school or employer.'),
      ('Can each certificate have its own number?', 'Yes. In the last step, tick “Put a certificate number on each certificate,” and download the register for your records.'),
      ('What is the difference between completion and participation?', 'Completion is for those who finished a whole course or program. Participation is for those who took part in an event or activity.'),
      faq_free(False), faq_private(False)]))

TYPES_GUIDES = [PARTICIPATION_EVENTS, COMPLETION_SAMPLE]
