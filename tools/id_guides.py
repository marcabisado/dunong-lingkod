#!/usr/bin/env python3
"""Writes the ID Maker guide, in Taglish (guides/SLUG/) and English (guides/en/SLUG/).
Run from the repository root:  python3 tools/id_guides.py && python3 tools/build.py"""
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
           "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org"}, "datePublished": "2026-12-16", "dateModified": "2026-12-16",
           "image": f"{B}/id/og.png"},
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
<meta property="og:image" content="{B}/id/og.png"><meta name="twitter:card" content="summary_large_image">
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
    return (f'<div class="cta"><p>{"Libre, walang sign-up, walang watermark, at gumagana sa phone at laptop." if tl else "Free, no sign-up, no watermark, and works on phones and laptops."}</p>'
            f'<a class="btn" href="/id/">{"Buksan ang ID Maker" if tl else "Open the ID Maker"}</a></div>')


COUNT_TL = '''<div class="tw"><table class="tbl"><thead><tr><th>Laki ng ID</th><th>Short bond (Letter)</th><th>Long bond o A4</th></tr></thead><tbody>
<tr><td class="t">ID card (2.13 × 3.38 in)</td><td>9</td><td>10</td></tr>
<tr><td class="t">Big badge (4 × 6 in)</td><td></td><td>4 (long bond)</td></tr>
</tbody></table></div>'''
COUNT_EN = '''<div class="tw"><table class="tbl"><thead><tr><th>ID size</th><th>Short bond (Letter)</th><th>Long bond or A4</th></tr></thead><tbody>
<tr><td class="t">ID card (2.13 × 3.38 in)</td><td>9</td><td>10</td></tr>
<tr><td class="t">Big badge (4 × 6 in)</td><td></td><td>4 (long bond)</td></tr>
</tbody></table></div>'''

