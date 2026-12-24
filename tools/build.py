#!/usr/bin/env python3
"""Builds every certificate page from tools/template.html.
Run from the repository root:  python3 tools/build.py
To add a certificate type, add an entry to TYPES and run again."""
import json, html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cert_tl import TL as CERT_TL, COMMON_FAQ_TL, HOW_TL

B = 'https://agapay.dunong.org'
TODAY = '2026-12-08'
TODAY_LONG = 'December 8, 2026'

# Site settings. Fill these in, then run this script again.
FEEDBACK_URL = ''          # e.g. the Facebook page link. Empty hides the "Send feedback" link.
FEEDBACK_NAME = 'our Facebook page'
ANALYTICS_TOKEN = '77a8cf904a3b4189ab30166551de8e02'       # Cloudflare Web Analytics token. Empty adds no analytics.

def footer():
    fb = f' \u00b7 <a href="{html.escape(FEEDBACK_URL)}" rel="noopener">Send feedback</a>' if FEEDBACK_URL else ''
    return f'<footer class="lfoot" style="padding:22px max(4vw,16px);text-align:center;font-size:15px"><a href="/" style="font-weight:600">Dunong Agapay</a> \u00b7 <a href="/guides/" style="font-weight:600" data-tl="Mga gabay">Guides</a> \u00b7 <a href="/privacy/" style="font-weight:600">Privacy</a>{fb}</footer>'


# Google Sheets templates (owner's Drive, "anyone with the link can view"; the site links to /copy)
TPL_CHILDREN = '1VmdnEQUWjoCFvv0hmo4AIvjUkwkFSkllcPqyFBEWg3k'
TPL_GENERAL = '1cbCTpXYni8UplKbNfSMRym94KPZOOqMV4hsBKtI75o8'
def tpl_copy(i): return f'https://docs.google.com/spreadsheets/d/{i}/copy'
SHEET_ICON = ('<svg class="tplx-ic" viewBox="0 0 64 64" aria-hidden="true"><rect x="4" y="4" width="56" height="56" rx="14" fill="#e3c786"/>'
  '<rect x="16" y="11" width="32" height="42" rx="4" fill="#fff"/><rect x="16" y="11" width="32" height="10" rx="4" fill="#1f7a4d"/><rect x="16" y="17" width="32" height="4" fill="#1f7a4d"/>'
  '<path d="M16 29h32M16 37h32M16 45h32M27 21v32M38 21v32" stroke="#9fc9b0" stroke-width="1.6"/>'
  '<path d="M44 44l2.2 4.5 5 .7-3.6 3.5.8 5-4.4-2.4-4.4 2.4.8-5-3.6-3.5 5-.7z" fill="#3a2e12" stroke="#fff" stroke-width="1.2"/></svg>')
def tpl_block():
    return ('<section class="tplx" aria-labelledby="tplx-h"><style>'
      '.tplx{padding:clamp(20px,3vw,32px) max(4vw,16px);border-top:1px solid rgba(127,140,150,.28);font:16px/1.5 Outfit,system-ui,sans-serif;color:inherit}'
      '.tplx-in{max-width:1100px;margin:0 auto;display:flex;gap:18px 22px;align-items:flex-start;padding:20px 22px;border-radius:18px;border:2px solid #e3c786;background:rgba(227,199,134,.12)}'
      '.tplx-ic{width:64px;height:64px;flex:none}.tplx-t{flex:1}'
      '.tplx h2{margin:0 0 4px;font-size:clamp(21px,2.6vw,26px);line-height:1.15}'
      '.tplx p{margin:0;opacity:.88;max-width:62ch}'
      '.tplx-b{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0 8px}'
      '.tplx-b a{display:inline-flex;align-items:center;gap:8px;min-height:46px;padding:8px 18px;border-radius:999px;background:#e3c786;color:#2b2414!important;font-weight:700;text-decoration:none}'
      '.tplx-b a:hover{background:#ecd59f}.tplx-b a span{font-weight:500;opacity:.8}'
      '.tplx .tplx-s{font-size:14px}.tplx .tplx-s a{color:inherit;font-weight:600}'
      '@media(max-width:560px){.tplx-in{flex-direction:column}}@media print{.tplx{display:none!important}}'
      '</style><div class="tplx-in">' + SHEET_ICON + '<div class="tplx-t">'
      '<h2 id="tplx-h" data-tl="Libreng Google Sheets templates">Free Google Sheets templates</h2>'
      '<p data-tl="Handang listahan para sa registration, attendance, IDs, certificates at raffles. Gumawa ng sariling kopya sa isang click. Tugma ang columns sa bawat tool ng Dunong Agapay, kaya diretsong maii-import ang napunang listahan sa ID Maker, Certificate Maker at Raffle Draw Maker.">Ready-made lists for registration, attendance, IDs, certificates and raffles. Make your own copy in one click. The columns match every Dunong Agapay tool, so a filled-in list imports straight into the ID Maker, Certificate Maker and Raffle Draw Maker.</p>'
      f'<div class="tplx-b"><a href="{tpl_copy(TPL_CHILDREN)}" target="_blank" rel="noopener" data-tl="Listahan ng mga bata <span>Gumawa ng kopya</span>">Children’s list <span>Make a copy</span></a>'
      f'<a href="{tpl_copy(TPL_GENERAL)}" target="_blank" rel="noopener" data-tl="Pangkalahatang listahan, lahat ng edad <span>Gumawa ng kopya</span>">General list, all ages <span>Make a copy</span></a></div>'
      '<p class="tplx-s"><a href="/templates/" data-tl="Paano gamitin">How to use them</a> · Excel: <a href="/register/templates/registration-list-children.xlsx" download data-tl="mga bata">children</a>, <a href="/register/templates/registration-list-general.xlsx" download data-tl="pangkalahatan">general</a></p>'
      '</div></div></section>')

def analytics():
    if not ANALYTICS_TOKEN: return ''
    return "<script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='" + json.dumps({'token': ANALYTICS_TOKEN}) + "'></script>"

T = open('tools/template.html', encoding='utf-8').read()

def kjv(text, ref):
    return f'\u201c{text}\u201d\n{ref} (KJV)'

V = {
 'gal327': kjv('For as many of you as have been baptized into Christ have put on Christ.', 'Galatians 3:27'),
 'mk1616': kjv('He that believeth and is baptized shall be saved.', 'Mark 16:16'),
 'rom64': kjv('Therefore we are buried with him by baptism into death: that like as Christ was raised up from the dead by the glory of the Father, even so we also should walk in newness of life.', 'Romans 6:4'),
 'mt2819': kjv('Go ye therefore, and teach all nations, baptizing them in the name of the Father, and of the Son, and of the Holy Ghost.', 'Matthew 28:19'),
 'sam127': kjv('For this child I prayed; and the LORD hath given me my petition which I asked of him.', '1 Samuel 1:27'),
 'pr226': kjv('Train up a child in the way he should go: and when he is old, he will not depart from it.', 'Proverbs 22:6'),
 'mk1014': kjv('Suffer the little children to come unto me, and forbid them not: for of such is the kingdom of God.', 'Mark 10:14'),
 'tim215': kjv('Study to shew thyself approved unto God, a workman that needeth not to be ashamed, rightly dividing the word of truth.', '2 Timothy 2:15'),
 'ps119': kjv('Thy word is a lamp unto my feet, and a light unto my path.', 'Psalm 119:105'),
 'gal69': kjv('And let us not be weary in well doing: for in due season we shall reap, if we faint not.', 'Galatians 6:9'),
 'col323': kjv('And whatsoever ye do, do it heartily, as to the Lord, and not unto men.', 'Colossians 3:23'),
 'cor1558': kjv('Your labour is not in vain in the Lord.', '1 Corinthians 15:58'),
 'eph219': kjv('Now therefore ye are no more strangers and foreigners, but fellowcitizens with the saints, and of the household of God.', 'Ephesians 2:19'),
 'ps1221': kjv('I was glad when they said unto me, Let us go into the house of the LORD.', 'Psalm 122:1'),
 'mk109': kjv('What therefore God hath joined together, let not man put asunder.', 'Mark 10:9'),
 'ecc412': kjv('A threefold cord is not quickly broken.', 'Ecclesiastes 4:12'),
 'pr35': kjv('Trust in the LORD with all thine heart; and lean not unto thine own understanding.', 'Proverbs 3:5'),
 'mt514': kjv('Ye are the light of the world.', 'Matthew 5:14'),
 'php13': kjv('I thank my God upon every remembrance of you.', 'Philippians 1:3'),
 'th513': kjv('And to esteem them very highly in love for their work\u2019s sake.', '1 Thessalonians 5:13'),
 'heb137': kjv('Remember them which have the rule over you, who have spoken unto you the word of God.', 'Hebrews 13:7'),
 'col316': kjv('Let the word of Christ dwell in you richly in all wisdom.', 'Colossians 3:16'),
 'ps11911': kjv('Thy word have I hid in mine heart, that I might not sin against thee.', 'Psalm 119:11'),
 'tim414': kjv('Neglect not the gift that is in thee, which was given thee by prophecy, with the laying on of the hands of the presbytery.', '1 Timothy 4:14'),
 'tim42': kjv('Preach the word; be instant in season, out of season; reprove, rebuke, exhort with all longsuffering and doctrine.', '2 Timothy 4:2'),
 'act133': kjv('And when they had fasted and prayed, and laid their hands on them, they sent them away.', 'Acts 13:3'),
 'tim31': kjv('If a man desire the office of a bishop, he desireth a good work.', '1 Timothy 3:1'),
}

PASTOR = {'n': 'Rev. Antonio Cruz', 't': 'Senior Pastor'}

# Wording for step 3 of Simple mode. The template's own wording is for a church;
# pages that are not only for churches use TX_ANY, and church guides on those pages use TX_CHURCH.
def _tx(en, tl):
    keys = ('d3', 's3', 'org', 'orgPh', 'logoBtn', 'sgTitle')
    return dict(en=dict(zip(keys, en)), tl=dict(zip(keys, tl)))
TX_CHURCH = _tx(('Church', 'Church and signers', 'Name of your church', 'e.g. Grace Bible Church', 'Add church logo (optional)', 'Title, e.g. Pastor'),
                ('Simbahan', 'Simbahan at pipirma', 'Pangalan ng inyong simbahan', 'hal. Grace Bible Church', 'Maglagay ng logo (optional)', 'Titulo, hal. Pastor'))
TX_ANY = _tx(('Group', 'Organization and signers', 'Name of your church, school or organization', 'e.g. Grace Bible Church or San Isidro Elementary School', 'Add logo (optional)', 'Title, e.g. Pastor or Principal'),
             ('Grupo', 'Grupo at pipirma', 'Pangalan ng church, school o organisasyon', 'hal. Grace Bible Church o San Isidro Elementary School', 'Maglagay ng logo (optional)', 'Titulo, hal. Pastor o Principal'))

# Named presets for guides that show the maker in a frame: /certificate/?embed=1&preset=<name>
GUIDE_PRESETS = {
 'christmas-awards': dict(tx=TX_CHURCH, 
  values=dict(title='Certificate of Award', pres='This certificate is proudly awarded to',
   ach='as {2} during our Christmas Fellowship 2026',
   extra=kjv('Glory to God in the highest, and on earth peace, good will toward men.', 'Luke 2:14'),
   names='Juan Dela Cruz | Best in Christmas Costume\nMaria Santos | Most Creative Gift Wrapper\nJose Reyes | Best Noche Buena Dish',
   border='christmas', bc='#1d5e34', bg='#fffdf7',
   signers=[{'n': 'Rev. Antonio Cruz', 't': 'Senior Pastor'}, {'n': 'Ana Lopez', 't': 'Christmas Program Chair'}]),
  st=dict(title={'c': '#a3201c'}, org={'c': '#1d5e34'}, name={'c': '#1d5e34'}, extra={'f': 'EB Garamond', 's': 14, 'c': '#a3201c', 'w': 400, 'i': 1}),
  extraLabel='Bible verse or greeting',
  simple=[dict(k='ach', en='Event line', tl='Linya ng event'), dict(k='extra', en='Bible verse or greeting', tl='Bible verse o pagbati')],
  detail=dict(en='Award', tl='Award', ph=dict(en='e.g. Best in Christmas Costume', tl='hal. Best in Christmas Costume')),
  titleOpts=['Certificate of Award', 'Certificate of Recognition', 'Certificate of Appreciation', 'Sertipiko ng Parangal', 'Sertipiko ng Pagkilala'],
  presOpts=['This certificate is proudly awarded to', 'This certificate is presented to', 'Ang sertipikong ito ay buong-galak na iginagawad kay'],
  achOpts=['as {2} during our Christmas Fellowship 2026', 'for being named {2} at our Christmas Party 2026',
   'in recognition of being {2} at our Christmas Program 2026',
   'bilang {2} sa aming Christmas Fellowship 2026', 'sa pagkapanalo bilang {2} sa aming Christmas Party 2026'],
  extraOpts=[kjv('Glory to God in the highest, and on earth peace, good will toward men.', 'Luke 2:14'),
   kjv('For unto you is born this day in the city of David a Saviour, which is Christ the Lord.', 'Luke 2:11'),
   kjv('Thanks be unto God for his unspeakable gift.', '2 Corinthians 9:15'),
   'Merry Christmas and a blessed New Year!', 'Maligayang Pasko at Manigong Bagong Taon!']),
}

TX_SCHOOL = _tx(('School', 'School and signers', 'Name of your school', 'e.g. San Isidro Elementary School', 'Add school logo (optional)', 'Title, e.g. Principal'),
                ('Paaralan', 'Paaralan at pipirma', 'Pangalan ng paaralan', 'hal. San Isidro Elementary School', 'Maglagay ng logo (optional)', 'Titulo, hal. Principal'))
TX_COMPANY = _tx(('Company', 'Company and signers', 'Name of your company or office', 'e.g. Bayanihan Trading Corp.', 'Add company logo (optional)', 'Title, e.g. HR Manager'),
                 ('Kumpanya', 'Kumpanya at pipirma', 'Pangalan ng kumpanya o opisina', 'hal. Bayanihan Trading Corp.', 'Maglagay ng logo (optional)', 'Titulo, hal. HR Manager'))
