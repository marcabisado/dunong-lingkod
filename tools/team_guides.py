# Awitan Team guide series (Taglish + English). Run: python3 tools/team_guides.py, then python3 tools/build.py
import json,os,html
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS=(open(ROOT+'/tools/parts/guide-css.txt').read().rstrip('\n')+'\n</style>').replace('</style>','''.series{border:1px solid var(--line);background:var(--card);border-radius:14px;padding:14px 18px;margin:30px 0;font-size:16px}.series ol{margin:6px 0 0}.series li{margin:3px 0}.series .now{font-weight:700}
.feat{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,230px),1fr));gap:12px;margin:16px 0}.feat>div{border:1px solid var(--line);background:var(--card);border-radius:14px;padding:14px 16px}.feat .i{font-size:26px;display:block;line-height:1.2}.feat b{display:block;font-size:17px;margin:4px 0 2px}.feat p{margin:0;font-size:15.5px;color:var(--soft)}
.scn{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:14px;margin:16px 0}.scn a,.scn>div{display:block;border:1px solid var(--line);background:var(--card);border-radius:14px;padding:16px 18px;text-decoration:none;color:inherit}.scn h3{margin:0 0 4px;font-size:18px}.scn p{margin:0;font-size:15.5px;color:var(--soft)}.scn span{display:inline-block;margin-top:8px;font-weight:600;color:var(--acd)}
ol.steps{counter-reset:s;list-style:none;padding:0}ol.steps>li{counter-increment:s;position:relative;padding-left:44px;margin:14px 0}ol.steps>li::before{content:counter(s);position:absolute;left:0;top:.1em;width:30px;height:30px;border-radius:50%;background:var(--mat);color:#2b2414;font-weight:700;display:grid;place-items:center;font-size:15px}
.tip{border-left:4px solid var(--acd);padding:8px 14px;background:var(--card);border-radius:0 12px 12px 0;margin:14px 0}
.story{font-family:Lora,Georgia,serif;font-size:18px;line-height:1.6;border-left:4px solid var(--mat);padding:2px 0 2px 16px;margin:16px 0}
.hero .lsw{font-size:14px;color:#2b2414}.hero .lsw b{font-weight:700}.hero .lsw a{font-weight:600}@media(prefers-color-scheme:dark){.hero .lsw{color:#f4eee0}}
.ui{display:inline-block;padding:0 8px;border:1px solid var(--line);border-radius:8px;background:var(--card);font-weight:600;font-size:.92em}
</style>''')
B='https://agapay.dunong.org'
NOTE_FIL='<p class="note" style="margin-top:32px">Gabay mula sa Dunong Agapay, libreng tools para sa church at ministry. Ang church ninyo ang nagpapasya kung anong songs ang idadagdag at ishe-share, at responsable kayo sa paggamit nito. Basahin ang <a href="/songs/terms/">Terms of Use</a>.</p>'
NOTE_EN='<p class="note" style="margin-top:32px">A guide from Dunong Agapay, free tools for churches and ministries. Your church decides which songs to add and share, and is responsible for how it uses them. Read the <a href="/songs/terms/">Terms of Use</a>.</p>'
SERIES_EN=[('awitan-team','Why Team is the most useful part of Awitan'),('awitan-team-setup','How to start a Team and invite your worship team'),('awitan-team-links','Editor, worship team and small group links'),('awitan-lineup-sync','A lineup that shows up on every team member\'s phone'),('awitan-livestream-worship','Lyrics for online Bible studies and livestreams'),('awitan-presenter','Lyrics on the church TV, live from the lineup'),('worship-without-tv','Cell group worship with no TV, only phones')]
SERIES=[('awitan-team','Bakit Team ang pinakamahalagang feature ng Awitan'),('awitan-team-setup','Paano gumawa ng Team at pasalihin ang worship team'),('awitan-team-links','Editor, worship team at small group links'),('awitan-lineup-sync','Lineup na kusang lumalabas sa phone ng buong team'),('awitan-livestream-worship','Lyrics para sa online Bible study at livestream'),('awitan-presenter','Lyrics sa TV ng church, live mula sa lineup'),('worship-without-tv','Cell group na walang TV, phones lang')]
def series(cur,S=None,lab=('📚 Serye: Awitan Team','binabasa mo','Serye ng gabay'),pre='/guides/'):
    S=S or SERIES
    li=''.join(f'<li class="now">{t} <small>({lab[1]})</small></li>' if s==cur else f'<li><a href="{pre}{s}/">{t}</a></li>' for s,t in S)
    return f'<aside class="series" aria-label="{lab[2]}"><b>{lab[0]}</b><ol>{li}</ol></aside>'
def page(slug,title,desc,h1,lead,small,toc,body,faq,lang='fil',ser=None):
    fil=f'{B}/guides/{slug}/';en=f'{B}/guides/en/{slug}/'
    url=fil if lang=='fil' else en
    # an FAQ page passes groups: [(heading, id, [(q, a), ...]), ...]
    groups=faq if faq and len(faq[0])==3 and isinstance(faq[0][2],list) else None
    if groups:faq=[qa for _,_,qs in groups for qa in qs]
    EN=lang=='en'
    alt=f'<link rel="alternate" hreflang="fil" href="{fil}"><link rel="alternate" hreflang="en" href="{en}"><link rel="alternate" hreflang="x-default" href="{fil}">'
    sw=f'<a href="{fil.replace(B,"")}" hreflang="fil" lang="fil">Tagalog</a> · <b>English</b>' if EN else f'<b>Tagalog</b> · <a href="{en.replace(B,"")}" hreflang="en" lang="en">English</a>'
    dfam=open(ROOT+('/tools/parts/dfam-en.html' if EN else '/tmp/gen/dfam_fil.html'.replace('/tmp/gen/dfam_fil.html','/tools/parts/dfam-fil.html'))).read()
    ld=[{"@context":"https://schema.org","@type":"Article","headline":h1,"description":desc,"url":url,"inLanguage":lang,"datePublished":"2026-12-06","author":{"@type":"Organization","name":"Dunong"},"publisher":{"@type":"Organization","name":"Dunong","url":"https://dunong.org"}}]
    if faq: ld.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":html.unescape(__import__('re').sub('<[^>]+>','',a))}} for q,a in faq]})
    ld.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Dunong Agapay","item":B+"/"},{"@type":"ListItem","position":2,"name":"Guides","item":B+"/guides/"},{"@type":"ListItem","position":3,"name":h1,"item":url}]})
    tochtml=('<nav class="toc" aria-label="'+('Contents' if EN else 'Laman')+'"><b>'+('In this guide' if EN else 'Laman ng gabay')+'</b>'+''.join(f'<a href="#{a}">{t}</a>' for a,t in toc)+'</nav>') if toc else ''
    faqhtml=('<h2 id="faq">'+('Frequently asked questions' if EN else 'Mga madalas itanong')+'</h2>'+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in faq)) if faq else ''
    if groups:faqhtml=''.join(f'<h2 id="{gid}">{gh}</h2>'+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in qs) for gh,gid,qs in groups)
    e=html.escape
    out=f'''<!DOCTYPE html>
<!-- Made by Dunong (https://dunong.org). Free to use and share. Keep the visible "Made by Dunong" credit and do not sell it. -->
<html lang="{lang}">
<head>
<meta charset="utf-8">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#e3c786">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">{alt}
<meta property="og:type" content="article"><meta property="og:site_name" content="Dunong Agapay">
<meta property="og:title" content="{e(h1)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{B}/certificate/og.png"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&family=Lora:ital@0;1&display=swap" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&family=Lora:ital@0;1&display=swap"></noscript>
{CSS}
<!--lan--><!--/lan-->
</head>
<body>
<header class="hero">
 <div class="nav"><a href="/guides/">‹ Guides</a><span class="lsw">{sw} · <a class="made" href="https://dunong.org" target="_blank" rel="noopener">Made by Dunong</a></span></div>
 <small>{small}</small>
 <h1>{h1}</h1>
 <p>{lead}</p>
</header>
<main>
<article class="art">
{tochtml}
{body}
{(ser(slug,EN) if ser else series(slug,SERIES_EN,('📚 Series: Awitan Team','you are reading this','Guide series'),'/guides/en/') if EN else series(slug))}
{faqhtml}
{NOTE_EN if EN else NOTE_FIL}
</article>
</main>
<!--lfoot--><!--/lfoot-->
{dfam}
</body>
</html>
'''
    d=f'{ROOT}/guides/{"en/" if EN else ""}{slug}'
    os.makedirs(d,exist_ok=True);open(d+'/index.html','w').write(out)

CTA='<div class="cta"><p>{}</p><a class="btn" href="/songs/">Buksan ang Awitan ›</a></div>'