GUIDES = [
dict(slug='id-maker',
tl=dict(
 title='Libreng ID Maker para sa VBS, Sunday School at Church Events | Dunong Agapay',
 desc='Gumawa ng name IDs para sa buong VBS o church event nang sabay-sabay. I-paste ang names, piliin ang size, i-download ang PDF. Libre, walang sign-up.',
 small='Gabay · ID Maker',
 h1='Paano gumawa ng IDs para sa VBS at church events (libre)',
 lead='I-paste lang ang names, at gagawa ang ID Maker ng isang ID bawat tao, pare-pareho ang design, marami sa isang page. Libre, walang sign-up, walang password na tatandaan, at walang watermark.',
 toc=[('need', 'Ano ang kailangan mo'), ('steps', 'Step by step'), ('count', 'Ilan ang kasya sa isang page'), ('print', 'Tips sa pag-print'), ('safe', 'Ligtas ba ang names ng kids?'), ('faq', 'Mga madalas itanong')],
 body='''<p>Pang-VBS, Sunday School, youth camp, seminar o Christmas program. Kahit 100 kids, isang listahan lang ang ipe-paste mo.</p>
<h2 id="need">Ano ang kailangan mo</h2>
<ul>
<li>Listahan ng names (pwedeng galing sa Google Sheets o Excel)</li>
<li>Logo ng church o organization (optional)</li>
<li>Printer at papel: short bond, long bond o A4</li>
</ul>
<h2 id="steps">Step by step</h2>
<ol>
<li><strong>Ilagay ang names.</strong> Sa box na “Names, isa bawat linya,” isang pangalan bawat linya. Para may sariling level ang isang tao, lagyan ng | pagkatapos ng name, halimbawa: <em>Ana Reyes | Grade 3</em>. Pwede ring i-paste ang dalawang columns (names at levels) mula sa Excel o Google Sheets. Kung nasa Google Sheets ang listahan, pwede ring i-download ito bilang Excel (File › Download › Microsoft Excel), tapos piliin ang file sa ID Maker. Para naka-capital lahat, i-check ang “Gawing ALL CAPS ang names.”</li>
<li><strong>Organization at level.</strong> I-type ang “Pangalan ng organization.” Kung iisa ang level ng lahat, ilagay sa “Level para sa lahat (optional).” Pwede ring mag-upload ng logo.</li>
<li><strong>Itsura.</strong> Piliin ang border, kulay at istilo ng letra: Montserrat (bold at malinaw), Poppins (round at modern), Cinzel (classic), Lora (book style) o Fredoka (masaya, pambata).</li>
<li><strong>Laki at papel.</strong> Laki ng ID: ID card (2.13 × 3.38 in), Badge (3 × 4 in), Big badge (4 × 6 in) o sariling size. Direksyon: patayo (portrait) o pahiga (landscape). Papel: short bond, long bond o A4. Cut lines: putol-putol na cut lines, maliit na marka sa gilid lang, o walang cut lines.</li>
<li><strong>I-check ang preview,</strong> tapos pindutin ang “I-download ang PDF” o “I-print.”</li>
</ol>
{CTA}
<h2 id="count">Ilan ang kasya sa isang page</h2>
''' + COUNT_TL + '''
<p>Kusang iniikot ng ID Maker ang page kapag mas marami ang kasya nang pahiga, at ipinapakita nito ang bilang bago ka mag-print.</p>
<h2 id="print">Tips sa pag-print</h2>
<ul>
<li>Sa print window, gawing <strong>100% (Actual size)</strong> ang Scale, hindi “Fit to page.” Kapag fit to page, liliit ang IDs.</li>
<li>Mag-print muna ng isang test page bago ang lahat.</li>
<li>Gupitin sa cut lines. Para sa VBS, pwedeng ilagay sa plastic ID holder o i-laminate.</li>
</ul>
<h2 id="safe">Ligtas ba ang names ng kids?</h2>
<p>Oo. Sa browser mo lang ginagawa ang IDs, at hindi ina-upload ang names. Naka-save lang ang entries sa device mo para sa susunod na gamit. Para sa kids, first name at level lang ang kailangan; hindi kailangan ng apelyido o pangalan ng school.</p>
<h2 id="more">Baka kailangan mo rin</h2>
<ul>
<li><a href="/certificate/">Certificate Maker</a>: certificates para sa buong VBS nang sabay-sabay</li>
<li><a href="/guides/vbs-online-registration/">Online registration para sa VBS</a>, bago pa ang unang araw</li>
<li><a href="/templates/">Google Sheets templates</a>: ready na listahan ng kids at members</li>
</ul>
''',
 faq=[('Bakit mas maliit ang na-print na IDs kaysa sa piniling size?', 'Naka-“Fit to page” ang print window. Gawing 100% o Actual size ang Scale, tapos i-print ulit.'),
      ('Ina-upload ba ang names?', 'Hindi. Sa device mo lang ginagawa ang lahat, at doon lang din naka-save ang entries.'),
      ('Kailangan ba ng account?', 'Hindi. Walang sign-up at walang password. Buksan lang ang ID Maker at simulan.'),
      ('Pwede bang magkakaiba ang level ng bawat tao?', 'Oo. Isulat ang level pagkatapos ng | sa tabi ng name, halimbawa “Ana Reyes | Grade 3,” o i-paste ang dalawang columns mula sa Excel o Google Sheets.')]),
en=dict(
 title='Free ID Maker for VBS, Sunday School and Church Events | Dunong Agapay',
 desc='Make name IDs for a whole VBS or church event at once. Paste the names, pick a size, download the PDF. Free, no sign-up.',
 small='Guide · ID Maker',
 h1='How to make IDs for VBS and church events (free)',
 lead='Paste the names and the ID Maker makes one ID per person, all in the same design, many to a page. Free, no sign-up, no password to remember and no watermark.',
 toc=[('need', 'What you need'), ('steps', 'Step by step'), ('count', 'How many fit on a page'), ('print', 'Printing tips'), ('safe', 'Are the kids’ names safe?'), ('faq', 'Frequently asked questions')],
 body='''<p>For VBS, Sunday School, youth camp, seminars or a Christmas program. Even for 100 kids, you paste one list.</p>
<h2 id="need">What you need</h2>
<ul>
<li>A list of names (it can come from Google Sheets or Excel)</li>
<li>Your church or organization’s logo (optional)</li>
<li>A printer and paper: short bond, long bond or A4</li>
</ul>
<h2 id="steps">Step by step</h2>
<ol>
<li><strong>Add the names.</strong> In the “Names, one per line” box, put one name on each line. To give someone their own level, add a | after the name, for example: <em>Ana Reyes | Grade 3</em>. You can also paste two columns (names and levels) from Excel or Google Sheets. If your list is in Google Sheets, you can download it as Excel (File › Download › Microsoft Excel) and choose the file in the ID Maker. To put every name in capitals, tick “Write the names in ALL CAPS.”</li>
<li><strong>Organization and level.</strong> Type the “Name of the organization.” If everyone has the same level, put it in “Level for everyone (optional).” You can also upload a logo.</li>
<li><strong>Look.</strong> Pick the border, color and letter style: Montserrat (bold and clear), Poppins (round and modern), Cinzel (classic), Lora (book style) or Fredoka (fun, for kids).</li>
<li><strong>Size and paper.</strong> ID size: ID card (2.13 × 3.38 in), Badge (3 × 4 in), Big badge (4 × 6 in) or your own size. Direction: standing (portrait) or lying down (landscape). Paper: short bond, long bond or A4. Cut lines: dashed cut lines, small marks at the edges only, or no cut lines.</li>
<li><strong>Check the preview,</strong> then press “Download PDF” or “Print.”</li>
</ol>
{CTA}
<h2 id="count">How many fit on a page</h2>
''' + COUNT_EN + '''
<p>The ID Maker turns the page sideways by itself when more IDs fit that way, and shows the count before you print.</p>
<h2 id="print">Printing tips</h2>
<ul>
<li>In the print window, set Scale to <strong>100% (Actual size)</strong>, not “Fit to page.” With fit to page, the IDs come out smaller.</li>
<li>Print one test page before printing them all.</li>
<li>Cut along the cut lines. For VBS, you can slip them into plastic ID holders or laminate them.</li>
</ul>
<h2 id="safe">Are the kids’ names safe?</h2>
<p>Yes. The IDs are made in your browser, and the names are not uploaded. Your entries are saved only on your device for next time. For kids, a first name and level are enough; there’s no need for a surname or the name of their school.</p>
<h2 id="more">You might also need</h2>
<ul>
<li><a href="/certificate/">Certificate Maker</a>: certificates for the whole VBS at once</li>
<li><a href="/guides/vbs-online-registration/">Online registration for VBS</a>, before the first day</li>
<li><a href="/templates/">Google Sheets templates</a>: ready-made lists of kids and members</li>
</ul>
''',
 faq=[('Why do my IDs print smaller than the size I chose?', 'The print window was set to Fit to page. Set Scale to 100% or Actual size, then print again.'),
      ('Are the names uploaded anywhere?', 'No. Everything is made on your device, and your entries are saved only there.'),
      ('Do I need an account?', 'No. There is no sign-up and no password. Just open the ID Maker and start.'),
      ('Can each person have a different level?', 'Yes. Write the level after a | next to the name, for example “Ana Reyes | Grade 3,” or paste two columns from Excel or Google Sheets.')])),
]

for g in GUIDES:
    for lang in ('tl', 'en'):
        d = g[lang]
        path = f'guides/{g["slug"]}/index.html' if lang == 'tl' else f'guides/en/{g["slug"]}/index.html'
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, 'w', encoding='utf-8').write(tscroll(page(lang, g['slug'], d['title'], d['desc'], d['small'], d['h1'], d['lead'], d['toc'], d['body'], d['faq'], cta(lang == 'tl'))))
        print('wrote', path)