TX_GROUP = _tx(('Group', 'Organization and signers', 'Name of your school or organization', 'e.g. Kapit-Bisig Foundation', 'Add logo (optional)', 'Title, e.g. President'),
               ('Grupo', 'Organisasyon at pipirma', 'Pangalan ng paaralan o organisasyon', 'hal. Kapit-Bisig Foundation', 'Maglagay ng logo (optional)', 'Titulo, hal. President'))
TX_HOST = _tx(('Host', 'Host and signers', 'School, company or church', 'e.g. San Isidro Elementary School', 'Add logo (optional)', 'Title, e.g. Principal or Pastor'),
              ('Host', 'Host at pipirma', 'Pangalan ng school, kumpanya o church', 'hal. San Isidro Elementary School', 'Maglagay ng logo (optional)', 'Titulo, hal. Principal o Pastor'))

SEMINAR_GUIDES = {
 'resource-speaker': dict(
  values=dict(title='Certificate of Appreciation', pres='This certificate is gratefully presented to',
   ach='for sharing knowledge and expertise on \u201c{2}\u201d as resource speaker in the', extra='Teachers\u2019 In-Service Training 2026',
   names='Dr. Maria Santos | Classroom Management\nEngr. Jose Reyes | Disaster Preparedness',
   signers=[{'n': 'Ana Lopez', 't': 'Training Coordinator'}, {'n': 'Dr. Ramon Cruz', 't': 'School Principal'}]),
  extraLabel='Seminar or training title',
  simple=[dict(k='extra', en='Seminar or training title', tl='Pamagat ng seminar o training'), dict(k='ach', en='Speaker line', tl='Linya para sa speaker')],
  detail=dict(en='Topic', tl='Topic', ph=dict(en='e.g. Classroom Management', tl='hal. Classroom Management')),
  titleOpts=['Certificate of Appreciation', 'Certificate of Recognition', 'Sertipiko ng Pasasalamat'],
  presOpts=['This certificate is gratefully presented to', 'This certificate is presented to', 'Ang sertipikong ito ay buong-pasasalamat na ipinagkakaloob kay'],
  achOpts=['for sharing knowledge and expertise on \u201c{2}\u201d as resource speaker in the',
   'for serving as resource speaker on \u201c{2}\u201d during the',
   'for generously giving time and expertise as resource speaker on \u201c{2}\u201d in the',
   'bilang pasasalamat sa pagbabahagi ng kaalaman tungkol sa \u201c{2}\u201d bilang resource speaker sa'],
  extraOpts=['Teachers\u2019 In-Service Training 2026', 'Learning Action Cell (LAC) Session', 'Leadership Seminar 2026', 'Youth Leaders\u2019 Training 2026'],
  tx=TX_HOST),
 'company-training': dict(
  values=dict(title='Certificate of Training', pres='This is to certify that',
   ach='has successfully completed the in-house training on', extra='Customer Service Excellence',
   names='Juan Dela Cruz\nMaria Santos\nJose Reyes',
   signers=[{'n': 'Ana Lopez', 't': 'HR Manager'}, {'n': 'Ramon Cruz', 't': 'General Manager'}]),
  extraLabel='Training title',
  simple=[dict(k='extra', en='Training title', tl='Pamagat ng training'), dict(k='ach', en='Training line', tl='Linya ng training')],
  titleOpts=['Certificate of Training', 'Certificate of Completion', 'Certificate of Attendance', 'Certificate of Participation'],
  presOpts=['This is to certify that', 'This certificate is awarded to'],
  achOpts=['has successfully completed the in-house training on', 'has attended the one-day training on',
   'has completed eight (8) hours of training on', 'ay matagumpay na nakatapos ng in-house training tungkol sa'],
  extraOpts=['Customer Service Excellence', 'Workplace Safety and First Aid', 'Food Safety and Sanitation', 'Basic Bookkeeping for Small Business'],
  tx=TX_COMPANY),
 'participation-tl': dict(
  values=dict(title='Sertipiko ng Pakikilahok', pres='Ang sertipikong ito ay ipinagkakaloob kay',
   ach='bilang pagkilala sa aktibong pakikilahok sa', extra='Seminar sa Pagpapatibay ng Pamilya 2026',
   names='Juan Dela Cruz\nMaria Santos\nJose Reyes',
   signers=[{'n': 'Ana Lopez', 't': 'Seminar Coordinator'}, PASTOR]),
  extraLabel='Pamagat ng seminar o event',
  simple=[dict(k='extra', en='Seminar or event title', tl='Pamagat ng seminar o event'), dict(k='ach', en='Participation line', tl='Linya ng pakikilahok')],
  titleOpts=['Sertipiko ng Pakikilahok', 'Sertipiko ng Pagdalo', 'Certificate of Participation', 'Certificate of Attendance'],
  presOpts=['Ang sertipikong ito ay ipinagkakaloob kay', 'Ito ay nagpapatunay na si', 'This certificate is awarded to'],
  achOpts=['bilang pagkilala sa aktibong pakikilahok sa', 'sa pagdalo at buong-pusong pakikilahok sa',
   'bilang pasasalamat sa pakikilahok bilang volunteer sa', 'sa matagumpay na pagtatapos ng', 'for actively participating in the'],
  extraOpts=['Seminar sa Pagpapatibay ng Pamilya 2026', 'Community Outreach at Feeding Program 2026', 'Youth Camp 2026',
   'Leadership Training 2026', 'Medical and Dental Mission 2026'],
  tx=TX_HOST),
}

RECOGNITION_GUIDES = {
 'employee-of-the-month': dict(
  values=dict(title='Certificate of Recognition', pres='This certificate is proudly presented to',
   ach='as {2} for December 2026, in recognition of outstanding work and dedication', extra='',
   names='Maria Santos | Employee of the Month\nJose Reyes | Best in Customer Service\nLiza Tan | Perfect Attendance',
   bc='#1f5f8b', signers=[{'n': 'Ana Lopez', 't': 'HR Manager'}, {'n': 'Ramon Cruz', 't': 'General Manager'}]),
  st=dict(name={'c': '#1f3b57'}),
  extraLabel='Event or company motto',
  simple=[dict(k='ach', en='Award line', tl='Linya ng award')],
  detail=dict(en='Award', tl='Award', ph=dict(en='e.g. Employee of the Month', tl='hal. Employee of the Month')),
  titleOpts=['Certificate of Recognition', 'Certificate of Achievement', 'Certificate of Excellence', 'Sertipiko ng Pagkilala'],
  presOpts=['This certificate is proudly presented to', 'This certificate is awarded to', 'Ang sertipikong ito ay ipinagkakaloob kay'],
  achOpts=['as {2} for December 2026, in recognition of outstanding work and dedication',
   'for being named {2} for the year 2026', 'in recognition of {2} and faithful service to the company',
   'bilang {2} ngayong Disyembre 2026, bilang pagkilala sa mahusay na trabaho at malasakit'],
  extraOpts=['Year-End Recognition Night 2026', 'Company Anniversary 2026'],
  tx=TX_COMPANY),
 'recognition-tl': dict(
  values=dict(title='Sertipiko ng Pagkilala', pres='Ang sertipikong ito ay ipinagkakaloob kay',
   ach='bilang pagkilala sa pagkamit ng {2} sa Ikalawang Markahan ng Taong Panuruan 2026\u20132027', extra='',
   names='Maria Santos | With Highest Honors\nPaolo Garcia | With High Honors\nLiza Tan | With Honors', bc='#b08d3c',
   signers=[{'n': 'Ana Lopez', 't': 'Gurong Tagapayo'}, {'n': 'Dr. Ramon Cruz', 't': 'Punong-guro'}]),
  extraLabel='Bible verse o event',
  simple=[dict(k='ach', en='Award line', tl='Linya ng award')],
  detail=dict(en='Award', tl='Award o karangalan', ph=dict(en='e.g. With Honors', tl='hal. With Honors')),
  titleOpts=['Sertipiko ng Pagkilala', 'Sertipiko ng Karangalan', 'Certificate of Recognition'],
  presOpts=['Ang sertipikong ito ay ipinagkakaloob kay', 'Ang sertipikong ito ay buong-pagmamalaking iginagawad kay', 'This certificate is awarded to'],
  achOpts=['bilang pagkilala sa pagkamit ng {2} sa Ikalawang Markahan ng Taong Panuruan 2026\u20132027',
   'bilang pagkilala sa pagiging {2} sa Taong Panuruan 2026\u20132027', 'bilang pagkilala sa natatanging husay sa {2}',
   'bilang pagkilala sa pinakamalaking pag-unlad sa pagbasa', 'for earning {2} in the Second Quarter of School Year 2026\u20132027'],
  extraOpts=['Araw ng Pagkilala 2027', V['col323'], V['pr35']],
  tx=TX_SCHOOL),
}

APPRECIATION_GUIDES = {
 'teachers-day': dict(
  values=dict(title='Certificate of Appreciation', pres='This certificate is gratefully presented to',
   ach='for your dedication, patience and care in teaching and guiding our learners',
   extra='National Teachers\u2019 Day \u00b7 October 5, 2027', names='Mrs. Ana Lopez\nMr. Paolo Garcia\nMs. Liza Tan',
   signers=[{'n': 'Dr. Ramon Cruz', 't': 'School Principal'}, {'n': 'Maria Santos', 't': 'PTA President'}]),
  extraLabel='Event or verse',
  simple=[dict(k='ach', en='What are you thanking them for?', tl='Para saan ang pasasalamat?'), dict(k='extra', en='Event or verse', tl='Event o verse')],
  titleOpts=['Certificate of Appreciation', 'Certificate of Recognition', 'Sertipiko ng Pasasalamat'],
  presOpts=['This certificate is gratefully presented to', 'This certificate is presented to', 'Ang sertipikong ito ay buong-pasasalamat na ipinagkakaloob kay'],
  achOpts=['for your dedication, patience and care in teaching and guiding our learners',
   'for faithfully serving as class adviser and for your love for our learners',
   'for your years of dedicated service to our learners and our school',
   'bilang pasasalamat sa inyong sipag, tiyaga at malasakit sa pagtuturo at paggabay sa aming mga anak'],
  extraOpts=['National Teachers\u2019 Day \u00b7 October 5, 2027', 'Happy Teachers\u2019 Day!',
   kjv('Train up a child in the way he should go: and when he is old, he will not depart from it.', 'Proverbs 22:6')],
  tx=TX_SCHOOL),
 'volunteers': dict(
  values=dict(title='Certificate of Appreciation', pres='This certificate is gratefully presented to',
   ach='for your selfless time and service as {2} in our community programs this 2026', extra='Volunteer Appreciation Night 2026',
   names='Juan Dela Cruz | Relief Packing Volunteer\nMaria Santos | Feeding Program Volunteer\nJose Reyes | Medical Mission Volunteer',
   signers=[{'n': 'Ana Lopez', 't': 'Volunteer Coordinator'}, {'n': 'Ramon Cruz', 't': 'President'}]),
  extraLabel='Event or verse',
  simple=[dict(k='ach', en='What are you thanking them for?', tl='Para saan ang pasasalamat?'), dict(k='extra', en='Event or verse', tl='Event o verse')],
  detail=dict(en='Volunteer role', tl='Volunteer role', ph=dict(en='e.g. Relief Packing Volunteer', tl='hal. Relief Packing Volunteer')),
  titleOpts=['Certificate of Appreciation', 'Certificate of Recognition', 'Sertipiko ng Pasasalamat'],
  presOpts=['This certificate is gratefully presented to', 'This certificate is presented to', 'Ang sertipikong ito ay buong-pasasalamat na ipinagkakaloob kay'],
  achOpts=['for your selfless time and service as {2} in our community programs this 2026',
   'for faithfully serving as {2} during our relief operations',
   'for generously giving your time and skills as {2}',
   'bilang pasasalamat sa inyong paglilingkod bilang {2} sa aming community programs ngayong 2026'],
  extraOpts=['Volunteer Appreciation Night 2026', 'Thank you for giving your time and your heart.',
   kjv('And let us not be weary in well doing: for in due season we shall reap, if we faint not.', 'Galatians 6:9')],
  tx=TX_GROUP),
 'sponsors': dict(
  values=dict(title='Certificate of Appreciation', pres='This certificate is gratefully presented to',
   ach='in grateful appreciation of your generous gift of {2} to our Back-to-School Drive 2026', extra='',
   names='ABC Hardware | 200 school kits\nSantos Family | 100 pairs of school shoes\nBayanihan Trading Corp. | 50 school chairs',
   signers=[{'n': 'Ana Lopez', 't': 'Project Chair'}, {'n': 'Dr. Ramon Cruz', 't': 'School Principal'}]),
  extraLabel='Event or verse',
  simple=[dict(k='ach', en='What are you thanking them for?', tl='Para saan ang pasasalamat?')],
  detail=dict(en='What they gave', tl='Ibinigay', ph=dict(en='e.g. 200 school kits', tl='hal. 200 school kits')),
  titleOpts=['Certificate of Appreciation', 'Certificate of Gratitude', 'Sertipiko ng Pasasalamat'],
  presOpts=['This certificate is gratefully presented to', 'This certificate is presented to', 'Ang sertipikong ito ay buong-pasasalamat na ipinagkakaloob kay'],
  achOpts=['in grateful appreciation of your generous gift of {2} to our Back-to-School Drive 2026',
   'for your generous sponsorship of {2} for our Fun Run for a Cause 2026',
   'for your faithful support of our feeding program through {2}',
   'bilang pasasalamat sa inyong bukas-palad na pagbibigay ng {2} para sa aming Back-to-School Drive 2026'],
  extraOpts=['Thank you for helping our learners.', 'Salamat sa inyong pagmamalasakit.',
   kjv('God loveth a cheerful giver.', '2 Corinthians 9:7')],
  tx=TX_GROUP),
 'church-thanks-tl': dict(tx=TX_CHURCH, 
  values=dict(title='Sertipiko ng Pasasalamat', pres='Ang sertipikong ito ay buong-pasasalamat na ipinagkakaloob kay',
   ach='bilang pasasalamat sa inyong tapat na paglilingkod sa {2} ngayong 2026', extra=V['php13'],
   names='Juan Dela Cruz | Music Ministry\nMaria Santos | Medical Mission\nJose Reyes | Christmas Outreach', bc='#2f6f6e',
   signers=[PASTOR, {'n': 'Ana Lopez', 't': 'Church Secretary'}]),
  extraLabel='Bible verse o event',
  simple=[dict(k='ach', en='What are you thanking them for?', tl='Para saan ang pasasalamat?'), dict(k='extra', en='Bible verse or event', tl='Bible verse o event')],
  detail=dict(en='Ministry or event', tl='Ministry o event', ph=dict(en='e.g. Music Ministry', tl='hal. Music Ministry')),
  titleOpts=['Sertipiko ng Pasasalamat', 'Sertipiko ng Pagkilala', 'Certificate of Appreciation'],
  presOpts=['Ang sertipikong ito ay buong-pasasalamat na ipinagkakaloob kay', 'Ang sertipikong ito ay ipinagkakaloob kay', 'This certificate is gratefully presented to'],
  achOpts=['bilang pasasalamat sa inyong tapat na paglilingkod sa {2} ngayong 2026',
   'bilang pasasalamat sa inyong bukas-palad na suporta sa {2}',
   'bilang pasasalamat sa inyong oras, talento at pagmamalasakit sa {2}',
   'bilang pasasalamat sa pagbabahagi ng Salita ng Diyos sa {2}',
   'in grateful appreciation of your faithful service in the {2}'],
  extraOpts=[V['php13'], V['gal69'], V['cor1558'], 'Salamat sa inyong paglilingkod!']),
 'pastor-appreciation': dict(tx=TX_CHURCH, 
  values=dict(title='Certificate of Appreciation', pres='This certificate is lovingly presented to',
   ach='in grateful appreciation of your faithful preaching of the Word, your prayers, and your loving care for our church family',
   extra=V['th513'], names='Ptr. Antonio Cruz', bc='#7a5c2e', border='classic',
   signers=[{'n': 'Ramon Garcia', 't': 'Chairman, Church Council'}, {'n': 'Ana Lopez', 't': 'Church Secretary'}]),
  st=dict(name={'c': '#5e4521'}, extra={'f': 'EB Garamond', 's': 14, 'c': '#7a5c2e', 'w': 400, 'i': 1}),
  extraLabel='Bible verse or event',
  simple=[dict(k='ach', en='What are you thanking your pastor for?', tl='Para saan ang pasasalamat sa pastor?'), dict(k='extra', en='Bible verse or event', tl='Bible verse o event')],
  titleOpts=['Certificate of Appreciation', 'Certificate of Gratitude', 'Certificate of Recognition', 'Sertipiko ng Pasasalamat'],
  presOpts=['This certificate is lovingly presented to', 'With love and gratitude, this is presented to', 'Ang sertipikong ito ay buong-pagmamahal na ipinagkakaloob kay'],
  achOpts=['in grateful appreciation of your faithful preaching of the Word, your prayers, and your loving care for our church family',
   'for twelve years of faithful service as our pastor and shepherd',
   'in grateful appreciation of you and your family\u2019s faithful labor in the Lord among us',
   'bilang pasasalamat sa inyong tapat na pangangaral ng Salita ng Diyos, sa inyong mga panalangin, at sa inyong pag-aalaga sa aming church family'],
  extraOpts=[V['th513'], V['heb137'], V['php13'], 'Pastor Appreciation Sunday \u00b7 October 2027']),
}

