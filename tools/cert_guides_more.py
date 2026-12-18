"""Certificate Maker guides for resource speakers, offices, schools and nonprofits.
Imported by tools/cert_guides.py, which writes the pages. Facts come from official pages (laws, DepEd, CSC, TESDA);
where a guide gives a reason to thank people, it quotes the Bible (KJV)."""

KJV = ' <span>(King James Version)</span>'
FOOT = dict(tl='Gabay mula sa Dunong Agapay, libreng tools para sa church, school at iba pang organization.',
            en='A guide from Dunong Agapay, free tools for churches, schools and other organizations.')
NOTE_TL = ('Para palitan ang font, kulay, border o papel, pindutin ang “Buksan ang buong Certificate Maker” sa ilalim ng maker. '
           'Libre ito, walang sign-up at walang watermark, at nasa device ninyo lang ang names.')
NOTE_EN = ('To change the font, colors, border or paper, tap “Open the full Certificate Maker” below the maker. '
           'It is free, with no sign-up and no watermark, and the names stay on your device.')
SRCNOTE = dict(tl='Official na pages ng gobyerno at ang Biblia (King James Version) ang pinagbasehan ng gabay na ito.',
               en='This guide is based on official government pages and the Bible (King James Version).')


def ex(label, lines):
    return f'<div class="ex"><span class="lb">{label}</span>' + ''.join(f'<p>{l}</p>' for l in lines) + '</div>'


def rel(items):
    return '<ul class="rel">' + ''.join(f'<li><a href="{h}">{t}<span>{s}</span></a></li>' for h, t, s in items) + '</ul>'


def faq_free(tl):
    return (('Libre ba ang Certificate Maker?', 'Oo. Walang sign-up, walang bayad at walang watermark. Gumagana ito sa phone at laptop.') if tl
            else ('Is the Certificate Maker free?', 'Yes. There is no sign-up, no fee and no watermark. It works on phones and laptops.'))


def faq_private(tl):
    return (('Naa-upload ba ang names?', 'Hindi. Sa browser ninyo ginagawa ang certificates, at sa device ninyo lang naka-save ang names.') if tl
            else ('Are the names uploaded anywhere?', 'No. The certificates are made in your browser, and the names are saved only on your device.'))


WORDING_TL = ('<p>Para sa iba pang wording, tingnan ang <a href="/guides/certificate-wording/">certificate wording examples</a>.</p>')
WORDING_EN = ('<p>For more wording, see the <a href="/guides/en/certificate-wording/">certificate wording examples</a>.</p>')