# ---------- 1. hub ----------
page('awitan-team',
 'Awitan Team: Iisang Song Library at Lineup para sa Buong Worship Team · Gabay',
 'Bakit ang Team ng Awitan ang pinakamadaling paraan para pare-pareho ang songs, chords at lineup ng worship team: libre, walang sign-up, kusang nagsi-sync, gumagana offline, at may Lead group.',
 'Awitan Team: iisang song library para sa buong worship team',
 'Isang link lang, pare-pareho na ang songs, chords at lineup sa phone ng singers at musicians. Libre, walang sign-up, at gumagana kahit mahina ang signal.',
 'Gabay · Awitan Team',
 [('kilala','Pamilyar ba ito?'),('ano','Ano ang Team'),('bakit','Bakit bagay sa church'),('links','Mga link'),('scenarios','Paano ginagamit'),('simula','Magsimula'),('faq','FAQ')],
 f'''<h2 id="kilala">Pamilyar ba ito?</h2>
<p class="story">Sabado ng gabi. Nag-send ang worship leader ng screenshot ng lineup sa group chat. Ang gitarista, iba ang key na nahanap sa internet. Ang keyboardist, lumang version ng chords ang hawak. Ang bagong singer, hindi alam kung saan hahanapin ang lyrics. Linggo ng umaga, may binago pa sa song number 3, kaya nag-send ulit ng panibagong screenshot.</p>
<p>Ito ang inaayos ng <b>Team</b> sa Awitan. Sa halip na magpasa-pasa ng screenshots, iisang song library at iisang lineup ang nasa phone ng lahat. Kapag may binago ang leader, kusang lalabas ito sa phone ng buong team.</p>

<h2 id="ano">Ano ang Team</h2>
<p>Ang Team ay song library na pinaghahatian ng buong worship team. Gagawa ang worship leader ng <b>team link</b> at ipapadala ito sa singers at musicians. Kapag binuksan nila ang link, pare-pareho na ang songs at lineups ninyo. Walang account, walang password at walang email na kailangan. Ang team link mismo ang susi.</p>
<div class="tip">Isipin ito na parang shared folder ng worship team, pero para sa songs at chords, at gumagana kahit walang internet.</div>

<h2 id="bakit">Bakit ito bagay sa church</h2>
<div class="feat">
<div><span class="i">🆓</span><b>Libre at walang account</b><p>Walang sign-up, password o subscription bawat member. Link lang ang kailangan.</p></div>
<div><span class="i">🔄</span><b>Kusang nagsi-sync</b><p>I-save ng leader ang song o lineup, at lalabas ito sa phone ng lahat: sa loob ng isang minuto kung bukas ang app, o pagbukas nila nito.</p></div>
<div><span class="i">📶</span><b>Gumagana kahit walang internet</b><p>Pagkatapos ng unang bukas, nasa phone na ang songs. Ang binago offline ay magsi-sync pagbalik ng signal.</p></div>
<div><span class="i">🎸</span><b>Tamang key bawat song</b><p>Piliin ang key sa lineup at nakaayos na ang chords para sa lahat. Hindi nito binabago ang orihinal na song.</p></div>
<div><span class="i">📡</span><b>Lead group</b><p>Sa oras ng worship, susunod ang phones sa song at section na pinili ng leader. Wala nang “Anong song na tayo?”</p></div>
<div><span class="i">📱</span><b>Link para sa buong grupo</b><p>Ang members ng cell group o viewers ng livestream ay bubuksan lang ang lineup link. Walang app na ii-install.</p></div>
<div><span class="i">🛟</span><b>Ligtas at naibabalik</b><p>Nasa “Recently deleted” nang 30 araw ang binura, at puwedeng mag-backup sa Excel. Kapag kumalat ang link, gumawa ng bago.</p></div>
<div><span class="i">🇵🇭</span><b>Para sa Filipino churches</b><p>English at Tagalog ang app, magaan sa data, at may Simple mode para sa pastors at cell group leaders.</p></div>
</div>

<h2 id="links">Mga link at gamit nila</h2>
<p>Madaling malito, kaya tandaan ito: magkakaiba ang kaya ng bawat link. Basahin ang <a href="/guides/awitan-team-links/">gabay sa team links</a> para sa detalye.</p>
<table class="tbl"><tr><th>Link</th><th>Para kanino</th><th>Ano ang kaya</th></tr>
<tr><td><b>Editor link</b></td><td>Leaders na nag-aasikaso ng Awitan</td><td>Lahat: songs, lahat ng lineups, team settings at links</td></tr>
<tr><td><b>Worship team link</b></td><td>Singers at musicians</td><td>Magdagdag at magbago ng songs at worship team lineups</td></tr>
<tr><td><b>Small group link</b></td><td>Song leader ng isang cell group</td><td>Gumawa ng lineups ng grupo nila lang. Naka-lock ang songs.</td></tr>
<tr><td><b>Lineup link</b><br><small>“Send to group”</small></td><td>Cell group, congregation, viewers ng livestream</td><td>Basa lang: lyrics ng lineup, may Chords button, A− A+ at dark mode. Kusang sumusunod sa leader.</td></tr>
<tr><td><b>Song book link</b></td><td>Buong church</td><td>Basa lang: lahat ng songs ninyo</td></tr></table>
<p class="note">Ang team link ay parang susi ng bahay. Sa worship team group chat lang ito ipadala, hindi sa public group o Facebook page.</p>

<h2 id="scenarios">Paano ito ginagamit ng churches</h2>
<div class="scn">
<a href="/guides/worship-without-tv/"><h3>📱 Cell group na phones lang</h3><p>Walang TV o projector. Ipadala ang lineup link sa group chat, at bawat isa ay may malaking lyrics sa sariling phone. Kapag nag-Lead group ka, sabay-sabay silang lilipat ng song.</p><span>Basahin ang gabay ›</span></a>
<a href="/guides/awitan-lineup-sync/"><h3>🎤 Song leader tuwing Linggo</h3><p>Gawin ang lineup sa Huwebes, palitan ang key sa Sabado, at pagdating ng Linggo, updated na ito sa phone ng buong banda nang walang pinapadalang bago.</p><span>Basahin ang gabay ›</span></a>
<a href="/guides/awitan-livestream-worship/"><h3>💻 Online Bible study at livestream</h3><p>I-pin ang lineup link sa Zoom chat o sa comments ng Facebook Live. Puwede ring i-share screen ang lyrics na kusang sumusunod sa phone ng leader.</p><span>Basahin ang gabay ›</span></a>
<div><h3>🥁 Band practice</h3><p>Ipakita ang QR code ng team link sa practice. Isang scan lang ng bagong member, nasa phone na niya ang lahat ng songs at chords.</p></div>
<div><h3>👨‍👩‍👧 Maraming ministry</h3><p>May sariling team ang youth, kids ministry at main service. Sa itaas ng app, lumipat lang sa library na kailangan mo.</p></div>
<div><h3>🙏 Pastor na hindi techy</h3><p>Sa Simple mode, ang buttons lang na kailangan ang lalabas. May Setup guide sa menu (⋯) na gagabay sa bawat hakbang.</p></div>
</div>

<h2 id="simula">Magsimula sa loob ng 5 minuto</h2>
<ol class="steps">
<li>Buksan ang <a href="/songs/">Awitan</a> at pumunta sa tab na <span class="ui">Team</span>.</li>
<li>Ilagay ang pangalan ng team, halimbawa “Zion Worship Team”, at i-tap ang <span class="ui">Start our team library</span>.</li>
<li>I-tap ang <span class="ui">Share</span> at ipadala ang team link sa group chat ng worship team. Tapos na.</li>
</ol>
<p>Para sa detalyadong hakbang, kasama ang ipapadalang message at kung paano ito i-install sa phone, basahin ang <a href="/guides/awitan-team-setup/">Paano gumawa ng Team at pasalihin ang worship team</a>.</p>
{CTA.format('Libre para sa kahit anong church o grupo. Walang sign-up.')}''',
 [('Magkano ang Team?','Libre. Walang bayad para sa leader o sa members, at walang sign-up. Huwag lang alisin ang “Made by Dunong” at huwag itong ibenta.'),
  ('Ilan ang puwedeng sumali?','Walang itinakdang limit ang app sa dami ng members. Lahat ng may team link ay kasama sa iisang library.'),
  ('Kailangan ba ng internet?','Kailangan ng internet sa unang bukas at para mag-sync. Pagkatapos noon, nasa phone na ang songs at gumagana kahit offline. Magsi-sync ang changes pagbalik ng internet.'),
  ('Paano kung sabay na nag-edit ang dalawang tao ng iisang song?','Ang pinakahuling na-save ang matitira. Para iwas-gulo, magkasundo kung sino ang nag-e-edit ng songs, halimbawa ang worship leader lang.'),
  ('Paano kung may umalis sa team o kumalat ang link?','Sa Team, i-tap ang “Make a new team link”. Hindi na gagana ang luma. Ipadala ang bago sa mga natitirang kasama.'),
  ('Paano ang copyright ng songs?','Ang church ninyo ang nagpapasya kung anong songs ang idadagdag, at responsable kayo dito. Karaniwang sakop ng church copyright license gaya ng CCLI ang lyrics na ginagamit sa services at small groups. Ilagay ang CCLI number sa details ng bawat song.')])

# ---------- 2. setup ----------
page('awitan-team-setup',
 'Paano Gumawa ng Team sa Awitan at Pasalihin ang Worship Team · Gabay',
 'Hakbang-hakbang na gabay sa paggawa ng team link sa Awitan, pagpapadala nito sa singers at musicians, pag-install sa phone, at pag-check kung synced ang songs.',
 'Paano gumawa ng Team sa Awitan at pasalihin ang worship team',
 'Limang minuto lang ito. Sa dulo, iisa na ang song library ng buong worship team.',
 'Gabay · Awitan Team · Bahagi 2',
 [('leader','Para sa worship leader'),('padala','Ipadala ang link'),('member','Para sa members'),('device','Sa ibang device'),('doble','Nakagawa ng dobleng team'),('sync','Paano malalaman kung synced'),('ayos','Kapag may nagbago'),('checklist','Checklist'),('faq','FAQ')],
 f'''<p>May dalawang bahagi ang gabay na ito: ang ginagawa ng worship leader (isang beses lang), at ang ginagawa ng bawat member (isang tap lang).</p>
<h2 id="leader">1. Para sa worship leader: gumawa ng Team</h2>
<ol class="steps">
<li>Buksan ang <a href="/songs/">agapay.dunong.org/songs</a> sa phone o laptop. Kung may songs ka na rito, mas mabuti, pero puwede ring magsimula nang wala.</li>
<li>I-tap ang tab na <span class="ui">Team</span> sa ibaba (sa phone) o sa itaas (sa laptop).</li>
<li>Sa <b>Team name</b>, ilagay ang pangalan ng team, halimbawa “Born in Zion Worship Team” o “Youth Band”.</li>
<li>Hayaang naka-check ang <span class="ui">Copy the songs and lineups on this device into the team</span> para madala ang songs na nasa phone mo na.</li>
<li>I-tap ang <span class="ui">Start our team library</span>. Lalabas ang <b>Editor link</b>. Ito ang susi ng buong team, kaya sa leaders lang ito.</li>
<li><b>I-save agad ang editor link.</b> I-tap ang <span class="ui">💾 I-save ang editor link (card)</span>. Mada-download ang isang larawan na may link at QR code. I-print o itago ito sa files ng church. Walang account ang Awitan, kaya kapag nawala ang editor link, hindi na ito maibabalik.</li>
</ol>
<div class="tip">Mas gusto mo ba ng gabay sa screen? Sa menu (⋯), piliin ang <span class="ui">Setup guide</span>. Isa-isang itatanong nito ang kailangan, kasama ang paggawa ng team.</div>

<h2 id="padala">2. Ipadala ang worship team link</h2>
<p>Huwag ipadala ang editor link sa buong team. Sa Team › <b>Team links</b>, i-tap ang <span class="ui">Gawin ang link</span> sa Worship team link (o sa setup guide, i-tap ang <span class="ui">Ipadala ang worship team link</span>). Para sa small groups, tingnan ang <a href="/guides/awitan-team-links/">gabay sa team links</a>. May tatlong paraan ng pagpapadala, nasa ilalim ng bawat link:</p>
<ul>
<li><span class="ui">Share</span>: bubukas ang share menu ng phone. Piliin ang Messenger, Viber o kung saan naroon ang group chat ng worship team.</li>
<li><span class="ui">Copy</span>: kopyahin at i-paste kahit saan.</li>
<li><span class="ui">QR code</span>: ipakita sa practice. I-scan ng members gamit ang camera ng phone nila.</li>
</ul>
<p>Puwede mong kopyahin itong message at idikit kasama ng link:</p>
<div class="ex"><span class="lb">Halimbawang message sa group chat</span><p>Hi team! Dito na natin ilalagay ang songs, chords at lineup tuwing Linggo. Pakibuksan ang link sa phone ninyo, libre at walang sign-up. I-save din ninyo sa home screen para madaling buksan. Huwag po itong i-share sa labas ng team. 🙏</p></div>
<p class="note">Kahit sino ang may team link ay puwedeng magdagdag, magbago at magbura ng songs. Kaya sa worship team lang ito ipadala, hindi sa buong church o sa public group.</p>

<h2 id="member">3. Para sa members: buksan ang link</h2>
<ol class="steps">
<li>I-tap ang team link na ipinadala ng leader. Bubukas ang Awitan sa browser.</li>
<li>Hintayin ang ilang segundo. Lalabas ang pangalan ng team sa itaas, at ang songs at lineups ninyo.</li>
<li>I-save sa home screen para parang app: sa <b>Android (Chrome)</b>, i-tap ang ⋮ at piliin ang <b>Add to Home screen</b> o <b>Install app</b>. Sa <b>iPhone (Safari)</b>, i-tap ang Share button at piliin ang <b>Add to Home Screen</b>.</li>
</ol>
<div class="tip">Kung binuksan ang link sa loob ng Messenger, i-tap ang ⋮ o ang compass icon at piliin ang “Open in browser” para ma-install ito sa home screen.</div>
<p>Kung marami kang library, halimbawa ang sarili mong songs at ang songs ng team, makikita ang pangalan ng library sa itaas ng app. I-tap ito para lumipat.</p>

<h2 id="device">4. Sumali mula sa ibang device (laptop, bagong phone)</h2>
<p>Gumawa ka ng team sa isang device, at gusto mo itong buksan sa iba, halimbawa sa laptop? <b>Huwag nang gumawa ng bagong team.</b> Ang kailangan lang ay ang <b>team link</b>.</p>
<ol class="steps">
<li>Kunin ang team link: sa device na kasali na, pumunta sa <span class="ui">Team</span> at i-tap ang <span class="ui">Copy</span>, <span class="ui">Share</span> o <span class="ui">QR code</span>. Puwede ring hanapin ito sa group chat kung saan ito ipinadala, o hingin sa worship leader.</li>
<li>Sa bagong device, buksan ang link (o i-scan ang QR code). Puwede ring i-paste ito sa tab na Team, sa ilalim ng <span class="ui">Join a team</span>.</li>
<li>Lalabas ang pangalan ng team sa itaas, may berdeng tuldok, at darating ang songs at lineups.</li>
</ol>
<div class="tip">I-pin ang team link sa group chat ng worship team, o i-save sa notes ng phone. Walang account ang Awitan, kaya kung mawala ang link sa lahat ng device at chat, hindi na ito mababawi.</div>

<h2 id="doble">5. Napindot ang “Start our team library” kahit may team na</h2>
<p>Walang nasira. Ang nangyari lang, may bagong hiwalay na library na walang kinalaman sa totoong team ninyo. Ganito ito ayusin:</p>
<ol class="steps">
<li><b>May naidagdag ka bang songs sa maling team?</b> Kung oo, sa menu (⋯) piliin ang <span class="ui">Share our songs with another church</span> at i-download ang file. Kung wala, laktawan ito.</li>
<li>Habang nasa maling team, pumunta sa <span class="ui">Team</span> at i-tap ang <span class="ui">Remove this team from this device</span>.</li>
<li>Buksan ang team link ng totoong team ninyo (tingnan ang Bahagi 4).</li>
<li>Kung may file ka mula sa hakbang 1, pumunta sa <span class="ui">From files</span> at piliin ito. Naka-uncheck na ang songs na nasa team na, kaya walang doble. I-tap ang <span class="ui">Add songs</span>.</li>
</ol>
<p class="note">Hindi na magagamit ang maling team dahil walang ibang may hawak ng link nito. Puwede na itong kalimutan.</p>

<h2 id="sync">6. Paano malalaman kung synced</h2>
<ul>
<li>May maliit na <b>berdeng tuldok</b> sa tabi ng pangalan ng team kapag maayos ang sync.</li>
<li>Sa tab na Team, makikita ang “Up to date just now”. I-tap ang <span class="ui">Update now</span> kung gusto mong kunin agad ang pinakabagong changes.</li>
<li>Kapag walang internet, sasabihin ng app na naka-save ang changes sa device at magsi-sync mamaya. Hindi mawawala ang ginawa mo.</li>
</ul>

<h2 id="ayos">7. Kapag may nagbago sa team</h2>
<ul>
<li><b>May bagong member:</b> ipadala lang ang parehong team link, o ipa-scan ang QR code.</li>
<li><b>May umalis, o napunta ang link sa iba:</b> i-tap ang <span class="ui">Make a new team link</span>. Hindi na gagana ang luma, kaya ipadala ang bago sa mga natitirang kasama.</li>
<li><b>Nagpalit ng phone:</b> buksan lang ulit ang team link sa bagong phone. Nasa team ang songs, hindi sa lumang phone.</li>
<li><b>Ayaw nang makita ang team sa isang device:</b> i-tap ang <span class="ui">Remove this team from this device</span>. Hindi nito binubura ang songs ng team.</li>
<li><b>May nabura nang hindi sinasadya:</b> nasa “Recently deleted” ito sa ibaba ng listahan ng songs nang 30 araw. I-tap ang Restore at babalik ito para sa lahat.</li>
</ul>

<h2 id="checklist">Checklist</h2>
<ul class="chk">
<li>Nagawa ang team at may pangalan</li>
<li>Naipadala ang team link sa worship team group chat lang</li>
<li>Nabuksan ng bawat member ang link at nakita ang songs</li>
<li>Naka-save sa home screen ng members</li>
<li>May backup file (menu ⋯ › Save a copy) sa Google Drive</li>
</ul>
{CTA.format('Gawin na ang team ninyo ngayon. Libre at walang sign-up.')}''',
 [('Kailangan bang may account ang members?','Hindi. Bubuksan lang nila ang team link. Walang email, password o sign-up.'),
  ('Puwede bang sa laptop at phone sabay?','Oo. Buksan ang parehong team link sa bawat device. Pare-pareho ang songs sa lahat. Huwag nang gumawa ng bagong team sa pangalawang device.'),
  ('Ano ang kailangan para sumali sa team ng church namin?','Ang team link lang, mula sa worship leader o sa Team tab ng device na kasali na. Walang account o password.'),
  ('Paano kung nakagawa ako ng pangalawang team nang hindi sinasadya?','I-tap ang “Remove this team from this device” sa maling team, tapos buksan ang team link ng totoong team. Kung may songs kang naidagdag doon, i-download muna gamit ang “Share our songs with another church” at i-import sa totoong team.'),
  ('Saan nakatago ang songs ng team?','Nasa bawat device na nagbukas ng team link, at may kopya sa team server ng Awitan para makapag-sync. Kaya kahit mawala ang isang phone, nasa team pa rin ang songs.'),
  ('Puwede bang hindi makapag-edit ang ilang members?','Lahat ng may team link ay puwedeng mag-edit. Para sa mga tao na titingin lang, ibigay ang lineup link o ang song book link, na basa lang.')])