VBS_GUIDES = {
 'vbs-awards': dict(
  values=dict(title='Certificate of Achievement', pres='This certificate is proudly presented to',
   ach='as our {2} in Vacation Bible School 2027', extra='Shine Bright: Jesus, the Light of the World',
   names='Ana Reyes | Memory Verse Champion\nCarlo Mendoza | Most Helpful Camper\nBea Villanueva | Perfect Attendance Awardee',
   signers=[{'n': 'Ana Lopez', 't': 'VBS Director'}, PASTOR]),
  extraLabel='VBS theme',
  simple=[dict(k='extra', en='VBS theme', tl='Tema ng VBS'), dict(k='ach', en='Award line', tl='Linya ng award')],
  detail=dict(en='Award', tl='Award', ph=dict(en='e.g. Memory Verse Champion', tl='hal. Memory Verse Champion')),
  titleOpts=['Certificate of Achievement', 'Certificate of Award', 'Certificate of Completion', 'Certificate of Perfect Attendance', 'Sertipiko ng Parangal'],
  presOpts=['This certificate is proudly presented to', 'This certificate is awarded to', 'Ang sertipikong ito ay buong-galak na iginagawad kay'],
  achOpts=['as our {2} in Vacation Bible School 2027', 'for being named {2} in Vacation Bible School 2027',
   'for joyfully completing Vacation Bible School 2027', 'bilang {2} sa aming Vacation Bible School 2027'],
  extraOpts=['Shine Bright: Jesus, the Light of the World', 'God\u2019s Big Family', 'Jesus, Our Good Shepherd']),
}

SUNDAY_SCHOOL_GUIDES = {
 'sunday-school-awards': dict(
  values=dict(title='Certificate of Achievement', pres='This certificate is presented to',
   ach='in recognition of {2} in Sunday School for the year 2026', extra=V['ps11911'],
   names='Ana Reyes | perfect attendance\nCarlo Mendoza | memorizing 52 Bible verses\nBea Villanueva | faithful service as class helper',
   signers=[{'n': 'Ana Lopez', 't': 'Sunday School Superintendent'}, PASTOR]),
  extraLabel='Bible verse',
  simple=[dict(k='ach', en='Award line', tl='Linya ng award'), dict(k='title', en='Certificate title', tl='Pamagat ng certificate')],
  detail=dict(en='What for', tl='Para saan', ph=dict(en='e.g. perfect attendance', tl='hal. perfect attendance')),
  titleOpts=['Certificate of Achievement', 'Certificate of Recognition', 'Certificate of Perfect Attendance', 'Certificate of Promotion', 'Sertipiko ng Pagkilala'],
  presOpts=['This certificate is presented to', 'This certificate is proudly presented to', 'Ang sertipikong ito ay ipinagkakaloob kay'],
  achOpts=['in recognition of {2} in Sunday School for the year 2026', 'for {2} in Sunday School this year',
   'bilang pagkilala sa {2} sa Sunday School ngayong 2026'],
  extraOpts=[V['ps11911'], V['pr226'], V['ps1221'], V['ps119']]),
}

BIBLE_CLASS_GUIDES = {
 'bible-study-completion': dict(
  values=dict(title='Certificate of Completion', pres='This certificate is proudly presented to',
   ach='for faithfully completing the 12-week Bible study on the Gospel of John', extra=V['tim215'],
   names='Juan Dela Cruz\nMaria Santos\nJose Reyes',
   signers=[{'n': 'Ana Lopez', 't': 'Bible Study Leader'}, PASTOR]),
  extraLabel='Bible verse',
  titleOpts=['Certificate of Completion', 'Certificate of Graduation', 'Sertipiko ng Pagtatapos'],
  presOpts=['This certificate is proudly presented to', 'This is to certify that', 'Ang sertipikong ito ay ipinagkakaloob kay'],
  achOpts=['for faithfully completing the 12-week Bible study on the Gospel of John', 'for completing the 13 lessons of our Discipleship Course',
   'for completing the New Believers\u2019 Class', 'for completing the Basic Bible Doctrines Class',
   'sa tapat na pagtatapos ng 12-linggong Bible study sa Ebanghelyo ni Juan', 'sa pagtatapos ng aming Discipleship Course'],
  extraOpts=[V['tim215'], V['col316'], V['ps119'], V['ps11911']]),
}

ORDINATION = dict(title='Certificate of Ordination', pres='This is to certify that',
   ach='having been examined and found qualified, was set apart and ordained to the Gospel Ministry by prayer and the laying on of hands',
   extra=V['tim414'], names='Daniel Reyes', border='classic', bc='#1f3b57',
   signers=[{'n': 'Rev. Samuel Garcia', 't': 'Chairman, Ordaining Council'}, PASTOR, {'n': 'Ana Lopez', 't': 'Church Clerk'}])
ORDINATION_GUIDES = {
 'ordination': dict(values=ORDINATION,
  simple=[dict(k='ach', en='Ordination line', tl='Linya ng ordinasyon'), dict(k='extra', en='Bible verse', tl='Bible verse')]),
}

PARTICIPATION_GUIDES = {
 'participation-events': dict(tx=TX_HOST,
  values=dict(title='Certificate of Participation', pres='This certificate is presented to',
   ach='for participating in the {2} during the', extra='Foundation Day 2027',
   names='Juan Dela Cruz | Quiz Bee\nMaria Santos | Poster-Making Contest\nJose Reyes | 100-Meter Dash',
   signers=[{'n': 'Ana Lopez', 't': 'Event Chairperson'}, {'n': 'Dr. Ramon Cruz', 't': 'School Principal'}]),
  extraLabel='Event',
  simple=[dict(k='extra', en='Event', tl='Event'), dict(k='ach', en='Participation line', tl='Linya ng pakikilahok')],
  detail=dict(en='Contest or activity', tl='Contest o aktibidad', ph=dict(en='e.g. Quiz Bee', tl='hal. Quiz Bee')),
  titleOpts=['Certificate of Participation', 'Certificate of Attendance', 'Sertipiko ng Pakikilahok'],
  presOpts=['This certificate is presented to', 'This certificate is awarded to', 'This is to certify that', 'Ang sertipikong ito ay iginagawad kay'],
  achOpts=['for participating in the {2} during the', 'for joining the {2} and showing excellent sportsmanship during the',
   'has actively participated in the {2} held during the', 'for taking part in the {2} at the',
   'sa pakikilahok sa {2} noong', 'bilang pagkilala sa kanyang pakikilahok sa {2} sa'],
  extraOpts=['Foundation Day 2027', 'Intramurals 2027', 'Science and Math Month 2027', 'Buwan ng Wika 2027', 'Barangay Sports Fest 2027']),
}

COMPLETION_GUIDES = {
 'completion-program': dict(tx=TX_HOST,
  values=dict(title='Certificate of Completion', pres='This is to certify that',
   ach='has successfully completed the 24-hour', extra='Basic Computer Literacy Course',
   names='Juan Dela Cruz\nMaria Santos\nJose Reyes',
   signers=[{'n': 'Ana Lopez', 't': 'Course Facilitator'}, {'n': 'Jose Ramos', 't': 'Program Director'}]),
  extraLabel='Course or program',
  simple=[dict(k='extra', en='Course or program', tl='Course o programa'), dict(k='ach', en='Completion line', tl='Linya ng pagtatapos')],
  titleOpts=['Certificate of Completion', 'Sertipiko ng Pagtatapos', 'Certificate of Training', 'Certificate of Attendance'],
  presOpts=['This is to certify that', 'This certificate is awarded to', 'Ito ay nagpapatunay na si'],
  achOpts=['has successfully completed the 24-hour', 'has successfully completed the',
   'has satisfactorily completed all the requirements of the', 'has completed ten (10) sessions of the',
   'ay matagumpay na nakatapos ng', 'ay matagumpay na nakatapos ng 24 na oras na'],
  extraOpts=['Basic Computer Literacy Course', 'Summer Reading Program 2027', 'Basic Baking and Pastry Training',
   'English Tutorial Program 2026\u20132027', 'Financial Literacy Seminar Series']),
}

