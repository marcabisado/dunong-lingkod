#!/usr/bin/env python3
"""Writes the Takda (worship team schedule) guides, in Taglish (guides/SLUG/) and English (guides/en/SLUG/).
Run from the repository root:  python3 tools/scheduler_guides.py && python3 tools/build.py"""
import json, os, re

B = 'https://agapay.dunong.org'
SRC = open('guides/en/church-christmas-raffle/index.html', encoding='utf-8').read()
CSS = re.search(r'<style>.*?</style>', SRC, re.S).group(0)

# Wide tables scroll sideways on phones instead of running off the screen (tools/parts/table-scroll.txt).
TSCROLL = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'parts', 'table-scroll.txt'), encoding='utf-8').read().strip()
def tscroll(html):
    return html.replace('<!--lan-->', TSCROLL + '\n<!--lan-->', 1) if '<table' in html and TSCROLL not in html else html
FAM = re.search(r'<!-- dunong-family -->.*?<!-- /dunong-family -->', SRC, re.S).group(0)
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&family=Lora:ital@0;1&display=swap" media="print" onload="this.media=\'all\'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&family=Lora:ital@0;1&display=swap"></noscript>')
EXTRA_CSS = '<style>.tbl{width:100%;border-collapse:collapse;margin:12px 0;font-size:15.5px}.tbl th,.tbl td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}.tbl th{background:var(--card)}.tbl td.t{font-weight:700;color:var(--acd)}.tw{overflow-x:auto}</style>'


def page(lang, slug, title, desc, small, h1, lead, toc, body, faq, cta):
    tl = lang == 'tl'
    url = f'{B}/guides/{"" if tl else "en/"}{slug}/'
    other = f'/guides/{"en/" if tl else ""}{slug}/'
    alt = (f'<link rel="alternate" hreflang="fil" href="{B}/guides/{slug}/"><link rel="alternate" hreflang="en" href="{B}/guides/en/{slug}/">'
           f'<link rel="alternate" hreflang="x-default" href="{B}/guides/{slug}/">')
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc, "url": url,
           "inLanguage": "fil" if tl else "en", "author": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org"},
           "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org"}, "datePublished": "2026-12-08", "dateModified": "2026-12-08",
           "image": f"{B}/scheduler/og.png"},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in faq]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Dunong Agapay", "item": B + '/'},
              {"@type": "ListItem", "position": 2, "name": "Mga gabay" if tl else "Guides", "item": B + '/guides/'},
              {"@type": "ListItem", "position": 3, "name": h1, "item": url}]}]
    lsw = (f'<b>Tagalog</b> · <a href="{other}" hreflang="en" lang="en">English</a>' if tl
           else f'<a href="{other}" hreflang="fil" lang="fil">Tagalog</a> · <b>English</b>')
    tocl = ''.join(f'<a href="#{i}">{n}</a>' for i, n in toc)
    faqh = f'<h2 id="faq">{"Mga madalas itanong" if tl else "Frequently asked questions"}</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in faq)
    return f'''<!DOCTYPE html>
<!-- Made by Dunong (https://dunong.org). Free to use and share. Keep the visible "Made by Dunong" credit and do not sell it. -->
<html lang="{'fil' if tl else 'en'}">
<head>
<meta charset="utf-8">
<link rel="icon" href="/favicon.ico?v=dl" sizes="48x48"><link rel="icon" href="/favicon.svg?v=dl" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v=dl"><meta name="theme-color" content="#e3c786">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">{alt}
<meta property="og:type" content="article"><meta property="og:site_name" content="Dunong Agapay">
<meta property="og:title" content="{h1}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{B}/scheduler/og.png"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{FONTS}
{CSS}
{EXTRA_CSS}
<!--lan--><!--/lan-->
</head>
<body>
<header class="hero">
 <div class="nav"><a href="/guides/">‹ {"Mga gabay" if tl else "Guides"}</a><span class="lsw">{lsw} · <a class="made" href="https://dunong.org" target="_blank" rel="noopener">Made by Dunong</a></span></div>
 <small>{small}</small>
 <h1>{h1}</h1>
 <p>{lead}</p>
</header>
<main>
<article class="art">
<nav class="toc" aria-label="{"Nilalaman" if tl else "Contents"}"><b>{"Sa gabay na ito" if tl else "In this guide"}</b>{tocl}</nav>
{body.replace("{CTA}", cta)}
{faqh}
<p class="note" style="margin-top:32px">{"Gabay mula sa Dunong Agapay, libreng tools para sa church at ministry." if tl else "A guide from Dunong Agapay, free tools for church and ministry."}</p>
</article>
</main>
<!--lfoot--><!--/lfoot-->
{FAM}
</body>
</html>
'''