# ---------- 3. lineup sync ----------
page('awitan-lineup-sync',
 'Song Leader: Gumawa ng Lineup na Kusang Nagsi-sync sa Worship Team · Awitan Gabay',
 'Gabay para sa song leader: gumawa ng lineup sa Awitan, piliin ang key bawat song, at hayaang kusang lumabas ito sa phone ng buong worship team. May Lead group para sabay-sabay ang lahat sa oras ng worship.',
 'Song leader: gumawa ng lineup na kusang lumalabas sa phone ng buong team',
 'Isang beses mo lang gagawin. Kapag may binago ka, updated na ito sa singers at musicians nang walang pinapadalang bago.',
 'Gabay · Awitan Team · Bahagi 4',
 [('kuwento','Isang linggo ng song leader'),('gawa','Gumawa ng lineup'),('team','Ano ang makikita ng team'),('lead','Lead group sa oras ng worship'),('grupo','Ipadala sa congregation'),('tips','Tips'),('checklist','Checklist'),('faq','FAQ')],
 f'''<h2 id="kuwento">Isang linggo ng song leader, gamit ang Team</h2>
<p class="story"><b>Huwebes:</b> Ginawa ni Leah ang lineup para sa Linggo, apat na songs, at pinili ang key na bagay sa boses ng singers. Pagka-save, nasa phone na ito ng buong banda.<br><b>Sabado:</b> Sa practice, napansing mataas ang song 3, kaya ibinaba ni Leah ang key mula G papuntang F. Ilang sandali lang, F na ang chords sa phones ng lahat.<br><b>Linggo:</b> Nag-Lead group si Leah. Kapag lumipat siya sa Chorus o sa susunod na song, sumusunod ang phones ng musicians at ng congregation.</p>
<p>Walang screenshots, walang “Anong key ulit?”, at walang lumang version ng chords.</p>
<div class="tip">Kailangan ng Team para kusang mag-sync ang lineup. Kung wala pa, sundan muna ang <a href="/guides/awitan-team-setup/">Paano gumawa ng Team</a>.</div>

<h2 id="gawa">1. Gumawa ng lineup</h2>
<ol class="steps">
<li>Sa Awitan, siguraduhing nasa library ng team ka (makikita ang pangalan ng team sa itaas). Pumunta sa tab na <span class="ui">Lineups</span>.</li>
<li>I-tap ang <span class="ui">New lineup</span>. Ilagay ang <b>Lineup name</b> (halimbawa “Sunday Service” o “Cell Group Biyernes”) at ang <b>Date</b>.</li>
<li>I-tap ang <span class="ui">Add songs</span> at piliin ang songs.</li>
<li>Sa bawat song, piliin ang <b>Key</b> para sa lineup na ito. Hindi nito binabago ang orihinal na song, kaya puwedeng iba ang key sa ibang lineup.</li>
<li>Ayusin ang pagkakasunod gamit ang ↑ at ↓ (o i-drag sa laptop).</li>
</ol>
<p>Iyon lang. Walang “Send” na kailangang i-tap para sa team, dahil kusang naise-save at nasi-sync ang lineup.</p>
<div class="tip">Halos pareho ba ang lineup linggo-linggo? I-duplicate ang lineup noong nakaraang linggo, tapos palitan lang ang petsa at ang songs na iba.</div>

<h2 id="team">2. Ano ang makikita ng team</h2>
<ul>
<li>Sa tab na Lineups, nandoon na ang bagong lineup, kasama ang key na pinili mo.</li>
<li>Kapag binuksan nila ang song, naka-transpose na ang chords sa key ng lineup.</li>
<li>Bawat isa ay puwedeng mag-ayos ng sariling view: laki ng letra, columns, chord diagrams para sa gitara, ukulele o piano, at chords bilang numbers (1 4 5). Sa phone lang nila ito; hindi nito binabago ang nakikita ng iba.</li>
<li>Kapag may binago ka, kahit sa huling minuto, lalabas ito sa phones nila sa loob ng isang minuto habang bukas ang app, o pagbukas nila nito. Puwede nilang i-tap ang <span class="ui">Update now</span> sa Team para siguradong pinakabago.</li>
</ul>

<h2 id="lead">3. Lead group sa oras ng worship</h2>
<ol class="steps">
<li>Buksan ang lineup at i-tap ang <span class="ui">▶ Start worship</span>.</li>
<li>I-tap ang <span class="ui">📡 Lead group</span>. Lalabas ang paalala na ikaw na ang nangunguna.</li>
<li>Kapag lumipat ka ng song, lilipat din ang phones ng lahat ng sumusunod. I-tap ang pangalan ng section (Verse 2, Chorus, Bridge) para ma-highlight ito sa phones nila.</li>
</ol>
<p><b>Para sa musicians na nasa team:</b> buksan ang parehong lineup, i-tap ang <span class="ui">Start worship</span>, at i-tap ang <span class="ui">Follow the leader</span>.</p>
<p><b>Para sa may lineup link:</b> kusa silang susunod. Makikita nila ang “Following the worship leader”. Kung gusto nilang mag-scroll mag-isa, i-tap ang <span class="ui">Stop following</span>.</p>

<h2 id="grupo">4. Ipadala sa congregation o cell group</h2>
<p>Sa lineup, i-tap ang <span class="ui">🔗 Send to group</span> at ipadala ang link sa group chat ng church o cell group. Lyrics lang ang makikita nila, malaki at madaling basahin, at may Chords button para sa gitarista. Dahil may team kayo, <b>pareho pa rin ang link</b> kahit baguhin mo ang lineup o ang song. Hindi na kailangang magpadala ulit.</p>
<p>May mga tao bang mas gusto ang text? I-tap ang <span class="ui">Copy as text for Messenger</span> para makopya ang lyrics ng buong lineup.</p>

<h2 id="tips">Tips para sa song leader</h2>
<ul>
<li><b>Isulat nang isang beses ang chorus.</b> Sa field na “Order” ng song, ilagay ang pagkakasunod, halimbawa <span class="mono">V1 C V2 C B C C</span>. Susundan ito ng chord chart at ng lyrics link.</li>
<li><b>Isang taga-edit.</b> Kapag sabay na nag-edit ang dalawang tao ng iisang song, ang huling na-save ang matitira. Mas maayos kung ang song leader lang ang nagbabago ng lineup.</li>
<li><b>I-download ang lineup sa practice.</b> Buksan ang lineup habang may WiFi pa, para gumana ito kahit mahina ang signal sa sanctuary.</li>
<li><b>Para sa musicians na baguhan:</b> ituro ang <a href="/guides/how-to-transpose-chords/">capo at number system</a>.</li>
</ul>

<h2 id="checklist">Checklist bago ang worship</h2>
<ul class="chk">
<li>Nasa library ng team ang lineup, may tamang petsa</li>
<li>May key ang bawat song</li>
<li>Nakita na ng musicians ang lineup sa phone nila</li>
<li>Naipadala ang lineup link sa cell group o church group chat</li>
<li>Alam ng leader kung saan ang Lead group</li>
</ul>
{CTA.format('Gawin ang lineup mo para sa susunod na Linggo.')}''',
 [('Kailangan bang ipadala ulit ang lineup kapag binago ko?','Hindi. Sa team, kusang nagsi-sync ang lineup. Ang lineup link para sa congregation ay pareho rin at laging ipinapakita ang pinakabago.'),
  ('Nababago ba ng key sa lineup ang orihinal na song?','Hindi. Ang key sa lineup ay para lang sa lineup na iyon. Ang song mismo ay nananatili sa orihinal nitong key.'),
  ('Gaano kabilis lumipat ang phones kapag nag-Lead group?','Karaniwan ay ilang segundo lang, basta may internet ang leader at ang sumusunod.'),
  ('Paano kung walang internet sa church?','Buksan muna ang lineup habang may internet para ma-save ito sa phone. Gagana ang lyrics at chords offline. Ang Lead group lang ang kailangan ng internet.')])