TYPES = [
 dict(slug='', path='certificate/', tx=TX_ANY, guides=GUIDE_PRESETS, simple=[dict(k='title', en='Certificate title', tl='Pamagat ng certificate'), dict(k='ach', en='What is it for?', tl='Para saan ito?')], link='Generic Certificate', short='Any certificate', h1='Free Certificate Maker',
  title='Free Certificate Maker (Libreng Sertipiko) for Church, School and Office · Dunong Agapay',
  desc='Free certificate maker for churches, schools and organizations. Type the names, add your logo and signers, then print or download one certificate per person.',
  intro='Fill in the details once, list the names, and get one certificate per person to print or download.',
  about='Use this general maker for any occasion: appreciation, completion, recognition, participation or attendance. Type your own wording or pick from ready-made lines, add your logo and up to four signers, and make a certificate for every name on your list in one go.',
  values={}, extraLabel='Theme, event or Bible verse', extraOpts=[V['ps119'], V['col323'], V['mt514']],
  faq=[]),

 dict(slug='certificate-of-participation', tx=TX_ANY, guides=PARTICIPATION_GUIDES, simple=[dict(k='extra', en='Event or activity', tl='Event o aktibidad'), dict(k='title', en='Certificate title', tl='Pamagat ng certificate')], link='Certificate of Participation', short='Participation', h1='Certificate of Participation Maker',
  title='Free Certificate of Participation Maker (Sertipiko ng Pakikilahok) · Dunong Agapay',
  desc='Make Certificates of Participation for seminars, camps, contests, outreach and school activities, with the event name on its own line. Free, one per name, print or download as PDF.',
  intro='Make Certificates of Participation for everyone who joined your seminar, camp, contest, outreach or school activity.',
  about='For any event where you want to thank everyone who took part: youth camps, seminars, sports fests, contests, outreach and school activities. The event name sits on its own line so it stands out. Use English or Tagalog wording, such as \u201cSertipiko ng Pakikilahok\u201d.',
  values=dict(title='Certificate of Participation', pres='This certificate is presented to',
   ach='for active participation in the', extra='Youth Camp 2026', bc='#5a3e8f', border='deco',
   signers=[{'n': 'Ana Lopez', 't': 'Event Coordinator'}, {'n': 'Jose Ramos', 't': 'President'}]),
  st=dict(extra={'f': 'Montserrat', 's': 22, 'c': '#5a3e8f', 'w': 700, 'i': 0}, title={'c': '#3d2a63'}, name={'c': '#5a3e8f'}),
  extraLabel='Event or activity',
  titleOpts=['Certificate of Participation', 'Certificate of Attendance', 'Certificate of Appreciation', 'Sertipiko ng Pakikilahok', 'Katibayan ng Pakikilahok'],
  presOpts=['This certificate is presented to', 'This certificate is awarded to', 'This is to certify that', 'Ang sertipikong ito ay iginagawad kay'],
  achOpts=['for active participation in the', 'for participating in the', 'has actively participated in the', 'for joining the',
   'sa aktibong pakikilahok sa', 'bilang pagkilala sa kanyang pakikilahok sa'],
  extraOpts=[],
  faq=[('What is a Certificate of Participation for?', 'It thanks and recognizes everyone who took part in an event, such as a seminar, camp, contest, outreach, sports fest or school activity. It shows that they joined, not that they won or finished a course.'),
       ('Can I write it in Tagalog?', 'Yes. Choose \u201cSertipiko ng Pakikilahok\u201d as the title and a Tagalog line such as \u201csa aktibong pakikilahok sa\u201d, or type your own.')]),

 dict(slug='certificate-of-completion', tx=TX_ANY, guides=COMPLETION_GUIDES, simple=[dict(k='extra', en='Course or program', tl='Course o programa'), dict(k='title', en='Certificate title', tl='Pamagat ng certificate')], link='Certificate of Completion', short='Completion', h1='Certificate of Completion Maker',
  title='Free Certificate of Completion Maker (Sertipiko ng Pagtatapos) · Dunong Agapay',
  desc='Make Certificates of Completion for courses, trainings, tutorials, reading programs and Bible studies, with the course name on its own line. Free, one per name, print or download as PDF.',
  intro='Make Certificates of Completion for everyone who finished your course, training, tutorial or program.',
  about='For trainings, short courses, tutorials, reading programs, livelihood seminars and Bible studies. The course or program name sits on its own line, with ready-made wording in English and Tagalog, such as \u201cSertipiko ng Pagtatapos\u201d.',
  values=dict(title='Certificate of Completion', pres='This is to certify that',
   ach='has successfully completed the', extra='Basic Computer Literacy Course', bc='#1d5e34', border='laurel',
   signers=[{'n': 'Ana Lopez', 't': 'Course Facilitator'}, {'n': 'Jose Ramos', 't': 'Program Director'}]),
  st=dict(extra={'f': 'Playfair Display', 's': 22, 'c': '#1d5e34', 'w': 700, 'i': 0}, title={'c': '#1d5e34'}, name={'c': '#7a5a12'}),
  extraLabel='Course or program',
  titleOpts=['Certificate of Completion', 'Certificate of Graduation', 'Certificate of Achievement', 'Sertipiko ng Pagtatapos', 'Katibayan ng Pagtatapos'],
  presOpts=['This is to certify that', 'This certificate is awarded to', 'This certificate is presented to', 'Ito ay nagpapatunay na si'],
  achOpts=['has successfully completed the', 'has satisfactorily completed all the requirements of the', 'for successfully completing the',
   'ay matagumpay na nakatapos ng', 'bilang pagkilala sa matagumpay na pagtatapos ng'],
  extraOpts=[],
  faq=[('What should a Certificate of Completion include?', 'The person\u2019s name, the course or program they finished, the date, the name of your school or organization, and the signatures of the teacher or program head. If your program counts hours, add them to the course line, for example \u201c24-Hour Basic Computer Literacy Course\u201d.'),
       ('Is this the same as the Bible class graduation certificate?', 'For Bible classes and discipleship courses, the Bible Class Graduation page has ready-made church wording and verses. This page is for any course or program.')]),

 dict(slug='baptismal-certificate', old='baptism', link='Baptismal Certificate', short='Baptism', h1='Baptismal Certificate Maker',
  title='Free Baptismal Certificate Maker (Certificate of Baptism, Binyag) · Dunong Agapay',
  desc='Make Certificates of Baptism for your church for free. Type the names of everyone baptized, add a Bible verse, your logo and the officiating minister, then print or download.',
  intro='Make a Certificate of Baptism for everyone baptized on the same day, with a Bible verse, your church logo and the officiating minister.',
  about='A baptism service often has several candidates at once. Type each name on its own line and the maker prepares a matching Certificate of Baptism for every person, with the date and place of the baptism, a verse such as Galatians 3:27 or Romans 6:4, and the signatures of the officiating minister and church secretary. The wording can be changed to fit your church, and Tagalog wording is included.',
  values=dict(title='Certificate of Baptism', pres='This is to certify that',
   ach='was baptized in water in the name of the Father, and of the Son, and of the Holy Spirit, upon confession of faith in the Lord Jesus Christ',
   extra=V['gal327'], border='classic', bc='#3d6e8f',
   signers=[{'n': 'Rev. Antonio Cruz', 't': 'Officiating Minister'}, {'n': 'Ana Lopez', 't': 'Church Secretary'}]),
  st=dict(name={'c': '#2a5b7d'}, extra={'f': 'EB Garamond', 's': 14, 'c': '#3d6e8f', 'w': 400, 'i': 1}, title={'c': '#1f3b57'}),
  extraLabel='Bible verse',
  titleOpts=['Certificate of Baptism', 'Certificate of Water Baptism', 'Baptismal Certificate', 'Sertipiko ng Bautismo'],
  presOpts=['This is to certify that', 'This certifies that', 'Ito ay nagpapatunay na si'],
  achOpts=['was baptized in water in the name of the Father, and of the Son, and of the Holy Spirit, upon confession of faith in the Lord Jesus Christ',
   'was baptized by immersion in obedience to the command of the Lord Jesus Christ',
   'having confessed Jesus Christ as Lord and Savior, was baptized in water',
   'ay bininyagan sa tubig sa pangalan ng Ama, at ng Anak, at ng Espiritu Santo, matapos ipahayag ang pananampalataya sa Panginoong Hesukristo'],
  extraOpts=[V['gal327'], V['rom64'], V['mk1616'], V['mt2819']],
  faq=[('Is this an official or legal document?', 'It is a church certificate that your church issues and signs. Keep a record of each baptism in your church files, since requirements for other official records can vary.'),
       ('Can I put a Bible verse on the baptismal certificate?', 'Yes. Pick one of the verses provided (Galatians 3:27, Romans 6:4, Mark 16:16 or Matthew 28:19, in the King James Version) or type your own. The verse line has its own font, size and color.')]),

 dict(slug='child-dedication-certificate', detail=dict(en='Parents\u2019 names', tl='Pangalan ng magulang', ph=dict(en='e.g. Mark and Joy Santos', tl='hal. Mark at Joy Santos')), old='child-dedication', link='Child Dedication Certificate', short='Child dedication', h1='Child Dedication Certificate Maker',
  title='Free Child Dedication Certificate Maker (Pag-aalay ng Bata) · Dunong Agapay',
  desc='Make Certificates of Child Dedication for free, with each child\u2019s parents, a Bible verse, your church logo and the officiating minister. Print or download as PDF.',
  intro='Make a Certificate of Child Dedication for each child, with the parents\u2019 names, a Bible verse and the officiating minister.',
  about='When several families dedicate their children on the same Sunday, write each child on a line followed by the parents after a | sign, for example \u201cGabriel Santos | Mark and Joy Santos\u201d. The {2} in the wording is replaced by each child\u2019s parents, so every certificate is personal while you type the wording only once.',
  values=dict(title='Certificate of Child Dedication', pres='This certifies that',
   ach='was presented and dedicated to the Lord by the parents, {2}, who promised to raise this child in the nurture and admonition of the Lord',
   extra=V['sam127'], names='Gabriel Santos | Mark and Joy Santos\nSofia Reyes | Paolo and Grace Reyes\nElijah Cruz | Daniel and Ruth Cruz',
   border='ornate', bc='#c48b9f',
   signers=[{'n': 'Rev. Antonio Cruz', 't': 'Officiating Minister'}]),
  st=dict(name={'c': '#9b5a72'}, title={'c': '#6b4a5a'}, org={'c': '#6b4a5a'}, sn={'c': '#6b4a5a'}, extra={'f': 'EB Garamond', 's': 14, 'c': '#9b5a72', 'w': 400, 'i': 1}),
  extraLabel='Bible verse',
  titleOpts=['Certificate of Child Dedication', 'Certificate of Dedication', 'Sertipiko ng Pagtatalaga sa Panginoon'],
  presOpts=['This certifies that', 'This is to certify that', 'Ito ay nagpapatunay na si'],
  achOpts=['was presented and dedicated to the Lord by the parents, {2}, who promised to raise this child in the nurture and admonition of the Lord',
   'was dedicated to the Lord in a service of thanksgiving by the parents, {2}',
   'ay itinalaga sa Panginoon ng kanyang mga magulang na sina {2}'],
  extraOpts=[V['sam127'], V['pr226'], V['mk1014']],
  faq=[('How do I put different parents on each certificate?', 'Type each child as \u201cChild\u2019s name | Parents\u2019 names\u201d, one per line. The {2} in the achievement line is replaced by the parents for each child.')]),

 dict(slug='bible-class-graduation-certificate', guides=BIBLE_CLASS_GUIDES, simple=[dict(k='ach', en='Which class or course?', tl='Anong class o course?')], old='bible-class', link='Bible Class Graduation Certificate', short='Bible class graduation', h1='Bible Class Graduation Certificate Maker',
  title='Free Bible Class Graduation Certificate Maker (Sertipiko ng Pagtatapos) · Dunong Agapay',
  desc='Make Bible class, Bible study and discipleship graduation certificates for free. Type your graduates\u2019 names, the course and a Bible verse, then print or download.',
  intro='Make graduation and completion certificates for your Bible class, Bible study or discipleship course graduates.',
  about='Celebrate the members who finished a Bible class, a book study or a discipleship course. Name the course in the achievement line, add a verse such as 2 Timothy 2:15, and sign as the teacher and the pastor. All graduates get matching certificates in one download, ready for the graduation service.',
  values=dict(title='Certificate of Completion', pres='This certificate is proudly presented to',
   ach='for faithfully completing the Bible Class on the Book of Jeremiah', extra=V['tim215'], bc='#7a5c2e',
   signers=[{'n': 'Ana Lopez', 't': 'Bible Class Teacher'}, PASTOR]),
  st=dict(extra={'f': 'EB Garamond', 's': 14, 'c': '#7a5c2e', 'w': 400, 'i': 1}),
  extraLabel='Bible verse or class name',
  titleOpts=['Certificate of Completion', 'Certificate of Graduation', 'Certificate of Achievement', 'Sertipiko ng Pagtatapos'],
  achOpts=['for faithfully completing the Bible Class on the Book of Jeremiah', 'for successfully completing the Bible Study Course',
   'for completing the Discipleship Course', 'for graduating from the Basic Bible Doctrines Class', 'for completing the New Believers\u2019 Class',
   'for completing the Leadership Training Course', 'sa matagumpay na pagtatapos ng Bible Class'],
  extraOpts=[V['tim215'], V['ps119'], V['pr35']],
  faq=[('Can I use it for a discipleship or new believers\u2019 class?', 'Yes. Pick one of the ready-made lines or type the exact name of your course in the achievement line.')]),

 dict(slug='vbs-certificate', guides=VBS_GUIDES, simple=[dict(k='extra', en='VBS theme', tl='Tema ng VBS'), dict(k='ach', en='What is it for?', tl='Para saan ito?')], old='vbs', link='VBS Certificate', short='VBS', h1='VBS Certificate Maker',
  title='Free VBS Certificate Maker (Vacation Bible School) · Dunong Agapay',
  desc='Make Vacation Bible School certificates for every child and teacher, with your VBS theme on its own colorful line. Free, print or download as PDF.',
  intro='Make Vacation Bible School certificates for every child, with your VBS theme on its own line that you can style.',
  about='Every VBS has a theme, so this maker gives the theme its own line under the achievement, with its own font, size and color. Make certificates of completion for the kids, perfect attendance and memory verse awards, and appreciation certificates for teachers and helpers, all with the same theme and look.',
  values=dict(title='Certificate of Completion', pres='This certificate is proudly presented to',
   ach='for joyfully completing Vacation Bible School 2026', extra='Shine Bright: Jesus, the Light of the World',
   border='modern', bc='#f2a23a', paper='half',
   signers=[{'n': 'Ana Lopez', 't': 'VBS Director'}, PASTOR]),
  st=dict(name={'f': 'Dancing Script', 's': 54, 'c': '#1f6f8b', 'w': 700}, title={'f': 'Baloo 2', 's': 38, 'c': '#1f6f8b', 'w': 800},
   org={'f': 'Baloo 2', 'c': '#1f6f8b', 'w': 600}, extra={'f': 'Baloo 2', 's': 26, 'c': '#e0601f', 'w': 800, 'i': 0},
   pres={'f': 'Nunito', 's': 14, 'i': 0}, ach={'f': 'Nunito', 's': 16, 'w': 600}, given={'f': 'Nunito', 'i': 0}, sn={'f': 'Nunito', 'c': '#1f6f8b', 'w': 800}, st={'f': 'Nunito'}),
  extraLabel='VBS theme',
  titleOpts=['Certificate of Completion', 'Certificate of Participation', 'Certificate of Attendance', 'Certificate of Perfect Attendance', 'Certificate of Achievement', 'Certificate of Appreciation'],
  achOpts=['for joyfully completing Vacation Bible School 2026', 'for perfect attendance in Vacation Bible School 2026',
   'for memorizing all the Bible verses in Vacation Bible School 2026', 'for being the most helpful camper in Vacation Bible School 2026',
   'for faithfully serving as a VBS teacher', 'for joyfully serving as a VBS helper',
   'sa masayang pagtatapos ng Vacation Bible School 2026'],
  extraOpts=[],
  faq=[('Can I change the font and color of the VBS theme?', 'Yes. The VBS theme is its own line. Open \u201cFonts, sizes and colors\u201d and change the VBS theme row to any font, size and color, separately from the rest.'),
       ('Can I make certificates for VBS teachers too?', 'Yes. Choose \u201cCertificate of Appreciation\u201d as the title and \u201cfor faithfully serving as a VBS teacher\u201d as the achievement, then list the teachers\u2019 names.')]),

 dict(slug='sunday-school-certificate', guides=SUNDAY_SCHOOL_GUIDES, simple=[dict(k='title', en='Certificate title', tl='Pamagat ng certificate')], detail=dict(en='Class', tl='Klase', ph=dict(en='e.g. Primary', tl='hal. Primary')), old='sunday-school', link='Sunday School Certificate', short='Sunday school', h1='Sunday School Certificate Maker',
  title='Free Sunday School Certificate Maker (Promotion and Attendance) · Dunong Agapay',
  desc='Make Sunday School promotion and attendance certificates for free, with each child\u2019s class on the certificate. Print or download as PDF.',
  intro='Make Sunday School promotion, attendance and achievement certificates, with each child\u2019s class filled in for you.',
  about='On Promotion Sunday, type each child as \u201cName | Class\u201d, for example \u201cAna Reyes | Beginners\u201d, and every certificate names the right class. It also works for attendance awards, memory verse champions and outstanding Sunday School pupils.',
  values=dict(title='Certificate of Promotion', pres='This certifies that',
   ach='has faithfully completed the {2} class of our Sunday School and is hereby promoted to the next class',
   extra=V['pr226'], names='Ana Reyes | Beginners\nCarlo Mendoza | Primary\nBea Villanueva | Juniors', bc='#4f8a3c',
   signers=[{'n': 'Ana Lopez', 't': 'Sunday School Superintendent'}, PASTOR]),
  st=dict(name={'c': '#3c6e2e'}, extra={'f': 'EB Garamond', 's': 14, 'c': '#4f8a3c', 'w': 400, 'i': 1}),
  extraLabel='Bible verse',
  titleOpts=['Certificate of Promotion', 'Certificate of Attendance', 'Certificate of Perfect Attendance', 'Certificate of Achievement', 'Certificate of Recognition'],
  achOpts=['has faithfully completed the {2} class of our Sunday School and is hereby promoted to the next class',
   'for faithful attendance in Sunday School this year', 'for memorizing the most Bible verses in Sunday School',
   'for being an outstanding Sunday School pupil', 'for faithfully serving as a Sunday School teacher'],
  extraOpts=[V['pr226'], V['mk1014'], V['ps119']],
  faq=[('How do I put each child\u2019s class on the certificate?', 'Type each child as \u201cName | Class\u201d, one per line. The {2} in the achievement line is replaced by that child\u2019s class.')]),

 dict(slug='certificate-of-appreciation', tx=TX_ANY, guides=APPRECIATION_GUIDES, simple=[dict(k='ach', en='What are you thanking them for?', tl='Para saan ang pasasalamat?')], old='appreciation', link='Certificate of Appreciation', short='Appreciation', h1='Certificate of Appreciation Maker',
  title='Free Certificate of Appreciation Maker (Sertipiko ng Pasasalamat) · Dunong Agapay',
  desc='Thank your volunteers, speakers, sponsors and ministry workers with a Certificate of Appreciation. Free, one per name, print or download.',
  intro='Thank your volunteers, guest speakers, sponsors and ministry workers with a Certificate of Appreciation.',
  about='Ministries run on people who give their time and gifts. Use this maker for guest speakers, choir and music ministry members, outreach and medical mission volunteers, teachers, sponsors and partners. Pick a ready-made line of thanks or write your own, then sign as the pastor or ministry head.',
  values=dict(title='Certificate of Appreciation', pres='This certificate is gratefully presented to',
   ach='in grateful appreciation of your faithful service and generous support to the ministry', extra=V['gal69'], bc='#2f6f6e',
   signers=[PASTOR]),
  st=dict(name={'c': '#2f6f6e'}, extra={'f': 'EB Garamond', 's': 14, 'c': '#2f6f6e', 'w': 400, 'i': 1}),
  extraLabel='Bible verse or event',
  titleOpts=['Certificate of Appreciation', 'Certificate of Recognition', 'Certificate of Gratitude', 'Sertipiko ng Pasasalamat'],
  presOpts=['This certificate is gratefully presented to', 'In grateful recognition, this is presented to', 'This certificate is presented to'],
  achOpts=['in grateful appreciation of your faithful service and generous support to the ministry',
   'for sharing the Word of God as our guest speaker', 'for faithfully serving in the music ministry',
   'for your selfless service as a volunteer in our medical and dental mission', 'for your generous support as a sponsor of our outreach',
   'for your faithful service as a Sunday School teacher', 'for your years of faithful service to the church',
   'bilang pasasalamat sa inyong tapat na paglilingkod sa ministeryo'],
  extraOpts=[V['gal69'], V['cor1558'], V['col323']],
  faq=[('Who can I give a Certificate of Appreciation to?', 'Anyone who served or helped: guest speakers, volunteers, choir members, teachers, sponsors, partner churches and staff.')]),

 dict(slug='church-membership-certificate', old='membership', link='Church Membership Certificate', short='Church membership', h1='Church Membership Certificate Maker',
  title='Free Church Membership Certificate Maker (Pagiging Miyembro) · Dunong Agapay',
  desc='Make Certificates of Membership for new church members for free, with a Bible verse, your church logo and the pastor\u2019s signature. Print or download.',
  intro='Welcome new members with a Certificate of Membership signed by the pastor and church clerk.',
  about='When new members are received into the church, give each one a certificate they can keep. The default wording confirms their confession of faith and fellowship with the congregation; change it to match your church\u2019s membership covenant.',
  values=dict(title='Certificate of Membership', pres='This certifies that',
   ach='has been received as a member of this church, having confessed faith in the Lord Jesus Christ and agreed to walk in fellowship with this congregation',
   extra=V['eph219'], border='classic', bc='#5b4a8a',
   signers=[PASTOR, {'n': 'Ana Lopez', 't': 'Church Clerk'}]),
  st=dict(name={'c': '#5b4a8a'}, extra={'f': 'EB Garamond', 's': 14, 'c': '#5b4a8a', 'w': 400, 'i': 1}),
  extraLabel='Bible verse',
  titleOpts=['Certificate of Membership', 'Certificate of Church Membership', 'Sertipiko ng Pagiging Kaanib'],
  achOpts=['has been received as a member of this church, having confessed faith in the Lord Jesus Christ and agreed to walk in fellowship with this congregation',
   'has been received into the membership of this church by baptism', 'has been received into the membership of this church by transfer of letter'],
  extraOpts=[V['eph219'], V['ps1221']],
  faq=[]),

 dict(slug='seminar-certificate', tx=TX_ANY, guides=SEMINAR_GUIDES, simple=[dict(k='extra', en='Seminar title', tl='Pamagat ng seminar'), dict(k='title', en='Certificate title', tl='Pamagat ng certificate')], old='seminar', link='Seminar and Training Certificate', short='Seminar and training', h1='Seminar and Training Certificate Maker',
  title='Free Seminar and Training Certificate Maker (Participation, Speaker) · Dunong Agapay',
  desc='Make certificates of participation, completion and appreciation for seminars, trainings and workshops, with the seminar title on its own line. Free.',
  intro='Make certificates for seminar participants and speakers, with the seminar title on its own line.',
  about='For teachers\u2019 trainings, leadership seminars, marriage enrichment, youth camps and workshops. The seminar title sits on its own line so it can stand out, and the same page makes appreciation certificates for your speakers and facilitators.',
  values=dict(title='Certificate of Participation', pres='This certificate is awarded to',
   ach='for actively participating in the', extra='Teachers\u2019 Training Seminar 2026', bc='#1f5f8b', border='simple',
   signers=[{'n': 'Ana Lopez', 't': 'Seminar Coordinator'}, PASTOR]),
  st=dict(extra={'f': 'Montserrat', 's': 22, 'c': '#1f5f8b', 'w': 700, 'i': 0}, name={'c': '#1f3b57'}),
  extraLabel='Seminar title',
  titleOpts=['Certificate of Participation', 'Certificate of Attendance', 'Certificate of Completion', 'Certificate of Appreciation', 'Certificate of Recognition'],
  presOpts=['This certificate is awarded to', 'This certificate is presented to', 'This is to certify that'],
  achOpts=['for actively participating in the', 'for attending the', 'for successfully completing the',
   'for sharing his or her knowledge and expertise as a resource speaker in the', 'for serving as a facilitator in the'],
  extraOpts=[],
  faq=[('Can I make certificates for the speakers too?', 'Yes. Change the title to \u201cCertificate of Appreciation\u201d and choose the resource speaker line, then list the speakers\u2019 names.')]),

 dict(slug='certificate-of-recognition', tx=TX_ANY, guides=RECOGNITION_GUIDES, simple=[dict(k='ach', en='What is it for?', tl='Para saan ito?')], detail=dict(en='Award', tl='Award o karangalan', ph=dict(en='e.g. With Honors', tl='hal. With Honors')), old='recognition', link='Certificate of Recognition', short='Recognition and honors', h1='Recognition Day Certificate Maker',
  title='Free Recognition Day Certificate Maker (Sertipiko ng Pagkilala) · Dunong Agapay',
  desc='Make Certificates of Recognition for honor students and awardees, with each student\u2019s award filled in. For Christian schools, tutorials and reading programs. Free.',
  intro='Make Certificates of Recognition for honor students and awardees, with each student\u2019s award filled in.',
  about='For Christian schools, tutorial centers, learning programs and church scholars. Type each student as \u201cName | Award\u201d, such as \u201cMaria Santos | With High Honors\u201d, and the award appears in the right place on each certificate. Sign as the class adviser and principal.',
  values=dict(title='Certificate of Recognition', pres='This certificate is awarded to',
   ach='for earning {2} in the First Quarter of School Year 2026\u20132027', extra='',
   names='Maria Santos | With Highest Honors\nPaolo Garcia | With High Honors\nLiza Tan | With Honors', bc='#b08d3c',
   signers=[{'n': 'Ana Lopez', 't': 'Class Adviser'}, {'n': 'Dr. Ramon Cruz', 't': 'School Principal'}]),
  st={}, extraLabel='Bible verse or event',
  titleOpts=['Certificate of Recognition', 'Certificate of Achievement', 'Certificate of Excellence', 'Certificate of Merit', 'Sertipiko ng Pagkilala'],
  presOpts=['This certificate is awarded to', 'This certificate is proudly presented to', 'Ang sertipikong ito ay ipinagkakaloob kay'],
  achOpts=['for earning {2} in the First Quarter of School Year 2026\u20132027', 'for being {2} for School Year 2026\u20132027',
   'for outstanding performance in {2}', 'for improving the most in reading', 'bilang pagkilala sa pagkamit ng {2}'],
  extraOpts=[V['col323'], V['pr35']],
  faq=[('How do I put a different award on each certificate?', 'Type each student as \u201cName | Award\u201d, one per line. The {2} in the achievement line is replaced by each student\u2019s award.')]),

 dict(slug='perfect-attendance-certificate', tx=TX_ANY, simple=[dict(k='ach', en='Attendance in what?', tl='Attendance saan?')], old='perfect-attendance', link='Perfect Attendance Certificate', short='Perfect attendance', h1='Perfect Attendance Certificate Maker',
  title='Free Perfect Attendance Certificate Maker (Pagdalo) · Dunong Agapay',
  desc='Make perfect attendance certificates for Sunday School, Bible class, choir, school and programs. Free, one per name, print or download as PDF.',
  intro='Reward faithful attendance at Sunday School, Bible class, choir, school or any program.',
  about='Faithfulness is worth celebrating. Choose where the perfect attendance was earned, from Sunday School and Bible class to choir practice, Saturday reading classes or school, and give every faithful attendee a certificate.',
  values=dict(title='Certificate of Perfect Attendance', pres='This certificate is presented to',
   ach='for perfect attendance in Sunday School for the year 2026', extra=V['ps1221'], bc='#c0563b',
   signers=[{'n': 'Ana Lopez', 't': 'Sunday School Superintendent'}, PASTOR]),
  st=dict(name={'c': '#a3442c'}, extra={'f': 'EB Garamond', 's': 14, 'c': '#a3442c', 'w': 400, 'i': 1}),
  extraLabel='Bible verse',
  titleOpts=['Certificate of Perfect Attendance', 'Certificate of Attendance', 'Certificate of Faithful Attendance'],
  achOpts=['for perfect attendance in Sunday School for the year 2026', 'for perfect attendance in our Bible Class',
   'for perfect attendance at choir practice', 'for perfect attendance in our Saturday reading class',
   'for perfect attendance for the School Year 2026\u20132027'],
  extraOpts=[V['ps1221'], V['col323']],
  faq=[]),

 dict(slug='church-wedding-certificate', old='wedding', link='Church Wedding Certificate', short='Wedding keepsake', h1='Church Wedding Certificate Maker (Keepsake)',
  title='Free Church Wedding Certificate Maker (Holy Matrimony, Kasal) · Dunong Agapay',
  desc='Make a keepsake Certificate of Holy Matrimony for couples married in your church, with a Bible verse, the solemnizing officer and witnesses. Free.',
  intro='Make a keepsake Certificate of Holy Matrimony for the couple, signed by the solemnizing officer and witnesses.',
  about='A beautiful keepsake for the couple to frame. Type the couple on one line, such as \u201cJuan Dela Cruz and Maria Santos\u201d, add a verse like Mark 10:9, and include the solemnizing officer and up to three witnesses. For several weddings, put each couple on its own line.',
  values=dict(title='Certificate of Holy Matrimony', pres='This certifies that',
   ach='were united in Holy Matrimony before God and these witnesses', extra=V['mk109'],
   names='Juan Dela Cruz and Maria Santos', border='ornate', bc='#b08d3c', dfmt='on',
   signers=[{'n': 'Rev. Antonio Cruz', 't': 'Solemnizing Officer'}, {'n': 'Ana Lopez', 't': 'Witness'}, {'n': 'Ramon Garcia', 't': 'Witness'}]),
  st=dict(name={'s': 46}, extra={'f': 'EB Garamond', 's': 14, 'c': '#8a6a1f', 'w': 400, 'i': 1}),
  extraLabel='Bible verse',
  titleOpts=['Certificate of Holy Matrimony', 'Certificate of Marriage', 'Wedding Certificate'],
  presOpts=['This certifies that', 'This is to certify that'],
  achOpts=['were united in Holy Matrimony before God and these witnesses', 'were joined together in Holy Matrimony according to the ordinance of God',
   'ay pinag-isa sa Banal na Pag-aasawa sa harap ng Diyos at ng mga saksi'],
  extraOpts=[V['mk109'], V['ecc412']],
  faq=[('Is this the official marriage certificate?', 'No. It is a keepsake from the church. The official marriage certificate is the one filed with the Local Civil Registrar.')]),
 dict(slug='ordination-certificate', guides=ORDINATION_GUIDES, simple=[dict(k='ach', en='Ordination line', tl='Linya ng ordinasyon'), dict(k='extra', en='Bible verse', tl='Bible verse')], link='Ordination Certificate', short='Ordination', h1='Ordination Certificate Maker',
  title='Free Ordination Certificate Maker (Certificate of Ordination) · Dunong Agapay',
  desc='Make a Certificate of Ordination for a pastor or deacon, with a Bible verse, your church logo and the ordaining council\u2019s signatures. Free, print or download as PDF.',
  intro='Make a Certificate of Ordination for a pastor or deacon, signed by the ordaining council and the senior pastor.',
  about='Give the newly ordained minister a certificate to frame on the day of the ordination service. The wording says that the candidate was examined, found qualified and set apart to the Gospel Ministry by prayer and the laying on of hands, with a verse such as 1 Timothy 4:14 and up to four signers. Change the wording to match your church or fellowship, and use the deacon line for deacons.',
  values=ORDINATION,
  st=dict(name={'c': '#1f3b57'}, title={'c': '#1f3b57'}, extra={'f': 'EB Garamond', 's': 14, 'c': '#3d5a78', 'w': 400, 'i': 1}),
  extraLabel='Bible verse',
  titleOpts=['Certificate of Ordination', 'Ordination Certificate', 'Sertipiko ng Ordinasyon'],
  presOpts=['This is to certify that', 'Be it known that', 'Ito ay nagpapatunay na si'],
  achOpts=['having been examined and found qualified, was set apart and ordained to the Gospel Ministry by prayer and the laying on of hands',
   'having given evidence of a call of God to the ministry, was publicly ordained to the Gospel Ministry by this church',
   'was ordained as Deacon of this church by prayer and the laying on of hands',
   'matapos suriin at mapatunayang karapat-dapat, ay itinalaga at inordenahan sa Ministeryo ng Ebanghelyo sa pamamagitan ng panalangin at pagpapatong ng mga kamay'],
  extraOpts=[V['tim414'], V['tim42'], V['act133'], V['tim31']],
  faq=[('Is this the same as the papers for the PSA (CRASM)?', 'No. This is the certificate given at the ordination service. For a pastor\u2019s registration as a solemnizing officer, the PSA asks for separate church papers, which the free CRASM Document Maker on this site prepares.'),
       ('Can I make one for a deacon?', 'Yes. Pick the deacon line in the wording list, or type your own.')]),
]