# ---------------------------------------------------------------- resource speaker
SPEAKER = dict(slug='resource-speaker-certificate', type='seminar-certificate', preset='resource-speaker',
sources=[('prov99', 'Proverbs 9:9' + KJV, 'Proverbs 9:9' + KJV), ('rom137', 'Romans 13:7' + KJV, 'Romans 13:7' + KJV)],
tl=dict(
 title='Certificate para sa Resource Speaker: Wording, Sample at Libreng Maker | Gabay',
 desc='Certificate of appreciation para sa resource speaker ng seminar, training, LAC session o church event: wording sa English at Tagalog, ano ang isusulat, at libreng maker.',
 small='Gabay · Seminar at training',
 h1='Certificate para sa resource speaker: wording, sample at libreng maker',
 lead='Para sa school, opisina, LGU at church na may seminar o training. I-type ang speaker at ang topic niya, tapos i-download ang certificate dito mismo sa page na ito.',
 maker='Certificate Maker: resource speaker',
 srcnote='Ang Biblia (King James Version) ang pinagbasehan ng mga verse sa gabay na ito.', foot=FOOT['tl'],
 toc=[('gawin', 'Gumawa ngayon'), ('laman', 'Ano ang isusulat'), ('wording', 'Wording'), ('kailan', 'Kailan ibibigay'), ('faq', 'FAQ'), ('sources', 'Sanggunian')],
 body=f'''<p>Halos lahat ng seminar, in-service training, LAC session at church training ay nagtatapos sa pagbibigay ng certificate of appreciation sa resource speaker. Simple lang ito, pero ito ang madalas na makalimutan hanggang sa huling oras. Nandito ang wording na puwedeng kopyahin at ang Certificate Maker mismo.</p>

<h2 id="gawin">1. Gumawa ng certificate dito mismo</h2>
<ol>
<li>I-type ang pangalan ng speaker, at sa katabing box ang topic niya. Isang row bawat speaker.</li>
<li>Pindutin ang Susunod. Ilagay ang pamagat ng seminar, ang pangalan ng school, kumpanya o church, ang petsa at ang pipirma.</li>
<li>Tingnan ang preview, tapos i-download ang PDF o i-print.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_TL}</p>

<h2 id="laman">2. Ano ang dapat nakasulat</h2>
<ul>
<li><b>Pamagat:</b> “Certificate of Appreciation” ang karaniwan. Puwede ring “Sertipiko ng Pasasalamat.”</li>
<li><b>Buong pangalan ng speaker,</b> kasama ang titulo kung gusto niya (Dr., Engr., Atty., Ptr.). Itanong muna kung paano niya gustong nakasulat.</li>
<li><b>Topic,</b> para alam kung para saan ang pasasalamat.</li>
<li><b>Pamagat ng seminar o training,</b> at kung sino ang nag-organize.</li>
<li><b>Petsa at lugar.</b></li>
<li><b>Pipirma:</b> karaniwan ang training coordinator at ang head ng school, opisina o church.</li>
</ul>

<h2 id="wording">3. Wording na puwedeng kopyahin</h2>
{ex('English', ['Certificate of Appreciation', 'This certificate is gratefully presented to', '<i>[Name]</i>', 'for sharing knowledge and expertise on “[Topic]” as resource speaker in the', '<b>Teachers’ In-Service Training 2026</b>'])}
{ex('Tagalog', ['Sertipiko ng Pasasalamat', 'Ang sertipikong ito ay buong-pasasalamat na ipinagkakaloob kay', '<i>[Pangalan]</i>', 'bilang pasasalamat sa pagbabahagi ng kaalaman tungkol sa “[Topic]” bilang resource speaker sa', '<b>Leadership Seminar 2026</b>'])}
<p>Nasa listahan ng maker ang mga linyang ito, kaya puwedeng pumili na lang. Ang [Topic] ay napapalitan ng topic na tina-type ninyo sa tabi ng pangalan.</p>
{WORDING_TL}

<h2 id="kailan">4. Kailan at paano ibibigay</h2>
<ul>
<li><b>Ihanda bago ang event.</b> Alam na ang speakers at topics, kaya puwedeng i-print at papirmahan nang maaga.</li>
<li><b>Ibigay pagkatapos ng talk,</b> sa harap ng participants, kasama ang maikling pasasalamat.</li>
<li><b>Para sa online na seminar,</b> i-download ang PDF at i-email o i-send sa speaker sa araw ding iyon.</li>
<li><b>Itago ang PDF.</b> Sa susunod na seminar, buksan ito sa Certificate Maker at palitan na lang ang pangalan at topic.</li>
</ul>
<p>Sinasabi ng Proverbs 9:9, “Give instruction to a wise man, and he will be yet wiser.”[[prov99]] Regalo sa participants ang oras at kaalamang ibinahagi ng speaker, kaya angkop ang pasasalamat. “Honour to whom honour,” sabi ng Romans 13:7.[[rom137]]</p>
<p>Para sa certificates ng participants, gamitin ang <a href="/certificate/seminar-certificate/">Seminar and Training Certificate Maker</a>.</p>
{rel([('/guides/company-training-certificate/', 'Certificate of training', 'Para sa in-house training ng kumpanya'), ('/guides/teachers-day-certificate-of-appreciation/', 'Teachers’ Day certificate', 'Pasasalamat sa teachers tuwing Oktubre 5')])}
''',
 faq=[('Ano ang isinusulat sa certificate ng resource speaker?', 'Ang pangalan ng speaker, ang topic, ang pamagat ng seminar, ang petsa at lugar, at ang pirma ng nag-organize. Pinupunan ng maker ang mga ito para sa inyo.'),
      ('Puwede bang Tagalog ang certificate?', 'Oo. Piliin ang “Sertipiko ng Pasasalamat” at ang Tagalog na linya sa listahan ng maker, o i-type ang sarili ninyong wording.'),
      ('Puwede ba sa church seminar?', 'Oo. Ilagay ang pangalan ng church at ang pastor bilang pipirma. Puwede ring magdagdag ng Bible verse sa buong Certificate Maker.'),
      faq_free(True), faq_private(True)]),
en=dict(
 title='Certificate for a Resource Speaker: Wording, Sample and Free Maker | Guide',
 desc='A certificate of appreciation for the resource speaker at a seminar, training, LAC session or church event: wording, what to include and a free maker.',
 small='Guide · Seminars and training',
 h1='Certificate for a resource speaker: wording, sample and free maker',
 lead='For schools, offices, LGUs and churches that hold seminars and trainings. Type the speaker and the topic, then download the certificate right here on this page.',
 maker='Certificate Maker: resource speaker',
 srcnote='The verses in this guide are from the Bible (King James Version).', foot=FOOT['en'],
 toc=[('make', 'Make it now'), ('include', 'What to include'), ('wording', 'Wording'), ('when', 'When to give it'), ('faq', 'FAQ'), ('sources', 'Sources')],
 body=f'''<p>Almost every seminar, in-service training, LAC session and church training ends with a certificate of appreciation for the resource speaker. It is simple, but it is often left until the last minute. Here is wording you can copy, and the Certificate Maker itself.</p>

<h2 id="make">1. Make the certificate right here</h2>
<ol>
<li>Type the speaker’s name, and the topic in the box beside it. One row per speaker.</li>
<li>Tap Next. Add the seminar title, the name of your school, company or church, the date and who will sign.</li>
<li>Check the preview, then download the PDF or print.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_EN}</p>

<h2 id="include">2. What to include</h2>
<ul>
<li><b>Title:</b> “Certificate of Appreciation” is the usual one.</li>
<li><b>The speaker’s full name,</b> with a title if they use one (Dr., Engr., Atty., Ptr.). Ask how they want it written.</li>
<li><b>The topic,</b> so it is clear what the thanks is for.</li>
<li><b>The seminar or training title,</b> and who organized it.</li>
<li><b>The date and place.</b></li>
<li><b>Signers:</b> usually the training coordinator and the head of the school, office or church.</li>
</ul>

<h2 id="wording">3. Wording you can copy</h2>
{ex('English', ['Certificate of Appreciation', 'This certificate is gratefully presented to', '<i>[Name]</i>', 'for sharing knowledge and expertise on “[Topic]” as resource speaker in the', '<b>Teachers’ In-Service Training 2026</b>'])}
{ex('Shorter', ['Certificate of Appreciation', 'This certificate is presented to', '<i>[Name]</i>', 'for serving as resource speaker on “[Topic]” during the', '<b>Leadership Seminar 2026</b>'])}
<p>These lines are in the maker’s lists, so you can just pick one. [Topic] is replaced by the topic you type beside each name.</p>
{WORDING_EN}

<h2 id="when">4. When and how to give it</h2>
<ul>
<li><b>Prepare it before the event.</b> You already know the speakers and topics, so print and sign ahead.</li>
<li><b>Give it right after the talk,</b> in front of the participants, with a short word of thanks.</li>
<li><b>For an online seminar,</b> download the PDF and email or message it to the speaker the same day.</li>
<li><b>Keep the PDF.</b> For the next seminar, open it in the Certificate Maker and change only the name and topic.</li>
</ul>
<p>Proverbs 9:9 says, “Give instruction to a wise man, and he will be yet wiser.”[[prov99]] The speaker’s time and knowledge are a gift to the participants, so thanks are fitting. “Honour to whom honour,” says Romans 13:7.[[rom137]]</p>
<p>For the participants’ certificates, use the <a href="/certificate/seminar-certificate/">Seminar and Training Certificate Maker</a>.</p>
{rel([('/guides/en/company-training-certificate/', 'Certificate of training', 'For a company’s in-house training'), ('/guides/en/teachers-day-certificate-of-appreciation/', 'Teachers’ Day certificate', 'Thanking teachers every October 5')])}
''',
 faq=[('What goes on a resource speaker certificate?', 'The speaker’s name, the topic, the seminar title, the date and place, and the organizer’s signature. The maker fills these in for you.'),
      ('Can the certificate be in Tagalog?', 'Yes. Pick “Sertipiko ng Pasasalamat” and the Tagalog line in the maker’s lists, or type your own wording.'),
      ('Can I use it for a church seminar?', 'Yes. Add the church name and the pastor as a signer. You can also add a Bible verse in the full Certificate Maker.'),
      faq_free(False), faq_private(False)]))

