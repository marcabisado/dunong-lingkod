# Worship Service Suite in real life: four workflows, from a cell group with phones only to the whole church
# (Taglish + English). Each scenario has a diagram whose boxes show what that step does, with a link to the guide.
# Run: python3 tools/workflow_guides.py, then python3 tools/build.py
import os,sys,html
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import team_guides as G
page=G.page
e=html.escape

CSS='''<style>
.wf{border:1px solid var(--line);border-radius:16px;background:var(--card);padding:16px;margin:18px 0 8px}
.wf-apps{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 12px;font-size:14px}.wf-apps span{padding:3px 10px;border-radius:999px;border:1px solid var(--line);background:var(--bg);font-weight:600}
.wf-flow{display:flex;align-items:center;gap:8px}
.wf-col{flex:1 1 0;display:flex;flex-direction:column;gap:10px}
.wf-arr{flex:none;color:var(--acd);font-weight:700;font-size:20px;line-height:1}.wf-arr::before{content:"→"}
.wf-n{display:block;width:100%;text-align:left;font:inherit;border:1px solid;border-radius:12px;padding:9px 12px;cursor:pointer;line-height:1.3}
.wf-n b{display:block;font-size:15px}.wf-n span{display:block;font-size:13px;opacity:.85}
.wf-n.p{background:light-dark(#eeedfe,#26215c);border-color:light-dark(#afa9ec,#534ab7);color:light-dark(#3c3489,#cecbf6)}
.wf-n.a{background:light-dark(#e1f5ee,#04342c);border-color:light-dark(#5dcaa5,#0f6e56);color:light-dark(#085041,#9fe1cb)}
.wf-n.o{background:var(--bg);border-color:var(--line);color:var(--ink)}
.wf-n:hover{outline:2px solid var(--mat)}.wf-n:focus-visible{outline:3px solid var(--acd);outline-offset:2px}
.wf-n[aria-pressed=true]{outline:3px solid var(--acd)}
.wf-x{margin-top:14px;border-top:1px solid var(--line);padding-top:12px}
.wf-i{margin:0 0 12px}.wf-i h4{margin:0 0 2px;font-size:16px}.wf-i p{margin:0;font-size:16px}.wf-i a{font-weight:600;font-size:15px}
.js .wf-i{display:none}.js .wf-i.on{display:block}
.wf-hint{display:none;font-size:14px;color:var(--soft);margin:10px 0 0}.js .wf-hint{display:block}
.wf-key{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:14px;color:var(--soft);margin:6px 0 0}.wf-key i{display:inline-block;width:12px;height:12px;border-radius:3px;border:1px solid;vertical-align:-1px;margin-right:5px}
.story{counter-reset:st;list-style:none;padding:0}.story li{counter-increment:st;position:relative;padding-left:34px;margin:8px 0}.story li::before{content:counter(st);position:absolute;left:0;top:1px;width:24px;height:24px;border-radius:50%;background:var(--mat);color:#2b2414;font-weight:700;font-size:13px;display:grid;place-items:center}
.when{border-left:4px solid var(--mat);padding:4px 12px;margin:8px 0;background:var(--card)}
@media(max-width:700px){.wf-flow{flex-direction:column;align-items:stretch}.wf-arr{text-align:center}.wf-arr::before{content:"↓"}.wf-col{flex-direction:row;flex-wrap:wrap}.wf-col .wf-n{flex:1 1 140px;width:auto}}
</style>
<script>document.documentElement.classList.add('js')</script>'''

JS='''<script>
document.querySelectorAll('.wf').forEach(function(w){
  var bs=w.querySelectorAll('.wf-n'),is=w.querySelectorAll('.wf-i');
  function pick(k){bs.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.k===k?'true':'false')});is.forEach(function(i){i.classList.toggle('on',i.dataset.k===k)})}
  bs.forEach(function(b){b.addEventListener('click',function(){pick(b.dataset.k)})});
  if(bs.length)pick(bs[0].dataset.k);
});
</script>'''

APPN={'aw':'🎵 Awitan','pr':'📺 Awitan Presenter','pa':'📖 Pangaral'}