COMMON_FAQ = [
 ('Do I need to sign up or make an account?', 'No. There is no sign-up, no account and no password to remember. Just open the page and start. Your work is saved on the device you use. To continue on another phone or computer, open a certificate PDF you downloaded from here.'),
 ('Is it free?', 'Yes. It is free to use, with no watermark.'),
 ('Is it easy to use on a phone?', 'Yes. Simple mode walks you through 4 steps on one screen at a time: choose the certificate, type the names, add your church and signers, then download the PDF. It works in English or Tagalog, and the full editor is one tap away for fonts, borders and Excel import.'),
 ('How do I make certificates for many people at once?', 'Type or paste the names, one per line. Each name gets its own certificate, and you can download them all as one PDF or print them all at once.'),
 ('Can I reopen a certificate I made before?', 'Yes. Open a certificate PDF downloaded from this maker: it carries its design inside, so new certificates match the old ones. You can also save the design as a file or on your device. Pictures (PNG), screenshots and printed copies cannot be opened, so keep the PDF.'),
 ('Can the certificates show our signatures?', 'Yes. Each signer can upload a photo of their signature on white paper, or sign with a finger on the phone screen. The paper background is removed automatically, and the signature appears on every certificate.'),
 ('Can each certificate have its own number?', 'Yes. Turn on certificate numbers to print a number like BIZCC-2026-BAP-001 on each one, then download the register, an Excel-ready list of every number, name, date and signer, for your church records. On another phone or computer, open that register or a past certificate PDF and the numbers carry on where you stopped.'),
 ('Are the names and logo I enter uploaded anywhere?', 'No. Everything runs in your browser and stays on your device.'),
  ('Which borders are available?', 'Eleven border styles: classic with corners, classic double line, laurel leaves, art deco corners, corner ribbons, rounded frame, wavy frame, stars for kids, Christmas holly, modern bands and simple line, each in any color, or no border.'),
 ('Which paper sizes are available?', 'Letter (short bond, 11 \u00d7 8.5 in), A4, long bond (13 \u00d7 8.5 in) and half short bond (8.5 \u00d7 5.5 in), all in landscape. Half-size certificates can print two on one short bond sheet, ready to cut.'),
 ('Can I make 100 certificates at once?', 'Yes. Paste the names from Excel or Google Sheets, or import an Excel or CSV file, then download them all as one PDF or print them all.'),
]