# ---------------------------------------------------------------- employee of the month
EMPLOYEE = dict(slug='employee-of-the-month-certificate', type='certificate-of-recognition', preset='employee-of-the-month',
sources=[('csc', '<a href="https://csc.gov.ph/programs/honor-awards-program" rel="noopener">Honor Awards Program</a>, Civil Service Commission',
          '<a href="https://csc.gov.ph/programs/honor-awards-program" rel="noopener">Honor Awards Program</a>, Civil Service Commission'),
         ('col323', 'Colossians 3:23' + KJV, 'Colossians 3:23' + KJV), ('rom137', 'Romans 13:7' + KJV, 'Romans 13:7' + KJV)],
tl=dict(
 title='Employee of the Month Certificate: Wording, Award Ideas at Libreng Maker | Gabay',
 desc='Employee of the Month at employee recognition certificate para sa office at negosyo: award ideas, wording sa English at Tagalog, at libreng maker na may award ng bawat tao.',
 small='Gabay · Office at negosyo',
 h1='Employee of the Month certificate: wording, award ideas at libreng maker',
 lead='Para sa may-ari ng negosyo, HR at office heads. I-type ang staff at ang award ng bawat isa, tapos i-download ang certificates dito mismo.',
 maker='Certificate Maker: employee recognition',
 srcnote=SRCNOTE['tl'], foot=FOOT['tl'],
 toc=[('gawin', 'Gumawa ngayon'), ('ideas', 'Award ideas'), ('wording', 'Wording'), ('patas', 'Patas na pagpili'), ('faq', 'FAQ'), ('sources', 'Sanggunian')],
 body=f'''<p>Sa maliit na negosyo man o malaking opisina, malaking bagay sa staff ang mapansin ang sipag nila. Ang Employee of the Month certificate ay simpleng paraan para gawin iyon buwan-buwan, at sa year-end party para sa buong taon.</p>

<h2 id="gawin">1. Gumawa ng certificates dito mismo</h2>
<ol>
<li>I-type ang pangalan ng bawat staff, at sa katabing box ang award niya.</li>
<li>Pindutin ang Susunod. Ilagay ang pangalan ng kumpanya o opisina, ang petsa at ang pipirma, gaya ng HR manager at general manager. Palitan ang buwan sa linya ng award.</li>
<li>Tingnan ang preview, tapos i-download ang PDF o i-print. Isang certificate bawat tao ang lalabas.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_TL}</p>

<h2 id="ideas">2. Award ideas para sa staff</h2>
<ul class="ideas">
<li>Employee of the Month</li>
<li>Employee of the Year</li>
<li>Best in Customer Service</li>
<li>Perfect Attendance</li>
<li>Most Punctual</li>
<li>Top Sales Performer</li>
<li>Most Improved Employee</li>
<li>Team Player Award</li>
<li>Best New Hire</li>
<li>Loyalty Award (5, 10 o 15 years of service)</li>
</ul>

<h2 id="wording">3. Wording na puwedeng kopyahin</h2>
{ex('English', ['Certificate of Recognition', 'This certificate is proudly presented to', '<i>[Pangalan]</i>', 'as Employee of the Month for December 2026, in recognition of outstanding work and dedication'])}
{ex('Tagalog', ['Sertipiko ng Pagkilala', 'Ang sertipikong ito ay ipinagkakaloob kay', '<i>[Pangalan]</i>', 'bilang Employee of the Month ngayong Disyembre 2026, bilang pagkilala sa mahusay na trabaho at malasakit'])}
<p>Napapalitan ng award na tina-type ninyo ang award sa linya, kaya iba-iba ang award sa bawat certificate kahit isang beses lang kayong mag-print.</p>
{WORDING_TL}

<h2 id="patas">4. Para patas at may saysay ang award</h2>
<ul>
<li><b>Sabihin nang maaga ang basehan,</b> gaya ng attendance, sales, feedback ng customers o tulong sa kasama.</li>
<li><b>Iikot ang pagkakataon.</b> Kung iisang tao palagi ang nananalo, dagdagan ang klase ng award para mapansin din ang iba.</li>
<li><b>Ibigay sa harap ng team,</b> kahit maikli lang, at sabihin kung ano mismo ang ginawa niya.</li>
<li><b>Lagyan ng maliit na kasama,</b> kung kaya ng budget, gaya ng meryenda o half-day off.</li>
</ul>
<p>Sa gobyerno, may sariling awards program ang Civil Service Commission, ang Honor Awards Program, para kilalanin ang mga empleyadong may natatanging kontribusyon at magandang asal sa trabaho.[[csc]] Kung government office kayo, magagamit din ang maker para sa sariling recognition ng opisina.</p>
<p>Sinasabi ng Colossians 3:23, “And whatsoever ye do, do it heartily, as to the Lord, and not unto men.”[[col323]] At sa Romans 13:7, “honour to whom honour.”[[rom137]] Magandang paalala ito sa employer at sa empleyado.</p>
{rel([('/guides/company-training-certificate/', 'Certificate of training', 'Para sa in-house training ng staff'), ('/guides/christmas-party-awards-certificate/', 'Christmas party awards', 'Awards at certificate para sa year-end party')])}
''',
 faq=[('Ano ang isinusulat sa Employee of the Month certificate?', 'Ang pangalan ng empleyado, ang award at ang buwan, ang dahilan ng pagkilala, ang pangalan ng kumpanya, ang petsa at ang pirma ng manager.'),
      ('Paano kung iba-iba ang award ng bawat tao?', 'Ilagay ang award sa box sa tabi ng pangalan. Sa buong Certificate Maker, i-type ang bawat tao bilang “Pangalan | Award.”'),
      ('Puwede bang may logo ng kumpanya?', 'Oo. Sa step 3, pindutin ang “Maglagay ng logo” at piliin ang logo file.'),
      faq_free(True), faq_private(True)]),
en=dict(
 title='Employee of the Month Certificate: Wording, Award Ideas and Free Maker | Guide',
 desc='Employee of the Month and employee recognition certificates for offices and businesses: award ideas, wording and a free maker that puts each person’s award on their certificate.',
 small='Guide · Offices and businesses',
 h1='Employee of the Month certificate: wording, award ideas and free maker',
 lead='For business owners, HR and office heads. Type your staff and each person’s award, then download the certificates right here.',
 maker='Certificate Maker: employee recognition',
 srcnote=SRCNOTE['en'], foot=FOOT['en'],
 toc=[('make', 'Make it now'), ('ideas', 'Award ideas'), ('wording', 'Wording'), ('fair', 'Keeping it fair'), ('faq', 'FAQ'), ('sources', 'Sources')],
 body=f'''<p>In a small business or a big office, being noticed for hard work means a lot to staff. An Employee of the Month certificate is a simple way to do that every month, and at the year-end party for the whole year.</p>

<h2 id="make">1. Make the certificates right here</h2>
<ol>
<li>Type each staff member’s name, and their award in the box beside it.</li>
<li>Tap Next. Add the company or office name, the date and who will sign, such as the HR manager and general manager. Change the month in the award line.</li>
<li>Check the preview, then download the PDF or print. You get one certificate per person.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_EN}</p>

<h2 id="ideas">2. Award ideas for staff</h2>
<ul class="ideas">
<li>Employee of the Month</li>
<li>Employee of the Year</li>
<li>Best in Customer Service</li>
<li>Perfect Attendance</li>
<li>Most Punctual</li>
<li>Top Sales Performer</li>
<li>Most Improved Employee</li>
<li>Team Player Award</li>
<li>Best New Hire</li>
<li>Loyalty Award (5, 10 or 15 years of service)</li>
</ul>

<h2 id="wording">3. Wording you can copy</h2>
{ex('Monthly award', ['Certificate of Recognition', 'This certificate is proudly presented to', '<i>[Name]</i>', 'as Employee of the Month for December 2026, in recognition of outstanding work and dedication'])}
{ex('Year-end award', ['Certificate of Recognition', 'This certificate is awarded to', '<i>[Name]</i>', 'for being named Best in Customer Service for the year 2026'])}
<p>The award in the line is replaced by the award you type for each person, so every certificate shows its own award from one print.</p>
{WORDING_EN}

<h2 id="fair">4. Keeping the award fair and meaningful</h2>
<ul>
<li><b>Share the basis ahead of time,</b> such as attendance, sales, customer feedback or helping co-workers.</li>
<li><b>Spread it around.</b> If the same person always wins, add more kinds of awards so others are noticed too.</li>
<li><b>Give it in front of the team,</b> even briefly, and say what exactly the person did.</li>
<li><b>Add a small extra</b> if the budget allows, such as snacks or a half-day off.</li>
</ul>
<p>In government, the Civil Service Commission runs its own awards program, the Honor Awards Program, which recognizes officials and employees for outstanding contributions and consistent ethical behavior.[[csc]] A government office can also use the maker for its own office recognition.</p>
<p>Colossians 3:23 says, “And whatsoever ye do, do it heartily, as to the Lord, and not unto men.”[[col323]] And Romans 13:7 says, “honour to whom honour.”[[rom137]] Both are good reminders for employers and employees alike.</p>
{rel([('/guides/en/company-training-certificate/', 'Certificate of training', 'For staff in-house training'), ('/guides/en/christmas-party-awards-certificate/', 'Christmas party awards', 'Awards and certificates for the year-end party')])}
''',
 faq=[('What goes on an Employee of the Month certificate?', 'The employee’s name, the award and month, the reason for the recognition, the company name, the date and the manager’s signature.'),
      ('What if each person has a different award?', 'Put the award in the box beside the name. In the full Certificate Maker, type each person as “Name | Award.”'),
      ('Can I add the company logo?', 'Yes. In step 3, tap “Add company logo” and pick the logo file.'),
      faq_free(False), faq_private(False)]))