def cta(tl):
    return (f'<div class="cta"><p>{"Libre, walang sign-up, at gumagana sa phone at laptop." if tl else "Free, no sign-up, and works on phones and laptops."}</p>'
            f'<a class="btn" href="/scheduler/">{"Buksan ang Takda" if tl else "Open Takda"}</a></div>')


SAMPLE_EN = '''<div class="tw"><table class="tbl"><thead><tr><th>Date</th><th>Speaker</th><th>Worship leader</th><th>Emcee</th><th>Guitar</th></tr></thead><tbody>
<tr><td><b>Sun, Dec 6</b></td><td>Ptr. Ramon Cruz</td><td>Sis. Joy Reyes</td><td>Bro. Carlo Villanueva</td><td>Bro. Jon Aquino</td></tr>
<tr><td><b>Sun, Dec 13</b></td><td>Bro. Mark Santos</td><td>Sis. Grace Tan</td><td>Sis. Liza Mendoza</td><td>Bro. Paolo Reyes</td></tr>
<tr><td><b>Sat, Dec 19</b></td><td class="t" colspan="4">Christmas Party</td></tr>
<tr><td><b>Sun, Dec 20</b></td><td>Ptr. Ana Lopez</td><td>Bro. Ben Garcia</td><td>Sis. Bea Ramos</td><td>Bro. Daniel Cruz</td></tr>
</tbody></table></div>'''
SAMPLE_TL = (SAMPLE_EN.replace('<th>Date</th>', '<th>Petsa</th>').replace('Sun, Dec 6', 'Lin, Dis 6').replace('Sun, Dec 13', 'Lin, Dis 13')
             .replace('Sat, Dec 19', 'Sab, Dis 19').replace('Sun, Dec 20', 'Lin, Dis 20'))