def url(t): return f"{B}/{t.get('path') or 'certificate/' + t['slug'] + '/'}"

DESC_TL = ' Libre at walang sign-up, sa English o Tagalog.'

def build(t):
    u = url(t)
    faq = t['faq'] + COMMON_FAQ
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": t['h1'], "url": u,
           "applicationCategory": "DesignApplication", "operatingSystem": "Any (web browser)", "inLanguage": ["en", "tl"],
           "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PHP"},
           "description": t['desc'] + ' No sign-up, no account, no password.', "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org"}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Dunong Agapay", "item": B + "/"},
              {"@type": "ListItem", "position": 2, "name": "Certificate Maker", "item": B + "/certificate/"}] +
              ([{"@type": "ListItem", "position": 3, "name": t['h1'], "item": u}] if t['slug'] else [])}]
    e = html.escape
    head = f'''<link rel="canonical" href="{u}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Dunong Agapay">
<meta property="og:title" content="{e(t['h1'])}: free, one certificate per name">
<meta property="og:description" content="{e(t['desc'] + DESC_TL)}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{B}/certificate/og.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("<", "\\u003c")}</script>'''
    L = CERT_TL.get(t['slug'], {})
    tla = lambda x: ' data-tl="' + e(x) + '"'
    picker = '<nav class="tpl" aria-label="Certificate templates"><span' + tla(HOW_TL['choose']) + '>Choose a template</span><ul>' + ''.join(
        f'<li><a href="/{o.get("path") or "certificate/" + o["slug"] + "/"}"{" aria-current=\"page\"" if o is t else ""}{tla(CERT_TL.get(o["slug"], {}).get("link", o["link"]))}>{e(o["link"])}</a></li>' for o in TYPES) + '</ul></nav>'
    faq_tl = L.get('faq', []) + COMMON_FAQ_TL
    st = HOW_TL['steps']
    en_steps = ['Type or paste the names, one per line. Each name gets its own certificate.', 'Keep the ready-made wording or type your own. Tagalog works too.',
                'Add your church, school or company name and upload your logo.', 'Set the date and place, and add up to four signers with their titles.',
                'Change the fonts, sizes, colors, border and paper size if you like.', 'Print them all, print one, or download them as a PDF or PNG.']
    qa = [(q, a, faq_tl[i] if i < len(faq_tl) else (q, a)) for i, (q, a) in enumerate(faq)]
    about = f'''<section class="about" aria-labelledby="how">
  <div class="cols">
    <div>
      <h2 id="how"{tla(HOW_TL['about'])}>About this certificate</h2>
      <p{tla(L.get('about', t['about']))}>{e(t['about'])}</p>
      <h3{tla(HOW_TL['how'])}>How to make them</h3>
      <ol>
''' + '\n'.join(f'        <li{tla(st[i])}>{e(x)}</li>' for i, x in enumerate(en_steps)) + f'''
      </ol>
      <p{tla(HOW_TL['wording'])}>Need ideas for the wording? See our <a href="/guides/certificate-wording/">certificate wording examples for churches</a>, in English and Tagalog with Bible verses.</p>
      <p{tla(HOW_TL['ids'])}>Making name IDs for the same event? Use the <a href="/id/">free ID Maker</a>.</p>
    </div>
    <div>
      <h2{tla(HOW_TL['q'])}>Questions</h2>
''' + '\n'.join(f'      <h3{tla(x[0])}>{e(q)}</h3>\n      <p{tla(x[1])}>{e(a)}</p>' for q, a, x in qa) + f'''
    </div>
  </div>
  <p><a href="/" style="color:var(--acd);font-weight:600"{tla(HOW_TL['more'])}>More free tools from Dunong Agapay \u203a</a></p>
</section>'''
    preset = {k: t[k] for k in ('slug', 'values', 'st', 'extraLabel', 'titleOpts', 'presOpts', 'achOpts', 'extraOpts', 'simple', 'detail', 'guides', 'tx') if k in t}
    # each type's own wording and look, so step 1 can draw a small picture of it
    preset['types'] = [{'href': '/' + (o.get('path') or 'certificate/' + o['slug'] + '/'), 'link': o['link'], 'ltl': CERT_TL.get(o['slug'], {}).get('link', o['link']), 'slug': o['slug'],
                        'v': o['values'], 's': o.get('st', {}),
                        'd': (o.get('detail') or {}).get('ph', {}).get('en', '').replace('e.g. ', '')} for o in TYPES]
    out = T
    out = out.replace('id="extraLab">Theme or verse line<', 'id="extraLab">' + e(t['extraLabel']) + ' (optional)<')
    for k, v in {'{{HEAD}}': head, '{{TITLE}}': e(t['title']), '{{DESC}}': e(t['desc'] + DESC_TL), '{{H1}}': e(t['h1']),
                 '{{FOOTER}}': footer(), '{{ANALYTICS}}': analytics(), '{{TEMPLATES}}': tpl_block(),
                 '{{INTRO}}': e(t['intro']), '{{H1TL}}': e(L.get('h1', t['h1'])), '{{INTROTL}}': e(L.get('intro', t['intro'])), '{{PICKER}}': picker, '{{ABOUT}}': about,
                 '{{PRESET}}': json.dumps(preset, ensure_ascii=False).replace('<', '\\u003c')}.items():
        out = out.replace(k, v)
    path = t.get('path') or f"certificate/{t['slug']}/"
    os.makedirs(path, exist_ok=True)
    open(path + 'index.html', 'w', encoding='utf-8').write(out)

for t in TYPES:
    build(t)

for t in TYPES:
    if t.get('old'):
        os.makedirs('certificate/' + t['old'], exist_ok=True)
        n = url(t)
        open('certificate/' + t['old'] + '/index.html', 'w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><meta name="robots" content="noindex"><link rel="canonical" href="{n}"><meta http-equiv="refresh" content="0; url={n}"></head><body><a href="{n}">This page moved here.</a></body></html>')
# privacy page
pv = open('tools/parts/privacy.html', encoding='utf-8').read()
fbl = (f'Send us a message on <a href="{html.escape(FEEDBACK_URL)}" rel="noopener">{html.escape(FEEDBACK_NAME)}</a>.' if FEEDBACK_URL else 'Use the feedback link on the Certificate Maker.')
fbl_tl = (f'Mag-message sa <a href="{html.escape(FEEDBACK_URL)}" rel="noopener">{html.escape(FEEDBACK_NAME)}</a>.' if FEEDBACK_URL else 'Gamitin ang feedback link sa Certificate Maker.')
cf = ', and counts visits without cookies or tracking you as a person' if ANALYTICS_TOKEN else ''
cf_tl = ', at nagbibilang ng bisita nang walang cookies at hindi ka sinusundan' if ANALYTICS_TOKEN else ''
for k, v in {'{{ANALYTICS}}': analytics(), '{{FOOTER}}': footer(), '{{FEEDBACK_LINE}}': fbl, '{{FEEDBACK_LINE_TL}}': fbl_tl,
             '{{CF_NOTE}}': cf, '{{CF_NOTE_TL}}': cf_tl, '{{TODAY_LONG}}': TODAY_LONG}.items():
    pv = pv.replace(k, v)
os.makedirs('privacy', exist_ok=True)
open('privacy/index.html', 'w', encoding='utf-8').write(pv)