# ---------- 4. livestream ----------
page('awitan-livestream-worship',
 'Lyrics para sa Online Bible Study at Livestream Worship · Awitan Gabay',
 'Paano ipakita ang lyrics sa Zoom o Google Meet Bible study at sa Facebook Live o YouTube Live gamit ang lineup link ng Awitan: sa phone ng viewers, sa share screen, at kasabay ng Lead group.',
 'Lyrics para sa online Bible study at livestream worship',
 'Ibahagi ng worship leader ang lineup, at makakasabay sa pag-awit ang lahat, nasaan man sila.',
 'Gabay · Awitan Team · Bahagi 5',
 [('saan','Saan ito bagay'),('phone','Paraan 1: sa phone ng viewers'),('screen','Paraan 2: share screen'),('obs','Paraan 3: lyrics sa camera (OBS)'),('delay','Tungkol sa delay'),('license','Paalala sa license'),('checklist','Checklist'),('faq','FAQ')],
 f'''<p>Maraming Bible study at fellowship ang online na: sa Zoom, Google Meet, Messenger video call, Facebook Live o YouTube Live. Ang problema, hindi alam ng lahat ang lyrics, at mahirap basahin ang maliit na screen ng video call. Sa Awitan, isang lineup link lang ang kailangan.</p>
<h2 id="saan">Saan ito bagay</h2>
<div class="scn">
<div><h3>💻 Zoom o Google Meet Bible study</h3><p>Maliit na grupo sa video call. I-share screen ang lyrics, o ipadala ang link sa chat.</p></div>
<div><h3>📺 Facebook Live o YouTube Live</h3><p>Sunday service o prayer meeting na naka-livestream. I-pin ang lineup link sa comments o description.</p></div>
<div><h3>⛪ Hybrid</h3><p>May nasa church, may nanonood online. Iisang lineup link para sa phones ng lahat.</p></div>
</div>
<div class="tip">Gumawa muna ng lineup sa team. Tingnan ang <a href="/guides/awitan-lineup-sync/">Lineup na kusang nagsi-sync</a>.</div>

<h2 id="phone">Paraan 1: lyrics sa phone ng viewers</h2>
<p>Pinakasimple ito, at pinakamadaling basahin ng viewers.</p>
<ol class="steps">
<li>Sa lineup, i-tap ang <span class="ui">🔗 Send to group</span> at kopyahin ang link.</li>
<li>Ipadala ito sa Zoom o Meet chat, o i-post at i-pin sa comments ng Facebook Live. Sa YouTube, ilagay sa description o sa pinned comment.</li>
<li>Bubuksan ito ng viewers sa phone habang nanonood sa laptop o TV. Puwede nilang lakihan ang letra (A+) at mag-dark mode.</li>
<li>Sa oras ng worship, buksan ng worship leader ang lineup, i-tap ang <span class="ui">Start worship</span> at <span class="ui">📡 Lead group</span>. Lilipat ang lyrics sa phones ng viewers kasabay mo, at mahi-highlight ang section na kinakanta.</li>
</ol>
<p class="note">Kung nanonood lang ang viewer sa iisang phone, puwede rin niyang buksan ang link sa ibang tab o i-split screen, depende sa phone.</p>

<h2 id="screen">Paraan 2: i-share screen ang lyrics</h2>
<p>Bagay ito sa Zoom o Meet, para hindi na kailangang magbukas ng link ang lahat.</p>
<ol class="steps">
<li>Sa laptop na magse-share screen, buksan ang lineup link. I-tap ang dark mode at lakihan ang letra para mabasa sa video.</li>
<li>Sa Zoom o Meet, i-share ang window o tab ng lyrics.</li>
<li>Sa phone ng worship leader, i-tap ang <span class="ui">📡 Lead group</span>. Dahil nakabukas din sa laptop ang lineup link, <b>susunod ang shared screen sa phone ng leader</b>. Hindi na kailangang may hiwalay na taga-pindot ng slides.</li>
</ol>
<div class="tip">Kung OBS Studio, vMix o ibang streaming software ang gamit ninyo, mas maganda ang Paraan 3: lyrics sa ibaba ng camera, gaya ng TV broadcast.</div>

<h2 id="obs">Paraan 3: lyrics sa ibabaw ng camera (OBS, vMix, Streamlabs)</h2>
<p class="tip">Buong gabay, kasama ang dalawang computer, internet, videos at itsura: <a href="/guides/obs-lyrics-overlay/">Lyrics sa ibabaw ng camera sa OBS</a>.</p>
<p>Ito ang hitsura ng propesyonal na livestream: nakikita ng viewers ang worship team sa camera, at nasa ibaba ng screen ang lyrics, Bible verses at sermon points. Kasabay ito ng church TV, dahil iisang <a href="/presenter/">Awitan Presenter</a> ang nagpapatakbo sa dalawa. Words lang ang napupunta sa livestream; mananatili sa TV ang pictures, videos at countdown.</p>
<h3>Paraan A: OBS browser source (see-through, pinakamaganda)</h3>
<ol class="steps">
<li>Sa Awitan Presenter (gamit ang team library), i-click ang <span class="ui">🎥 Livestream</span> at kopyahin ang link.</li>
<li>Sa OBS, i-click ang <span class="ui">+</span> sa Sources at piliin ang <span class="ui">Browser</span>. I-paste ang link sa URL, gawing <b>1920</b> ang Width at <b>1080</b> ang Height, at i-click ang OK.</li>
<li>Ilagay ang browser source sa ibabaw ng camera source. Tapos na. Kapag pinindot ng operator ang slide sa Presenter, lalabas ito sa TV at sa livestream.</li>
</ol>
<p class="note">Puwede itong gamitin sa laptop na ito o sa hiwalay na streaming computer, dahil sa internet dumadaan ang words. Mga 1 segundo ang huli nito sa TV, pero karaniwang 5 hanggang 30 segundong huli ang livestreams, kaya hindi ito napapansin.</p>
<h3>Paraan B: window capture (gumagana kahit offline, walang team na kailangan)</h3>
<ol class="steps">
<li>Sa Presenter, i-click ang <span class="ui">🎥 Livestream</span> › <span class="ui">Buksan ang livestream window</span>. Magbubukas ang green na window.</li>
<li>Sa OBS, magdagdag ng <span class="ui">+</span> › <span class="ui">Window Capture</span> at piliin ang <b>Awitan Presenter · Livestream</b>.</li>
<li>I-right-click ang source › <span class="ui">Filters</span> › magdagdag ng <span class="ui">Chroma Key</span> (green). Mawawala ang green at words na lang ang matitira.</li>
</ol>
<h3>Itsura ng words sa livestream</h3>
<p>May sariling itsura ang livestream, hiwalay sa TV ng church. Kaya puwedeng malaki at nasa gitna ang words sa TV, pero maliit at nasa ibaba sa camera. Sa 🎥 Livestream window, may preview sa ibabaw ng camera picture habang inaayos mo:</p>
<ul>
<li><b>Font, laki at kulay</b>, bold, shadow, outline at ALL CAPS.</li>
<li><b>Lines sa screen:</b> kapareho ng bawat slide sa TV, <b>dalawang line</b>, o <b>isang line</b>. Pinagdudugtong ang lines ng slide, kaya hindi kailangang pumindot nang mas madalas ang operator. Para sa isang line, gawing 2 ang lines bawat slide sa 🎨 Look para hindi lumiit nang husto ang letters.</li>
<li><b>Puwesto:</b> ibaba o itaas, at gaano kalayo sa gilid ng screen.</li>
<li><b>Sa likod ng words:</b> band sa buong lapad, box sa paligid ng words, o wala (shadow lang), at gaano kadilim.</li>
</ul>
<div class="tip">Kapag pinindot ang Black o itinago ang words, mawawala rin sila sa livestream. Hindi lumalabas sa livestream ang song credits at label ng verse.</div>

<h2 id="delay">Tungkol sa delay ng livestream</h2>
<p>Sa Facebook Live at YouTube Live, karaniwang ilang segundo ang huli ng video sa viewers. Ang lyrics naman ay sumusunod agad sa leader, kaya minsan nauuna nang kaunti ang lyrics sa naririnig nila. Kung nakakalito ito sa viewer, puwede niyang i-tap ang <span class="ui">Stop following</span> at mag-scroll mag-isa. Sa Zoom at Meet, halos walang delay.</p>

<h2 id="license">Paalala sa license</h2>
<p>Copyrighted ang karamihan ng worship songs. Iba ang license para sa pagpapakita ng lyrics sa livestream kaysa sa loob ng church; halimbawa, may hiwalay na streaming license ang CCLI. Alamin kung ano ang sakop ng license ng church ninyo. Ang church ang responsable sa songs na ipinapakita at ishine-share. Ang public domain hymns ay malayang gamitin.</p>

<h2 id="checklist">Checklist bago mag-live</h2>
<ul class="chk">
<li>Handa ang lineup sa team, may tamang key</li>
<li>Nakopya ang lineup link at handang i-pin sa chat o comments</li>
<li>Kung share screen: nakabukas ang lineup link sa laptop, dark mode at malaking letra</li>
<li>Na-test ang Lead group bago magsimula</li>
<li>Kung OBS: nakapatong ang browser source sa camera, at na-test ang isang slide</li>
<li>Na-check ang license para sa streaming</li>
</ul>
{CTA.format('Ihanda ang lineup para sa susunod na online Bible study.')}''',
 [('Kailangan bang mag-install ng app ang viewers?','Hindi. Bubuksan lang nila ang lineup link sa browser. Walang sign-up.'),
  ('Puwede bang makita ng viewers ang chords?','Oo. May Chords button sa lineup link para sa mga tumutugtog ng gitara sa bahay.'),
  ('Kailangan bang naka-Team para mag-Lead group?','Oo. Kailangan ng team link para sa Lead group at para pareho ang lineup link kahit baguhin ang lineup.'),
  ('Puwede bang ilagay ang lyrics sa ibaba ng camera sa OBS o vMix?','Oo. Sa Awitan Presenter, i-click ang 🎥 Livestream. Kopyahin ang link para sa OBS browser source, o buksan ang green na livestream window para sa window capture at chroma key. Tingnan ang Paraan 3 sa itaas.'),
  ('Ano ang gagawin kapag nahuli ang lyrics o nauna?','Puwedeng i-tap ng viewer ang “Stop following” at mag-scroll mag-isa, tapos “Follow the leader” ulit kapag gusto nang sumabay.')])