def diagram(sid,cols,apps,EN):
    pre='/guides/en/' if EN else '/guides/'
    more='Read more ›' if EN else 'Basahin pa ›'
    out=[f'<div class="wf" id="{sid}-d"><div class="wf-apps" aria-label="{"Apps used" if EN else "Apps na gamit"}">'+''.join(f'<span>{APPN[a]}</span>' for a in apps)+'</div><div class="wf-flow">']
    items=[];n=0
    for ci,col in enumerate(cols):
        if ci:out.append('<div class="wf-arr" aria-hidden="true"></div>')
        out.append('<div class="wf-col">')
        for kind,title,sub,expl,link in col:
            n+=1;k=f'{sid}-{n}'
            out.append(f'<button type="button" class="wf-n {kind}" data-k="{k}" aria-controls="{sid}-x" aria-pressed="false"><b>{e(title)}</b><span>{e(sub)}</span></button>')
            items.append(f'<div class="wf-i" data-k="{k}"><h4>{e(title)}</h4><p>{expl}</p>'+(f'<a href="{pre}{link}/">{more}</a>' if link else '')+'</div>')
        out.append('</div>')
    out.append('</div>')
    out.append(f'<p class="wf-hint">{"Tap a box to see what that step does." if EN else "I-tap ang isang box para makita ang ginagawa sa hakbang na iyon."}</p>')
    out.append(f'<div class="wf-x" id="{sid}-x" aria-live="polite">'+''.join(items)+'</div></div>')
    return ''.join(out)

def key(EN):
    if EN:return '<p class="wf-key"><span><i style="background:light-dark(#eeedfe,#26215c);border-color:#7f77dd"></i>People</span><span><i style="background:light-dark(#e1f5ee,#04342c);border-color:#1d9e75"></i>Apps</span><span><i style="background:var(--bg);border-color:var(--line)"></i>What they make or see</span></p>'
    return '<p class="wf-key"><span><i style="background:light-dark(#eeedfe,#26215c);border-color:#7f77dd"></i>Tao</span><span><i style="background:light-dark(#e1f5ee,#04342c);border-color:#1d9e75"></i>Apps</span><span><i style="background:var(--bg);border-color:var(--line)"></i>Ginagawa o nakikita nila</span></p>'