# home page and hand-written tool pages: footer and analytics between markers
import re as _re
for page in ['index.html', 'raffle/index.html', 'scheduler/index.html', 'shots/index.html', 'id/index.html', 'memory-verse/index.html', 'crasm/index.html', 'change-of-venue/index.html', 'sermon-slides/index.html', 'register/index.html', 'templates/index.html', 'guides/index.html', 'guides/online-registration/index.html', 'guides/church-christmas-raffle/index.html', 'guides/certificate-wording/index.html', 'guides/christmas-party-awards-certificate/index.html', 'guides/en/christmas-party-awards-certificate/index.html', 'guides/resource-speaker-certificate/index.html', 'guides/en/resource-speaker-certificate/index.html', 'guides/employee-of-the-month-certificate/index.html', 'guides/en/employee-of-the-month-certificate/index.html', 'guides/company-training-certificate/index.html', 'guides/en/company-training-certificate/index.html', 'guides/teachers-day-certificate-of-appreciation/index.html', 'guides/en/teachers-day-certificate-of-appreciation/index.html', 'guides/volunteer-certificate-of-appreciation/index.html', 'guides/en/volunteer-certificate-of-appreciation/index.html', 'guides/sponsor-donor-certificate-of-appreciation/index.html', 'guides/en/sponsor-donor-certificate-of-appreciation/index.html', 'guides/certificate-of-appreciation-tagalog/index.html', 'guides/en/certificate-of-appreciation-tagalog/index.html', 'guides/certificate-of-participation-tagalog/index.html', 'guides/en/certificate-of-participation-tagalog/index.html', 'guides/certificate-of-recognition-tagalog/index.html', 'guides/en/certificate-of-recognition-tagalog/index.html', 'guides/vbs-awards-certificate/index.html', 'guides/en/vbs-awards-certificate/index.html', 'guides/sunday-school-year-end-awards/index.html', 'guides/en/sunday-school-year-end-awards/index.html', 'guides/bible-study-certificate-of-completion/index.html', 'guides/en/bible-study-certificate-of-completion/index.html', 'guides/pastor-appreciation-certificate/index.html', 'guides/en/pastor-appreciation-certificate/index.html', 'guides/ordination-certificate-guide/index.html', 'guides/en/ordination-certificate-guide/index.html', 'guides/sermon-verse-slides/index.html', 'guides/lyrics-and-chords-app/index.html', 'guides/how-to-transpose-chords/index.html', 'guides/worship-without-tv/index.html', 'guides/awitan-team/index.html', 'guides/awitan-team-setup/index.html', 'guides/awitan-team-links/index.html', 'guides/awitan-faq/index.html', 'guides/en/awitan-faq/index.html', 'guides/en/awitan-team-links/index.html', 'guides/awitan-lineup-sync/index.html', 'guides/awitan-livestream-worship/index.html', 'guides/en/awitan-team/index.html', 'guides/en/awitan-team-setup/index.html', 'guides/en/awitan-lineup-sync/index.html', 'guides/en/awitan-livestream-worship/index.html', 'guides/en/worship-without-tv/index.html', 'guides/church-tv-lyrics/index.html', 'guides/awitan-presenter/index.html', 'guides/quelea-openlp-alternative/index.html', 'guides/en/church-tv-lyrics/index.html', 'guides/en/awitan-presenter/index.html', 'guides/en/quelea-openlp-alternative/index.html', 'songs/index.html', 'presenter/index.html', 'bible-illustrations/index.html', 'bible-illustrations/genesis/index.html'] + sorted(__import__('glob').glob('guides/**/index.html', recursive=True)):
    hp = open(page, encoding='utf-8').read()
    hp = _re.sub(r'<!--lfoot-->.*?<!--/lfoot-->', lambda m: '<!--lfoot-->' + footer() + '<!--/lfoot-->', hp, flags=_re.S)
    hp = _re.sub(r'<!--lan-->.*?<!--/lan-->', lambda m: '<!--lan-->' + analytics() + '<!--/lan-->', hp, flags=_re.S)
    hp = _re.sub(r'<!--tpl-->.*?<!--/tpl-->', lambda m: '<!--tpl-->' + tpl_block() + '<!--/tpl-->', hp, flags=_re.S)
    open(page, 'w', encoding='utf-8').write(hp)

LANGKEEP = "<script>document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[hreflang]');if(a){try{localStorage.setItem('agapay-lang',a.getAttribute('hreflang')==='en'?'en':'tl')}catch(x){}}})</script>"
# analytics on every other page that has the <!--lan--> slot (lineup links, terms, join pages…)
for page in sorted(__import__('glob').glob('**/index.html', recursive=True)):
    if page.startswith(('tools/', 'node_modules/')): continue
    hp = open(page, encoding='utf-8').read()
    if '<!--lan-->' not in hp: continue
    # guide pages: tapping the English / Tagalog switch is remembered for the whole site
    keep = LANGKEEP if page.startswith('guides/') and page != 'guides/index.html' else ''
    nh = _re.sub(r'<!--lan-->.*?<!--/lan-->', lambda m: '<!--lan-->' + analytics() + keep + '<!--/lan-->', hp, flags=_re.S)
    if nh != hp: open(page, 'w', encoding='utf-8').write(nh)

# video guides on YouTube (Awitan, Awitan Presenter and Pangaral playlists): a link near the top of every Awitan and Presenter guide
AWVID = 'https://www.youtube.com/playlist?list=PLByGIeCgDjRY'
PRVID = 'https://www.youtube.com/playlist?list=PLQXrX4fT-Wyk'  # "Awitan Presenter: Kumpletong Gabay"
PGVID = 'https://www.youtube.com/playlist?list=PLSMRom1BQ-xg'  # "Pangaral: Kumpletong Gabay"
PANG_KEYS = ('pangaral', 'sermon-verse', 'lecture-bible-class', 'nkjv-verse', 'add-verse-main-point', 'present-sermon-slides', 'sermon-main-points', 'sermon-slide-look', 'two-bible-versions', 'show-bible-verse-on-tv', 'sermon-slides-powerpoint')
PRES_KEYS = ('presenter', 'church-tv', 'quelea-openlp', 'obs-lyrics-overlay', 'scrolling-notice', 'countdown-timer-church', 'slide-transitions', 'show-videos-pdf', 'add-announcements-church-tv', 'black-hide-text')
for page in sorted(__import__('glob').glob('guides/**/index.html', recursive=True)):
    pres = any(k in page for k in PRES_KEYS);pang = not pres and any(k in page for k in PANG_KEYS)
    if not pres and not pang and not any(k in page for k in ('awitan', 'lyrics-and-chords-app', 'how-to-transpose-chords', 'worship-without-tv')): continue
    hp = open(page, encoding='utf-8').read()
    if '<!--awvid-->' in hp or '</h1>' not in hp: continue
    en = '/en/' in page;vurl,nm = (PRVID,'Awitan Presenter: Kumpletong Gabay') if pres else (PGVID,'Pangaral: Kumpletong Gabay') if pang else (AWVID,'Awitan: Kumpletong Gabay')
    box = ('<!--awvid--><p class="vidlink" style="margin:6px 0 14px;font-weight:600">▶ <a href="' + vurl + '" target="_blank" rel="noopener">'
           + ('Watch the video guides: ' + nm + ' (15 short videos, in Taglish)' if en else 'Panoorin ang video guides: ' + nm + ' (15 maiikling video)') + '</a></p>')
    i = hp.index('</h1>') + 5
    open(page, 'w', encoding='utf-8').write(hp[:i] + box + hp[i:])

# Awitan walkthroughs: a box near the top of every Awitan guide (and the suite guides) pointing to the step-by-step walkthroughs
WT_PAGES = ('awitan', 'lyrics-and-chords-app', 'how-to-transpose-chords', 'worship-without-tv', 'how-to/', 'worship-workflows', 'worship-service-suite', 'which-app',
            'install-apps', 'mobile-data', 'whats-new', 'add-song-with-chords', 'import-songs-pdf-word', 'screenshot-to-lyrics-chords', 'make-worship-lineup',
            'send-lineup-to-group-chat', 'attach-pdf-chord-chart', 'free-hymns-with-chords', 'backup-restore-songs', 'restore-deleted-song', 'print-song-sheet-pdf',
            'start-worship-singers-musicians', 'simple-full-mode-settings', 'song-order-sections', 'share-song-link', 'share-songs-another-church',
            'report-problem-song', 'search-filter-sort-songs', 'duplicate-song-copy-lyrics-chordpro', 'editor-link-card-your-name', 'renew-turn-off-team-link',
            'empty-library-delete-team', 'lead-group-follow-leader', 'who-is-serving-lineup', 'announce-new-lineup', 'my-schedule-this-is-me', 'full-schedule-awitan',
            'add-serving-dates-calendar', 'chord-diagrams-numbers-capo', 'phones-follow-tv-qr-code')
WT_ROLES = [('🧑‍💼', 'team-coordinator', 'Team coordinator', 'Team coordinator'), ('📖', 'bible-study-leader', 'Bible study song leader', 'Song leader ng Bible study'),
            ('🎸', 'musician', 'Singers and musicians', 'Singers at musicians'), ('🙏', 'cell-group-leader', 'Cell group leader', 'Cell group leader')]
WT_CSS = ('<style>.wtbox2{margin:4px 0 18px;border:2px solid #e3c786;border-radius:16px;padding:12px 16px;background:#fff6dc}.wtbox2 p{margin:0 0 8px;font-weight:700}'
          '.wtbox2 a{display:inline-block;margin:0 6px 6px 0;padding:7px 12px;border-radius:999px;background:#fff;border:1px solid #e3c786;color:#2b2414;font-weight:600;text-decoration:none;font-size:15px}'
          '.wtbox2 a:hover{background:#e3c786}.wtbox2 a.all{background:#2b2414;border-color:#2b2414;color:#fff}</style>')
PW_PAGES = ('presenter', 'church-tv', 'quelea-openlp', 'obs-lyrics-overlay', 'scrolling-notice', 'countdown-timer-church', 'slide-transitions', 'show-videos-pdf',
            'add-announcements-church-tv', 'black-hide-text', 'phones-follow-tv-qr-code', 'stage-screen-for-musicians', 'loop-announcements-before-service',
            'fix-lyric-live-church-tv', 'show-bible-verse-on-tv', 'send-sermon-slides-to-presenter', 'worship-service-suite', 'which-app', 'install-apps',
            'worship-workflows', 'how-to/', 'whats-new', 'mobile-data', 'awitan-team', 'awitan-livestream-worship', 'awitan-lineup-sync', 'outage-notice', 'sunday-test')
PW_ROLES = [('🔌', 'first-setup', 'First-time setup: Awitan to the TV', 'First-time setup: Awitan hanggang TV'), ('⛪', 'sunday-service', 'The Sunday service', 'Ang Sunday service'),
            ('📢', 'before-service', 'Announcements and countdown', 'Announcements at countdown'), ('🎤', 'stage-screen', 'Stage screen', 'Stage screen'), ('📱', 'phones-follow', 'Phones follow the TV', 'Sumusunod ang phones sa TV')]
PG_PAGES = ('pangaral', 'sermon-verse', 'nkjv', 'lecture-bible', 'add-verse-main-point', 'present-sermon-slides', 'sermon-main-points', 'sermon-slide-look',
            'two-bible-versions', 'sermon-slides-powerpoint', 'send-sermon-slides-to-presenter', 'sermon-slides-library-presenter', 'save-bibles-offline',
            'worship-service-suite', 'which-app', 'install-apps', 'worship-workflows', 'how-to/', 'whats-new', 'mobile-data')
PG_ROLES = [('📖', 'first-slides', 'Your first sermon slides', 'Unang sermon slides mo'), ('🎵', 'send-to-lineup', 'Send to Sunday’s lineup', 'Ipadala sa lineup'),
            ('📺', 'present-yourself', 'Present it yourself', 'Ikaw mismo ang magpakita'), ('🧑‍🏫', 'bible-class', 'Bible class slides', 'Bible class slides'), ('✍️', 'own-version', 'NKJV and other versions', 'NKJV at ibang version')]
for page in sorted(__import__('glob').glob('guides/**/index.html', recursive=True)):
    if 'walkthrough' in page: continue
    aw = 'presenter' not in page and any(k in page for k in WT_PAGES)
    pw = any(k in page for k in PW_PAGES) and not any(k in page for k in ('pangaral', 'sermon-verse', 'nkjv', 'lecture-bible'))
    pg = any(k in page for k in PG_PAGES)
    if not aw and not pw and not pg: continue
    hp = open(page, encoding='utf-8').read()
    if '</h1>' not in hp: continue
    en = '/en/' in page; pre = '/guides/en/' if en else '/guides/'
    box = '<!--awwt--><div class="wtbox2">' + WT_CSS
    if aw:
        box += ('<p>🧭 ' + ('New to Awitan? Follow the step-by-step walkthrough for your role:' if en else 'Bago sa Awitan? Sundan ang hakbang-hakbang na walkthrough para sa tungkulin mo:') + '</p>'
                + ''.join(f'<a href="{pre}awitan-walkthrough-{s_}/">{ic} {e if en else t}</a>' for ic, s_, e, t in WT_ROLES)
                + f'<a class="all" href="{pre}awitan-walkthroughs/">' + ('All walkthroughs ›' if en else 'Lahat ›') + '</a>')
    if pw:
        box += (('<p style="margin-top:10px">' if aw else '<p>') + '📺 ' + ('Awitan Presenter for the church TV, step by step:' if en else 'Awitan Presenter para sa TV ng church, hakbang-hakbang:') + '</p>'
                + ''.join(f'<a href="{pre}presenter-walkthrough-{s_}/">{ic} {e if en else t}</a>' for ic, s_, e, t in PW_ROLES)
                + f'<a class="all" href="{pre}awitan-presenter-walkthroughs/">' + ('All Presenter walkthroughs ›' if en else 'Lahat ›') + '</a>')
    if pg:
        box += (('<p style="margin-top:10px">' if (aw or pw) else '<p>') + '📖 ' + ('Pangaral sermon slides, step by step:' if en else 'Pangaral sermon slides, hakbang-hakbang:') + '</p>'
                + ''.join(f'<a href="{pre}pangaral-walkthrough-{s_}/">{ic} {e if en else t}</a>' for ic, s_, e, t in PG_ROLES)
                + f'<a class="all" href="{pre}pangaral-walkthroughs/">' + ('All Pangaral walkthroughs ›' if en else 'Lahat ›') + '</a>')
    box += '</div><!--/awwt-->'
    hp = _re.sub(r'<!--awwt-->.*?<!--/awwt-->', '', hp, flags=_re.S)
    m = _re.search(r'<!--awvid--><p class="vidlink".*?</p>', hp, flags=_re.S)
    i = m.end() if m else hp.index('</h1>') + 5
    open(page, 'w', encoding='utf-8').write(hp[:i] + box + hp[i:])

# share images: Awitan pages use the Awitan card, Presenter pages the Presenter card (not the Certificate Maker's)
OGMAP = [(('presenter', 'church-tv-lyrics', 'quelea-openlp-alternative', 'obs-lyrics-overlay'), '/presenter/og.png'),
         (('awitan', 'songs/', 'lyrics-and-chords-app', 'how-to-transpose-chords', 'worship-without-tv'), '/songs/og.png')]
for page in sorted(__import__('glob').glob('**/index.html', recursive=True)):
    if page.startswith(('tools/', 'node_modules/')): continue
    img = next((i for keys, i in OGMAP if any(k in page for k in keys)), None)
    if not img: continue
    hp = open(page, encoding='utf-8').read()
    nh = hp.replace(B + '/certificate/og.png', B + img)
    if nh != hp: open(page, 'w', encoding='utf-8').write(nh)