GUIDES = [
 dict(slug='worship-team-schedule',
  en=dict(
   title='How to Make a Worship Team Schedule with No Double-Booking · Guide',
   desc='A step-by-step guide for pastors: lists of speakers, worship leaders, emcees and musicians, every Sunday filled fairly, special events, fixed assignments, days off, and no name scheduled twice.',
   small='Guide · Worship team', h1='How to make a worship team schedule with no double-booking',
   lead='Speakers, worship leaders, emcees, singers and musicians for every Sunday, the Outreach and special events, without a name landing in two places. For pastors and worship team leaders.',
   toc=[('why', 'Why names get doubled'), ('lists', 'Lists'), ('dates', 'Dates and events'), ('fixed', 'Fixed and days off'), ('fill', 'Fill and adjust'), ('share', 'Share it'), ('checklist', 'Checklist'), ('faq', 'FAQ')],
   body='''<p>Making the worship team schedule looks simple until the month you have two services, a Christmas Party, a pastor who always preaches on the first Sunday and a keyboardist who is away for two weeks. Here is a way to make a schedule that is fair, has no doubled names, and is easy to send to the team.</p>
<h2 id="why">1. Why names get doubled</h2>
<p>In a small church, the same faithful people are on many lists. The worship leader also sings, the guitarist also preaches at the Outreach, the emcee also teaches Sunday School. When each list is scheduled on its own, on paper or in separate chats, nobody sees that one person landed in two places on the same Sunday until that Sunday comes.</p>
<p>The fix is to keep every list and every schedule in one place and check them against each other.</p>
<h2 id="lists">2. Make your lists first</h2>
<ul>
<li>Make one list per role: speakers, worship leaders, emcees, singers, keyboard, guitar, bass, drums, ushers, media.</li>
<li>Write names the same way every time, for example “Bro. Mark Santos”, so the same person is recognized in every list.</li>
<li>Put a person on every list they can serve in. A worship leader who also plays guitar goes on both lists.</li>
<li>Ask before you add someone, especially new believers and young people.</li>
</ul>
<p>In <a href="/scheduler/">Takda</a>, type the names under each role in <b>1. Names</b>, one name per line, then press <b>Make the schedule</b>. The next 3 months of Sundays are filled for you.</p>
<h2 id="dates">3. Add the dates and special events</h2>
<p>The next 3 months of Sundays are already there. Each service can have its own schedule, for example Main Church and Outreach: add one in More options › Another schedule.</p>
<ol>
<li>For more dates, press <b>📅 Dates</b> and choose the day and how often: every week, every 2 weeks, every 1st Sunday of the month, or the 1st and 3rd.</li>
<li>For an event where no one is assigned, such as a Christmas Party, a church anniversary or an outing, press <b>＋ Event</b>, type the name and tick <b>Text only</b>. The row shows your text across the schedule.</li>
</ol>
''' + SAMPLE_EN + '''
<h2 id="fixed">4. Fixed assignments and days off</h2>
<p>Both are under <b>More options</b>. Some things are always the same. The senior pastor preaches every 1st Sunday. The youth leader leads worship on Youth Sunday. Others cannot serve on certain dates because of work, travel or a family event.</p>
<ul>
<li><b>Fixed assignment</b>: a person, a schedule, a column and when: one date, every month (for example every last Sunday), or every few weeks.</li>
<li><b>Day off</b>: one date, or from one date to another. A day off keeps that person out of every schedule on those dates, and it wins over a fixed assignment.</li>
</ul>
<h2 id="fill">5. Fill the schedule, then adjust</h2>
<p>When you press <b>Make the schedule</b>, Takda puts the fixed assignments first, then fills the boxes with the people who have served the least, and avoids putting the same person on two weeks in a row when it can. It never puts one person in two places on the same day.</p>
<p>Then look it over like a pastor, not like a computer:</p>
<ul>
<li><b>Tap a box</b> to choose another person. Free people are listed first, with how many times each has served.</li>
<li><b>Swap</b> two people: tap a box, choose ⇄ Swap, then tap the other box. On a computer you can drag a name.</li>
<li><b>Shuffle</b> picks again for the boxes Takda filled. Names you set yourself (📌) and fixed ones (🔒) stay.</li>
<li>A <b>red name</b> means a conflict: the same person twice on that day, or on a day off. If it is on purpose, open it and tick <b>Allow this conflict</b>.</li>
</ul>
{CTA}
<h2 id="share">6. Send it to the team</h2>
<ul>
<li><b>Download picture</b> for the Messenger group chat. It is easy to read and nobody needs to open a file.</li>
<li><b>Copy for Messenger</b> sends the schedule as text, which reads well on small phones.</li>
<li><b>Print</b> it for the bulletin board.</li>
<li>In More options, <b>My schedules</b> lets each worker see only their own dates in every schedule.</li>
<li>Send it at least two weeks ahead, and send a reminder a few days before each Sunday.</li>
</ul>
<p class="note">Everything is saved on the device you use. Save a backup file in More options › Settings and backup to move it to another phone or computer.</p>
<h2 id="checklist">Checklist before you send the schedule</h2>
<ul class="chk">
<li>Every list is up to date, with names written the same way</li>
<li>Special events are on the schedule as text-only rows</li>
<li>Fixed assignments and days off are entered</li>
<li>No red names, or each one was allowed on purpose</li>
<li>No one serves too often: check More options › Partners and people</li>
<li>New members are paired with someone experienced</li>
<li>The picture or text is sent to the group chat, two weeks ahead</li>
</ul>
''',
   faq=[('How far ahead should the schedule be made?', 'One to three months is common. Make it at least two weeks ahead so workers can plan, and adjust the coming weeks as needed.'),
        ('What if two services are on the same Sunday?', 'Make one schedule for each, such as Main Church and Outreach. Takda checks all schedules together, so a person is not put in both on the same day unless you allow it.'),
        ('Can one person be in two roles on the same Sunday?', 'It is best to avoid it so the work is shared, and Takda never does it by itself. If it is on purpose, for example a worship leader who also plays guitar, choose the person and tick Allow this conflict.'),
        ('What counts as a conflict, the same day or the same week?', 'The same day by default. You can change it to the same week (Monday to Sunday) in More options › Settings and backup, for example if you also have a midweek service.'),
        ('Do the workers need to install an app?', 'No. Send the picture or the text in the group chat. Takda has no sign-up and runs in the browser of any phone or computer.')]),
  tl=dict(
   title='Paano Gumawa ng Worship Team Schedule na Walang Doble · Gabay',
   desc='Step-by-step na gabay para sa pastors: listahan ng speakers, worship leaders, emcees at musicians, patas na schedule bawat Linggo, special events, fixed assignments, day off, at walang pangalang nadodoble.',
   small='Gabay · Worship team', h1='Paano gumawa ng worship team schedule na walang doble',
   lead='Speakers, worship leaders, emcees, singers at musicians para sa bawat Linggo, sa Outreach at sa special events, nang walang pangalang napupunta sa dalawang lugar. Para sa pastors at worship team leaders.',
   toc=[('why', 'Bakit nadodoble'), ('lists', 'Listahan'), ('dates', 'Petsa at events'), ('fixed', 'Fixed at day off'), ('fill', 'Punuin at ayusin'), ('share', 'I-share'), ('checklist', 'Checklist'), ('faq', 'FAQ')],
   body='''<p>Mukhang madali ang worship team schedule hanggang dumating ang buwang may dalawang service, may Christmas Party, may pastor na laging nagpi-preach tuwing unang Linggo, at may keyboardist na wala nang dalawang linggo. Narito ang paraan para makagawa ng schedule na patas, walang dobleng pangalan, at madaling ipadala sa team.</p>
<h2 id="why">1. Bakit nadodoble ang pangalan</h2>
<p>Sa maliit na church, iisang tapat na grupo ang nasa maraming listahan. Kumakanta rin ang worship leader, nagpi-preach din sa Outreach ang gitarista, nagtuturo rin sa Sunday School ang emcee. Kapag hiwa-hiwalay na ginagawa ang bawat listahan, sa papel man o sa magkakaibang chat, walang nakakapansin na napunta ang isang tao sa dalawang lugar sa iisang Linggo hanggang dumating ang Linggong iyon.</p>
<p>Ang solusyon: ilagay sa iisang lugar ang lahat ng listahan at schedule, at suriin ang mga ito nang magkakasama.</p>
<h2 id="lists">2. Unahin ang listahan</h2>
<ul>
<li>Gumawa ng isang listahan bawat gawain: speakers, worship leaders, emcees, singers, keyboard, guitar, bass, drums, ushers, media.</li>
<li>Isulat ang pangalan sa iisang paraan palagi, halimbawa “Bro. Mark Santos”, para makilala ang iisang tao sa bawat listahan.</li>
<li>Ilagay ang tao sa bawat listahang kaya niyang paglingkuran. Ang worship leader na gitarista rin ay nasa dalawang listahan.</li>
<li>Magtanong muna bago magdagdag ng tao, lalo na ang bagong mananampalataya at kabataan.</li>
</ul>
<p>Sa <a href="/scheduler/">Takda</a>, i-type ang mga pangalan sa ilalim ng bawat gawain sa <b>1. Mga pangalan</b>, isang pangalan bawat linya, tapos pindutin ang <b>Gawin ang schedule</b>. Mapupuno na ang susunod na 3 buwan ng Linggo.</p>
<h2 id="dates">3. Idagdag ang petsa at special events</h2>
<p>Nandiyan na ang susunod na 3 buwan ng Linggo. Puwedeng may sariling schedule ang bawat service, halimbawa Main Church at Outreach: magdagdag sa Iba pang options › Isa pang schedule.</p>
<ol>
<li>Para sa dagdag na petsa, pindutin ang <b>📅 Petsa</b> at piliin ang araw at kung gaano kadalas: bawat linggo, bawat 2 linggo, bawat unang Linggo ng buwan, o una at ikatlo.</li>
<li>Para sa event na walang naka-assign, gaya ng Christmas Party, church anniversary o outing, pindutin ang <b>＋ Event</b>, i-type ang pangalan at i-tsek ang <b>Text lang</b>. Lalabas ang text mo sa buong hilera.</li>
</ol>
''' + SAMPLE_TL + '''
<h2 id="fixed">4. Fixed assignments at day off</h2>
<p>Parehong nasa <b>Iba pang options</b> ang mga ito. May mga bagay na laging pareho. Ang senior pastor ang nagpi-preach tuwing unang Linggo. Ang youth leader ang nagli-lead ng worship tuwing Youth Sunday. May iba namang hindi puwede sa ilang petsa dahil sa trabaho, biyahe o family event.</p>
<ul>
<li><b>Fixed assignment</b>: tao, schedule, column at kailan: isang petsa, bawat buwan (halimbawa tuwing huling Linggo), o bawat ilang linggo.</li>
<li><b>Day off</b>: isang petsa, o mula isang petsa hanggang isa pa. Inaalis ng day off ang tao sa lahat ng schedule sa mga petsang iyon, at nananaig ito sa fixed assignment.</li>
</ul>
<h2 id="fill">5. Punuin ang schedule, tapos ayusin</h2>
<p>Kapag pinindot mo ang <b>Gawin ang schedule</b>, inuuna ng Takda ang fixed assignments, tapos pinupuno ang mga kahon ng mga taong pinakakaunti pa ang paglilingkod, at iniiwasan hangga’t maaari na ilagay ang iisang tao sa dalawang magkasunod na linggo. Hindi nito kailanman inilalagay ang iisang tao sa dalawang lugar sa iisang araw.</p>
<p>Pagkatapos, tingnan ito bilang pastor, hindi bilang computer:</p>
<ul>
<li><b>I-tap ang kahon</b> para pumili ng ibang tao. Nasa unahan ang bakante, kasama kung ilang beses na siyang naglingkod.</li>
<li><b>Pagpalitin</b> ang dalawang tao: i-tap ang kahon, piliin ang ⇄ Ipagpalit, tapos i-tap ang kabilang kahon. Sa computer, puwedeng i-drag ang pangalan.</li>
<li>Pumipili ulit ang <b>Shuffle</b> para sa mga kahong pinuno ng Takda. Hindi gagalawin ang inilagay mo (📌) at ang fixed (🔒).</li>
<li>Ang <b>pulang pangalan</b> ay conflict: iisang tao na dalawang beses sa araw na iyon, o naka-day off. Kung sinadya, buksan ito at i-tsek ang <b>Payagan ang conflict na ito</b>.</li>
</ul>
{CTA}
<h2 id="share">6. Ipadala sa team</h2>
<ul>
<li><b>I-download ang picture</b> para sa Messenger group chat. Madaling basahin at hindi na kailangang magbukas ng file.</li>
<li><b>Kopyahin para sa Messenger</b> para maipadala bilang text, na madaling basahin sa maliit na phone.</li>
<li><b>I-print</b> para sa bulletin board.</li>
<li>Sa Iba pang options, puwedeng tingnan ng bawat worker ang <b>Mga schedule ko</b> para makita lang ang sarili niyang petsa sa lahat ng schedule.</li>
<li>Ipadala nang hindi bababa sa dalawang linggo bago, at magpaalala ilang araw bago ang bawat Linggo.</li>
</ul>
<p class="note">Naka-save ang lahat sa device na gamit mo. Mag-save ng backup file sa Iba pang options › Settings at backup para mailipat sa ibang phone o computer.</p>
<h2 id="checklist">Checklist bago ipadala ang schedule</h2>
<ul class="chk">
<li>Updated ang bawat listahan, at pare-pareho ang pagsulat ng pangalan</li>
<li>Nasa schedule ang special events bilang text lang</li>
<li>Nailagay na ang fixed assignments at day off</li>
<li>Walang pulang pangalan, o sinadya at pinayagan ang bawat isa</li>
<li>Walang sobrang dalas maglingkod: tingnan ang Iba pang options › Partners at mga tao</li>
<li>May kasamang may karanasan ang bagong members</li>
<li>Naipadala na ang picture o text sa group chat, dalawang linggo bago</li>
</ul>
''',
   faq=[('Gaano kaaga dapat gawin ang schedule?', 'Karaniwang isa hanggang tatlong buwan. Gawin nang hindi bababa sa dalawang linggo bago para makapagplano ang workers, at ayusin ang darating na linggo kung kailangan.'),
        ('Paano kung may dalawang service sa iisang Linggo?', 'Gumawa ng schedule para sa bawat isa, gaya ng Main Church at Outreach. Sabay na sinusuri ng Takda ang lahat ng schedule, kaya hindi mailalagay ang isang tao sa dalawa sa iisang araw maliban kung payagan mo.'),
        ('Puwede bang dalawang gawain ang iisang tao sa iisang Linggo?', 'Mas mabuting iwasan para nahahati ang gawain, at hindi ito kusang ginagawa ng Takda. Kung sinadya, halimbawa worship leader na gitarista rin, piliin ang tao at i-tsek ang Payagan ang conflict na ito.'),
        ('Ano ang itinuturing na conflict, iisang araw o iisang linggo?', 'Iisang araw sa simula. Puwedeng gawing iisang linggo (Lunes hanggang Linggo) sa Iba pang options › Settings at backup, halimbawa kung may midweek service din kayo.'),
        ('Kailangan bang mag-install ng app ang workers?', 'Hindi. Ipadala ang picture o text sa group chat. Walang sign-up ang Takda at tumatakbo ito sa browser ng kahit anong phone o computer.')])),

 dict(slug='volunteer-burnout',
  en=dict(
   title='How to Keep Church Volunteers from Burning Out: A Fair Schedule · Guide',
   desc='Practical ways for pastors to share the work fairly: rest weeks, a deep bench, pairing new volunteers, days off, swaps and honest check-ins. With a checklist and Takda, a free scheduling tool.',
   small='Guide · Volunteers', h1='How to keep volunteers from burning out',
   lead='The same few people carry most of the work in many churches. A fair schedule, rest weeks and new people on every list keep the team serving with joy for years. For pastors and ministry leaders.',
   toc=[('signs', 'Signs'), ('fair', 'Share the work'), ('rest', 'Rest weeks'), ('bench', 'A deeper bench'), ('swaps', 'Days off and swaps'), ('care', 'Care for the team'), ('checklist', 'Checklist'), ('faq', 'FAQ')],
   body='''<p>Serving is a joy, but even faithful volunteers grow tired when they serve every Sunday for months with no break. When a key person quits, the whole team feels it. Here are simple habits that keep the load fair and the team healthy.</p>
<div class="vs">“And let us not be weary in well doing: for in due season we shall reap, if we faint not.”<cite>Galatians 6:9 (KJV)</cite></div>
<h2 id="signs">1. Know the signs of burnout</h2>
<ul>
<li>Coming late or missing practice more often than before</li>
<li>Saying yes to everything, then canceling at the last minute</li>
<li>Less joy, more complaints, or quiet withdrawal</li>
<li>No time left for their own family, rest or quiet time with God</li>
</ul>
<p>Often the most faithful people show these signs last, because they keep going until they cannot.</p>
<h2 id="fair">2. Share the work fairly</h2>
<ul>
<li>Count how many times each person served in the last three months. Numbers show what feelings miss.</li>
<li>Give the next dates to the people who served the least.</li>
<li>Avoid giving one person two roles on the same Sunday, like emcee and worship leader.</li>
</ul>
<p>In <a href="/scheduler/">Takda</a>, Takda picks the people who have served the least, and More options › Partners and people shows each person’s count, past and coming.</p>
<h2 id="rest">3. Plan rest weeks</h2>
<ul>
<li>Try not to schedule the same person two Sundays in a row. Takda does this by itself when it can.</li>
<li>Give every worker at least one Sunday a month to simply worship with their family.</li>
<li>After a big event like VBS or the Christmas program, give the busiest workers a lighter month.</li>
</ul>
{CTA}
<h2 id="bench">4. Build a deeper bench</h2>
<p>Burnout usually means the list is too short. When a box stays empty because no one is free, that is a sign to train someone new.</p>
<ul>
<li>Invite one or two new people to each list every year.</li>
<li>Pair a new volunteer with an experienced one for the first few Sundays.</li>
<li>Let youth start with simpler roles, like reading the Scripture or being a second singer.</li>
</ul>
<h2 id="swaps">5. Make days off and swaps easy</h2>
<ul>
<li>Ask the team for the dates they cannot serve before you make the schedule, and enter them as days off.</li>
<li>When someone cannot come, let them find a swap and tell the leader, instead of just not showing up.</li>
<li>Send the schedule early so people can plan, and remind them a few days before.</li>
</ul>
<h2 id="care">6. Care for the people, not only the program</h2>
<ul>
<li>Thank them by name, in public and in private. A simple <a href="/certificate/certificate-of-appreciation/">certificate of appreciation</a> at year end means a lot.</li>
<li>Ask how they are doing, not only whether they can serve.</li>
<li>Pray for the team before the service, and let them know they can say no.</li>
</ul>
<h2 id="checklist">Checklist for a healthy team</h2>
<ul class="chk">
<li>No one has served more than three Sundays in a row</li>
<li>Each person has at least one free Sunday a month</li>
<li>Every list has at least three or four names</li>
<li>Days off were asked for before the schedule was made</li>
<li>New volunteers are paired with someone experienced</li>
<li>The team was thanked this month</li>
</ul>
''',
   faq=[('How often should a volunteer serve?', 'It depends on the size of your list, but two Sundays a month is a healthy goal for most roles. Check the counts each month and adjust.'),
        ('What if we only have one keyboardist?', 'Then that person carries every Sunday. Start training a second one, plan Sundays with simpler music or recorded tracks, and give the keyboardist planned rest.'),
        ('How do I ask the team for their days off?', 'Before making the next schedule, ask in the group chat for dates they are away, then enter them as days off. Takda keeps them out of every schedule on those dates.'),
        ('Is it all right to say no to serving?', 'Yes. Serving is better when it is willing. A team where people can rest is a team that lasts.')]),
  tl=dict(
   title='Paano Iiwas sa Burnout ang Church Volunteers: Patas na Schedule · Gabay',
   desc='Praktikal na paraan para sa pastors para patas ang hatian ng gawain: pahingang linggo, mas maraming tao sa listahan, pagpares sa bagong volunteers, day off, palitan at pangangamusta. May checklist at libreng scheduling tool.',
   small='Gabay · Volunteers', h1='Paano iiwas sa burnout ang volunteers',
   lead='Sa maraming church, iilang tao ang may dala ng karamihan ng gawain. Patas na schedule, pahingang linggo at bagong tao sa bawat listahan ang nagpapanatili sa team na masayang naglilingkod nang maraming taon. Para sa pastors at ministry leaders.',
   toc=[('signs', 'Palatandaan'), ('fair', 'Patas na hatian'), ('rest', 'Pahinga'), ('bench', 'Mas maraming tao'), ('swaps', 'Day off at palitan'), ('care', 'Pag-aalaga'), ('checklist', 'Checklist'), ('faq', 'FAQ')],
   body='''<p>Kagalakan ang maglingkod, pero napapagod din kahit ang pinakatapat na volunteer kapag naglilingkod siya bawat Linggo nang ilang buwan nang walang pahinga. Kapag huminto ang isang mahalagang tao, ramdam ito ng buong team. Narito ang simpleng gawi para patas ang bigat at malusog ang team.</p>
<div class="vs">“At huwag tayong mangapagod sa paggawa ng mabuti: sapagka't sa kapanahunan ay magsisipagani tayo, kung hindi tayo manganghihimagod.”<cite>Galacia 6:9 (Ang Biblia 1905)</cite></div>
<h2 id="signs">1. Kilalanin ang palatandaan ng burnout</h2>
<ul>
<li>Mas madalas na late o absent sa practice kaysa dati</li>
<li>Oo nang oo sa lahat, tapos nagkakansela sa huling minuto</li>
<li>Nawawala ang saya, dumarami ang reklamo, o tahimik na lumalayo</li>
<li>Wala nang oras para sa sariling pamilya, pahinga o quiet time kasama ang Diyos</li>
</ul>
<p>Kadalasan, ang pinakatapat ang huling nagpapakita ng palatandaan, dahil tuloy lang sila hanggang hindi na kaya.</p>
<h2 id="fair">2. Hatiin nang patas ang gawain</h2>
<ul>
<li>Bilangin kung ilang beses naglingkod ang bawat tao sa nakaraang tatlong buwan. Ipinapakita ng numero ang hindi napapansin ng pakiramdam.</li>
<li>Ibigay ang susunod na petsa sa pinakakaunti pa ang paglilingkod.</li>
<li>Iwasang bigyan ang iisang tao ng dalawang gawain sa iisang Linggo, gaya ng emcee at worship leader.</li>
</ul>
<p>Sa <a href="/scheduler/">Takda</a>, inuuna ng Takda ang pinakakaunti pa ang paglilingkod, at makikita sa Iba pang options › Partners at mga tao ang bilang ng bawat isa, nakaraan at darating.</p>
<h2 id="rest">3. Magplano ng pahingang linggo</h2>
<ul>
<li>Iwasang i-schedule ang iisang tao nang dalawang magkasunod na Linggo. Ginagawa ito ng Takda hangga’t kaya.</li>
<li>Bigyan ang bawat worker ng kahit isang Linggo bawat buwan para sumamba lang kasama ang pamilya.</li>
<li>Pagkatapos ng malaking event gaya ng VBS o Christmas program, bigyan ng mas magaan na buwan ang pinakaabala.</li>
</ul>
{CTA}
<h2 id="bench">4. Dagdagan ang tao sa bawat listahan</h2>
<p>Kadalasan, ibig sabihin ng burnout ay masyadong maikli ang listahan. Kapag may kahong laging bakante dahil walang libreng tao, palatandaan iyon na kailangang magsanay ng bago.</p>
<ul>
<li>Mag-imbita ng isa o dalawang bagong tao sa bawat listahan bawat taon.</li>
<li>Ipares ang bagong volunteer sa may karanasan sa unang ilang Linggo.</li>
<li>Hayaang magsimula ang kabataan sa mas simpleng gawain, gaya ng pagbasa ng Scripture o second singer.</li>
</ul>
<h2 id="swaps">5. Gawing madali ang day off at palitan</h2>
<ul>
<li>Bago gawin ang schedule, itanong sa team ang mga petsang hindi sila puwede, at ilagay bilang day off.</li>
<li>Kapag hindi makakarating ang isang tao, hayaan siyang humanap ng kapalit at sabihan ang leader, sa halip na basta hindi dumating.</li>
<li>Ipadala nang maaga ang schedule para makapagplano, at magpaalala ilang araw bago.</li>
</ul>
<h2 id="care">6. Alagaan ang tao, hindi lang ang programa</h2>
<ul>
<li>Pasalamatan sila sa pangalan, sa harap ng iba at nang sarilinan. Malaking bagay ang simpleng <a href="/certificate/certificate-of-appreciation/">certificate of appreciation</a> sa katapusan ng taon.</li>
<li>Kumustahin sila, hindi lang tanungin kung puwede silang maglingkod.</li>
<li>Ipanalangin ang team bago ang service, at ipaalam na puwede silang tumanggi.</li>
</ul>
<h2 id="checklist">Checklist para sa malusog na team</h2>
<ul class="chk">
<li>Walang naglingkod nang higit sa tatlong magkakasunod na Linggo</li>
<li>May kahit isang bakanteng Linggo bawat buwan ang bawat tao</li>
<li>May hindi bababa sa tatlo o apat na pangalan ang bawat listahan</li>
<li>Naitanong ang day off bago ginawa ang schedule</li>
<li>May kapares na may karanasan ang bagong volunteers</li>
<li>Napasalamatan ang team ngayong buwan</li>
</ul>
''',
   faq=[('Gaano kadalas dapat maglingkod ang isang volunteer?', 'Depende sa haba ng listahan, pero malusog na layunin ang dalawang Linggo bawat buwan para sa karamihan ng gawain. Tingnan ang bilang bawat buwan at ayusin.'),
        ('Paano kung iisa lang ang keyboardist namin?', 'Siya ang may dala ng bawat Linggo. Magsimulang magsanay ng pangalawa, magplano ng Linggong may mas simpleng tugtog o recorded tracks, at bigyan siya ng planadong pahinga.'),
        ('Paano itatanong sa team ang day off nila?', 'Bago gawin ang susunod na schedule, itanong sa group chat ang mga petsang wala sila, tapos ilagay bilang day off. Hindi sila ilalagay ng Takda sa kahit anong schedule sa mga petsang iyon.'),
        ('Okay lang bang tumanggi sa paglilingkod?', 'Oo. Mas maganda ang paglilingkod kapag kusang-loob. Ang team na nakakapagpahinga ang team na tumatagal.')])),
]

for g in GUIDES:
    for lang in ('tl', 'en'):
        d = g[lang]
        path = f'guides/{g["slug"]}/index.html' if lang == 'tl' else f'guides/en/{g["slug"]}/index.html'
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, 'w', encoding='utf-8').write(tscroll(page(lang, g['slug'], d['title'], d['desc'], d['small'], d['h1'], d['lead'], d['toc'], d['body'], d['faq'], cta(lang == 'tl'))))
        print('wrote', path)