# ---------------------------------------------------------------- company training
TRAINING = dict(slug='company-training-certificate', type='seminar-certificate', preset='company-training',
sources=[('tesda', '<a href="https://tesda.gov.ph/About/TESDA/25" rel="noopener">Competency assessment and certification</a>, Technical Education and Skills Development Authority (TESDA)',
          '<a href="https://tesda.gov.ph/About/TESDA/25" rel="noopener">Competency assessment and certification</a>, Technical Education and Skills Development Authority (TESDA)'),
         ('prov15', 'Proverbs 1:5' + KJV, 'Proverbs 1:5' + KJV)],
tl=dict(
 title='Certificate of Training para sa In-House Training: Wording at Libreng Maker | Gabay',
 desc='Certificate of training at certificate of completion para sa in-house training ng kumpanya o opisina: ano ang isusulat, wording, at libreng maker. Kasama ang pagkakaiba nito sa TESDA certificate.',
 small='Gabay · Training sa trabaho',
 h1='Certificate of training para sa in-house training ng kumpanya',
 lead='Para sa HR, training officers at may-ari ng negosyo. I-type ang participants, ilagay ang pamagat ng training, at i-download ang certificates dito mismo.',
 maker='Certificate Maker: company training',
 srcnote=SRCNOTE['tl'], foot=FOOT['tl'],
 toc=[('gawin', 'Gumawa ngayon'), ('laman', 'Ano ang isusulat'), ('wording', 'Wording'), ('tesda', 'Hindi ito TESDA NC'), ('faq', 'FAQ'), ('sources', 'Sanggunian')],
 body=f'''<p>Pagkatapos ng in-house training, gaya ng customer service, food safety o first aid, magandang may certificate ang bawat participant. Patunay ito na tinapos nila ang training, at madalas itong hinihingi para sa records ng HR o para sa client audit.</p>

<h2 id="gawin">1. Gumawa ng certificates dito mismo</h2>
<ol>
<li>I-type o i-paste ang pangalan ng participants, isa bawat linya.</li>
<li>Pindutin ang Susunod. Ilagay ang pamagat ng training, ang pangalan ng kumpanya, ang petsa at ang pipirma.</li>
<li>Tingnan ang preview, tapos i-download ang PDF o i-print.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_TL}</p>

<h2 id="laman">2. Ano ang dapat nakasulat</h2>
<ul>
<li><b>Pamagat:</b> “Certificate of Training,” “Certificate of Completion” o “Certificate of Attendance.” Completion kung tinapos nila ang buong training; attendance kung dumalo lang.</li>
<li><b>Buong pangalan ng participant,</b> gaya ng nasa company ID o records.</li>
<li><b>Pamagat ng training</b> at, kung kailangan, ang bilang ng oras (hal. 8 hours).</li>
<li><b>Petsa at lugar</b> ng training.</li>
<li><b>Pipirma:</b> karaniwan ang HR manager, training officer o trainer, at ang general manager.</li>
</ul>

<h2 id="wording">3. Wording na puwedeng kopyahin</h2>
{ex('English', ['Certificate of Training', 'This is to certify that', '<i>[Pangalan]</i>', 'has successfully completed the in-house training on', '<b>Customer Service Excellence</b>'])}
{ex('May bilang ng oras', ['Certificate of Completion', 'This is to certify that', '<i>[Pangalan]</i>', 'has completed eight (8) hours of training on', '<b>Workplace Safety and First Aid</b>'])}
{ex('Tagalog', ['Sertipiko ng Pagsasanay', 'Pinatutunayan nito na si', '<i>[Pangalan]</i>', 'ay matagumpay na nakatapos ng in-house training tungkol sa', '<b>Food Safety and Sanitation</b>'])}
{WORDING_TL}

<h2 id="tesda">4. Hindi ito kapalit ng TESDA National Certificate</h2>
<p>Patunay ang certificate ng kumpanya na tinapos ng staff ang training ninyo. Iba ang TESDA certification: dumadaan ito sa competency assessment na ginagawa ng TESDA-accredited assessment centers at accredited assessors, para malaman kung pasado ang tao sa competency standards ng trabaho.[[tesda]] Kaya huwag isulat sa certificate ng kumpanya ang “National Certificate” o “NC II,” at huwag gamitin ang logo ng TESDA kung hindi kayo accredited.</p>
<p>Sinasabi ng Proverbs 1:5, “A wise man will hear, and will increase learning.”[[prov15]] Puhunan sa tao ang training, at magandang paraan ang certificate para kilalanin ang pagsisikap nila.</p>
<p>Para sa trainer o resource speaker, basahin ang <a href="/guides/resource-speaker-certificate/">gabay sa certificate para sa resource speaker</a>.</p>
{rel([('/guides/resource-speaker-certificate/', 'Resource speaker certificate', 'Pasasalamat sa trainer o speaker'), ('/guides/employee-of-the-month-certificate/', 'Employee of the Month', 'Recognition para sa staff')])}
''',
 faq=[('Ano ang pagkakaiba ng certificate of training at certificate of completion?', 'Halos pareho. Mas malinaw ang “completion” kapag may requirement na kailangang tapusin, gaya ng exam o bilang ng oras. Ang “attendance” ay para sa dumalo lang.'),
      ('Puwede ba itong gamitin bilang TESDA certificate?', 'Hindi. Sa TESDA competency assessment lang nakukuha ang TESDA certification. Ang certificate ng kumpanya ay patunay ng sariling training ninyo.'),
      ('Puwede bang ilagay ang bilang ng oras?', 'Oo. Piliin ang linyang “has completed eight (8) hours of training on” at palitan ang bilang.'),
      faq_free(True), faq_private(True)]),
en=dict(
 title='Certificate of Training for In-House Training: Wording and Free Maker | Guide',
 desc='Certificates of training and completion for a company’s or office’s in-house training: what to include, wording and a free maker, plus how it differs from a TESDA certificate.',
 small='Guide · Workplace training',
 h1='Certificate of training for a company’s in-house training',
 lead='For HR, training officers and business owners. Type the participants, add the training title and download the certificates right here.',
 maker='Certificate Maker: company training',
 srcnote=SRCNOTE['en'], foot=FOOT['en'],
 toc=[('make', 'Make it now'), ('include', 'What to include'), ('wording', 'Wording'), ('tesda', 'Not a TESDA NC'), ('faq', 'FAQ'), ('sources', 'Sources')],
 body=f'''<p>After an in-house training, such as customer service, food safety or first aid, each participant should get a certificate. It shows they finished the training, and HR records or client audits often ask for it.</p>

<h2 id="make">1. Make the certificates right here</h2>
<ol>
<li>Type or paste the participants’ names, one per line.</li>
<li>Tap Next. Add the training title, the company name, the date and who will sign.</li>
<li>Check the preview, then download the PDF or print.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_EN}</p>

<h2 id="include">2. What to include</h2>
<ul>
<li><b>Title:</b> “Certificate of Training,” “Certificate of Completion” or “Certificate of Attendance.” Use completion when they finished the whole training, attendance when they only attended.</li>
<li><b>The participant’s full name,</b> as on their company ID or records.</li>
<li><b>The training title</b> and, if needed, the number of hours (for example, 8 hours).</li>
<li><b>The date and place</b> of the training.</li>
<li><b>Signers:</b> usually the HR manager, training officer or trainer, and the general manager.</li>
</ul>

<h2 id="wording">3. Wording you can copy</h2>
{ex('Standard', ['Certificate of Training', 'This is to certify that', '<i>[Name]</i>', 'has successfully completed the in-house training on', '<b>Customer Service Excellence</b>'])}
{ex('With hours', ['Certificate of Completion', 'This is to certify that', '<i>[Name]</i>', 'has completed eight (8) hours of training on', '<b>Workplace Safety and First Aid</b>'])}
{WORDING_EN}

<h2 id="tesda">4. It does not replace a TESDA National Certificate</h2>
<p>A company certificate shows that staff finished your training. TESDA certification is different: it goes through a competency assessment run by TESDA-accredited assessment centers and accredited assessors, to check whether a person meets the work’s competency standards.[[tesda]] So do not write “National Certificate” or “NC II” on a company certificate, and do not use the TESDA logo unless you are accredited.</p>
<p>Proverbs 1:5 says, “A wise man will hear, and will increase learning.”[[prov15]] Training is an investment in people, and a certificate is a good way to honor their effort.</p>
<p>For the trainer or resource speaker, read the <a href="/guides/en/resource-speaker-certificate/">guide to the resource speaker certificate</a>.</p>
{rel([('/guides/en/resource-speaker-certificate/', 'Resource speaker certificate', 'Thanking the trainer or speaker'), ('/guides/en/employee-of-the-month-certificate/', 'Employee of the Month', 'Recognition for staff')])}
''',
 faq=[('What is the difference between a certificate of training and a certificate of completion?', 'They are close. “Completion” is clearer when there was a requirement to finish, such as an exam or a number of hours. “Attendance” is for those who only attended.'),
      ('Can this be used as a TESDA certificate?', 'No. TESDA certification comes only through TESDA’s competency assessment. A company certificate shows your own training.'),
      ('Can I put the number of hours?', 'Yes. Pick the line “has completed eight (8) hours of training on” and change the number.'),
      faq_free(False), faq_private(False)]))