open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + f'  <url><loc>{B}/</loc><lastmod>{TODAY}</lastmod></url>\n'
    + f'  <url><loc>{B}/privacy/</loc><lastmod>{TODAY}</lastmod></url>\n'
    + f'  <url><loc>{B}/raffle/</loc><lastmod>{TODAY}</lastmod></url>\n'
    + f'  <url><loc>{B}/scheduler/</loc><lastmod>{TODAY}</lastmod></url>\n'
    + f'  <url><loc>{B}/shots/</loc><lastmod>2026-12-23</lastmod></url>\n'
    + f'  <url><loc>{B}/id/</loc><lastmod>{TODAY}</lastmod></url>\n'
    + f'  <url><loc>{B}/memory-verse/</loc><lastmod>2026-12-22</lastmod></url>\n'
    + f'  <url><loc>{B}/crasm/</loc><lastmod>{TODAY}</lastmod></url>\n'
    + f'  <url><loc>{B}/change-of-venue/</loc><lastmod>{TODAY}</lastmod></url>\n'
    + f'  <url><loc>{B}/sermon-slides/</loc><lastmod>{TODAY}</lastmod></url>\n'
    + f'  <url><loc>{B}/songs/</loc><lastmod>{TODAY}</lastmod></url>\n'
    + f'  <url><loc>{B}/songs/terms/</loc><lastmod>{TODAY}</lastmod></url>\n'
    + f'  <url><loc>{B}/sermon-slides/copyright/</loc><lastmod>{TODAY}</lastmod></url>\n'
    + f'  <url><loc>{B}/presenter/</loc><lastmod>{TODAY}</lastmod></url>\n'
    + f'  <url><loc>{B}/sunday-test/</loc><lastmod>{TODAY}</lastmod></url>\n'
    + f'  <url><loc>{B}/register/</loc><lastmod>{TODAY}</lastmod></url>\n'
    + f'  <url><loc>{B}/templates/</loc><lastmod>{TODAY}</lastmod></url>\n'
    + f'  <url><loc>{B}/bible-illustrations/</loc><lastmod>{TODAY}</lastmod></url>\n'
    + f'  <url><loc>{B}/bible-illustrations/genesis/</loc><lastmod>{TODAY}</lastmod></url>\n'
    + ''.join(f'  <url><loc>{B}/guides/{g}</loc><lastmod>{TODAY}</lastmod></url>\n' for g in ['crasm-solemnizing-officer/', 'en/crasm-solemnizing-officer/', 'wedding-philippines-guide/', 'en/wedding-philippines-guide/', 'wedding-timeline/', 'en/wedding-timeline/', 'marriage-license-requirements/', 'en/marriage-license-requirements/', 'wedding-checklist/', 'en/wedding-checklist/', 'civil-wedding-philippines/', 'en/civil-wedding-philippines/', 'church-wedding-requirements/', 'en/church-wedding-requirements/', 'after-the-wedding/', 'en/after-the-wedding/', 'wedding-faq-philippines/', 'en/wedding-faq-philippines/', 'en/lyrics-and-chords-app/', 'en/church-christmas-raffle/', 'en/how-to-transpose-chords/', 'en/certificate-wording/', 'en/online-registration/', 'en/sermon-verse-slides/', 'outage-notice/', 'en/outage-notice/', 'mobile-data/', 'en/mobile-data/', 'how-to/', 'en/how-to/', 'add-song-with-chords/', 'en/add-song-with-chords/', 'import-songs-pdf-word/', 'en/import-songs-pdf-word/', 'screenshot-to-lyrics-chords/', 'en/screenshot-to-lyrics-chords/', 'make-worship-lineup/', 'en/make-worship-lineup/', 'send-lineup-to-group-chat/', 'en/send-lineup-to-group-chat/', 'attach-pdf-chord-chart/', 'en/attach-pdf-chord-chart/', 'free-hymns-with-chords/', 'en/free-hymns-with-chords/', 'backup-restore-songs/', 'en/backup-restore-songs/', 'restore-deleted-song/', 'en/restore-deleted-song/', 'print-song-sheet-pdf/', 'en/print-song-sheet-pdf/', 'add-announcements-church-tv/', 'en/add-announcements-church-tv/', 'countdown-timer-church-tv/', 'en/countdown-timer-church-tv/', 'show-videos-pdf-on-church-tv/', 'en/show-videos-pdf-on-church-tv/', 'show-bible-verse-on-tv/', 'en/show-bible-verse-on-tv/', 'stage-screen-for-musicians/', 'en/stage-screen-for-musicians/', 'loop-announcements-before-service/', 'en/loop-announcements-before-service/', 'send-sermon-slides-to-presenter/', 'en/send-sermon-slides-to-presenter/', 'nkjv-verse-slides/', 'en/nkjv-verse-slides/', 'sermon-slides-powerpoint/', 'en/sermon-slides-powerpoint/', 'start-worship-singers-musicians/', 'en/start-worship-singers-musicians/', 'fix-lyric-live-church-tv/', 'en/fix-lyric-live-church-tv/', 'church-tv-look-and-logo/', 'en/church-tv-look-and-logo/', 'phones-follow-tv-qr-code/', 'en/phones-follow-tv-qr-code/', 'scrolling-notice-church-tv/', 'en/scrolling-notice-church-tv/', 'lecture-bible-class-slides/', 'en/lecture-bible-class-slides/', 'two-bible-versions-slides/', 'en/two-bible-versions-slides/', 'present-sermon-slides-clicker/', 'en/present-sermon-slides-clicker/', 'simple-full-mode-settings/', 'en/simple-full-mode-settings/', 'song-order-sections/', 'en/song-order-sections/', 'share-song-link/', 'en/share-song-link/', 'share-songs-another-church/', 'en/share-songs-another-church/', 'awitan-song-sheet-google-sheets/', 'en/awitan-song-sheet-google-sheets/', 'report-problem-song/', 'en/report-problem-song/', 'search-filter-sort-songs/', 'en/search-filter-sort-songs/', 'duplicate-song-copy-lyrics-chordpro/', 'en/duplicate-song-copy-lyrics-chordpro/', 'editor-link-card-your-name/', 'en/editor-link-card-your-name/', 'renew-turn-off-team-link/', 'en/renew-turn-off-team-link/', 'empty-library-delete-team/', 'en/empty-library-delete-team/', 'lead-group-follow-leader/', 'en/lead-group-follow-leader/', 'black-hide-text-church-tv/', 'en/black-hide-text-church-tv/', 'presenter-keyboard-shortcuts-clicker/', 'en/presenter-keyboard-shortcuts-clicker/', 'slide-transitions-church-tv/', 'en/slide-transitions-church-tv/', 'sermon-slides-library-presenter/', 'en/sermon-slides-library-presenter/', 'switch-team-library-presenter/', 'en/switch-team-library-presenter/', 'sermon-main-points-bold/', 'en/sermon-main-points-bold/', 'add-verse-main-point-by-hand/', 'en/add-verse-main-point-by-hand/', 'sermon-slide-look-title-slide/', 'en/sermon-slide-look-title-slide/', 'save-bibles-offline/', 'en/save-bibles-offline/', 'who-is-serving-lineup/', 'en/who-is-serving-lineup/', 'announce-new-lineup/', 'en/announce-new-lineup/', 'my-schedule-this-is-me/', 'en/my-schedule-this-is-me/', 'full-schedule-awitan/', 'en/full-schedule-awitan/', 'add-serving-dates-calendar/', 'en/add-serving-dates-calendar/', 'chord-diagrams-numbers-capo/', 'en/chord-diagrams-numbers-capo/', 'takda-save-schedule-team/', 'en/takda-save-schedule-team/', 'takda-draft-publish/', 'en/takda-draft-publish/', 'obs-lyrics-overlay/', 'en/obs-lyrics-overlay/', 'install-apps/', 'en/install-apps/', 'which-app/', 'en/which-app/', 'worship-service-suite/', 'en/worship-service-suite/', 'whats-new/', 'en/whats-new/', 'awitan-presenter-faq/', 'en/awitan-presenter-faq/', 'pangaral-faq/', 'en/pangaral-faq/', 'worship-workflows/', 'en/worship-workflows/', 'worship-team-schedule/', 'en/worship-team-schedule/', 'volunteer-burnout/', 'en/volunteer-burnout/', 'awitan-walkthroughs/', 'en/awitan-walkthroughs/', 'awitan-walkthrough-team-coordinator/', 'en/awitan-walkthrough-team-coordinator/', 'awitan-walkthrough-bible-study-leader/', 'en/awitan-walkthrough-bible-study-leader/', 'awitan-walkthrough-musician/', 'en/awitan-walkthrough-musician/', 'awitan-walkthrough-cell-group-leader/', 'en/awitan-walkthrough-cell-group-leader/', 'awitan-presenter-walkthroughs/', 'en/awitan-presenter-walkthroughs/', 'presenter-walkthrough-first-setup/', 'en/presenter-walkthrough-first-setup/', 'presenter-walkthrough-sunday-service/', 'en/presenter-walkthrough-sunday-service/', 'presenter-walkthrough-before-service/', 'en/presenter-walkthrough-before-service/', 'presenter-walkthrough-stage-screen/', 'en/presenter-walkthrough-stage-screen/', 'presenter-walkthrough-phones-follow/', 'en/presenter-walkthrough-phones-follow/', 'pangaral-walkthroughs/', 'en/pangaral-walkthroughs/', 'pangaral-walkthrough-first-slides/', 'en/pangaral-walkthrough-first-slides/', 'pangaral-walkthrough-send-to-lineup/', 'en/pangaral-walkthrough-send-to-lineup/', 'pangaral-walkthrough-present-yourself/', 'en/pangaral-walkthrough-present-yourself/', 'pangaral-walkthrough-bible-class/', 'en/pangaral-walkthrough-bible-class/', 'pangaral-walkthrough-own-version/', 'en/pangaral-walkthrough-own-version/'] + ['', 'church-christmas-raffle/', 'certificate-wording/', 'christmas-party-awards-certificate/', 'en/christmas-party-awards-certificate/', 'resource-speaker-certificate/', 'en/resource-speaker-certificate/', 'employee-of-the-month-certificate/', 'en/employee-of-the-month-certificate/', 'company-training-certificate/', 'en/company-training-certificate/', 'teachers-day-certificate-of-appreciation/', 'en/teachers-day-certificate-of-appreciation/', 'volunteer-certificate-of-appreciation/', 'en/volunteer-certificate-of-appreciation/', 'sponsor-donor-certificate-of-appreciation/', 'en/sponsor-donor-certificate-of-appreciation/', 'certificate-of-appreciation-tagalog/', 'en/certificate-of-appreciation-tagalog/', 'certificate-of-participation-tagalog/', 'en/certificate-of-participation-tagalog/', 'certificate-of-recognition-tagalog/', 'en/certificate-of-recognition-tagalog/', 'vbs-awards-certificate/', 'en/vbs-awards-certificate/', 'sunday-school-year-end-awards/', 'en/sunday-school-year-end-awards/', 'bible-study-certificate-of-completion/', 'en/bible-study-certificate-of-completion/', 'pastor-appreciation-certificate/', 'en/pastor-appreciation-certificate/', 'ordination-certificate-guide/', 'en/ordination-certificate-guide/', 'certificate-of-participation-sample/', 'en/certificate-of-participation-sample/', 'certificate-of-completion-sample/', 'en/certificate-of-completion-sample/', 'online-registration/', 'sermon-verse-slides/', 'lyrics-and-chords-app/', 'how-to-transpose-chords/', 'worship-without-tv/', 'awitan-team/', 'awitan-team-setup/', 'awitan-team-links/', 'awitan-faq/', 'en/awitan-faq/', 'en/awitan-team-links/', 'awitan-lineup-sync/', 'awitan-livestream-worship/', 'en/awitan-team/', 'en/awitan-team-setup/', 'en/awitan-lineup-sync/', 'en/awitan-livestream-worship/', 'en/worship-without-tv/', 'church-tv-lyrics/', 'awitan-presenter/', 'quelea-openlp-alternative/', 'en/church-tv-lyrics/', 'en/awitan-presenter/', 'en/quelea-openlp-alternative/'])
    + ''.join(f'  <url><loc>{url(t)}</loc><lastmod>{TODAY}</lastmod></url>\n' for t in TYPES) + '</urlset>\n')
# sitemap safety net: add every public page that the list above leaves out (Pagbati, Tunog and their guides were lost this way on Dec 18, 2026)
def _lastmod(page):
    try: return __import__('subprocess').run(['git', 'log', '-1', '--format=%cs', '--', page], capture_output=True, text=True).stdout.strip() or TODAY
    except OSError: return TODAY
_sm = open('sitemap.xml', encoding='utf-8').read()
_extra = ''
for page in sorted(__import__('glob').glob('**/index.html', recursive=True)):
    if page.startswith(('tools/', 'node_modules/')): continue
    hp = open(page, encoding='utf-8').read(); u = B + '/' + page[:-len('index.html')]
    if f'<loc>{u}</loc>' in _sm or _re.search(r'<meta[^>]*(noindex|http-equiv=["\']?refresh)', hp, _re.I): continue
    can = _re.search(r'<link rel="canonical" href="([^"]+)"', hp)
    if not can or can.group(1) != u: continue
    _extra += f'  <url><loc>{u}</loc><lastmod>{_lastmod(page)}</lastmod></url>\n'
open('sitemap.xml', 'w', encoding='utf-8').write(_sm.replace('</urlset>', _extra + '</urlset>'))
json.dump([{'href': '/' + (t.get('path') or 'certificate/' + t['slug'] + '/'), 'name': t['link'], 'h1': t['h1']} for t in TYPES],
          open('tools/types.json', 'w'), ensure_ascii=False, indent=1)
# Dunong bar (lamp + strand name) at the top of every page with the Dunong strip, hand-written tools included
import dunong_bar
dunong_bar.apply_all('.', 'agapay', skip=('tools/',))
# Church Office strip (Pagbati, Certificate Maker, ID Maker, Memory Verse Maker link to each other); see church_office.py
import church_office
church_office.apply_all('.')
print('built', len(TYPES))
