#!/usr/bin/env python3
"""Writes the Certificate Maker guides that show the maker inside the page, in Taglish (guides/SLUG/)
and English (guides/en/SLUG/).

Each guide frames /certificate/<type>/?embed=1&preset=<name>&lang=<tl|en>. The preset's wording lives in
GUIDE_PRESETS in tools/build.py. The framed maker sends its height (dunong-cert-height) and asks to be
scrolled into view (dunong-cert-scroll); the page only listens to its own site.

Run from the repository root:  python3 tools/cert_guides.py && python3 tools/build.py"""
import json, os, re

B = 'https://agapay.dunong.org'
SRC = open('guides/church-christmas-raffle/index.html', encoding='utf-8').read()
CSS = re.search(r'<style>.*?</style>', SRC, re.S).group(0)
FAM = re.search(r'<!-- dunong-family -->.*?<!-- /dunong-family -->', SRC, re.S).group(0)
LFOOT = re.search(r'<!--lfoot-->.*?<!--/lfoot-->', SRC, re.S).group(0)
FONTS = re.search(r'<link rel="preconnect" href="https://fonts.googleapis.com">.*?</noscript>', SRC, re.S).group(0)
TODAY = '2026-12-18'

EXTRA_CSS = ('<style>'
             'a.ref{font-size:.72em;vertical-align:super;text-decoration:none;font-weight:700;color:var(--acd);margin-left:1px}'
             '.srcs{font-size:15px;color:var(--soft)}.srcs li{margin:6px 0}.srcs li a{word-break:break-word}'
             '.mk{margin:18px 0 8px;border:1px solid var(--line);border-radius:18px;background:var(--card);overflow:hidden}'
             '.mk iframe{display:block;width:100%;height:880px;border:0;background:transparent}'
             '.mk-h{margin:0;padding:12px 16px;border-bottom:1px solid var(--line);font-weight:700;font-size:16px}'
             '.ideas{columns:2 15em;column-gap:28px}.ideas li{break-inside:avoid}'
             '.rel{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;padding:0;list-style:none}'
             '.rel li{margin:0}.rel a{display:block;height:100%;padding:12px 14px;border:1px solid var(--line);border-radius:12px;background:var(--card);text-decoration:none;font-weight:600}'
             '.rel a span{display:block;font-weight:400;font-size:14.5px;color:var(--soft)}'
             '</style>')

# The page sizes the framed maker to its content and scrolls to it when it opens a step or the preview.
FRAME_JS = ("<script>addEventListener('message',function(e){if(e.origin!==location.origin)return;var d=e.data||{},f=null;"
            "document.querySelectorAll('.mk iframe').forEach(function(x){if(x.contentWindow===e.source)f=x});if(!f)return;"
            "if(d.type==='dunong-cert-height'&&d.h>200&&d.h<6000)f.style.height=d.h+'px';"
            "if(d.type==='dunong-cert-scroll'){var r=f.getBoundingClientRect();if(r.top<0||r.top>innerHeight*.4)f.scrollIntoView({behavior:'smooth',block:'start'})}})</script>")


def maker(tl, typ, preset, title):
    src = f'/certificate/{typ + "/" if typ else ""}?embed=1&amp;preset={preset}&amp;lang={"tl" if tl else "en"}'
    return (f'<div class="mk" id="maker"><p class="mk-h">{title}</p>'
            f'<iframe src="{src}" title="Certificate Maker" loading="lazy"></iframe></div>')


def refs(body, ids):
    """[[key]] becomes a numbered link to the source with that key."""
    return re.sub(r'\[\[([a-z0-9-]+)\]\]', lambda m: f'<a class="ref" href="#src-{m.group(1)}" aria-label="source {ids.index(m.group(1)) + 1}">[{ids.index(m.group(1)) + 1}]</a>', body)