# ---------------------------------------------------------------- teachers' day
TEACHERS = dict(slug='teachers-day-certificate-of-appreciation', type='certificate-of-appreciation', preset='teachers-day',
sources=[('ra10743', '<a href="https://lawphil.net/statutes/repacts/ra2016/ra_10743_2016.html" rel="noopener">Republic Act No. 10743</a>, An Act Declaring the Fifth Day of October of Every Year as the National Teachers’ Day, January 29, 2016',
          '<a href="https://lawphil.net/statutes/repacts/ra2016/ra_10743_2016.html" rel="noopener">Republic Act No. 10743</a>, An Act Declaring the Fifth Day of October of Every Year as the National Teachers’ Day, January 29, 2016'),
         ('prov226', 'Proverbs 22:6' + KJV, 'Proverbs 22:6' + KJV), ('gal66', 'Galatians 6:6' + KJV, 'Galatians 6:6' + KJV)],
tl=dict(
 title='Teachers’ Day Certificate of Appreciation: Wording at Libreng Maker | Gabay',
 desc='Certificate of appreciation para sa teachers tuwing National Teachers’ Day, Oktubre 5: wording sa English at Tagalog para sa school, PTA at magulang, at libreng maker.',
 small='Gabay · Paaralan',
 h1='Teachers’ Day: certificate of appreciation para sa teachers',
 lead='Para sa school heads, PTA officers, class officers at magulang. I-type ang teachers, tapos i-download ang certificates dito mismo.',
 maker='Certificate Maker: Teachers’ Day',
 srcnote=SRCNOTE['tl'], foot=FOOT['tl'],
 toc=[('gawin', 'Gumawa ngayon'), ('kailan', 'Kailan ang Teachers’ Day'), ('wording', 'Wording'), ('ideas', 'Ideas'), ('faq', 'FAQ'), ('sources', 'Sanggunian')],
 body=f'''<p>Isang simpleng certificate of appreciation, galing sa school, PTA o klase, ay madalas na itinatago ng teacher sa loob ng maraming taon. Nandito ang wording at ang Certificate Maker para makagawa kayo para sa lahat ng teachers sa isang upuan.</p>

<h2 id="gawin">1. Gumawa ng certificates dito mismo</h2>
<ol>
<li>I-type o i-paste ang pangalan ng teachers, isa bawat linya. Isama ang Mr., Mrs., Ms. o Dr. kung gusto ninyo.</li>
<li>Pindutin ang Susunod. Ilagay ang pangalan ng paaralan, ang petsa at ang pipirma, gaya ng principal at PTA president.</li>
<li>Tingnan ang preview, tapos i-download ang PDF o i-print.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_TL}</p>

<h2 id="kailan">2. Kailan ang National Teachers’ Day</h2>
<p>Oktubre 5 ng bawat taon ang National Teachers’ Day, ayon sa Republic Act No. 10743.[[ra10743]] Ito rin ang araw ng World Teachers’ Day, kaya maraming paaralan ang may programa sa linggong iyon. Ihanda ang certificates sa huling linggo ng Setyembre para may oras pa sa pag-print at pagpirma.</p>

<h2 id="wording">3. Wording na puwedeng kopyahin</h2>
{ex('English, mula sa school o PTA', ['Certificate of Appreciation', 'This certificate is gratefully presented to', '<i>[Pangalan ng teacher]</i>', 'for your dedication, patience and care in teaching and guiding our learners', '<i>National Teachers’ Day · October 5, 2027</i>'])}
{ex('Tagalog, mula sa magulang o klase', ['Sertipiko ng Pasasalamat', 'Ang sertipikong ito ay buong-pasasalamat na ipinagkakaloob kay', '<i>[Pangalan ng teacher]</i>', 'bilang pasasalamat sa inyong sipag, tiyaga at malasakit sa pagtuturo at paggabay sa aming mga anak'])}
{ex('Para sa adviser', ['Certificate of Appreciation', 'This certificate is presented to', '<i>[Pangalan ng teacher]</i>', 'for faithfully serving as class adviser and for your love for our learners'])}
{WORDING_TL}

<h2 id="ideas">4. Ideas para mas personal</h2>
<ul>
<li><b>Papirmahan sa buong klase</b> ang likod ng certificate, o lagyan ng maikling sulat ng isang estudyante.</li>
<li><b>Isama ang lahat ng staff,</b> pati ang guidance counselor, librarian, guard at utility staff. Puwedeng palitan ang linya para sa kanila.</li>
<li><b>Para sa retiring teacher,</b> piliin ang linyang “for your years of dedicated service to our learners and our school.”</li>
<li><b>Christian school o Sunday School,</b> may Proverbs 22:6 sa listahan ng verse: “Train up a child in the way he should go: and when he is old, he will not depart from it.”[[prov226]]</li>
</ul>
<p>Sinasabi ng Galatians 6:6, “Let him that is taught in the word communicate unto him that teacheth in all good things.”[[gal66]] Para sa amin, magandang paalala ito na pasalamatan at pagpalain ang mga nagtuturo.</p>
{rel([('/guides/resource-speaker-certificate/', 'Resource speaker certificate', 'Para sa LAC session at in-service training'), ('/guides/sponsor-donor-certificate-of-appreciation/', 'Certificate para sa sponsors', 'Pasasalamat sa tumulong sa paaralan')])}
''',
 faq=[('Kailan ang National Teachers’ Day sa Pilipinas?', 'Oktubre 5 ng bawat taon, ayon sa Republic Act No. 10743.'),
      ('Sino ang puwedeng magbigay ng certificate sa teacher?', 'Ang school, ang PTA, ang klase o ang mga magulang. Ilagay sa pipirma ang principal, PTA president o class president.'),
      ('Puwede bang Tagalog ang certificate?', 'Oo. Piliin ang “Sertipiko ng Pasasalamat” at ang Tagalog na linya sa listahan ng maker.'),
      faq_free(True), faq_private(True)]),
en=dict(
 title='Teachers’ Day Certificate of Appreciation: Wording and Free Maker | Guide',
 desc='A certificate of appreciation for teachers on National Teachers’ Day, October 5: wording for schools, PTAs and parents, and a free maker.',
 small='Guide · Schools',
 h1='Teachers’ Day: certificate of appreciation for teachers',
 lead='For school heads, PTA officers, class officers and parents. Type the teachers, then download the certificates right here.',
 maker='Certificate Maker: Teachers’ Day',
 srcnote=SRCNOTE['en'], foot=FOOT['en'],
 toc=[('make', 'Make it now'), ('when', 'When Teachers’ Day is'), ('wording', 'Wording'), ('ideas', 'Ideas'), ('faq', 'FAQ'), ('sources', 'Sources')],
 body=f'''<p>A simple certificate of appreciation from the school, the PTA or a class is often something a teacher keeps for years. Here is the wording and the Certificate Maker, so you can make one for every teacher in one sitting.</p>

<h2 id="make">1. Make the certificates right here</h2>
<ol>
<li>Type or paste the teachers’ names, one per line. Include Mr., Mrs., Ms. or Dr. if you like.</li>
<li>Tap Next. Add the school name, the date and who will sign, such as the principal and PTA president.</li>
<li>Check the preview, then download the PDF or print.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_EN}</p>

<h2 id="when">2. When National Teachers’ Day is</h2>
<p>National Teachers’ Day is October 5 every year, under Republic Act No. 10743.[[ra10743]] It falls on World Teachers’ Day too, so many schools hold a program that week. Prepare the certificates in the last week of September to leave time for printing and signing.</p>

<h2 id="wording">3. Wording you can copy</h2>
{ex('From the school or PTA', ['Certificate of Appreciation', 'This certificate is gratefully presented to', '<i>[Teacher’s name]</i>', 'for your dedication, patience and care in teaching and guiding our learners', '<i>National Teachers’ Day · October 5, 2027</i>'])}
{ex('For an adviser', ['Certificate of Appreciation', 'This certificate is presented to', '<i>[Teacher’s name]</i>', 'for faithfully serving as class adviser and for your love for our learners'])}
{ex('For a retiring teacher', ['Certificate of Appreciation', 'This certificate is gratefully presented to', '<i>[Teacher’s name]</i>', 'for your years of dedicated service to our learners and our school'])}
{WORDING_EN}

<h2 id="ideas">4. Ideas to make it personal</h2>
<ul>
<li><b>Have the whole class sign</b> the back of the certificate, or add a short note from a student.</li>
<li><b>Include all staff,</b> such as the guidance counselor, librarian, guard and utility staff. Change the line for them.</li>
<li><b>For a Christian school or Sunday School,</b> Proverbs 22:6 is in the verse list: “Train up a child in the way he should go: and when he is old, he will not depart from it.”[[prov226]]</li>
</ul>
<p>Galatians 6:6 says, “Let him that is taught in the word communicate unto him that teacheth in all good things.”[[gal66]] To us it is a good reminder to thank and bless those who teach.</p>
{rel([('/guides/en/resource-speaker-certificate/', 'Resource speaker certificate', 'For LAC sessions and in-service training'), ('/guides/en/sponsor-donor-certificate-of-appreciation/', 'Certificate for sponsors', 'Thanking those who helped the school')])}
''',
 faq=[('When is National Teachers’ Day in the Philippines?', 'October 5 every year, under Republic Act No. 10743.'),
      ('Who can give a teacher a certificate?', 'The school, the PTA, a class or the parents. Put the principal, PTA president or class president as signers.'),
      ('Can the certificate be in Tagalog?', 'Yes. Pick “Sertipiko ng Pasasalamat” and the Tagalog line in the maker’s lists.'),
      faq_free(False), faq_private(False)]))