# =================== ENGLISH ===================
CTAE='<div class="cta"><p>{}</p><a class="btn" href="/songs/">Open Awitan ›</a></div>'
page('awitan-team',
 'Awitan Team: One Shared Song Library and Lineup for Your Whole Worship Team · Guide',
 'Why Awitan Team is the simplest way to keep your worship team on the same songs, chords and lineup: free, no sign-up, syncs by itself, works offline, and lets the leader guide everyone\'s phone.',
 'Awitan Team: one shared song library for your whole worship team',
 'One link, and every singer and musician has the same songs, chords and lineup on their phone. Free, no sign-up, and it works even with a weak signal.',
 'Guide · Awitan Team',
 [('familiar','Sound familiar?'),('what','What Team is'),('why','Why churches love it'),('links','The links'),('scenarios','How churches use it'),('start','Get started'),('faq','FAQ')],
 f'''<h2 id="familiar">Sound familiar?</h2>
<p class="story">Saturday night. The worship leader posts a screenshot of the lineup in the group chat. The guitarist found the song online in a different key. The keyboardist has an old version of the chords. The new singer has no idea where to find the lyrics. Sunday morning, song number 3 changes, so another screenshot goes out.</p>
<p>This is what <b>Team</b> in Awitan fixes. Instead of passing screenshots around, everyone has the same song library and the same lineup on their phone. When the leader changes something, it shows up on everyone's phone by itself.</p>

<h2 id="what">What Team is</h2>
<p>A Team is a song library your whole worship team shares. The worship leader makes a <b>team link</b> and sends it to the singers and musicians. Once they open it, everyone has the same songs and lineups. No accounts, no passwords, no email. The team link itself is the key.</p>
<div class="tip">Think of it as a shared folder for your worship team, made for songs and chords, that keeps working without internet.</div>

<h2 id="why">Why churches love it</h2>
<div class="feat">
<div><span class="i">🆓</span><b>Free, no accounts</b><p>No sign-up, no passwords, no per-member subscription. A link is all anyone needs.</p></div>
<div><span class="i">🔄</span><b>Syncs by itself</b><p>The leader saves a song or lineup and it reaches everyone: within a minute while the app is open, or as soon as they open it.</p></div>
<div><span class="i">📶</span><b>Works without internet</b><p>After the first visit the songs live on the phone. Changes made offline sync when the signal returns.</p></div>
<div><span class="i">🎸</span><b>The right key for every song</b><p>Pick a key in the lineup and the chords are ready for everyone. The original song stays as it is.</p></div>
<div><span class="i">📡</span><b>Lead group</b><p>During worship, phones follow the song and section the leader picks. No more “Which song are we on?”</p></div>
<div><span class="i">📱</span><b>A link for everyone else</b><p>Cell group members and livestream viewers just open the lineup link. Nothing to install.</p></div>
<div><span class="i">🛟</span><b>Safe and recoverable</b><p>Deleted songs stay in “Recently deleted” for 30 days, and you can back up to Excel. If the link spreads, make a new one.</p></div>
<div><span class="i">🇵🇭</span><b>Made for Filipino churches</b><p>English and Tagalog, light on data, with a Simple mode for pastors and cell group leaders.</p></div>
</div>

<h2 id="links">The links and what they do</h2>
<p>This is the part people mix up, so remember it: each link can do different things. See the <a href="/guides/en/awitan-team-links/">team links guide</a> for details.</p>
<table class="tbl"><tr><th>Link</th><th>Who it is for</th><th>What they can do</th></tr>
<tr><td><b>Editor link</b></td><td>The leaders who manage Awitan</td><td>Everything: songs, all lineups, team settings and links</td></tr>
<tr><td><b>Worship team link</b></td><td>Singers and musicians</td><td>Add and change songs and worship team lineups</td></tr>
<tr><td><b>Small group link</b></td><td>A cell group's song leader</td><td>Make lineups for their own group only. Songs are locked.</td></tr>
<tr><td><b>Lineup link</b><br><small>“Send to group”</small></td><td>Cell group, congregation, livestream viewers</td><td>Read only: the lineup's lyrics, with a Chords button, A− A+ and dark mode. Follows the leader by itself.</td></tr>
<tr><td><b>Song book link</b></td><td>The whole church</td><td>Read only: all your songs</td></tr></table>
<p class="note">The team link is like a house key. Send it only to your worship team's group chat, never to a public group or Facebook page.</p>

<h2 id="scenarios">How churches use it</h2>
<div class="scn">
<a href="/guides/en/worship-without-tv/"><h3>📱 A cell group with only phones</h3><p>No TV or projector. Send the lineup link to the group chat and everyone gets big lyrics on their own phone. When you lead, they all move to the next song together.</p><span>Read the guide ›</span></a>
<a href="/guides/en/awitan-lineup-sync/"><h3>🎤 The Sunday song leader</h3><p>Build the lineup on Thursday, change a key on Saturday, and by Sunday the whole band has the update without anything new being sent.</p><span>Read the guide ›</span></a>
<a href="/guides/en/awitan-livestream-worship/"><h3>💻 Online Bible study and livestream</h3><p>Pin the lineup link in the Zoom chat or the Facebook Live comments, or share your screen with lyrics that follow the leader's phone.</p><span>Read the guide ›</span></a>
<div><h3>🥁 Band practice</h3><p>Show the team link's QR code at practice. One scan and a new member has every song and chord chart on their phone.</p></div>
<div><h3>👨‍👩‍👧 Several ministries</h3><p>Youth, kids ministry and the main service can each have their own team. Switch libraries at the top of the app.</p></div>
<div><h3>🙏 A pastor who isn't techy</h3><p>Simple mode shows only the buttons most people need, and the Setup guide in the ⋯ menu walks through each step.</p></div>
</div>

<h2 id="start">Get started in 5 minutes</h2>
<ol class="steps">
<li>Open <a href="/songs/">Awitan</a> and go to the <span class="ui">Team</span> tab.</li>
<li>Type your team's name, for example “Zion Worship Team”, and tap <span class="ui">Start our team library</span>.</li>
<li>Tap <span class="ui">Share</span> and send the team link to your worship team's group chat. That's it.</li>
</ol>
<p>For every step, including a message you can send and how to put Awitan on the home screen, read <a href="/guides/en/awitan-team-setup/">How to start a Team and invite your worship team</a>.</p>
{CTAE.format('Free for any church or group. No sign-up.')}''',
 [('How much does Team cost?','Nothing. It is free for the leader and every member, with no sign-up. Please keep the “Made by Dunong” credit and do not sell it.'),
  ('How many people can join?','The app sets no limit on members. Everyone with the team link shares the same library.'),
  ('Do we need internet?','You need internet the first time and to sync. After that the songs are on the phone and work offline. Changes sync when you are back online.'),
  ('What if two people edit the same song at once?','The last one saved is kept. To avoid confusion, agree on who edits songs, for example only the worship leader.'),
  ('What if someone leaves the team or the link gets out?','In Team, tap “Make a new team link”. The old link stops working. Send the new one to the people still on the team.'),
  ('What about song copyright?','Your church decides which songs to add and is responsible for them. Lyrics used in services and small groups are usually covered by a church copyright license such as CCLI. Keep each song\'s CCLI number in its details.')],lang='en')

page('awitan-team-setup',
 'How to Start a Team in Awitan and Invite Your Worship Team · Guide',
 'Step-by-step: make a team link in Awitan, send it to your singers and musicians, put the app on their home screen, and check that the songs are synced.',
 'How to start a Team in Awitan and invite your worship team',
 'It takes five minutes. At the end, your whole worship team shares one song library.',
 'Guide · Awitan Team · Part 2',
 [('leader','For the worship leader'),('send','Send the link'),('member','For team members'),('device','On another device'),('duplicate','Made a second team by mistake'),('sync','How to tell it is synced'),('changes','When things change'),('checklist','Checklist'),('faq','FAQ')],
 f'''<p>This guide has two parts: what the worship leader does (once), and what each member does (one tap).</p>
<h2 id="leader">1. For the worship leader: start the Team</h2>
<ol class="steps">
<li>Open <a href="/songs/">agapay.dunong.org/songs</a> on your phone or laptop. It helps if your songs are already there, but you can start with none.</li>
<li>Tap the <span class="ui">Team</span> tab, at the bottom on a phone or at the top on a laptop.</li>
<li>Under <b>Team name</b>, type your team's name, for example “Born in Zion Worship Team” or “Youth Band”.</li>
<li>Leave <span class="ui">Copy the songs and lineups on this device into the team</span> ticked to bring along the songs already on your phone.</li>
<li>Tap <span class="ui">Start our team library</span>. The <b>Editor link</b> appears. It is the key to the whole team, so keep it with the leaders.</li>
<li><b>Save the editor link right away.</b> Tap <span class="ui">💾 Save the editor link (card)</span>. A picture with the link and a QR code downloads. Print it or keep it in the church files. Awitan has no accounts, so a lost editor link cannot be recovered.</li>
</ol>
<div class="tip">Prefer to be guided on screen? In the ⋯ menu, choose <span class="ui">Setup guide</span>. It asks one thing at a time, including making the team.</div>

<h2 id="send">2. Send the worship team link</h2>
<p>Don't send the editor link to the whole team. In Team › <b>Team links</b>, tap <span class="ui">Make the link</span> under Worship team link (or, in the setup guide, tap <span class="ui">Send the worship team link</span>). For small groups, see the <a href="/guides/en/awitan-team-links/">team links guide</a>. There are three ways to send, right under each link:</p>
<ul>
<li><span class="ui">Share</span>: opens your phone's share menu. Pick Messenger, Viber or wherever your worship team chats.</li>
<li><span class="ui">Copy</span>: copy it and paste it anywhere.</li>
<li><span class="ui">QR code</span>: show it at practice. Members scan it with their phone camera.</li>
</ul>
<p>You can copy this message and send it with the link:</p>
<div class="ex"><span class="lb">Sample group chat message</span><p>Hi team! From now on our songs, chords and Sunday lineups will be here. Please open the link on your phone. It's free and there's no sign-up. Save it to your home screen so it's easy to open. Please don't share it outside the team. 🙏</p></div>
<p class="note">Anyone with the team link can add, change and delete songs. Send it only to your worship team, not to the whole church or a public group.</p>

<h2 id="member">3. For team members: open the link</h2>
<ol class="steps">
<li>Tap the team link your leader sent. Awitan opens in the browser.</li>
<li>Wait a few seconds. Your team's name appears at the top, along with your songs and lineups.</li>
<li>Save it to the home screen so it works like an app: on <b>Android (Chrome)</b>, tap ⋮ and choose <b>Add to Home screen</b> or <b>Install app</b>. On <b>iPhone (Safari)</b>, tap the Share button and choose <b>Add to Home Screen</b>.</li>
</ol>
<div class="tip">If the link opened inside Messenger, tap ⋮ or the compass icon and choose “Open in browser” so you can install it.</div>
<p>If you have more than one library, for example your own songs and your team's songs, the library name shows at the top of the app. Tap it to switch.</p>

<h2 id="device">4. Join from another device (laptop, new phone)</h2>
<p>Made the team on one device and want it on another, like your laptop? <b>Don't make a new team.</b> All you need is the <b>team link</b>.</p>
<ol class="steps">
<li>Get the team link: on a device that's already on the team, go to <span class="ui">Team</span> and tap <span class="ui">Copy</span>, <span class="ui">Share</span> or <span class="ui">QR code</span>. You can also find it in the group chat where it was sent, or ask your worship leader.</li>
<li>On the new device, open the link (or scan the QR code). You can also paste it in the Team tab under <span class="ui">Join a team</span>.</li>
<li>The team's name appears at the top with a green dot, and the songs and lineups come in.</li>
</ol>
<div class="tip">Pin the team link in your worship team's group chat, or save it in your phone's notes. Awitan has no accounts, so if the link is lost from every device and chat, it can't be recovered.</div>

<h2 id="duplicate">5. Tapped “Start our team library” when you already had a team</h2>
<p>Nothing is broken. You just made a new, separate library that has nothing to do with your real team. Here's how to fix it:</p>
<ol class="steps">
<li><b>Did you add songs to the wrong team?</b> If so, in the ⋯ menu choose <span class="ui">Share our songs with another church</span> and download the file. If not, skip this.</li>
<li>While in the wrong team, go to <span class="ui">Team</span> and tap <span class="ui">Remove this team from this device</span>.</li>
<li>Open your real team's link (see Part 4).</li>
<li>If you saved a file in step 1, go to <span class="ui">From files</span> and choose it. Songs the team already has are unticked, so nothing is doubled. Tap <span class="ui">Add songs</span>.</li>
</ol>
<p class="note">The wrong team just sits unused, since no one else has its link. You can forget about it.</p>

<h2 id="sync">6. How to tell it is synced</h2>
<ul>
<li>A small <b>green dot</b> next to the team name means sync is working.</li>
<li>The Team tab says “Up to date just now”. Tap <span class="ui">Update now</span> to fetch the newest changes right away.</li>
<li>With no internet, the app tells you changes are saved on the device and will sync later. Nothing you did is lost.</li>
</ul>

<h2 id="changes">7. When things change on the team</h2>
<ul>
<li><b>A new member:</b> send the same team link, or let them scan the QR code.</li>
<li><b>Someone left, or the link got out:</b> tap <span class="ui">Make a new team link</span>. The old one stops working, so send the new one to everyone still on the team.</li>
<li><b>A new phone:</b> just open the team link again on the new phone. The songs belong to the team, not the old phone.</li>
<li><b>Don't want the team on a device anymore:</b> tap <span class="ui">Remove this team from this device</span>. It does not delete the team's songs.</li>
<li><b>Something deleted by mistake:</b> it stays in “Recently deleted” at the bottom of the song list for 30 days. Tap Restore and it comes back for everyone.</li>
</ul>

<h2 id="checklist">Checklist</h2>
<ul class="chk">
<li>The team is made and has a name</li>
<li>The team link went to the worship team group chat only</li>
<li>Every member opened the link and sees the songs</li>
<li>Members saved it to their home screen</li>
<li>There is a backup file (⋯ menu › Save a copy) in Google Drive</li>
</ul>
{CTAE.format('Start your team today. Free, with no sign-up.')}''',
 [('Do members need an account?','No. They just open the team link. No email, password or sign-up.'),
  ('Can I use it on a phone and a laptop?','Yes. Open the same team link on each device. The songs are the same everywhere. Don\'t make a new team on the second device.'),
  ('What do we need to join our church\'s team?','Just the team link, from the worship leader or from the Team tab of a device that is already on the team. No account or password.'),
  ('What if I made a second team by mistake?','Tap “Remove this team from this device” in the wrong team, then open your real team\'s link. If you added songs there, first download them with “Share our songs with another church” and import them into the real team.'),
  ('Where are the team\'s songs kept?','On every device that opened the team link, with a copy on the Awitan team server so they can sync. Even if one phone is lost, the songs are still with the team.'),
  ('Can some members be view-only?','Everyone with the team link can edit. For people who only need to look, give them the lineup link or the song book link, which are read-only.')],lang='en')