def page(lang, g):
    tl = lang == 'tl'
    d = g[lang]
    slug = g['slug']
    url = f'{B}/guides/{"" if tl else "en/"}{slug}/'
    other = f'/guides/{"en/" if tl else ""}{slug}/'
    alt = (f'<link rel="alternate" hreflang="fil" href="{B}/guides/{slug}/"><link rel="alternate" hreflang="en" href="{B}/guides/en/{slug}/">'
           f'<link rel="alternate" hreflang="x-default" href="{B}/guides/{slug}/">')
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": d['h1'], "description": d['desc'], "url": url,
           "inLanguage": "fil" if tl else "en", "author": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org"},
           "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org"}, "datePublished": TODAY, "dateModified": TODAY,
           "image": f"{B}/certificate/og.png"},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in d['faq']]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Dunong Agapay", "item": B + '/'},
              {"@type": "ListItem", "position": 2, "name": "Mga gabay" if tl else "Guides", "item": B + '/guides/'},
              {"@type": "ListItem", "position": 3, "name": d['h1'], "item": url}]}]
    lsw = (f'<b>Tagalog</b> · <a href="{other}" hreflang="en" lang="en">English</a>' if tl
           else f'<a href="{other}" hreflang="fil" lang="fil">Tagalog</a> · <b>English</b>')
    tocl = ''.join(f'<a href="#{i}">{n}</a>' for i, n in d['toc'])
    ids = [k for k, *_ in g['sources']]
    srch = (f'<h2 id="sources">{"Mga sanggunian" if tl else "Sources"}</h2><p class="note">{d["srcnote"]}</p><ol class="srcs">'
            + ''.join(f'<li id="src-{k}">{vt if tl else ve}</li>' for k, vt, ve in g['sources']) + '</ol>')
    faqh = f'<h2 id="faq">{"Mga madalas itanong" if tl else "Frequently asked questions"}</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in d['faq'])
    body = refs(d['body'], ids).replace('{MAKER}', maker(tl, g['type'], g['preset'], d['maker']))
    return f'''<!DOCTYPE html>
<!-- Made by Dunong (https://dunong.org). Free to use and share. Keep the visible "Made by Dunong" credit and do not sell it. -->
<html lang="{'fil' if tl else 'en'}">
<head>
<meta charset="utf-8">
<link rel="icon" href="/favicon.ico?v=dl" sizes="48x48"><link rel="icon" href="/favicon.svg?v=dl" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v=dl"><meta name="theme-color" content="#e3c786">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{d['title']}</title>
<meta name="description" content="{d['desc']}">
<link rel="canonical" href="{url}">{alt}
<meta property="og:type" content="article"><meta property="og:site_name" content="Dunong Agapay">
<meta property="og:title" content="{d['h1']}"><meta property="og:description" content="{d['desc']}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{B}/certificate/og.png"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{FONTS}
{CSS}
{EXTRA_CSS}
<!--lan--><!--/lan-->
</head>
<body>
<header class="hero">
 <div class="nav"><a href="/guides/">‹ {"Mga gabay" if tl else "Guides"}</a><span class="lsw">{lsw} · <a class="made" href="https://dunong.org" target="_blank" rel="noopener">Made by Dunong</a></span></div>
 <small>{d['small']}</small>
 <h1>{d['h1']}</h1>
 <p>{d['lead']}</p>
</header>
<main>
<article class="art">
<nav class="toc" aria-label="Laman"><b>{"Laman ng gabay" if tl else "In this guide"}</b>{tocl}</nav>
{body}
{faqh}
{srch}
<p class="note" style="margin-top:32px">{d.get("foot") or ("Gabay mula sa Dunong Agapay, libreng tools para sa church at ministry." if tl else "A guide from Dunong Agapay, free tools for church and ministry.")}</p>
</article>
</main>
{FRAME_JS}
{LFOOT}
{FAM}
</body>
</html>
'''


KJV = ' <span>(King James Version)</span>'