# ---------------------------------------------------------------- volunteers
VOLUNTEERS = dict(slug='volunteer-certificate-of-appreciation', type='certificate-of-appreciation', preset='volunteers',
sources=[('ra9418', '<a href="https://lawphil.net/statutes/repacts/ra2007/ra_9418_2007.html" rel="noopener">Republic Act No. 9418</a>, Volunteer Act of 2007, April 10, 2007',
          '<a href="https://lawphil.net/statutes/repacts/ra2007/ra_9418_2007.html" rel="noopener">Republic Act No. 9418</a>, Volunteer Act of 2007, April 10, 2007'),
         ('heb610', 'Hebrews 6:10' + KJV, 'Hebrews 6:10' + KJV), ('gal69', 'Galatians 6:9' + KJV, 'Galatians 6:9' + KJV)],
tl=dict(
 title='Certificate of Appreciation para sa Volunteers: Wording at Libreng Maker | Gabay',
 desc='Certificate of appreciation para sa volunteers ng NGO, foundation, barangay at church: wording sa English at Tagalog na may role ng bawat volunteer, at libreng maker.',
 small='Gabay · NGO at foundation',
 h1='Certificate of appreciation para sa volunteers ng NGO, foundation at barangay',
 lead='Para sa volunteer coordinators at officers. I-type ang volunteers at ang role ng bawat isa, tapos i-download ang certificates dito mismo.',
 maker='Certificate Maker: volunteers',
 srcnote=SRCNOTE['tl'], foot=FOOT['tl'],
 toc=[('gawin', 'Gumawa ngayon'), ('wording', 'Wording'), ('roles', 'Volunteer roles'), ('bigay', 'Pagbibigay'), ('faq', 'FAQ'), ('sources', 'Sanggunian')],
 body=f'''<p>Pagkatapos ng relief operation, feeding program, medical mission o clean-up drive, ang pinakasimpleng paraan para pasalamatan ang volunteers ay isang certificate na may pangalan nila at kung ano ang ginawa nila. Nandito ang wording at ang Certificate Maker.</p>

<h2 id="gawin">1. Gumawa ng certificates dito mismo</h2>
<ol>
<li>I-type ang pangalan ng bawat volunteer, at sa katabing box ang role niya.</li>
<li>Pindutin ang Susunod. Ilagay ang pangalan ng organisasyon, ang petsa at ang pipirma, gaya ng president at volunteer coordinator.</li>
<li>Tingnan ang preview, tapos i-download ang PDF o i-print. Isang certificate bawat volunteer ang lalabas.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_TL}</p>

<h2 id="wording">2. Wording na puwedeng kopyahin</h2>
{ex('English', ['Certificate of Appreciation', 'This certificate is gratefully presented to', '<i>[Pangalan]</i>', 'for your selfless time and service as [Role] in our community programs this 2026'])}
{ex('Para sa relief operations', ['Certificate of Appreciation', 'This certificate is presented to', '<i>[Pangalan]</i>', 'for faithfully serving as [Role] during our relief operations'])}
{ex('Tagalog', ['Sertipiko ng Pasasalamat', 'Ang sertipikong ito ay buong-pasasalamat na ipinagkakaloob kay', '<i>[Pangalan]</i>', 'bilang pasasalamat sa inyong paglilingkod bilang [Role] sa aming community programs ngayong 2026'])}
<p>Napapalitan ng role na tina-type ninyo ang [Role], kaya tama ang nakasulat sa bawat certificate.</p>
{WORDING_TL}

<h2 id="roles">3. Volunteer roles na puwedeng ilagay</h2>
<ul class="ideas">
<li>Relief Packing Volunteer</li>
<li>Feeding Program Volunteer</li>
<li>Medical Mission Volunteer</li>
<li>Tutor sa Reading Program</li>
<li>Clean-Up Drive Volunteer</li>
<li>Registration Team</li>
<li>Logistics at Driver</li>
<li>Photo at Documentation</li>
</ul>

<h2 id="bigay">4. Pagbibigay at records</h2>
<ul>
<li><b>Ibigay sa isang maikling pagtitipon,</b> gaya ng Volunteer Appreciation Night, o sa dulo ng huling araw ng activity.</li>
<li><b>Itala ang oras o araw ng serbisyo</b> sa records ninyo. Puwede itong ilagay sa linya, gaya ng “for 40 hours of volunteer service.”</li>
<li><b>Para sa students na kailangan ng patunay,</b> gaya ng NSTP o school requirement, isulat nang malinaw ang activity at petsa.</li>
<li><b>Itago ang PDF</b> para pareho ang design sa susunod na activity.</li>
</ul>
<p>Kinikilala ng Volunteer Act of 2007 (Republic Act No. 9418) ang volunteerism bilang paglilingkod para sa kabutihan ng publiko, kung saan hindi pera o gantimpala ang pangunahing dahilan.[[ra9418]] Kaya hindi bayad ang certificate, kundi pasasalamat at pagkilala.</p>
<p>Sinasabi ng Hebrews 6:10, “For God is not unrighteous to forget your work and labour of love.”[[heb610]] At sa Galatians 6:9, “let us not be weary in well doing.”[[gal69]]</p>
{rel([('/guides/sponsor-donor-certificate-of-appreciation/', 'Certificate para sa sponsors at donors', 'Pasasalamat sa nagbigay'), ('/guides/resource-speaker-certificate/', 'Resource speaker certificate', 'Para sa trainers ng volunteers')])}
''',
 faq=[('Ano ang isinusulat sa certificate ng volunteer?', 'Ang pangalan ng volunteer, ang role o activity, ang taon o petsa, ang pangalan ng organisasyon at ang pirma ng officer.'),
      ('Puwede ba ito sa church outreach?', 'Oo. Ilagay ang pangalan ng church at ng pastor. May Bible verses din sa listahan ng maker.'),
      ('Paano kung iba-iba ang role ng bawat volunteer?', 'Ilagay ang role sa box sa tabi ng pangalan. Sa buong Certificate Maker, i-type ang bawat tao bilang “Pangalan | Role.”'),
      faq_free(True), faq_private(True)]),
en=dict(
 title='Certificate of Appreciation for Volunteers: Wording and Free Maker | Guide',
 desc='A certificate of appreciation for volunteers of NGOs, foundations, barangays and churches: wording with each volunteer’s role, and a free maker.',
 small='Guide · NGOs and foundations',
 h1='Certificate of appreciation for volunteers of NGOs, foundations and barangays',
 lead='For volunteer coordinators and officers. Type the volunteers and each one’s role, then download the certificates right here.',
 maker='Certificate Maker: volunteers',
 srcnote=SRCNOTE['en'], foot=FOOT['en'],
 toc=[('make', 'Make it now'), ('wording', 'Wording'), ('roles', 'Volunteer roles'), ('giving', 'Giving them out'), ('faq', 'FAQ'), ('sources', 'Sources')],
 body=f'''<p>After a relief operation, feeding program, medical mission or clean-up drive, the simplest way to thank volunteers is a certificate with their name and what they did. Here is the wording and the Certificate Maker.</p>

<h2 id="make">1. Make the certificates right here</h2>
<ol>
<li>Type each volunteer’s name, and their role in the box beside it.</li>
<li>Tap Next. Add the organization name, the date and who will sign, such as the president and volunteer coordinator.</li>
<li>Check the preview, then download the PDF or print. You get one certificate per volunteer.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_EN}</p>

<h2 id="wording">2. Wording you can copy</h2>
{ex('Community programs', ['Certificate of Appreciation', 'This certificate is gratefully presented to', '<i>[Name]</i>', 'for your selfless time and service as [Role] in our community programs this 2026'])}
{ex('Relief operations', ['Certificate of Appreciation', 'This certificate is presented to', '<i>[Name]</i>', 'for faithfully serving as [Role] during our relief operations'])}
<p>[Role] is replaced by the role you type, so each certificate says the right thing.</p>
{WORDING_EN}

<h2 id="roles">3. Volunteer roles you can use</h2>
<ul class="ideas">
<li>Relief Packing Volunteer</li>
<li>Feeding Program Volunteer</li>
<li>Medical Mission Volunteer</li>
<li>Reading Program Tutor</li>
<li>Clean-Up Drive Volunteer</li>
<li>Registration Team</li>
<li>Logistics and Driver</li>
<li>Photo and Documentation</li>
</ul>

<h2 id="giving">4. Giving them out and keeping records</h2>
<ul>
<li><b>Give them at a short gathering,</b> such as a Volunteer Appreciation Night, or at the end of the last day of the activity.</li>
<li><b>Record the hours or days served</b> in your records. You can put it in the line, such as “for 40 hours of volunteer service.”</li>
<li><b>For students who need proof,</b> such as for NSTP or a school requirement, write the activity and date clearly.</li>
<li><b>Keep the PDF</b> so the next activity’s certificates match.</li>
</ul>
<p>The Volunteer Act of 2007 (Republic Act No. 9418) describes volunteerism as work for the public good where money or rewards are not the main motivation.[[ra9418]] So the certificate is not payment but thanks and recognition.</p>
<p>Hebrews 6:10 says, “For God is not unrighteous to forget your work and labour of love.”[[heb610]] And Galatians 6:9 says, “let us not be weary in well doing.”[[gal69]]</p>
{rel([('/guides/en/sponsor-donor-certificate-of-appreciation/', 'Certificate for sponsors and donors', 'Thanking those who gave'), ('/guides/en/resource-speaker-certificate/', 'Resource speaker certificate', 'For those who train your volunteers')])}
''',
 faq=[('What goes on a volunteer certificate?', 'The volunteer’s name, the role or activity, the year or date, the organization name and an officer’s signature.'),
      ('Can I use it for a church outreach?', 'Yes. Add the church name and the pastor. There are Bible verses in the maker’s lists too.'),
      ('What if each volunteer has a different role?', 'Put the role in the box beside the name. In the full Certificate Maker, type each person as “Name | Role.”'),
      faq_free(False), faq_private(False)]))