page('awitan-lineup-sync',
 'Song Leaders: Build a Lineup That Syncs to Your Whole Worship Team · Awitan Guide',
 'For song leaders: build a lineup in Awitan, choose a key for each song, and let it appear on every team member\'s phone by itself. Lead group keeps everyone together during worship.',
 'Song leaders: a lineup that shows up on every team member\'s phone',
 'You make it once. When you change something, your singers and musicians have it without you sending anything new.',
 'Guide · Awitan Team · Part 4',
 [('story','A song leader\'s week'),('build','Build a lineup'),('team','What the team sees'),('lead','Lead group during worship'),('group','Send it to the congregation'),('tips','Tips'),('checklist','Checklist'),('faq','FAQ')],
 f'''<h2 id="story">A song leader's week with Team</h2>
<p class="story"><b>Thursday:</b> Leah builds Sunday's lineup, four songs, in keys that suit her singers. Once she saves, it's on the whole band's phones.<br><b>Saturday:</b> At practice, song 3 sits too high, so Leah moves it from G down to F. Moments later, everyone's chords are in F.<br><b>Sunday:</b> Leah taps Lead group. When she moves to the chorus or the next song, the musicians' and the congregation's phones follow.</p>
<p>No screenshots, no “What key again?”, and no old versions of the chords.</p>
<div class="tip">The lineup syncs by itself only in a Team. If you don't have one yet, follow <a href="/guides/en/awitan-team-setup/">How to start a Team</a> first.</div>

<h2 id="build">1. Build the lineup</h2>
<ol class="steps">
<li>In Awitan, make sure you're in your team's library (its name shows at the top). Go to the <span class="ui">Lineups</span> tab.</li>
<li>Tap <span class="ui">New lineup</span>. Enter the <b>Lineup name</b> (for example “Sunday Service” or “Friday Cell Group”) and the <b>Date</b>.</li>
<li>Tap <span class="ui">Add songs</span> and choose the songs.</li>
<li>For each song, choose the <b>Key</b> for this lineup. It doesn't change the original song, so another lineup can use a different key.</li>
<li>Set the order with ↑ and ↓ (or drag on a laptop).</li>
</ol>
<p>That's it. There's no “Send” to tap for the team, because the lineup saves and syncs by itself.</p>
<div class="tip">Is the lineup almost the same every week? Duplicate last week's lineup, then change the date and the songs that differ.</div>

<h2 id="team">2. What the team sees</h2>
<ul>
<li>The new lineup is in their Lineups tab, with the keys you chose.</li>
<li>When they open a song, the chords are already transposed to the lineup's key.</li>
<li>Each person can set up their own view: text size, columns, chord diagrams for guitar, ukulele or piano, and chords as numbers (1 4 5). These stay on their own phone and don't change what others see.</li>
<li>When you change something, even at the last minute, it reaches their phones within a minute while the app is open, or as soon as they open it. They can tap <span class="ui">Update now</span> in Team to be sure they have the latest.</li>
</ul>

<h2 id="lead">3. Lead group during worship</h2>
<ol class="steps">
<li>Open the lineup and tap <span class="ui">▶ Start worship</span>.</li>
<li>Tap <span class="ui">📡 Lead group</span>. A note confirms that you're leading.</li>
<li>When you move to another song, everyone following moves too. Tap a section name (Verse 2, Chorus, Bridge) to highlight it on their phones.</li>
</ol>
<p><b>Musicians on the team:</b> open the same lineup, tap <span class="ui">Start worship</span>, then tap <span class="ui">Follow the leader</span>.</p>
<p><b>People with the lineup link:</b> they follow automatically and see “Following the worship leader”. To scroll on their own, they tap <span class="ui">Stop following</span>.</p>

<h2 id="group">4. Send it to the congregation or cell group</h2>
<p>In the lineup, tap <span class="ui">🔗 Send to group</span> and send the link to your church or cell group chat. They see only the lyrics, big and easy to read, with a Chords button for guitarists. Because you have a team, <b>the link stays the same</b> even when you change the lineup or a song. No need to send it again.</p>
<p>Some people prefer plain text? Tap <span class="ui">Copy as text for Messenger</span> to copy the lyrics of the whole lineup.</p>

<h2 id="tips">Tips for song leaders</h2>
<ul>
<li><b>Write the chorus once.</b> In a song's “Order” field, type the order, for example <span class="mono">V1 C V2 C B C C</span>. The chord chart and the lyrics link follow it.</li>
<li><b>One editor.</b> If two people edit the same song at once, the last save wins. It's smoother when only the song leader changes the lineup.</li>
<li><b>Open the lineup before you go.</b> Open it while you still have Wi-Fi so it works even with a weak signal in the sanctuary.</li>
<li><b>For newer musicians:</b> point them to the <a href="/guides/how-to-transpose-chords/">capo and number system guide</a>.</li>
</ul>

<h2 id="checklist">Checklist before worship</h2>
<ul class="chk">
<li>The lineup is in the team library with the right date</li>
<li>Every song has a key</li>
<li>The musicians have seen the lineup on their phones</li>
<li>The lineup link went to the cell group or church group chat</li>
<li>The leader knows where Lead group is</li>
</ul>
{CTAE.format('Build your lineup for next Sunday.')}''',
 [('Do I need to send the lineup again after I change it?','No. In a team, the lineup syncs by itself. The congregation\'s lineup link also stays the same and always shows the latest.'),
  ('Does the key in the lineup change the original song?','No. The lineup key is only for that lineup. The song itself keeps its original key.'),
  ('How fast do phones move when I lead?','Usually within a few seconds, as long as the leader and the followers have internet.'),
  ('What if there is no internet at church?','Open the lineup beforehand while you have internet so it is saved on the phone. Lyrics and chords work offline. Only Lead group needs internet.')],lang='en')

page('awitan-livestream-worship',
 'Lyrics for Online Bible Studies and Livestream Worship · Awitan Guide',
 'How to show lyrics in a Zoom or Google Meet Bible study and on Facebook Live or YouTube Live with an Awitan lineup link: on viewers\' phones, by screen sharing, and in step with Lead group.',
 'Lyrics for online Bible studies and livestream worship',
 'The worship leader shares the lineup, and everyone can sing along wherever they are.',
 'Guide · Awitan Team · Part 5',
 [('where','Where it fits'),('phone','Option 1: on viewers\' phones'),('screen','Option 2: share your screen'),('obs','Option 3: lyrics over the camera (OBS)'),('delay','About stream delay'),('license','A note on licenses'),('checklist','Checklist'),('faq','FAQ')],
 f'''<p>Many Bible studies and fellowships meet online now, on Zoom, Google Meet, Messenger video calls, Facebook Live or YouTube Live. The trouble is that not everyone knows the lyrics, and a video call's small screen is hard to read. With Awitan, all you need is one lineup link.</p>
<h2 id="where">Where it fits</h2>
<div class="scn">
<div><h3>💻 Zoom or Google Meet Bible study</h3><p>A small group on a video call. Share your screen with the lyrics, or send the link in the chat.</p></div>
<div><h3>📺 Facebook Live or YouTube Live</h3><p>A streamed Sunday service or prayer meeting. Pin the lineup link in the comments or the description.</p></div>
<div><h3>⛪ Hybrid</h3><p>Some people in the building, some watching online. One lineup link for everyone's phone.</p></div>
</div>
<div class="tip">First build the lineup in your team. See <a href="/guides/en/awitan-lineup-sync/">A lineup that syncs by itself</a>.</div>

<h2 id="phone">Option 1: lyrics on viewers' phones</h2>
<p>This is the simplest, and the easiest for viewers to read.</p>
<ol class="steps">
<li>In the lineup, tap <span class="ui">🔗 Send to group</span> and copy the link.</li>
<li>Send it in the Zoom or Meet chat, or post and pin it in the Facebook Live comments. On YouTube, put it in the description or a pinned comment.</li>
<li>Viewers open it on their phone while watching on a laptop or TV. They can make the text bigger (A+) and switch to dark mode.</li>
<li>When worship starts, the worship leader opens the lineup and taps <span class="ui">Start worship</span> and <span class="ui">📡 Lead group</span>. The lyrics on viewers' phones move with you, and the section being sung is highlighted.</li>
</ol>
<p class="note">If a viewer is watching on the same phone, they can open the link in another tab or use split screen, depending on the phone.</p>

<h2 id="screen">Option 2: share your screen</h2>
<p>This suits Zoom or Meet, so nobody has to open a link.</p>
<ol class="steps">
<li>On the laptop that will share its screen, open the lineup link. Turn on dark mode and make the text large so it reads well on video.</li>
<li>In Zoom or Meet, share that window or tab.</li>
<li>On the worship leader's phone, tap <span class="ui">📡 Lead group</span>. Because the laptop has the lineup link open too, <b>the shared screen follows the leader's phone</b>. No separate person needed to change slides.</li>
</ol>
<div class="tip">If you use OBS Studio, vMix or other streaming software, Option 3 looks better: lyrics low on the camera picture, like a TV broadcast.</div>

<h2 id="obs">Option 3: lyrics over the camera (OBS, vMix, Streamlabs)</h2>
<p class="tip">Full guide, including two computers, internet, videos and the look: <a href="/guides/en/obs-lyrics-overlay/">Lyrics over the camera in OBS</a>.</p>
<p>This is what a professional livestream looks like: viewers see the worship team on camera, with the lyrics, Bible verses and sermon points low on the screen. It stays in step with the church TV, because one <a href="/presenter/">Awitan Presenter</a> runs both. Only the words go to the livestream; pictures, videos and the countdown stay on the TV.</p>
<h3>Way A: OBS browser source (see-through, best)</h3>
<ol class="steps">
<li>In Awitan Presenter (using a team library), click <span class="ui">🎥 Livestream</span> and copy the link.</li>
<li>In OBS, click <span class="ui">+</span> under Sources and choose <span class="ui">Browser</span>. Paste the link as the URL, set Width <b>1920</b> and Height <b>1080</b>, and click OK.</li>
<li>Put the browser source above your camera source. That's it. When the operator clicks a slide in the Presenter, it shows on the TV and in the livestream.</li>
</ol>
<p class="note">It works on the same laptop or on a separate streaming computer, because the words travel over the internet. They arrive about 1 second after the TV, but livestreams usually run 5 to 30 seconds behind, so nobody notices.</p>
<h3>Way B: window capture (works offline, no team needed)</h3>
<ol class="steps">
<li>In the Presenter, click <span class="ui">🎥 Livestream</span> › <span class="ui">Open livestream window</span>. A green window opens.</li>
<li>In OBS, add <span class="ui">+</span> › <span class="ui">Window Capture</span> and pick <b>Awitan Presenter · Livestream</b>.</li>
<li>Right-click the source › <span class="ui">Filters</span> › add <span class="ui">Chroma Key</span> (green). The green disappears and only the words stay.</li>
</ol>
<h3>The look of the words on the livestream</h3>
<p>The livestream has its own look, separate from the church TV. So the TV can show big words in the middle while the camera gets small words at the bottom. The 🎥 Livestream window shows a preview over a camera picture as you adjust:</p>
<ul>
<li><b>Font, size and color</b>, bold, shadow, outline and ALL CAPS.</li>
<li><b>Lines on screen:</b> the same as each TV slide, <b>two lines</b>, or <b>one line</b>. The slide's lines are joined together, so the operator does not have to click more often. For one line, set lines per slide to 2 in 🎨 Look so the letters don't get too small.</li>
<li><b>Place:</b> bottom or top, and how far from the edge of the screen.</li>
<li><b>Behind the words:</b> a band across the screen, a box around the words, or nothing (shadow only), and how dark.</li>
</ul>
<div class="tip">When you press Black or hide the words, they leave the livestream too. Song credits and the verse label stay off the livestream.</div>

<h2 id="delay">About stream delay</h2>
<p>On Facebook Live and YouTube Live, viewers usually see the video several seconds late. The lyrics follow the leader right away, so they can run slightly ahead of what viewers hear. If that confuses a viewer, they can tap <span class="ui">Stop following</span> and scroll on their own. Zoom and Meet have almost no delay.</p>

<h2 id="license">A note on licenses</h2>
<p>Most worship songs are copyrighted. Showing lyrics in a livestream is usually licensed separately from showing them inside the church; CCLI, for example, has a separate streaming license. Check what your church's license covers. Your church is responsible for the songs it shows and shares. Public domain hymns are free to use.</p>

<h2 id="checklist">Checklist before going live</h2>
<ul class="chk">
<li>The lineup is ready in the team, with the right keys</li>
<li>The lineup link is copied and ready to pin in the chat or comments</li>
<li>For screen sharing: the lineup link is open on the laptop, in dark mode with large text</li>
<li>Lead group was tested before starting</li>
<li>For OBS: the browser source sits above the camera, and one slide was tested</li>
<li>The streaming license was checked</li>
</ul>
{CTAE.format('Get the lineup ready for your next online Bible study.')}''',
 [('Do viewers need to install an app?','No. They open the lineup link in their browser. No sign-up.'),
  ('Can viewers see the chords?','Yes. The lineup link has a Chords button for people playing guitar at home.'),
  ('Do I need a Team to use Lead group?','Yes. You need a team link for Lead group and for the lineup link to stay the same when the lineup changes.'),
  ('Can the lyrics go low on the camera picture in OBS or vMix?','Yes. In Awitan Presenter, click 🎥 Livestream. Copy the link for an OBS browser source, or open the green livestream window for a window capture with chroma key. See Option 3 above.'),
  ('What if the lyrics run behind or ahead?','The viewer can tap “Stop following” and scroll on their own, then tap “Follow the leader” again when they want to sync up.')],lang='en')