GUIDES = [
dict(slug='christmas-party-awards-certificate', type='', preset='christmas-awards',
sources=[
 ('rom1210', 'Romans 12:10' + KJV, 'Romans 12:10' + KJV),
 ('eph429', 'Ephesians 4:29' + KJV, 'Ephesians 4:29' + KJV),
 ('ligonier', '<a href="https://learn.ligonier.org/devotionals/loving-affection-and-honor" rel="noopener">“Loving Affection and Honor”</a>, devotional mula sa <i>Tabletalk</i>, Ligonier Ministries',
  '<a href="https://learn.ligonier.org/devotionals/loving-affection-and-honor" rel="noopener">“Loving Affection and Honor”</a>, a <i>Tabletalk</i> devotional, Ligonier Ministries'),
 ('lifeway', 'Royland Kirkwood, <a href="https://studentministry.lifeway.com/2019/11/13/5-ways-to-show-your-volunteers-you-care/" rel="noopener">“5 Ways to Show Your Volunteers You Care”</a>, Lifeway Student Ministry, November 13, 2019',
  'Royland Kirkwood, <a href="https://studentministry.lifeway.com/2019/11/13/5-ways-to-show-your-volunteers-you-care/" rel="noopener">“5 Ways to Show Your Volunteers You Care”</a>, Lifeway Student Ministry, November 13, 2019'),
 ('tgc', '<a href="https://www.thegospelcoalition.org/blogs/ray-ortlund/showing-honor/" rel="noopener">“Showing honor”</a>, blog ni Ray Ortlund sa The Gospel Coalition',
  '<a href="https://www.thegospelcoalition.org/blogs/ray-ortlund/showing-honor/" rel="noopener">“Showing honor”</a>, Ray Ortlund’s blog at The Gospel Coalition'),
],
tl=dict(
 title='Christmas Party Awards: Certificate Ideas, Wording at Libreng Maker | Gabay',
 desc='Award ideas para sa church Christmas party, wording sa English at Tagalog, at libreng Certificate Maker na may Christmas border. Gawin ang certificates dito mismo.',
 small='Gabay · Christmas party',
 h1='Christmas party awards: certificate ideas, wording at libreng maker',
 lead='Para sa pastors, youth leaders at Christmas party committee. Piliin ang awards, i-type ang names, at i-download ang certificates na may Christmas border, dito mismo sa page na ito.',
 maker='Certificate Maker: Christmas awards',
 srcnote='Biblia (King James Version) at Christian publications ang pinagbasehan ng gabay na ito.',
 toc=[('gawin', 'Gumawa ngayon'), ('ideas', 'Award ideas'), ('wording', 'Wording'), ('bakit', 'Bakit may awards'), ('print', 'Pag-print'), ('checklist', 'Checklist'), ('faq', 'FAQ'), ('sources', 'Sanggunian')],
 body='''<p>Sa dulo ng Christmas party, ang awards ang madalas na pinakamasayang bahagi: Best in Christmas Costume, Best Noche Buena Dish, Most Cheerful Volunteer. Mas tumatagal ang saya kapag may certificate na maiuuwi ang nanalo. Nandito ang award ideas, wording na puwedeng kopyahin, at ang Certificate Maker mismo, kaya hindi na kailangang lumipat ng page.</p>

<h2 id="gawin">1. Gumawa ng certificates dito mismo</h2>
<ol>
<li>I-type ang pangalan ng bawat nanalo, at sa katabing box ang award niya.</li>
<li>Pindutin ang Susunod. Ilagay ang pangalan ng church, ang petsa at ang pipirma. Puwedeng palitan ang linya ng event at ang Bible verse.</li>
<li>Tingnan ang preview, tapos i-download ang PDF o i-print. Isang certificate bawat tao ang lalabas.</li>
</ol>
{MAKER}
<p class="note">Naka-set na ang Christmas holly border, pula at berdeng letra, at ang Luke 2:14. Para palitan ang font, kulay o border, pindutin ang “Buksan ang buong Certificate Maker” sa ilalim ng maker. Libre ito, walang sign-up, at nasa device ninyo lang ang names.</p>

<h2 id="ideas">2. Award ideas para sa church Christmas party</h2>
<h3>Para sa lahat</h3>
<ul class="ideas">
<li>Best in Christmas Costume</li>
<li>Best Noche Buena Dish</li>
<li>Most Creative Gift Wrapper</li>
<li>Best Christmas Dance Number (para sa grupo)</li>
<li>Parol-Making Champion</li>
<li>Christmas Carol Champion</li>
</ul>
<h3>Para sa kids at youth</h3>
<ul class="ideas">
<li>Best in Christmas Recitation</li>
<li>Bible Quiz Champion</li>
<li>Best Nativity Play Actor</li>
<li>Most Helpful Youth</li>
<li>Sunday School Perfect Attendance (may sariling <a href="/certificate/perfect-attendance-certificate/">Perfect Attendance maker</a>)</li>
</ul>
<h3>Para sa volunteers at ministry teams</h3>
<ul class="ideas">
<li>Faithful Servant Award</li>
<li>Christmas Program Hero (para sa sound, media at stage team)</li>
<li>Most Cheerful Usher</li>
<li>Kitchen Crew Champion</li>
<li>Choir and Worship Team Appreciation</li>
</ul>
<p>Iwasan ang awards na pang-asar, tulad ng “Pinakamatakaw” o “Laging Late.” Nakakatawa sa entablado, pero puwedeng masaktan ang tatanggap at ang pamilya niya. Ang paalala ng Biblia, ang lumalabas sa bibig natin ay dapat “good to the use of edifying, that it may minister grace unto the hearers.”[[eph429]] Pumili ng award na ikatutuwa ng tatanggap kahit basahin ito sa harap ng buong church.</p>

<h2 id="wording">3. Wording na puwedeng kopyahin</h2>
<p>Nasa listahan na ng maker ang mga linyang ito. Ang <b>{2}</b> sa wording ang napapalitan ng award ng bawat tao.</p>
<div class="ex"><span class="lb">English, para sa games at contests</span><p>Certificate of Award</p><p>This certificate is proudly awarded to</p><p><i>[Pangalan]</i></p><p>as Best in Christmas Costume during our Christmas Fellowship 2026</p></div>
<div class="ex"><span class="lb">Tagalog, para sa games at contests</span><p>Sertipiko ng Parangal</p><p>Ang sertipikong ito ay buong-galak na iginagawad kay</p><p><i>[Pangalan]</i></p><p>bilang Best in Christmas Costume sa aming Christmas Fellowship 2026</p></div>
<div class="ex"><span class="lb">English, para sa volunteers</span><p>Certificate of Appreciation</p><p>This certificate is presented to</p><p><i>[Pangalan]</i></p><p>for faithfully serving in our Christmas Program 2026</p></div>
<div class="ex"><span class="lb">Tagalog, para sa volunteers</span><p>Sertipiko ng Pasasalamat</p><p>Ang sertipikong ito ay iginagawad kay</p><p><i>[Pangalan]</i></p><p>bilang pasasalamat sa tapat na paglilingkod sa aming Christmas Program 2026</p></div>
<h3>Bible verses para sa Christmas certificate</h3>
<p class="vs">“Glory to God in the highest, and on earth peace, good will toward men.”<cite>Luke 2:14 (KJV)</cite></p>
<p class="vs">“For unto you is born this day in the city of David a Saviour, which is Christ the Lord.”<cite>Luke 2:11 (KJV)</cite></p>
<p class="vs">“Thanks be unto God for his unspeakable gift.”<cite>2 Corinthians 9:15 (KJV)</cite></p>
<p>Para sa iba pang klase ng certificate, tingnan ang <a href="/guides/certificate-wording/">certificate wording examples para sa church</a>.</p>

<h2 id="bakit">4. Bakit magandang may awards sa Christmas party</h2>
<p>Hindi lang ito laro. Sinasabi ng Romans 12:10, “in honour preferring one another.”[[rom1210]] Ayon sa isang devotional ng Ligonier Ministries, ang pagpaparangal ay pagiging mabilis na purihin ang nagawa at ang paglilingkod ng kapatid, at kasama nito ang kababaang-loob na gustong mapansin ang iba.[[ligonier]] Sa blog ni Ray Ortlund sa The Gospel Coalition, sinabi niyang dapat makilala ang church bilang lugar kung saan pinahahalagahan ang isa’t isa.[[tgc]]</p>
<p>Pagkakataon din ang Christmas party para pasalamatan sa harap ng church ang volunteers na naglingkod buong taon. Sa isang article ng Lifeway Student Ministry, kasama sa limang paraan ng pag-aalaga sa volunteers ang pagkilala sa kanila sa events at services, at ang maliit na handwritten note.[[lifeway]] Nagagawa ng isang certificate ang dalawa: may pagkilala sa harap ng lahat, at may maiuuwi silang nakasulat na pasasalamat.</p>

<h2 id="print">5. Pag-print at pagbibigay</h2>
<ul>
<li><b>Para makatipid sa papel:</b> sa huling step, piliin ang Half short bond at i-check ang “Print 2 on one short bond sheet.” Dalawang certificate bawat papel, tapos gupitin sa gitna.</li>
<li><b>Papel:</b> mas maganda sa specialty board o cream na papel. Kung inkjet, hayaang matuyo bago isalansan.</li>
<li><b>Pirma:</b> papirmahan sa pastor at sa chairperson bago magsimula ang party, para diretso nang maibigay.</li>
<li><b>Winners na pipiliin sa mismong party:</b> dalhin ang laptop at printer, o i-print pagkatapos at ibigay sa susunod na Linggo.</li>
<li><b>Itago ang PDF:</b> sa susunod na taon, buksan ito sa Certificate Maker para pareho ang design at palitan na lang ang names.</li>
</ul>
<p>May raffle din ba kayo? Basahin ang <a href="/guides/church-christmas-raffle/">gabay sa patas na raffle sa church Christmas party</a> at gamitin ang libreng <a href="/raffle/">Raffle Draw</a>. Para sa Christmas greeting cards na ipo-post o ipapadala, gamitin ang <a href="/pagbati/">Pagbati</a>.</p>

<h2 id="checklist">Checklist bago ang party</h2>
<ul class="chk">
<li>Napili na ang awards at kung sino ang pipili ng winners</li>
<li>Naka-type na ang names at award ng winners na alam na</li>
<li>Tama ang spelling ng names (itanong sa pamilya kung hindi sigurado)</li>
<li>Nakalagay ang tamang pangalan ng church, petsa at pipirma</li>
<li>Naka-print, napirmahan at nakaayos ayon sa pagkakasunod ng pagtawag</li>
<li>May dalang laptop at printer, o plano para sa awards na pipiliin sa party</li>
</ul>
''',
 faq=[('Libre ba ang Certificate Maker?', 'Oo. Walang sign-up, walang bayad at walang watermark. Gumagana ito sa phone at laptop.'),
      ('Puwede bang Tagalog ang certificate?', 'Oo. Piliin ang “Sertipiko ng Parangal” at ang Tagalog na linya sa listahan ng maker, o i-type ang sarili ninyong wording.'),
      ('Paano kung iba-iba ang award ng bawat tao?', 'Ilagay ang award sa katabing box ng pangalan. Sa buong Certificate Maker, i-type ang bawat tao bilang “Pangalan | Award,” halimbawa “Ana Reyes | Best Noche Buena Dish.” Ang {2} sa wording ang napapalitan ng award.'),
      ('Puwede ba ito sa office o school Christmas party?', 'Oo. Palitan ang Bible verse ng pagbati gaya ng “Merry Christmas and a blessed New Year!” at ilagay ang pangalan ng company o school.'),
      ('Na-a-upload ba ang names?', 'Hindi. Sa browser ninyo ginagawa ang certificates at sa device ninyo lang naka-save ang names.')]),
en=dict(
 title='Christmas Party Awards: Certificate Ideas, Wording and a Free Maker | Guide',
 desc='Award ideas for the church Christmas party, wording in English and Tagalog, and a free Certificate Maker with a Christmas border. Make the certificates right on this page.',
 small='Guide · Christmas party',
 h1='Christmas party awards: certificate ideas, wording and a free maker',
 lead='For pastors, youth leaders and the Christmas party committee. Pick the awards, type the names, and download certificates with a Christmas border, right on this page.',
 maker='Certificate Maker: Christmas awards',
 srcnote='This guide draws on the Bible (King James Version) and Christian publications.',
 toc=[('make', 'Make them now'), ('ideas', 'Award ideas'), ('wording', 'Wording'), ('why', 'Why give awards'), ('print', 'Printing'), ('checklist', 'Checklist'), ('faq', 'FAQ'), ('sources', 'Sources')],
 body='''<p>At the end of the Christmas party, the awards are often the happiest part: Best in Christmas Costume, Best Noche Buena Dish, Most Cheerful Volunteer. The joy lasts longer when the winner takes home a certificate. Here are award ideas, wording you can copy, and the Certificate Maker itself, so you don’t have to leave this page.</p>

<h2 id="make">1. Make the certificates right here</h2>
<ol>
<li>Type each winner’s name, and their award in the box beside it.</li>
<li>Tap Next. Add your church’s name, the date and who will sign. You can change the event line and the Bible verse.</li>
<li>Check the preview, then download the PDF or print. You get one certificate per person.</li>
</ol>
{MAKER}
<p class="note">The Christmas holly border, red and green lettering and Luke 2:14 are already set. To change the font, colors or border, tap “Open the full Certificate Maker” below the maker. It is free, with no sign-up, and the names stay on your device.</p>

<h2 id="ideas">2. Award ideas for the church Christmas party</h2>
<h3>For everyone</h3>
<ul class="ideas">
<li>Best in Christmas Costume</li>
<li>Best Noche Buena Dish</li>
<li>Most Creative Gift Wrapper</li>
<li>Best Christmas Dance Number (for groups)</li>
<li>Parol-Making Champion</li>
<li>Christmas Carol Champion</li>
</ul>
<h3>For kids and youth</h3>
<ul class="ideas">
<li>Best in Christmas Recitation</li>
<li>Bible Quiz Champion</li>
<li>Best Nativity Play Actor</li>
<li>Most Helpful Youth</li>
<li>Sunday School Perfect Attendance (it has its own <a href="/certificate/perfect-attendance-certificate/">Perfect Attendance maker</a>)</li>
</ul>
<h3>For volunteers and ministry teams</h3>
<ul class="ideas">
<li>Faithful Servant Award</li>
<li>Christmas Program Hero (for the sound, media and stage team)</li>
<li>Most Cheerful Usher</li>
<li>Kitchen Crew Champion</li>
<li>Choir and Worship Team Appreciation</li>
</ul>
<p>Skip teasing awards like “Biggest Eater” or “Always Late.” They get a laugh on stage, but they can hurt the person and their family. Scripture reminds us that what we say should be “good to the use of edifying, that it may minister grace unto the hearers.”[[eph429]] Choose an award the person would be glad to hear read in front of the whole church.</p>

<h2 id="wording">3. Wording you can copy</h2>
<p>These lines are already in the maker’s lists. The <b>{2}</b> in the wording is replaced by each person’s award.</p>
<div class="ex"><span class="lb">English, for games and contests</span><p>Certificate of Award</p><p>This certificate is proudly awarded to</p><p><i>[Name]</i></p><p>as Best in Christmas Costume during our Christmas Fellowship 2026</p></div>
<div class="ex"><span class="lb">Tagalog, for games and contests</span><p>Sertipiko ng Parangal</p><p>Ang sertipikong ito ay buong-galak na iginagawad kay</p><p><i>[Name]</i></p><p>bilang Best in Christmas Costume sa aming Christmas Fellowship 2026</p></div>
<div class="ex"><span class="lb">English, for volunteers</span><p>Certificate of Appreciation</p><p>This certificate is presented to</p><p><i>[Name]</i></p><p>for faithfully serving in our Christmas Program 2026</p></div>
<div class="ex"><span class="lb">Tagalog, for volunteers</span><p>Sertipiko ng Pasasalamat</p><p>Ang sertipikong ito ay iginagawad kay</p><p><i>[Name]</i></p><p>bilang pasasalamat sa tapat na paglilingkod sa aming Christmas Program 2026</p></div>
<h3>Bible verses for a Christmas certificate</h3>
<p class="vs">“Glory to God in the highest, and on earth peace, good will toward men.”<cite>Luke 2:14 (KJV)</cite></p>
<p class="vs">“For unto you is born this day in the city of David a Saviour, which is Christ the Lord.”<cite>Luke 2:11 (KJV)</cite></p>
<p class="vs">“Thanks be unto God for his unspeakable gift.”<cite>2 Corinthians 9:15 (KJV)</cite></p>
<p>For other kinds of certificates, see the <a href="/guides/en/certificate-wording/">certificate wording examples for church</a>.</p>

<h2 id="why">4. Why awards belong at the Christmas party</h2>
<p>It is more than a game. Romans 12:10 says, “in honour preferring one another.”[[rom1210]] A Ligonier Ministries devotional describes honoring as being quick to praise what fellow believers have done and how they have served, with a humility that wants others to get the credit.[[ligonier]] On his blog at The Gospel Coalition, Ray Ortlund writes that churches should be known as places where people celebrate one another’s worth.[[tgc]]</p>
<p>The Christmas party is also a chance to thank, in front of the church, the volunteers who served all year. A Lifeway Student Ministry article lists public recognition at events and services, and a small handwritten note, among five ways to care for volunteers.[[lifeway]] A certificate does both: the thanks are given in front of everyone, and the volunteer takes home a written thank-you.</p>

<h2 id="print">5. Printing and giving them out</h2>
<ul>
<li><b>To save paper:</b> in the last step, choose Half short bond and tick “Print 2 on one short bond sheet.” Two certificates fit on each sheet; cut them in half.</li>
<li><b>Paper:</b> specialty board or cream paper looks best. With an inkjet, let the ink dry before stacking.</li>
<li><b>Signatures:</b> have the pastor and the chairperson sign before the party starts, so you can hand them out right away.</li>
<li><b>Winners chosen at the party:</b> bring a laptop and printer, or print afterwards and hand them out the next Sunday.</li>
<li><b>Keep the PDF:</b> next year, open it in the Certificate Maker to get the same design and just change the names.</li>
</ul>
<p>Having a raffle too? Read the <a href="/guides/en/church-christmas-raffle/">guide to a fair raffle at the church Christmas party</a> and use the free <a href="/raffle/">Raffle Draw</a>. For Christmas greeting cards to post or send, use <a href="/pagbati/">Pagbati</a>.</p>

<h2 id="checklist">Checklist before the party</h2>
<ul class="chk">
<li>The awards are chosen, and so is who picks the winners</li>
<li>The names and awards of winners already known are typed in</li>
<li>The names are spelled right (ask the family if unsure)</li>
<li>The church name, date and signers are correct</li>
<li>Certificates are printed, signed and stacked in the order they will be called</li>
<li>A laptop and printer are packed, or there is a plan for awards chosen at the party</li>
</ul>
''',
 faq=[('Is the Certificate Maker free?', 'Yes. There is no sign-up, no fee and no watermark. It works on phones and laptops.'),
      ('Can the certificate be in Tagalog?', 'Yes. Pick “Sertipiko ng Parangal” and a Tagalog line from the maker’s lists, or type your own wording.'),
      ('What if each person has a different award?', 'Put the award in the box next to the name. In the full Certificate Maker, type each person as “Name | Award,” for example “Ana Reyes | Best Noche Buena Dish.” The {2} in the wording is replaced by the award.'),
      ('Can I use it for an office or school Christmas party?', 'Yes. Swap the Bible verse for a greeting such as “Merry Christmas and a blessed New Year!” and add your company or school name.'),
      ('Are the names uploaded anywhere?', 'No. The certificates are made in your browser, and the names are saved only on your device.')])),
]

from cert_guides_more import MORE  # resource speakers, offices, schools and nonprofits
GUIDES += MORE
from cert_guides_church import CHURCH  # church occasions, Tagalog wording and ordination
GUIDES += CHURCH
from cert_guides_types import TYPES_GUIDES  # guides for the Participation and Completion makers
GUIDES += TYPES_GUIDES

if __name__ == '__main__':
    for g in GUIDES:
        for lang in ('tl', 'en'):
            path = f'guides/{g["slug"]}/index.html' if lang == 'tl' else f'guides/en/{g["slug"]}/index.html'
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path, 'w', encoding='utf-8').write(page(lang, g))
            print('wrote', path)