# ---------------------------------------------------------------- sponsors and donors
SPONSORS = dict(slug='sponsor-donor-certificate-of-appreciation', type='certificate-of-appreciation', preset='sponsors',
sources=[('2cor97', '2 Corinthians 9:7' + KJV, '2 Corinthians 9:7' + KJV), ('acts2035', 'Acts 20:35' + KJV, 'Acts 20:35' + KJV)],
tl=dict(
 title='Certificate of Appreciation para sa Sponsors at Donors: Wording at Libreng Maker | Gabay',
 desc='Certificate of appreciation para sa sponsors at donors ng school, NGO o event: wording sa English at Tagalog na may nakasulat na ibinigay nila, at libreng maker.',
 small='Gabay · Sponsors at donors',
 h1='Certificate para sa sponsors at donors: wording ng pasasalamat',
 lead='Para sa schools, NGOs, barangays at event organizers. I-type ang sponsors at ang ibinigay ng bawat isa, tapos i-download ang certificates dito mismo.',
 maker='Certificate Maker: sponsors at donors',
 srcnote='Ang Biblia (King James Version) ang pinagbasehan ng mga verse sa gabay na ito.', foot=FOOT['tl'],
 toc=[('gawin', 'Gumawa ngayon'), ('wording', 'Wording'), ('tips', 'Tips'), ('resibo', 'Hindi ito resibo'), ('faq', 'FAQ'), ('sources', 'Sanggunian')],
 body=f'''<p>Sa Brigada Eskwela, back-to-school drive, fun run o outreach, malaking tulong ang sponsors at donors. Ang certificate of appreciation na nakasulat kung ano mismo ang ibinigay nila ay pasasalamat na puwede nilang i-display o itago.</p>

<h2 id="gawin">1. Gumawa ng certificates dito mismo</h2>
<ol>
<li>I-type ang pangalan ng sponsor (tao, pamilya o kumpanya), at sa katabing box ang ibinigay nila.</li>
<li>Pindutin ang Susunod. Ilagay ang pangalan ng paaralan o organisasyon, ang petsa at ang pipirma. Palitan ang pangalan ng event sa linya.</li>
<li>Tingnan ang preview, tapos i-download ang PDF o i-print.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_TL}</p>

<h2 id="wording">2. Wording na puwedeng kopyahin</h2>
{ex('English', ['Certificate of Appreciation', 'This certificate is gratefully presented to', '<i>[Sponsor]</i>', 'in grateful appreciation of your generous gift of [ibinigay] to our Back-to-School Drive 2026'])}
{ex('Para sa event sponsor', ['Certificate of Appreciation', 'This certificate is presented to', '<i>[Sponsor]</i>', 'for your generous sponsorship of [ibinigay] for our Fun Run for a Cause 2026'])}
{ex('Tagalog', ['Sertipiko ng Pasasalamat', 'Ang sertipikong ito ay buong-pasasalamat na ipinagkakaloob kay', '<i>[Sponsor]</i>', 'bilang pasasalamat sa inyong bukas-palad na pagbibigay ng [ibinigay] para sa aming Back-to-School Drive 2026'])}
<p>Napapalitan ng tina-type ninyo ang [ibinigay], gaya ng “200 school kits” o “the sound system.”</p>
{WORDING_TL}

<h2 id="tips">3. Tips sa pagbibigay</h2>
<ul>
<li><b>Itanong kung paano gustong nakasulat ang pangalan,</b> lalo na sa kumpanya. May mga donor din na ayaw magpakilala; igalang iyon at huwag silang isama sa public na awarding.</li>
<li><b>Kung pera ang ibinigay,</b> puwedeng hindi na isulat ang halaga. “Your generous support” ay sapat na.</li>
<li><b>Ibigay sa programa o personal na dalhin,</b> kasama ang litrato ng activity kung mayroon.</li>
<li><b>Ipadala ang PDF</b> sa sponsor na wala sa event.</li>
</ul>

<h2 id="resibo">4. Hindi ito official receipt</h2>
<p>Pasasalamat ang certificate of appreciation, hindi official receipt o patunay ng donasyon para sa tax. Kung kailangan ng donor ng papeles para sa tax, tanungin ang accountant ninyo kung ano ang dapat ibigay.</p>
<p>Sinasabi ng 2 Corinthians 9:7, “God loveth a cheerful giver.”[[2cor97]] At sa Acts 20:35, “It is more blessed to give than to receive.”[[acts2035]] Kaya angkop na pasalamatan nang maayos ang mga nagbibigay.</p>
{rel([('/guides/volunteer-certificate-of-appreciation/', 'Certificate para sa volunteers', 'Pasasalamat sa naglingkod'), ('/guides/teachers-day-certificate-of-appreciation/', 'Teachers’ Day certificate', 'Pasasalamat sa teachers')])}
''',
 faq=[('Ano ang isinusulat sa certificate ng sponsor?', 'Ang pangalan ng sponsor, ang ibinigay nila o ang sinuportahan, ang event, ang petsa at ang pirma ng officer o principal.'),
      ('Kailangan bang isulat ang halaga ng donasyon?', 'Hindi kailangan. Mas maganda pa ngang hindi isulat ang halaga ng pera; sapat na ang “generous support.”'),
      ('Puwede bang gamitin ito bilang resibo ng donasyon?', 'Hindi. Pasasalamat lang ito. Tanungin ang accountant ninyo kung kailangan ng donor ng papeles para sa tax.'),
      faq_free(True), faq_private(True)]),
en=dict(
 title='Certificate of Appreciation for Sponsors and Donors: Wording and Free Maker | Guide',
 desc='A certificate of appreciation for sponsors and donors of a school, NGO or event: wording that names what they gave, and a free maker.',
 small='Guide · Sponsors and donors',
 h1='Certificate for sponsors and donors: wording of thanks',
 lead='For schools, NGOs, barangays and event organizers. Type the sponsors and what each one gave, then download the certificates right here.',
 maker='Certificate Maker: sponsors and donors',
 srcnote='The verses in this guide are from the Bible (King James Version).', foot=FOOT['en'],
 toc=[('make', 'Make it now'), ('wording', 'Wording'), ('tips', 'Tips'), ('receipt', 'Not a receipt'), ('faq', 'FAQ'), ('sources', 'Sources')],
 body=f'''<p>For a Brigada Eskwela, back-to-school drive, fun run or outreach, sponsors and donors make a big difference. A certificate of appreciation that names exactly what they gave is thanks they can display or keep.</p>

<h2 id="make">1. Make the certificates right here</h2>
<ol>
<li>Type the sponsor’s name (a person, family or company), and what they gave in the box beside it.</li>
<li>Tap Next. Add the school or organization name, the date and who will sign. Change the event name in the line.</li>
<li>Check the preview, then download the PDF or print.</li>
</ol>
{{MAKER}}
<p class="note">{NOTE_EN}</p>

<h2 id="wording">2. Wording you can copy</h2>
{ex('For a gift', ['Certificate of Appreciation', 'This certificate is gratefully presented to', '<i>[Sponsor]</i>', 'in grateful appreciation of your generous gift of [what they gave] to our Back-to-School Drive 2026'])}
{ex('For an event sponsor', ['Certificate of Appreciation', 'This certificate is presented to', '<i>[Sponsor]</i>', 'for your generous sponsorship of [what they gave] for our Fun Run for a Cause 2026'])}
<p>[What they gave] is replaced by what you type, such as “200 school kits” or “the sound system.”</p>
{WORDING_EN}

<h2 id="tips">3. Tips for giving them</h2>
<ul>
<li><b>Ask how they want their name written,</b> especially companies. Some donors prefer not to be named; respect that and leave them out of a public awarding.</li>
<li><b>If the gift was money,</b> you can leave out the amount. “Your generous support” is enough.</li>
<li><b>Give it at the program or deliver it in person,</b> with a photo of the activity if you have one.</li>
<li><b>Send the PDF</b> to sponsors who could not attend.</li>
</ul>

<h2 id="receipt">4. It is not an official receipt</h2>
<p>A certificate of appreciation is thanks, not an official receipt or proof of donation for taxes. If a donor needs papers for taxes, ask your accountant what to issue.</p>
<p>2 Corinthians 9:7 says, “God loveth a cheerful giver.”[[2cor97]] And Acts 20:35 says, “It is more blessed to give than to receive.”[[acts2035]] So it is fitting to thank givers well.</p>
{rel([('/guides/en/volunteer-certificate-of-appreciation/', 'Certificate for volunteers', 'Thanking those who served'), ('/guides/en/teachers-day-certificate-of-appreciation/', 'Teachers’ Day certificate', 'Thanking teachers')])}
''',
 faq=[('What goes on a sponsor certificate?', 'The sponsor’s name, what they gave or supported, the event, the date and the signature of an officer or the principal.'),
      ('Should I write the amount donated?', 'No need. It is often better to leave out a money amount; “generous support” is enough.'),
      ('Can this be used as a donation receipt?', 'No. It is only a thank-you. Ask your accountant if a donor needs papers for taxes.'),
      faq_free(False), faq_private(False)]))

MORE = [SPEAKER, EMPLOYEE, TRAINING, TEACHERS, VOLUNTEERS, SPONSORS]