page('worship-without-tv',
 'How to Lead Cell Group Worship With No TV, Only Phones · Guide',
 'For cell groups and small Bible studies with no TV or projector: how to prepare the songs, send a lyrics link to the group chat, and worship using only phones.',
 'How to lead cell group worship with no TV, only phones',
 'No TV, no projector, no printed song sheets. One link in the group chat, and every phone has the lyrics.',
 'Guide · Cell group',
 [('before','The old way'),('prep','Before the cell group'),('during','During worship'),('offline','If some members have no internet'),('guitar','For the guitarist'),('license','Song licenses'),('checklist','Checklist'),('faq','FAQ')],
 f'''<p>Many cell groups and small Bible studies meet in homes, offices or by the roadside. Usually there's no TV or projector, but almost everyone has a phone. Here's how to make worship smoother using just that.</p>
<div class="vs">Praise ye the LORD. Sing unto the LORD a new song, and his praise in the congregation of saints.<cite>Psalm 149:1 (KJV)</cite></div>
<h2 id="before">1. The old way, and the problem</h2>
<p>The worship leader copies each song's lyrics and pastes them into Messenger, one by one. The chat gets long, the songs get buried under other messages, and it's hard to find the right song while singing. When a song changes, everything has to be pasted again.</p>
<h2 id="prep">2. Before the cell group</h2>
<ol>
<li><b>Choose the songs.</b> Three to five is enough for most cell groups: one or two upbeat, and one or two quieter ones before prayer or the Bible study.</li>
<li><b>Build a lineup.</b> In <a href="/songs/">Awitan</a>, make a lineup with a name and date, and add the songs in order.</li>
<li><b>Send the link a day ahead.</b> Tap “Send to group” and send it to the group chat. If members open it while they have internet, it is usually saved on their phone for the day itself.</li>
<li><b>Pin the message.</b> Pin the link in the group chat so it's easy to find.</li>
</ol>
<h2 id="during">3. During worship</h2>
<ul>
<li>One person leads the singing and announces the next song. At the top of the page, tap a song title to jump to it.</li>
<li>If the worship leader has a team link, they tap “Lead group” in “Start worship”. Members' phones move to the song and section being sung by themselves, so nobody has to search.</li>
<li>Tap A+ for bigger text, especially for older members. Use dark mode if the room is dim.</li>
<li>Turn on Do Not Disturb so notifications don't interrupt.</li>
<li>Turn up screen brightness outdoors or in a bright room.</li>
<li>Pair anyone without a phone with the person beside them, or print the lyrics before the cell group.</li>
</ul>
<h2 id="offline">4. If some members have no internet</h2>
<ul>
<li>Send the link earlier so they can open it at home on Wi-Fi.</li>
<li>In the lineup, tap “Copy as text for Messenger” to get all the lyrics as one message. It can be read even in Messenger Lite or by SMS.</li>
<li>You can also screenshot the lyrics and send them as pictures.</li>
</ul>
<h2 id="guitar">5. For the guitarist in the cell group</h2>
<p>On the same link, tap “Chords” at the bottom to show the chords above the lyrics, in the key the worship leader chose. If the guitarist wants to transpose or use a capo, give them the team link so they can use the full app.</p>
<h2 id="license">6. About song licenses</h2>
<p>Most worship songs are copyrighted. Many churches have a church copyright license such as CCLI that covers showing lyrics in worship and small groups. Ask your pastor whether your church has one, write each song's CCLI number in its details, and share links only within your own church and groups. Old hymns that are now public domain, such as Amazing Grace, are free to use.</p>
{CTAE.format('Build the lineup now and send it to your group chat. Free, with no sign-up.')}
<h2 id="checklist">Checklist for the cell group worship leader</h2>
<ul class="chk">
<li>3 to 5 songs chosen, and their order</li>
<li>A dated lineup in Awitan</li>
<li>The link sent and pinned in the group chat a day ahead</li>
<li>Members reminded to open the link while they have internet</li>
<li>A text version or printout ready for anyone without a phone or internet</li>
<li>The guitarist knows each song's key</li>
</ul>''',
 [('Does it work in Messenger?','Yes. Tapping the link in Messenger opens it inside Messenger. It can also be opened in Chrome or Safari for a bigger screen.'),
  ('Do we need internet during worship?','Not always. Once the link has been opened with internet, the songs are usually saved on the phone and show up offline. To be sure, have members open the link before the cell group.'),
  ('Can members change songs with the link?','No. The lineup link is read-only. Only the worship team, with the team link, can change songs.'),
  ('What if I change the lineup after sending the link?','If you have a team link, members see the change on the same link. If you sent a one-time link, send a new one.')],lang='en')


# =================== TEAM LINKS (both languages) ===================
page('awitan-team-links',
 'Editor, Worship Team at Small Group Links sa Awitan: Naka-lock na Songs at Hiwalay na Lineups · Gabay',
 'Paano bigyan ang bawat tao ng tamang link sa Awitan: editor link para sa leaders, worship team link para sa singers at musicians, at small group link para sa bawat cell group na may sariling lineups at naka-lock na songs.',
 'Editor, worship team at small group links: sino ang puwedeng magbago ng ano',
 'Iisang song library ng church, pero may sariling lineups ang bawat cell group, at hindi magagalaw ng iba ang songs.',
 'Gabay · Awitan Team · Bahagi 3',
 [('bakit','Bakit may iba-ibang link'),('table','Ang mga link'),('gawa','Gumawa ng links'),('lineups','Lineups ng bawat grupo'),('tatlo','Sa tatlong app'),('ayos','Kapag may nagbago'),('faq','FAQ')],
 f"""<h2 id="bakit">Bakit may iba-ibang link</h2>
<p class="story">Biyernes ng gabi. Sabay-sabay ang apat na cell group ng church. Gumagawa ng lineup ang song leader ng bawat grupo, at bawat isa ay pumipili ng songs mula sa iisang song library ng church. Walang nagkakahalo ang lineups, at walang aksidenteng nabubura o nababago na song.</p>
<p>Ganito ito gumagana sa Awitan: iisa ang song library ng buong church, pero iba-iba ang link na ibinibigay sa bawat tao, ayon sa kailangan nila.</p>

<h2 id="table">Ang mga link</h2>
<table class="tbl"><tr><th>Link</th><th>Para kanino</th><th>Ano ang kaya</th></tr>
<tr><td><b>Editor link</b></td><td>Pastor o leaders na nag-aasikaso ng Awitan</td><td>Lahat: songs, lahat ng lineups, team name, at paggawa o pag-off ng ibang links</td></tr>
<tr><td><b>Worship team link</b></td><td>Singers at musicians ng worship team</td><td>Magdagdag at magbago ng songs at ng worship team lineups. Nakikita ang lineups ng small groups pero hindi nababago (🔒).</td></tr>
<tr><td><b>Small group link</b></td><td>Song leader ng isang cell group o Bible study</td><td>Gumawa at magbago ng lineups ng grupo nila lang, at ipadala ang lineup link sa grupo. Nakikita ang lahat ng songs pero <b>naka-lock</b>. Lineups lang ng grupo nila ang makikita.</td></tr>
<tr><td><b>Lineup link</b></td><td>Members ng grupo, congregation, viewers</td><td>Basa lang: lyrics ng isang lineup, kusang sumusunod sa leader</td></tr>
<tr><td><b>Song book link</b></td><td>Buong church</td><td>Basa lang: lahat ng songs</td></tr>
<tr><td><b>🎥 Livestream link</b></td><td>Nagpapatakbo ng OBS o vMix</td><td>Words lang ng nasa TV, para sa ibabaw ng camera. Walang nabubuksan o nababago.</td></tr></table>
<div class="tip">Ang unang team link na ginawa mo ay ang <b>editor link</b>. Sa leaders lang ito itago.</div>

<h2 id="gawa">Gumawa ng links (gamit ang editor link)</h2>
<ol class="steps">
<li>Sa Awitan, pumunta sa <span class="ui">Team</span>. Hanapin ang card na <b>Team links</b>.</li>
<li>Sa <b>Worship team link</b>, i-tap ang <span class="ui">Gawin ang link</span> (Make the link). Ipadala ito sa group chat ng singers at musicians.</li>
<li>Sa <b>Small groups</b>, i-type ang pangalan ng grupo, halimbawa “Cell Group Tondo (Biyernes)”, at i-tap ang <span class="ui">Magdagdag ng small group</span>. Lalabas agad ang link ng grupong iyon.</li>
<li>I-tap ang <span class="ui">Share</span> o <span class="ui">QR code</span> at ibigay ang link sa song leader ng grupo. Ulitin para sa bawat grupo.</li>
</ol>
<div class="tip">Madaling makita kung aling link ang alin: nagtatapos ang editor link sa <span class="mono">/editor</span>, ang worship team link sa <span class="mono">/worship-team</span>, at ang small group link sa pangalan ng grupo (halimbawa <span class="mono">/cell-tondo-biyernes</span>). Kapag ginamit ang <span class="ui">Share</span>, may kasama itong maikling mensahe kung para kanino ang link, at pagbukas ng link, sasabihin ng Awitan kung anong link ang ginamit.</div>
<p class="note">Kung dati nang naibigay ang editor link sa buong worship team, i-tap ang “Make a new team link” para palitan ito, tapos ibigay sa kanila ang worship team link.</p>

<h2 id="lineups">Lineups ng bawat grupo</h2>
<ul>
<li>Sa tab na <span class="ui">Lineups</span>, may buttons sa itaas: <b>Lahat</b>, <b>Worship team</b>, at ang pangalan ng bawat small group. I-tap para makita ang lineups ng isang grupo lang.</li>
<li>Ang bagong lineup ay napupunta sa grupong nakabukas. Ang lineup na ginawa gamit ang small group link ay laging para sa grupong iyon.</li>
<li>Gamit ang editor link, puwedeng ilipat ang lineup sa ibang grupo sa <b>Lineup para sa</b>.</li>
<li>Bawat lineup ay may sariling lineup link at sariling Lead group, kaya kahit sabay-sabay ang mga cell group, hindi magkakahalo ang sinusundan ng phones nila.</li>
</ul>

<h2 id="tatlo">Iisang links sa tatlong app</h2>
<p>Pag-aari ng <b>team</b> ang links, hindi ng isang app. Kaya gumagana ang parehong editor, worship team at small group link sa <b>Awitan</b>, <b>Awitan Presenter</b> at <b>Pangaral</b>, at sa Awitan lang ito ginagawa at inaayos. Kapag ginawan mo ng bagong link o in-off ang isa sa Awitan, titigil ito sa tatlong app.</p>
<table class="tbl"><tr><th>Link</th><th>Sa Awitan Presenter</th><th>Sa Pangaral</th></tr>
<tr><td><b>Editor</b></td><td>Lahat ng songs at lineups, kayang baguhin ang lahat</td><td>Ipadala ang sermon sa kahit anong lineup</td></tr>
<tr><td><b>Worship team</b></td><td>Ipakita at ayusin ang worship team lineups. <b>Ito ang para sa laptop ng church.</b></td><td>Ipadala ang sermon sa worship team lineups</td></tr>
<tr><td><b>Small group</b></td><td>Lineups lang ng grupong iyon, para sa cell group na may TV</td><td>Ipadala ang lesson sa lineups ng grupong iyon</td></tr></table>
<h3>Ang “Presenter link” sa Team tab</h3>
<p>Hindi ito ibang klase ng link. Ito ang team link ng device na kinopyahan mo, na may address na bumubukas sa Presenter (<span class="mono">/presenter/#join=…</span>) sa halip na sa Awitan (<span class="mono">/songs/#join=…</span>). <b>Kung kinopya mo ito sa device na may editor link, editor link din ito.</b> Para sa media volunteers, ibigay ang <b>worship team link</b>, at ipa-paste nila ito sa Presenter sa listahan ng library sa kaliwang itaas › <span class="ui">+ Magdagdag ng team library…</span>.</p>
<h3>Kailangan bang gamitin ng lahat ang Awitan?</h3>
<p>Hindi. Isa o dalawang tao lang ang talagang gumagamit ng Awitan: ang song leader na naghahanda ng songs at lineups, at ang gumawa ng team. Presenter lang ang binubuksan ng media volunteer. Pangaral lang ang ginagamit ng pastor (o i-paste ang team link sa Pangaral). Walang app na kailangan ang members: lineup link lang. Tingnan ang <a href="/guides/which-app/">Aling app ang gagamitin?</a></p>

<h2 id="ayos">Kapag may nagbago</h2>
<ul>
<li><b>Napalitan ang song leader ng grupo:</b> sa Team links, i-tap ang <span class="ui">Bagong link</span> sa grupong iyon at ibigay sa bagong leader. Hindi na gagana ang luma.</li>
<li><b>Napunta sa maling tao ang editor link:</b> sa Team links, i-tap ang “Gumawa ng bagong team link”. Hindi na gagana ang luma sa tatlong app; buksan ang bago sa sarili mong devices.</li>
<li><b>Ayaw nang ipagamit ang isang link:</b> i-tap ang <span class="ui">I-off ang link</span>.</li>
<li><b>Natapos na ang isang grupo:</b> i-tap ang <span class="ui">Burahin ang grupo</span>. Mapupunta sa worship team ang lineups nito, kaya walang nawawala.</li>
</ul>
{CTA.format('Ayusin ang team links ng church ninyo ngayon.')}""",
 [('Makakapagbago ba ng songs ang small group leader?','Hindi. Naka-lock ang songs sa small group link. Puwede nilang piliin ang songs at key para sa lineup nila. Ang worship team o editor ang nagdadagdag at nagbabago ng songs.'),
  ('Makikita ba ng isang cell group ang lineups ng ibang grupo?','Hindi. Lineups lang ng sariling grupo ang makikita gamit ang small group link. Ang worship team at editor ang nakakakita ng lahat.'),
  ('Ilan ang puwedeng small group?','Walang itinakdang limit. Magdagdag ng isa para sa bawat cell group, Bible study o ministry.'),
  ('Paano kung may nagtangkang magbago ng song gamit ang small group link?','Hindi ito tatanggapin ng team server, at ibabalik sa phone niya ang dating song.'),
  ('May sariling editor, worship team at small group links ba ang Presenter at Pangaral?','Wala. Ang parehong team links mula sa Awitan ang gumagana sa tatlong app. Iba lang ang simula ng address: /songs/ para sa Awitan at /presenter/ para sa Presenter, pero pareho ang team at key.'),
  ('Puwede ko bang i-share ang Presenter link ng church?','Sa mga pinagkakatiwalaan lang, at mas mabuti kung worship team link. Ang Presenter link ay may key ng device na kinopyahan mo, kaya kung galing ito sa phone ng editor, kaya nitong baguhin ang lahat, pati ang team links. Sa members, lineup link o QR code lang. Sa OBS operator, ang 🎥 Livestream link.'),
  ('Ligtas bang ibigay ang 🎥 Livestream link?','Oo. Words lang ng nasa TV ang ipinapakita nito, at hindi nito mabubuksan o mababago ang songs, lineups o links.')])