# ---------------- the four scenarios: (heading, example, apps, when, story, cols) per language ----------------
def S(EN):
    if EN:return [
 ('s1','1. Cell group with phones only','Example: the Parañaque small group leader to the members',['aw'],
  'Your group meets in a home, there is no TV, and everyone has a phone.',
  ['On Thursday night, the Parañaque small group leader opens Awitan and makes a lineup for Friday’s Bible study, with each song in the key the group sings it.',
   'The leader taps <b>Send to group</b> and posts the link in the group’s Messenger chat.',
   'On Friday, members open the link on their phones. There is no app to install and no sign-up. During worship the leader taps <b>Lead group</b>, and every phone scrolls to the part being sung.',
   'If the leader swaps a song at the last minute, the same link shows the new lineup. Nobody needs a new link.'],
  [[('p','Small group leader','Picks the songs','The leader chooses the songs and the keys in Awitan. With a small group link from the church’s team, the songs come from the church library and the lineups belong to the group.','awitan-lineup-sync')],
   [('a','Awitan','Makes the lineup','A lineup is the list of songs for one meeting, each in its own key. Musicians see the chords; members see the lyrics.','lyrics-and-chords-app')],
   [('o','Lineup link','In the group chat','Send to group makes one link for the lineup. Post it once in the group chat. It always shows the latest version, so there is no need to send it again after a change.','worship-without-tv')],
   [('o','Members’ phones','Follow the leader','Members open the link in their browser, in big letters, with dark mode. When the leader taps Lead group, their phones scroll to the part being sung.','worship-without-tv')]]),
 ('s2','2. One laptop, no team','Example: a church plant with one pastor and one laptop',['aw','pr','pa'],
  'One person does everything, there is one laptop by the TV, and the internet at church is weak.',
  ['On Saturday, the pastor adds Sunday’s songs to Awitan on the church laptop and makes a lineup.',
   'The pastor uploads the sermon to Pangaral, checks the verses and taps <b>Open in Presenter on this computer</b>.',
   'On Sunday, the pastor opens Awitan Presenter on the same laptop, chooses <b>This laptop (Awitan)</b>, shows the songs, then the sermon slides from <b>More › Sermon slides</b>.',
   'All three apps were opened once with internet, so the service runs even when the church Wi-Fi is down.'],
  [[('p','Pastor','Writes the sermon','In a small church the pastor is often also the song leader and the media volunteer. All three apps can run on one laptop.',None),
    ('p','Song leader','Picks the songs','Often the same person. Songs saved in Awitan on this laptop stay on this laptop; no team link is needed when only one laptop is used.','lyrics-and-chords-app')],
   [('a','Pangaral','Open in Presenter','Upload the sermon (Word, PDF or text) and every Bible verse becomes a slide. Open in Presenter on this computer puts the slides in the Presenter on the same laptop, under More › Sermon slides.','pangaral-faq'),
    ('a','Awitan','Songs on the laptop','Awitan Presenter reads the Awitan library on the same laptop: choose This laptop (Awitan) at the top left.','awitan-presenter-faq')],
   [('a','Awitan Presenter','Same laptop','One screen for the whole service: songs, sermon slides, Bible verses, announcements and a countdown.','church-tv-lyrics')],
   [('o','Church TV','Or projector','Connect with an HDMI cable, set Windows to Extend, then click Open TV screen. Pangaral can also show the slides by itself with its own TV screen.','church-tv-lyrics')]]),
 ('s3','3. Sunday service with a team','Example: the Born in Zion Community Church worship team to all members',['aw','pr','pa'],
  'The song leader, the pastor and the media volunteer each use their own device, and the church has a TV.',
  ['On Wednesday, the Born in Zion song leader makes Sunday’s lineup in Awitan on a phone. The singers and musicians, who joined with the worship team link, see it right away, with the chords in the right keys.',
   'On Saturday night, the pastor uploads the sermon to Pangaral and sends the slides to Sunday’s lineup. They sit between the songs.',
   'On Sunday, the media volunteer opens Awitan Presenter on the church laptop, clicks 📱 <b>Phones</b> (which also makes phones follow the TV) and shows the QR code on the TV. Members scan it and read the lyrics and the sermon verses on their phones.',
   'During the second song, the song leader spots a typo and fixes it in Awitan. The TV changes within seconds, on the same part of the song.'],
  [[('p','Song leader','Fixes lyrics anytime','Uses Awitan on a phone to prepare the lineup and the keys. Any change, even during the service, reaches the TV and the phones within seconds.','awitan-lineup-sync'),
    ('p','Pastor','Writes the sermon','Makes the slides in Pangaral on any phone or computer. The first time, he pastes the worship team link in Send to Awitan Presenter.','pangaral-faq')],
   [('a','Awitan','Songs and lineup','Holds the church’s song library and lineups, shared by everyone on the team.','awitan-team'),
    ('a','Pangaral','Sends the slides','Send to Awitan Presenter puts the sermon into the lineup. Sending again after a fix replaces the slides in the same place.','sermon-verse-slides')],
   [('o','Team lineup','One for everyone','One lineup, the same on every device: the song leader’s phone, the pastor’s laptop, the church laptop and the members’ phones.','worship-service-suite')],
   [('a','Awitan Presenter','Shows it on the TV','The media volunteer clicks through the songs and the sermon. With 📱 Phones, the members’ phones highlight what is on the TV.','awitan-presenter'),
    ('o','Members’ phones','Follow the TV','Scan the QR code on the TV or open the link from the group chat. Songs show as lyrics, and the sermon as easy-to-read verses.','awitan-presenter-faq')]]),
 ('s4','4. The whole church','Example: Born in Zion Community Church on a livestreamed Sunday, with its small groups',['aw','pr','pa'],
  'You have a worship team, several cell groups, a stage screen for the band, or a livestream.',
  ['The pastor keeps the editor link, gives the worship team link to the singers and musicians, and a small group link to each cell group leader, like the Parañaque small group.',
   'The worship team prepares Sunday’s lineup. Each small group makes its own lineups, which never mix with the worship team’s or with other groups’.',
   'On Sunday morning, the pastor spots a wrong verse, fixes it in Pangaral on a phone and sends it again. Pangaral asks to replace the slides already in the lineup, so the church laptop still has one sermon.',
   'At church, Awitan Presenter shows the lineup on the TV, the chords on the stage screen for the band, and the words at the bottom for the livestream.',
   'On Friday, the Parañaque small group worships with its own lineup on phones, using the same church song library.'],
  [[('p','Editor link','Pastor or leader','The editor link can do everything: make and turn off the other links, add small groups, and change any lineup. Keep it with the leaders, and save the editor link card.','awitan-team-links'),
    ('p','Worship team link','Singers, musicians','Singers and musicians can add and fix songs and make worship team lineups, but cannot change the team’s settings or links.','awitan-team-links'),
    ('p','Small group links','One per cell group','Each cell group sees all the church’s songs, locked, and only its own lineups. Several groups can meet at the same time without mixing.','awitan-team-links')],
   [('a','Pangaral','Fix from a phone','If the slides were started on another device, Pangaral asks to replace the ones already in the lineup. A new sermon file starts new slides, so last week’s are never changed.','pangaral-faq'),
    ('o','Worship lineup','Songs and sermon','The songs and the sermon in the order of the service. Members open the same lineup link on their phones.','awitan-lineup-sync'),
    ('o','Cell group lineups','One per group','Each group’s lineups have their own link and their own Lead group, separate from the worship team’s.','awitan-team-links')],
   [('a','Awitan Presenter','Church laptop','Opened with the worship team link, it lists the worship team’s lineups first, and each small group’s under the group’s name.','awitan-presenter-faq'),
    ('o','Cell group phones','Lyrics, no TV','Groups without a TV worship with phones only, using the same church song library.','worship-without-tv')],
   [('o','Church TV','Lyrics and verses','Lyrics, sermon slides, Bible verses, announcements and media.','church-tv-lyrics'),
    ('o','Stage screen','Chords for the band','On a second monitor facing the band: the chords in the lineup’s key, the next part, a clock, and messages like “Repeat chorus”.','awitan-presenter-faq'),
    ('o','Livestream','Words over the camera','Click 🎥 Livestream and add the link to OBS as a Browser source. Songs, verses and sermon points sit low over the camera picture, in step with the TV.','obs-lyrics-overlay')]]),
 ]
    return [
 ('s1','1. Cell group na phones lang ang gamit','Halimbawa: ang leader ng Parañaque small group papunta sa members',['aw'],
  'Sa bahay nagkikita ang grupo, walang TV, at may phone ang bawat isa.',
  ['Huwebes ng gabi, binuksan ng leader ng Parañaque small group ang Awitan at gumawa ng lineup para sa Bible study sa Biyernes, nasa key na kinakanta ng grupo ang bawat song.',
   'I-tap ng leader ang <b>Ipadala sa grupo</b> at ipo-post ang link sa Messenger chat ng grupo.',
   'Pagdating ng Biyernes, bubuksan ng members ang link sa phones nila. Walang app na ii-install at walang sign-up. Habang nagwo-worship, i-tap ng leader ang <b>Lead group</b>, at sasabay ang bawat phone sa bahaging kinakanta.',
   'Kung magpalit ng song ang leader sa huling minuto, ang parehong link ang magpapakita ng bagong lineup. Walang kailangang bagong link.'],
  [[('p','Leader ng small group','Pumipili ng songs','Pinipili ng leader ang songs at keys sa Awitan. Kapag may small group link mula sa team ng church, galing sa song library ng church ang songs at sa grupo ang lineups.','awitan-lineup-sync')],
   [('a','Awitan','Gumagawa ng lineup','Ang lineup ay listahan ng songs para sa isang pagtitipon, may sariling key ang bawat isa. Chords ang nakikita ng musicians; lyrics ang nakikita ng members.','lyrics-and-chords-app')],
   [('o','Lineup link','Nasa group chat','Gumagawa ang Ipadala sa grupo ng isang link para sa lineup. I-post ito nang isang beses sa group chat. Laging pinakabago ang ipinapakita nito, kaya hindi na kailangang ipadala ulit pagkatapos magbago.','worship-without-tv')],
   [('o','Phones ng members','Sumusunod sa leader','Binubuksan ng members ang link sa browser, malalaki ang letra at may dark mode. Kapag i-tap ng leader ang Lead group, sasabay ang phones nila sa bahaging kinakanta.','worship-without-tv')]]),
 ('s2','2. Isang laptop, walang team','Halimbawa: isang church plant na may isang pastor at isang laptop',['aw','pr','pa'],
  'Iisang tao ang gumagawa ng lahat, may isang laptop sa tabi ng TV, at mahina ang internet sa church.',
  ['Sabado, idinagdag ng pastor ang songs sa Linggo sa Awitan sa laptop ng church at gumawa ng lineup.',
   'In-upload ng pastor ang sermon sa Pangaral, chineck ang verses at tinap ang <b>Buksan sa Presenter sa computer na ito</b>.',
   'Linggo, binuksan ng pastor ang Awitan Presenter sa parehong laptop, pinili ang <b>Ang laptop na ito (Awitan)</b>, inilabas ang songs, at pagkatapos ang sermon slides mula sa <b>Iba pa › Sermon slides</b>.',
   'Nabuksan na nang isang beses nang may internet ang tatlong app, kaya tuloy ang service kahit mawala ang Wi-Fi ng church.'],
  [[('p','Pastor','Sumusulat ng sermon','Sa maliit na church, madalas na ang pastor din ang song leader at media volunteer. Kayang patakbuhin ang tatlong app sa iisang laptop.',None),
    ('p','Song leader','Pumipili ng songs','Madalas, iisang tao lang. Nananatili sa laptop na ito ang songs na naka-save sa Awitan dito; hindi kailangan ng team link kapag iisang laptop lang ang gamit.','lyrics-and-chords-app')],
   [('a','Pangaral','Buksan sa Presenter','I-upload ang sermon (Word, PDF o text) at magiging slide ang bawat Bible verse. Inilalagay ng Buksan sa Presenter sa computer na ito ang slides sa Presenter sa parehong laptop, sa ilalim ng Iba pa › Sermon slides.','pangaral-faq'),
    ('a','Awitan','Songs sa laptop','Binabasa ng Awitan Presenter ang Awitan library sa parehong laptop: piliin ang Ang laptop na ito (Awitan) sa kaliwang itaas.','awitan-presenter-faq')],
   [('a','Awitan Presenter','Parehong laptop','Iisang screen para sa buong service: songs, sermon slides, Bible verses, announcements at countdown.','church-tv-lyrics')],
   [('o','TV ng church','O projector','Ikabit gamit ang HDMI cable, i-Extend sa Windows, tapos i-click ang Buksan ang TV screen. Kaya ring ilabas ng Pangaral ang slides nang mag-isa gamit ang sarili nitong TV screen.','church-tv-lyrics')]]),
 ('s3','3. Sunday service na may team','Halimbawa: ang worship team ng Born in Zion Community Church papunta sa lahat ng members',['aw','pr','pa'],
  'May kanya-kanyang device ang song leader, ang pastor at ang media volunteer, at may TV ang church.',
  ['Miyerkules, ginawa ng song leader ng Born in Zion ang lineup sa Linggo sa Awitan gamit ang phone. Makikita agad ito ng singers at musicians na sumali gamit ang worship team link, nasa tamang key ang chords.',
   'Sabado ng gabi, in-upload ng pastor ang sermon sa Pangaral at ipinadala ang slides sa lineup sa Linggo. Nasa pagitan ito ng songs.',
   'Linggo, binuksan ng media volunteer ang Awitan Presenter sa laptop ng church, kinlik ang 📱 <b>Phones</b> (para sumunod din sa TV ang phones) at inilabas ang QR code sa TV. Ini-scan ito ng members at nababasa nila ang lyrics at sermon verses sa phones nila.',
   'Habang kinakanta ang pangalawang song, may napansing typo ang song leader at inayos ito sa Awitan. Nagbago ang TV sa loob ng ilang segundo, sa parehong bahagi ng kanta.'],
  [[('p','Song leader','Nag-aayos ng lyrics kahit kailan','Gumagamit ng Awitan sa phone para ihanda ang lineup at keys. Ang anumang pagbabago, kahit habang nagse-service, ay umaabot sa TV at sa phones sa loob ng ilang segundo.','awitan-lineup-sync'),
    ('p','Pastor','Sumusulat ng sermon','Ginagawa ang slides sa Pangaral sa kahit anong phone o computer. Sa unang beses, ipe-paste niya ang worship team link sa Ipadala sa Awitan Presenter.','pangaral-faq')],
   [('a','Awitan','Songs at lineup','Nandito ang song library at lineups ng church, pareho para sa lahat ng nasa team.','awitan-team'),
    ('a','Pangaral','Nagpapadala ng slides','Inilalagay ng Ipadala sa Awitan Presenter ang sermon sa lineup. Kapag ipinadala ulit pagkatapos mag-ayos, papalitan ang slides sa parehong puwesto.','sermon-verse-slides')],
   [('o','Team lineup','Iisa para sa lahat','Iisang lineup, pareho sa bawat device: sa phone ng song leader, laptop ng pastor, laptop ng church at phones ng members.','worship-service-suite')],
   [('a','Awitan Presenter','Inilalabas sa TV','Isa-isang ini-click ng media volunteer ang songs at ang sermon. Dahil sa 📱 Phones, iha-highlight ng phones ng members ang nasa TV.','awitan-presenter'),
    ('o','Phones ng members','Sumusunod sa TV','I-scan ang QR code sa TV o buksan ang link mula sa group chat. Lyrics ang songs, at madaling basahing verses ang sermon.','awitan-presenter-faq')]]),
 ('s4','4. Ang buong church','Halimbawa: ang Born in Zion Community Church sa isang Linggo na may livestream, kasama ang small groups',['aw','pr','pa'],
  'May worship team kayo, ilang cell groups, stage screen para sa band, o livestream.',
  ['Hawak ng pastor ang editor link, ibinigay ang worship team link sa singers at musicians, at ang small group link sa bawat cell group leader, gaya ng Parañaque small group.',
   'Inihahanda ng worship team ang lineup sa Linggo. May sariling lineups ang bawat small group, at hindi ito nahahalo sa lineups ng worship team o ng ibang grupo.',
   'Linggo ng umaga, may napansing maling verse ang pastor, inayos ito sa Pangaral gamit ang phone at ipinadala ulit. Itinanong ng Pangaral kung papalitan ang slides na nasa lineup na, kaya iisang sermon pa rin ang nasa laptop ng church.',
   'Sa church, inilalabas ng Awitan Presenter ang lineup sa TV, ang chords sa stage screen para sa band, at ang lyrics sa ibaba para sa livestream.',
   'Biyernes, nagwo-worship ang Parañaque small group gamit ang sarili nitong lineup sa phones, mula sa parehong song library ng church.'],
  [[('p','Editor link','Pastor o leader','Kaya ng editor link ang lahat: gumawa at mag-off ng ibang links, magdagdag ng small groups, at baguhin ang kahit anong lineup. Itago ito sa leaders, at i-save ang editor link card.','awitan-team-links'),
    ('p','Worship team link','Singers, musicians','Puwedeng magdagdag at mag-ayos ng songs at gumawa ng worship team lineups ang singers at musicians, pero hindi nila mababago ang settings o links ng team.','awitan-team-links'),
    ('p','Small group links','Isa bawat cell group','Nakikita ng bawat cell group ang lahat ng songs ng church, naka-lock, at ang sarili lang nitong lineups. Puwedeng sabay-sabay ang ilang grupo nang hindi naghahalo.','awitan-team-links')],
   [('a','Pangaral','Ayos mula sa phone','Kapag sinimulan ang slides sa ibang device, itatanong ng Pangaral kung papalitan ang nasa lineup na. Ang bagong sermon file ay nagsisimula ng bagong slides, kaya hindi nababago ang slides noong nakaraang linggo.','pangaral-faq'),
    ('o','Worship lineup','Songs at sermon','Ang songs at sermon ayon sa daloy ng service. Binubuksan ng members ang parehong lineup link sa phones nila.','awitan-lineup-sync'),
    ('o','Lineups ng cell groups','Isa bawat grupo','May sariling link at sariling Lead group ang lineups ng bawat grupo, hiwalay sa worship team.','awitan-team-links')],
   [('a','Awitan Presenter','Laptop ng church','Kapag binuksan gamit ang worship team link, nauuna ang lineups ng worship team, at nasa ilalim ng pangalan ng bawat small group ang lineups nito.','awitan-presenter-faq'),
    ('o','Phones ng cell groups','Lyrics, walang TV','Nagwo-worship gamit lang ang phones ang mga grupong walang TV, mula sa parehong song library ng church.','worship-without-tv')],
   [('o','TV ng church','Lyrics at verses','Lyrics, sermon slides, Bible verses, announcements at media.','church-tv-lyrics'),
    ('o','Stage screen','Chords para sa band','Sa pangalawang monitor na nakaharap sa band: chords sa key ng lineup, ang susunod na bahagi, orasan, at messages gaya ng “Ulitin ang chorus”.','awitan-presenter-faq'),
    ('o','Livestream','Words sa camera','I-click ang 🎥 Livestream at idagdag ang link sa OBS bilang Browser source. Nasa ibaba ng kuha ng camera ang songs, verses at sermon points, kasabay ng TV.','obs-lyrics-overlay')]]),
 ]