page('awitan-team-links',
 'Editor, Worship Team and Small Group Links in Awitan: Locked Songs and Separate Lineups · Guide',
 'How to give each person the right link in Awitan: an editor link for leaders, a worship team link for singers and musicians, and a small group link for each cell group with its own lineups and locked songs.',
 'Editor, worship team and small group links: who can change what',
 'One church song library, but every cell group has its own lineups, and nobody else can touch the songs.',
 'Guide · Awitan Team · Part 3',
 [('why','Why different links'),('table','The links'),('make','Make the links'),('lineups','Each group\'s lineups'),('three','In all three apps'),('changes','When things change'),('faq','FAQ')],
 f"""<h2 id="why">Why different links</h2>
<p class="story">Friday night. Four of the church's cell groups meet at the same time. Each group's song leader builds a lineup, all picking from the same church song library. No lineups get mixed up, and no song gets deleted or changed by accident.</p>
<p>That's how it works in Awitan: one song library for the whole church, but each person gets a link with only the power they need.</p>

<h2 id="table">The links</h2>
<table class="tbl"><tr><th>Link</th><th>Who it is for</th><th>What it can do</th></tr>
<tr><td><b>Editor link</b></td><td>The pastor or leaders who manage Awitan</td><td>Everything: songs, all lineups, the team name, and making or turning off the other links</td></tr>
<tr><td><b>Worship team link</b></td><td>Worship team singers and musicians</td><td>Add and change songs and worship team lineups. Sees small group lineups but can't change them (🔒).</td></tr>
<tr><td><b>Small group link</b></td><td>The song leader of one cell group or Bible study</td><td>Make and change their own group's lineups, and send the lineup link to the group. Sees all songs, but they are <b>locked</b>. Sees only their own group's lineups.</td></tr>
<tr><td><b>Lineup link</b></td><td>Group members, congregation, viewers</td><td>Read only: one lineup's lyrics, following the leader</td></tr>
<tr><td><b>Song book link</b></td><td>The whole church</td><td>Read only: all songs</td></tr>
<tr><td><b>🎥 Livestream link</b></td><td>Whoever runs OBS or vMix</td><td>Only the words on the TV, for the camera picture. It cannot open or change anything.</td></tr></table>
<div class="tip">The first team link you made is the <b>editor link</b>. Keep it with the leaders.</div>

<h2 id="make">Make the links (with the editor link)</h2>
<ol class="steps">
<li>In Awitan, go to <span class="ui">Team</span> and find the <b>Team links</b> card.</li>
<li>Under <b>Worship team link</b>, tap <span class="ui">Make the link</span>. Send it to your singers' and musicians' group chat.</li>
<li>Under <b>Small groups</b>, type the group's name, for example “Cell Group Tondo (Friday)”, and tap <span class="ui">Add small group</span>. That group's link appears right away.</li>
<li>Tap <span class="ui">Share</span> or <span class="ui">QR code</span> and give the link to the group's song leader. Repeat for each group.</li>
</ol>
<div class="tip">It's easy to tell the links apart: the editor link ends in <span class="mono">/editor</span>, the worship team link in <span class="mono">/worship-team</span>, and a small group link in the group's name (for example <span class="mono">/cell-tondo-friday</span>). <span class="ui">Share</span> adds a short message saying who the link is for, and when someone opens a link, Awitan tells them which link they joined with.</div>
<p class="note">If the editor link was given to the whole worship team before, tap “Make a new team link” to replace it, then give them the worship team link instead.</p>

<h2 id="lineups">Each group's lineups</h2>
<ul>
<li>In the <span class="ui">Lineups</span> tab, buttons at the top show <b>All</b>, <b>Worship team</b> and each small group by name. Tap one to see only that group's lineups.</li>
<li>A new lineup goes to the group you have open. A lineup made with a small group link always belongs to that group.</li>
<li>With the editor link, you can move a lineup to another group under <b>Lineup for</b>.</li>
<li>Every lineup has its own lineup link and its own Lead group, so even when cell groups meet at the same time, their phones never follow the wrong leader.</li>
</ul>

<h2 id="three">The same links in all three apps</h2>
<p>The links belong to the <b>team</b>, not to one app. So the same editor, worship team and small group links work in <b>Awitan</b>, <b>Awitan Presenter</b> and <b>Pangaral</b>, and you make and manage them only in Awitan. When you make a new link or turn one off in Awitan, it stops in all three apps.</p>
<table class="tbl"><tr><th>Link</th><th>In Awitan Presenter</th><th>In Pangaral</th></tr>
<tr><td><b>Editor</b></td><td>All songs and lineups, can change everything</td><td>Send the sermon to any lineup</td></tr>
<tr><td><b>Worship team</b></td><td>Show and fix worship team lineups. <b>This is the one for the church laptop.</b></td><td>Send the sermon to worship team lineups</td></tr>
<tr><td><b>Small group</b></td><td>Only that group’s lineups, for a cell group with a TV</td><td>Send the lesson to that group’s lineups</td></tr></table>
<h3>The “Presenter link” on the Team tab</h3>
<p>It is not a different kind of link. It is the team link of the device you copied it from, with an address that opens the Presenter (<span class="mono">/presenter/#join=…</span>) instead of Awitan (<span class="mono">/songs/#join=…</span>). <b>If you copied it on a device that has the editor link, it is the editor link.</b> For media volunteers, give the <b>worship team link</b>, and have them paste it in the Presenter under the library list at the top left › <span class="ui">+ Add a team library…</span>.</p>
<h3>Does everyone have to use Awitan?</h3>
<p>No. Only one or two people really use Awitan: the song leader who prepares songs and lineups, and whoever made the team. The media volunteer opens only the Presenter. The pastor uses only Pangaral (or pastes the team link into Pangaral). Members need no app at all: just the lineup link. See <a href="/guides/en/which-app/">Which app does what?</a></p>

<h2 id="changes">When things change</h2>
<ul>
<li><b>A group has a new song leader:</b> in Team links, tap <span class="ui">New link</span> for that group and give it to the new leader. The old one stops working.</li>
<li><b>The editor link reached the wrong person:</b> in Team links, tap “Make a new team link”. The old one stops working in all three apps; open the new one on your own devices.</li>
<li><b>A link should not be used anymore:</b> tap <span class="ui">Turn off this link</span>.</li>
<li><b>A group has ended:</b> tap <span class="ui">Delete group</span>. Its lineups move to the worship team, so nothing is lost.</li>
</ul>
{CTAE.format('Set up your church\'s team links today.')}""",
 [('Can a small group leader change songs?','No. Songs are locked on a small group link. They can pick songs and keys for their lineups. The worship team or the editor adds and changes songs.'),
  ('Can one cell group see another group\'s lineups?','No. A small group link shows only its own group\'s lineups. The worship team and the editor see them all.'),
  ('How many small groups can we have?','There is no set limit. Add one for each cell group, Bible study or ministry.'),
  ('What if someone tries to change a song with a small group link?','The team server will not accept it, and the song goes back to how it was on their phone.'),
  ('Do the Presenter and Pangaral have their own editor, worship team and small group links?','No. The same team links from Awitan work in all three apps. Only the start of the address differs: /songs/ for Awitan and /presenter/ for the Presenter, with the same team and key.'),
  ('Can I share our church’s Presenter link?','Only with people you trust, and preferably as the worship team link. The Presenter link carries the key of the device you copied it from, so if it came from the editor’s phone, it can change everything, including the team links. Give members the lineup link or the QR code, and the OBS operator the 🎥 Livestream link.'),
  ('Is the 🎥 Livestream link safe to give out?','Yes. It shows only the words on the TV, and it cannot open or change songs, lineups or links.')],lang='en')
print('ok')