def body(EN):
    sc=S(EN);pre='/guides/en/' if EN else '/guides/'
    if EN:
        intro=f'''<p>The Worship Service Suite is <b>Awitan</b>, <b>Awitan Presenter</b> and <b>Pangaral</b>. Each app works on its own, and together they are more powerful. Here are four real-life workflows, from the simplest to the most complex. Find the one that fits your church or group, and start there.</p>
<table class="tbl"><tr><th>{"Your situation" if EN else ""}</th><th>Workflow</th><th>Apps</th></tr>
<tr><td>A cell group, no TV, only phones</td><td><a href="#s1">1. Cell group with phones only</a></td><td>Awitan</td></tr>
<tr><td>One person, one laptop by the TV</td><td><a href="#s2">2. One laptop, no team</a></td><td>All three, on one laptop</td></tr>
<tr><td>Song leader, pastor and media volunteer on their own devices</td><td><a href="#s3">3. Sunday service with a team</a></td><td>All three, joined by a team</td></tr>
<tr><td>Worship team, several cell groups, stage screen or livestream</td><td><a href="#s4">4. The whole church</a></td><td>All three, with team links</td></tr></table>
<p>In each diagram, tap a box to see what that step does, with a link to the guide that explains it.</p>{key(True)}'''
    else:
        intro=f'''<p>Ang Worship Service Suite ay ang <b>Awitan</b>, <b>Awitan Presenter</b> at <b>Pangaral</b>. Gumagana ang bawat app kahit mag-isa, pero mas malakas kapag magkakasama. Narito ang apat na workflow mula sa totoong buhay, mula sa pinakasimple hanggang sa pinakamalawak. Hanapin ang bagay sa church o grupo ninyo, at doon magsimula.</p>
<table class="tbl"><tr><th>Sitwasyon ninyo</th><th>Workflow</th><th>Apps</th></tr>
<tr><td>Cell group, walang TV, phones lang</td><td><a href="#s1">1. Cell group na phones lang</a></td><td>Awitan</td></tr>
<tr><td>Isang tao, isang laptop sa tabi ng TV</td><td><a href="#s2">2. Isang laptop, walang team</a></td><td>Tatlo, sa iisang laptop</td></tr>
<tr><td>May kanya-kanyang device ang song leader, pastor at media volunteer</td><td><a href="#s3">3. Sunday service na may team</a></td><td>Tatlo, pinagsama ng team</td></tr>
<tr><td>Worship team, ilang cell groups, stage screen o livestream</td><td><a href="#s4">4. Ang buong church</a></td><td>Tatlo, may team links</td></tr></table>
<p>Sa bawat diagram, i-tap ang isang box para makita ang ginagawa sa hakbang na iyon, kasama ang link sa gabay na nagpapaliwanag nito.</p>{key(False)}'''
    parts=[CSS,intro]
    for sid,h,ex,apps,when,story,cols in sc:
        parts.append(f'<h2 id="{sid}">{h}</h2><p><b>{ex}</b></p><p class="when"><b>{"Use this when" if EN else "Gamitin ito kapag"}:</b> {when}</p>')
        parts.append(diagram(sid,cols,apps,EN))
        parts.append(f'<h3>{"How it goes" if EN else "Ganito ang takbo"}</h3><ol class="story">'+''.join(f'<li>{s}</li>' for s in story)+'</ol>')
    parts.append(f'<h2 id="next">{"Where to start" if EN else "Saan magsisimula"}</h2>')
    parts.append(f'<p>{"Every workflow that uses a team starts in Awitan, because Awitan makes the team link. Follow the steps in" if EN else "Lahat ng workflow na may team ay nagsisimula sa Awitan, dahil dito ginagawa ang team link. Sundan ang mga hakbang sa"} <a href="{pre}worship-service-suite/">{"Start here" if EN else "Simulan dito"}</a>{". You can begin with workflow 1 or 2 and grow into 3 and 4 later: your songs and lineups come with you." if EN else ". Puwedeng magsimula sa workflow 1 o 2 at lumipat sa 3 at 4 sa susunod: kasama pa rin ang songs at lineups ninyo."}</p>')
    parts.append(JS)
    return ''.join(parts)

FAQ_EN=[('Can we start small and grow into a bigger workflow?','Yes. A cell group can start with Awitan alone, then add a team link, Awitan Presenter for the TV, and Pangaral for the sermon. The songs and lineups you already have stay with you.'),
 ('Do the examples need the same names as our church?','No. Born in Zion Community Church and the Parañaque small group are examples. Use your own church and group names: each church has its own team and its own song library.')]
FAQ_FIL=[('Puwede bang magsimula nang maliit at lumaki sa mas malawak na workflow?','Oo. Puwedeng magsimula ang cell group sa Awitan lang, tapos magdagdag ng team link, Awitan Presenter para sa TV, at Pangaral para sa sermon. Kasama pa rin ang songs at lineups na mayroon na kayo.'),
 ('Kailangan bang pareho ang pangalan sa church namin?','Hindi. Halimbawa lang ang Born in Zion Community Church at ang Parañaque small group. Gamitin ang pangalan ng sarili ninyong church at grupo: may sariling team at sariling song library ang bawat church.')]

import suite_guides as SG
page('worship-workflows',
 'Worship Service Suite sa Totoong Buhay: 4 na Workflow mula Cell Group hanggang Buong Church · Gabay',
 'Apat na workflow ng Awitan, Awitan Presenter at Pangaral: cell group na phones lang, isang laptop na walang team, Sunday service na may team, at ang buong church na may small groups, stage screen at livestream.',
 'Worship Service Suite sa totoong buhay',
 'Apat na workflow, mula sa cell group na phones lang hanggang sa buong church. I-tap ang bawat box para makita ang ginagawa nito.',
 'Gabay · Worship Service Suite · Version '+SG.VERSION,
 [('s1','1. Cell group'),('s2','2. Isang laptop'),('s3','3. Sunday service'),('s4','4. Buong church'),('next','Saan magsisimula'),('faq','FAQ')],
 body(False),FAQ_FIL,lang='fil',ser=SG.cta(False))
page('worship-workflows',
 'Worship Service Suite in Real Life: 4 Workflows from Cell Group to Whole Church · Guide',
 'Four workflows for Awitan, Awitan Presenter and Pangaral: a cell group with phones only, one laptop with no team, a Sunday service with a team, and the whole church with small groups, a stage screen and a livestream.',
 'Worship Service Suite in real life',
 'Four workflows, from a cell group with phones only to the whole church. Tap each box to see what it does.',
 'Guide · Worship Service Suite · Version '+SG.VERSION,
 [('s1','1. Cell group'),('s2','2. One laptop'),('s3','3. Sunday service'),('s4','4. Whole church'),('next','Where to start'),('faq','FAQ')],
 body(True),FAQ_EN,lang='en',ser=SG.cta(True))
print('workflow guides ok')
