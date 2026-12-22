# Worship Service Suite guides (Taglish + English): the getting-started guide, What's new,
# and the FAQs for Awitan Presenter and Pangaral. Run: python3 tools/suite_guides.py, then python3 tools/build.py
# Uses page() from team_guides.py (importing it also rebuilds the Awitan Team guides).
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import team_guides as G
page=G.page

VERSION='1.1.1'
FB='https://www.facebook.com/share/193kXb8V5a/'  # Dunong Facebook page (feedback and problem reports)
MAIL='dunong.org@gmail.com'
MA=f'<a href="mailto:{MAIL}?subject=Worship%20Service%20Suite%20feedback">{MAIL}</a>'
U=lambda t:f'<span class="ui">{t}</span>'

def links(EN):
    if EN:
        L=[('/guides/en/worship-service-suite/','Start here: the Worship Service Suite'),('/guides/en/which-app/','Which app does what?'),('/guides/en/install-apps/','How to install the apps'),('/guides/en/mobile-data/','How much mobile data the apps use'),('/guides/en/how-to/','How-to guides: one task at a time'),('/guides/en/obs-lyrics-overlay/','Lyrics over the camera in OBS'),('/guides/en/worship-workflows/','4 workflows, from cell group to whole church'),('/sunday-test/','Sunday test: 30 seconds before the service'),('/guides/en/outage-notice/','When sync is down: what to tell the church'),('/guides/en/whats-new/','What\'s new (version '+VERSION+')'),
           ('/guides/en/awitan-faq/','Awitan FAQ'),('/guides/en/awitan-presenter-faq/','Awitan Presenter FAQ'),('/guides/en/pangaral-faq/','Pangaral FAQ'),
           ('/guides/en/awitan-team-setup/','Start a Team in Awitan'),('/guides/en/awitan-presenter/','Lyrics on the TV, live from the lineup'),('/guides/en/sermon-verse-slides/','Bible verse slides for the Sunday service')]
        return '<aside class="series" aria-label="Guides"><b>📦 Worship Service Suite guides</b><ul>'+''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in L)+'</ul></aside>'
    L=[('/guides/worship-service-suite/','Simulan dito: ang Worship Service Suite'),('/guides/which-app/','Aling app ang gagamitin?'),('/guides/install-apps/','Paano i-install ang apps'),('/guides/mobile-data/','Gaano kalaking data ang nagagamit'),('/guides/how-to/','How-to guides: isang gawain bawat isa'),('/guides/obs-lyrics-overlay/','Lyrics sa camera sa OBS'),('/guides/worship-workflows/','4 na workflow, mula cell group hanggang buong church'),('/sunday-test/','Sunday test: 30 segundo bago ang service'),('/guides/outage-notice/','Kapag down ang sync: ano ang sasabihin sa church'),('/guides/whats-new/','Ano ang bago (version '+VERSION+')'),
       ('/guides/awitan-faq/','Awitan FAQ'),('/guides/awitan-presenter-faq/','Awitan Presenter FAQ'),('/guides/pangaral-faq/','Pangaral FAQ'),
       ('/guides/awitan-team-setup/','Paano gumawa ng Team sa Awitan'),('/guides/awitan-presenter/','Lyrics sa TV, live mula sa lineup'),('/guides/sermon-verse-slides/','Bible verse slides para sa Sunday service')]
    return '<aside class="series" aria-label="Mga gabay"><b>📦 Gabay sa Worship Service Suite</b><ul>'+''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in L)+'</ul></aside>'

def cta(EN,app='suite'):
    A={'suite':('/songs/','Open Awitan ›','Buksan ang Awitan ›'),'presenter':('/presenter/','Open Awitan Presenter ›','Buksan ang Awitan Presenter ›'),'pangaral':('/sermon-slides/','Open Pangaral ›','Buksan ang Pangaral ›'),'takda':('/scheduler/','Open Takda ›','Buksan ang Takda ›')}[app]
    t='Free, with no sign-up and no password to remember.' if EN else 'Libre, walang sign-up at walang password na kailangang tandaan.'
    fb=('Found a problem, or have an idea? <a href="'+FB+'" target="_blank" rel="noopener">Message us on Facebook</a> or email '+MA+'. Please include the version number (now '+VERSION+'), the app, and your phone or computer.') if EN else ('May napansing problema, o may mungkahi? <a href="'+FB+'" target="_blank" rel="noopener">Mag-message sa amin sa Facebook</a> o mag-email sa '+MA+'. Pakisama ang version number (ngayon ay '+VERSION+'), ang app, at ang phone o computer mo.')
    return lambda s,E:f'<div class="cta"><p>{t}</p><a class="btn" href="{A[0]}">{A[1] if EN else A[2]}</a></div>'+f'<p class="note">💬 {fb}</p>'+links(EN)
def toc(groups):return [(gid,gh) for gh,gid,_ in groups]

APPS_EN='''<div class="feat">
<div><span class="i">🎵</span><b>Awitan</b><p>Lyrics and chords. The song library, the lineups and the <span style="font-weight:700">team link</span> live here.</p></div>
<div><span class="i">📺</span><b>Awitan Presenter</b><p>For the laptop connected to the TV. Shows the lineup, Bible verses, announcements and media.</p></div>
<div><span class="i">📖</span><b>Pangaral</b><p>Sermon verse slides. Upload the sermon and every Bible verse becomes a slide.</p></div>
</div>'''
APPS_FIL='''<div class="feat">
<div><span class="i">🎵</span><b>Awitan</b><p>Lyrics at chords. Dito nakatira ang song library, ang lineups at ang <span style="font-weight:700">team link</span>.</p></div>
<div><span class="i">📺</span><b>Awitan Presenter</b><p>Para sa laptop na nakakabit sa TV. Ipinapakita ang lineup, Bible verses, announcements at media.</p></div>
<div><span class="i">📖</span><b>Pangaral</b><p>Sermon verse slides. I-upload ang sermon at magiging slide ang bawat Bible verse.</p></div>
</div>'''

# ======================= 1. Getting started (intro) =======================
INTRO_EN=f'''
<p>The <b>Worship Service Suite</b> is three free apps from Dunong Agapay that work as one for the worship service: the song leader prepares the songs, the pastor prepares the sermon, and the media volunteer shows it all on the church TV, while members follow along on their phones.</p>
{APPS_EN}
<h2 id="why">What makes it different</h2>
<p>This is not another copy of PowerPoint or of the big presentation programs. It was built for the way small churches and cell groups actually run a service: one laptop, a few phones, volunteers who change every week, and a signal that comes and goes.</p>
<div class="feat">
<div><span class="i">📖</span><b>The sermon makes its own slides</b><p>Upload the pastor’s Word or PDF sermon. Every Bible reference, in English or Tagalog (Juan 3:16, Mga Gawa 2:38), and every bold main point becomes a slide, in preaching order, in about a minute. No retyping verses.</p></div>
<div><span class="i">📱</span><b>The leader’s phone runs the lineup</b><p>The song leader changes a word or the song order on a phone, and the TV, the singers’ stage screen and every member’s phone change within seconds, even in the middle of a song.</p></div>
<div><span class="i">🎥</span><b>Lyrics on the livestream too</b><p>The same words go low on the camera picture in OBS, vMix or Streamlabs, in step with the TV. No second operator, no second program.</p></div>
<div><span class="i">🔗</span><b>One link, no accounts, no install</b><p>It runs in the browser on the old church laptop or any phone. No sign-up, no passwords, no seats to buy. Works offline once opened.</p></div>
<div><span class="i">👥</span><b>Members follow on their phones</b><p>A QR code on the TV or a link in the group chat. No app to install. Perfect for house churches and cell groups with no TV at all.</p></div>
<div><span class="i">🇵🇭</span><b>Made for Filipino churches</b><p>Tagalog and English, Ang Biblia 1905 built in, text that pastes cleanly into Messenger, and it keeps working on weak, prepaid data.</p></div>
</div>
<p class="tip"><b>Who it is for:</b> churches, cell groups and Bible classes that use PowerPoint, typed slides, printed song sheets or nothing at all today. If your church runs a full video production team with multi-camera timelines, keep your current software for that and try the suite for small groups and the sermon slides. <b>Easiest way to try it:</b> run it next Sunday beside your current setup. There is nothing to install, so the backup laptop can open the same link.</p>
<p class="tip">🧪 <b>Version {VERSION} is a pilot release.</b> It is already used in real services, but it is new, so please run it beside your current setup for the first Sundays and tell us what broke or confused someone: <a href="{FB}" target="_blank" rel="noopener">message us on Facebook</a> or email {MA}. Every report goes into the next version. Before each service, open the <a href="/sunday-test/">Sunday test</a> on the church laptop.</p>
<h2 id="alone">Each app works on its own</h2>
<p>You don’t have to use all three. Each app is complete by itself:</p>
<ul>
<li><b>Awitan alone</b> is enough for a cell group with phones only: chord charts for the musicians, and a lineup link in the group chat so everyone reads the lyrics on their phone.</li>
<li><b>Awitan Presenter alone</b> shows Bible verses, announcements, a countdown, pictures, videos and PDF slides on the TV. On a laptop that already has songs in Awitan, it shows those songs too.</li>
<li><b>Pangaral alone</b> makes the sermon verse slides, shows them on the TV from its own TV screen, and downloads them as PowerPoint or PDF.</li>
</ul>
<h2 id="together">…and they are more powerful together</h2>
<p>Joined by one team, the three apps share the same lineup:</p>
<p class="tip">📲➡️📺 <b>Nothing to send to the Presenter.</b> Awitan and Awitan Presenter open the <b>same team library</b>: the same songs and the same lineups. A lineup made or changed in Awitan appears in Awitan Presenter by itself, within seconds. No export, no file, no “Send to TV” button; the Presenter only needs the team link once.</p>
<ul>
<li>The song leader changes a word or the song order in Awitan, and the TV changes within seconds, even in the middle of a song.</li>
<li>The pastor sends the sermon slides from Pangaral into the same lineup, between the songs, so the media volunteer runs the whole service from one screen. No lineup yet? The pastor can save them to the team’s sermon slides and add them to the lineup later.</li>
<li>Members’ phones follow what is on the TV, songs and sermon slides alike, and the lineup link in the group chat always shows the latest version.</li>
<li>Nobody sends files back and forth, and nobody has to retype the lyrics or the verses.</li>
</ul>
<h2 id="first">Start with Awitan: it makes the team link</h2>
<p>The <b>team link</b> is what joins the three apps, and it is made in Awitan. So Awitan is the first app to open. There is no sign-up and no password: the team link itself is the key to your church’s team.</p>
<ol class="steps">
<li><b>Open Awitan and start your team.</b> Open <a href="/songs/">Awitan</a>. In the setup guide, tap {U("Start our team library")} and type your church’s name. This makes your team and its <b>editor link</b>.</li>
<li><b>Keep the editor link safe.</b> Tap {U("Save the editor link (card)")} and print it or keep it in the church files. Awitan has no accounts, so this card is how you get back into your team on a new device.</li>
<li><b>Add your songs.</b> Type them in, or bring them in from PDF songbooks, Word files, Google Docs or screenshots in {U("From files")}. Free public domain hymns are in {U("Free songs")}.</li>
<li><b>Invite the worship team.</b> In the {U("Team")} tab, open {U("Team links")} and send the <b>worship team link</b> to your singers and musicians, and a <b>small group link</b> to each cell group’s song leader.</li>
<li><b>Make Sunday’s lineup.</b> In {U("Lineups")}, tap {U("New lineup")}, set the date and add the songs with their keys.</li>
<li><b>Connect the church laptop.</b> In the Team tab, copy the link under <i>Lyrics on the church TV</i> and open it on the laptop connected to the TV. Awitan Presenter opens with your team’s songs and lineups.</li>
<li><b>Connect the pastor.</b> In <a href="/sermon-slides/">Pangaral</a>, upload the sermon and tap {U("Send to Awitan Presenter")}. The first time on that device, paste the worship team link there. Then pick Sunday’s lineup.</li>
<li><b>Send the lineup to the church.</b> In Awitan, tap {U("Send to group")}, or in the Presenter click 📱 <b>Phones</b> to show a QR code on the TV. Members open it with no app and no sign-up.</li>
</ol>
<p class="tip">Already made a team? Don’t make a second one on another device. Open the same team link there instead, so everyone stays in one library.</p>
<h2 id="roles">Who does what on Sunday</h2>
<table class="tbl"><tr><th>Person</th><th>App</th><th>What they do</th></tr>
<tr><td>Song leader</td><td>Awitan</td><td>Prepares the lineup and keys, fixes lyrics, can lead the phones with 📡 Lead group</td></tr>
<tr><td>Pastor</td><td>Pangaral</td><td>Makes the sermon slides and sends them to the lineup; sends again after any fix</td></tr>
<tr><td>Media volunteer</td><td>Awitan Presenter</td><td>Shows the lineup on the TV, plus Bible verses, announcements and media; clicks 📱 Phones so phones follow the TV</td></tr>
<tr><td>Musicians</td><td>Awitan</td><td>Read the chord charts in the lineup’s keys; tap Follow the leader</td></tr>
<tr><td>Members</td><td>Lineup link</td><td>Read the lyrics and the sermon verses on their phones</td></tr>
</table>
<p>For a full list of what each app can do, see <a href="/guides/en/which-app/">Which app does what?</a> See the suite in action in <a href="/guides/en/worship-workflows/">4 real-life workflows</a>, from a cell group with phones only to the whole church.</p>
<h2 id="nosignal">No signal on Sunday?</h2>
<p>The apps are built for a signal that comes and goes. Here is exactly what keeps working and what pauses, so nobody panics at the media table.</p>
<table class="tbl"><tr><th>Keeps working without internet</th><th>Pauses until the signal returns</th></tr>
<tr><td>Awitan Presenter opens and shows the lineup, songs, Bible verses, announcements, countdown and media already on the laptop</td><td>Changes the worship team makes in Awitan reaching the TV (they arrive by themselves when the signal is back)</td></tr>
<tr><td>Pangaral slides already sent to the lineup, or opened in Pangaral on that laptop</td><td>Members’ phones following the TV, and the lineup link in the group chat updating</td></tr>
<tr><td>Awitan on each phone, with the songs and lineups it already opened; chord charts, transpose, Start worship</td><td>Follow the leader and Lead group between phones</td></tr>
<tr><td>Fixes typed in the Presenter or in Awitan (they are saved on the device and sent later)</td><td>Adding a team on a new device, and the Awitan Library</td></tr>
</table>
<p>The rule for the media volunteer: <b>when the signal drops, run the service from the laptop like before.</b> The Presenter shows a plain line under the top bar when it cannot reach the team server, and says how many fixes are waiting to be sent. Nothing is lost. To be sure the laptop is ready, run the <a href="/sunday-test/">Sunday test</a> before the service; it checks the offline copies, the server, the TV window, the sound and the phone link in about 30 seconds.</p>
<p>📶 Worried about prepaid data? Once loaded, reading and showing songs and slides use no data. See <a href="/guides/en/mobile-data/">How much mobile data the apps use</a>.</p>
<h2 id="version">Versions</h2>
<p>The three apps are released together as one suite. This is <b>version {VERSION}</b> (December 2026). Bug fixes and small improvements come as 1.1, 1.2 and so on; big changes as 2.0. See <a href="/guides/en/whats-new/">What’s new</a> for what changed in each version. The apps update by themselves: just reload the page.</p>
'''
INTRO_FIL=f'''
<p>Ang <b>Worship Service Suite</b> ay tatlong libreng app mula sa Dunong Agapay na nagtutulungan para sa worship service: inihahanda ng song leader ang songs, inihahanda ng pastor ang sermon, at ipinapakita ng media volunteer ang lahat sa TV ng church, habang sumasabay ang members sa phones nila.</p>
{APPS_FIL}
<h2 id="bakit">Bakit iba ito</h2>
<p>Hindi ito kopya ng PowerPoint o ng malalaking presentation programs. Ginawa ito para sa totoong takbo ng service sa maliliit na church at cell groups: isang laptop, ilang phones, volunteers na nagpapalit linggo-linggo, at signal na nawawala-wala.</p>
<div class="feat">
<div><span class="i">📖</span><b>Ang sermon mismo ang gumagawa ng slides</b><p>I-upload ang Word o PDF na sermon ng pastor. Magiging slide ang bawat Bible reference, English man o Tagalog (Juan 3:16, Mga Gawa 2:38), at ang bawat naka-bold na main point, ayon sa pagkakasunod ng pangangaral, sa loob ng mga isang minuto. Wala nang pagta-type ulit ng verses.</p></div>
<div><span class="i">📱</span><b>Phone ng leader ang nagpapatakbo ng lineup</b><p>Binago ng song leader ang isang salita o ang order ng songs sa phone, at magbabago sa loob ng ilang segundo ang TV, ang stage screen ng singers at ang phone ng bawat member, kahit nasa gitna ng kanta.</p></div>
<div><span class="i">🎥</span><b>Lyrics pati sa livestream</b><p>Napupunta rin ang parehong words sa ibaba ng camera sa OBS, vMix o Streamlabs, kasabay ng TV. Walang pangalawang operator, walang pangalawang program.</p></div>
<div><span class="i">🔗</span><b>Isang link, walang account, walang install</b><p>Tumatakbo sa browser ng lumang laptop ng church o kahit anong phone. Walang sign-up, walang password, walang seats na bibilhin. Gumagana offline kapag nabuksan na.</p></div>
<div><span class="i">👥</span><b>Sumasabay ang members sa phones nila</b><p>QR code sa TV o link sa group chat. Walang app na ii-install. Bagay sa house churches at cell groups na walang TV.</p></div>
<div><span class="i">🇵🇭</span><b>Gawa para sa simbahang Pilipino</b><p>Tagalog at English, may Ang Biblia 1905, text na malinis i-paste sa Messenger, at gumagana kahit mahina o prepaid ang data.</p></div>
</div>
<p class="tip"><b>Para kanino ito:</b> churches, cell groups at Bible classes na PowerPoint, typed slides, printed song sheets o wala pang gamit ngayon. Kung may buong video production team ang church ninyo na may multi-camera timelines, ituloy ang kasalukuyang software para doon, at subukan ang suite sa small groups at sa sermon slides. <b>Pinakamadaling paraan ng pagsubok:</b> gamitin ito sa susunod na Linggo katabi ng kasalukuyang setup. Walang ii-install, kaya mabubuksan ng backup laptop ang parehong link.</p>
<p class="tip">🧪 <b>Pilot release ang version {VERSION}.</b> Ginagamit na ito sa totoong services, pero bago pa ito, kaya patakbuhin muna ito katabi ng kasalukuyang setup ninyo sa unang mga Linggo at sabihin sa amin kung ano ang sumira o nakalito: <a href="{FB}" target="_blank" rel="noopener">mag-message sa Facebook</a> o mag-email sa {MA}. Napupunta sa susunod na version ang bawat report. Bago ang bawat service, buksan ang <a href="/sunday-test/">Sunday test</a> sa laptop ng church.</p>
<h2 id="mag-isa">Gumagana ang bawat app kahit mag-isa</h2>
<p>Hindi kailangang gamitin ang tatlo. Buo na ang bawat app kahit mag-isa:</p>
<ul>
<li><b>Awitan lang</b> ay sapat na para sa cell group na phones lang ang gamit: chord charts para sa musicians, at lineup link sa group chat para mabasa ng lahat ang lyrics sa phone nila.</li>
<li><b>Awitan Presenter lang</b> ay naglalabas sa TV ng Bible verses, announcements, countdown, pictures, videos at PDF slides. Sa laptop na may songs na sa Awitan, maipapakita rin nito ang songs na iyon.</li>
<li><b>Pangaral lang</b> ay gumagawa ng sermon verse slides, naglalabas nito sa TV gamit ang sarili nitong TV screen, at nagda-download bilang PowerPoint o PDF.</li>
</ul>
<h2 id="sama-sama">…pero mas malakas kapag magkakasama</h2>
<p>Kapag pinagsama ng iisang team, iisang lineup ang gamit ng tatlong app:</p>
<p class="tip">📲➡️📺 <b>Walang kailangang ipadala sa Presenter.</b> <b>Iisang team library</b> ang binubuksan ng Awitan at ng Awitan Presenter: parehong songs, parehong lineups. Ang lineup na ginawa o binago sa Awitan ay kusang lalabas sa Awitan Presenter sa loob ng ilang segundo. Walang export, walang file, walang “Send to TV” button; isang beses lang kailangan ng Presenter ang team link.</p>
<ul>
<li>Binago ng song leader ang isang salita o ang order ng songs sa Awitan, at magbabago ang TV sa loob ng ilang segundo, kahit nasa gitna ng kanta.</li>
<li>Ipinapadala ng pastor ang sermon slides mula sa Pangaral papunta sa parehong lineup, sa pagitan ng songs, kaya iisang screen lang ang hawak ng media volunteer sa buong service. Wala pang lineup? Puwedeng i-save muna ng pastor sa sermon slides ng team at idagdag sa lineup pagkatapos.</li>
<li>Sumusunod sa TV ang phones ng members, songs man o sermon slides, at laging pinakabago ang lineup link sa group chat.</li>
<li>Walang nagpapadala ng files pabalik-balik, at walang kailangang mag-type ulit ng lyrics o verses.</li>
</ul>
<h2 id="una">Simulan sa Awitan: dito ginagawa ang team link</h2>
<p>Ang <b>team link</b> ang nagdudugtong sa tatlong app, at ginagawa ito sa Awitan. Kaya Awitan ang unang bubuksan. Walang sign-up at walang password: ang team link mismo ang susi sa team ng church ninyo.</p>
<ol class="steps">
<li><b>Buksan ang Awitan at simulan ang team.</b> Buksan ang <a href="/songs/">Awitan</a>. Sa setup guide, i-tap ang {U("Simulan ang team library namin")} at i-type ang pangalan ng church. Gagawin nito ang team ninyo at ang <b>editor link</b>.</li>
<li><b>Ingatan ang editor link.</b> I-tap ang {U("Save the editor link (card)")} at i-print ito o itago sa files ng church. Walang account ang Awitan, kaya ang card na ito ang paraan para makapasok ulit sa team sa bagong device.</li>
<li><b>Idagdag ang songs.</b> I-type, o mag-import mula sa PDF songbooks, Word files, Google Docs o screenshots sa {U("Mula sa file")}. Nasa {U("Libreng songs")} ang libreng public domain hymns.</li>
<li><b>Pasalihin ang worship team.</b> Sa tab na {U("Team")}, buksan ang {U("Team links")} at ipadala ang <b>worship team link</b> sa singers at musicians, at ang <b>small group link</b> sa song leader ng bawat cell group.</li>
<li><b>Gawin ang lineup sa Linggo.</b> Sa {U("Lineups")}, i-tap ang {U("Bagong lineup")}, ilagay ang petsa at idagdag ang songs kasama ang keys.</li>
<li><b>Ikabit ang laptop ng church.</b> Sa Team tab, kopyahin ang link sa ilalim ng <i>Lyrics sa TV ng church</i> at buksan ito sa laptop na nakakabit sa TV. Bubukas ang Awitan Presenter dala ang songs at lineups ng team.</li>
<li><b>Ikabit ang pastor.</b> Sa <a href="/sermon-slides/">Pangaral</a>, i-upload ang sermon at i-tap ang {U("Ipadala sa Awitan Presenter")}. Sa unang beses sa device na iyon, i-paste doon ang worship team link. Tapos piliin ang lineup sa Linggo.</li>
<li><b>Ipadala ang lineup sa church.</b> Sa Awitan, i-tap ang {U("Ipadala sa grupo")}, o sa Presenter i-click ang 📱 <b>Phones</b> para ilabas ang QR code sa TV. Mabubuksan ito ng members nang walang app at walang sign-up.</li>
</ol>
<p class="tip">May team na kayo? Huwag nang gumawa ng pangalawa sa ibang device. Buksan na lang doon ang parehong team link, para iisang library lang ang gamit ng lahat.</p>
<h2 id="tungkulin">Sino ang gagawa ng ano sa Linggo</h2>
<table class="tbl"><tr><th>Sino</th><th>App</th><th>Gagawin</th></tr>
<tr><td>Song leader</td><td>Awitan</td><td>Inihahanda ang lineup at keys, inaayos ang lyrics, puwedeng mag-lead sa phones gamit ang 📡 Lead group</td></tr>
<tr><td>Pastor</td><td>Pangaral</td><td>Ginagawa ang sermon slides at ipinapadala sa lineup; ipinapadala ulit kapag may inayos</td></tr>
<tr><td>Media volunteer</td><td>Awitan Presenter</td><td>Inilalabas ang lineup sa TV, pati Bible verses, announcements at media; kini-click ang 📱 Phones para sumunod sa TV ang phones</td></tr>
<tr><td>Musicians</td><td>Awitan</td><td>Binabasa ang chord charts sa key ng lineup; tina-tap ang Follow the leader</td></tr>
<tr><td>Members</td><td>Lineup link</td><td>Binabasa ang lyrics at sermon verses sa phones nila</td></tr>
</table>
<p>Para sa buong listahan ng kaya ng bawat app, tingnan ang <a href="/guides/which-app/">Aling app ang gagamitin?</a> Tingnan ang suite sa totoong buhay sa <a href="/guides/worship-workflows/">4 na workflow</a>, mula sa cell group na phones lang hanggang sa buong church.</p>
<h2 id="walang-signal">Walang signal sa Linggo?</h2>
<p>Ginawa ang apps para sa signal na nawawala-wala. Narito kung ano mismo ang gumagana pa rin at ano ang naghihintay, para walang mataranta sa media table.</p>
<table class="tbl"><tr><th>Gumagana pa rin kahit walang internet</th><th>Naghihintay hanggang bumalik ang signal</th></tr>
<tr><td>Bumubukas ang Awitan Presenter at ipinapakita ang lineup, songs, Bible verses, announcements, countdown at media na nasa laptop na</td><td>Ang changes ng worship team sa Awitan papunta sa TV (kusang darating pagbalik ng signal)</td></tr>
<tr><td>Ang Pangaral slides na naipadala na sa lineup, o nabuksan na sa Pangaral sa laptop na iyon</td><td>Ang pagsunod ng phones ng members sa TV, at ang pag-update ng lineup link sa group chat</td></tr>
<tr><td>Ang Awitan sa bawat phone, kasama ang songs at lineups na nabuksan na nito; chord charts, transpose, Start worship</td><td>Follow the leader at Lead group sa pagitan ng phones</td></tr>
<tr><td>Ang fixes na tina-type sa Presenter o sa Awitan (naka-save sa device at ipapadala mamaya)</td><td>Pagdagdag ng team sa bagong device, at ang Awitan Library</td></tr>
</table>
<p>Ang patakaran para sa media volunteer: <b>kapag nawala ang signal, patakbuhin ang service mula sa laptop gaya ng dati.</b> Nagpapakita ang Presenter ng simpleng linya sa ilalim ng top bar kapag hindi nito maabot ang team server, at sinasabi kung ilang fix ang naghihintay na maipadala. Walang mawawala. Para masiguro na handa ang laptop, patakbuhin ang <a href="/sunday-test/">Sunday test</a> bago ang service; tinitingnan nito ang offline copies, ang server, ang TV window, ang tunog at ang phone link sa loob ng mga 30 segundo.</p>
<p>📶 Nag-aalala sa prepaid data? Kapag nabuksan na, walang data ang pagbasa at pagpapakita ng songs at slides. Tingnan ang <a href="/guides/mobile-data/">Gaano kalaking data ang nagagamit ng apps</a>.</p>
<h2 id="version">Versions</h2>
<p>Sabay na inilalabas ang tatlong app bilang iisang suite. Ito ang <b>version {VERSION}</b> (December 2026). Ang bug fixes at maliliit na improvements ay 1.1, 1.2 at iba pa; ang malalaking pagbabago ay 2.0. Tingnan ang <a href="/guides/whats-new/">Ano ang bago</a> para sa nagbago sa bawat version. Kusang nag-a-update ang apps: i-reload lang ang page.</p>
'''
INTRO_FAQ_EN=[
 ('Which app should we open first?','Awitan. It makes the team link that joins the three apps. Awitan Presenter and Pangaral use that same team, so set up the team in Awitan before connecting the others.'),
 ('Do we have to use all three apps?','No. Each app works on its own. A cell group with only phones needs only Awitan. A church that only wants verse slides can use Pangaral by itself. Use all three when you want one lineup for the whole service.'),
 ('Do the apps cost anything or need an account?','No. They are free, with no sign-up, no email and no password. Please keep the “Made by Dunong” credit and do not sell them.'),
 ('Can we install the apps on our phones and the church laptop?','Yes, straight from the browser, with no app store. Open the app in Chrome or Safari (not inside Messenger) and choose Install or Add to Home Screen. See <a href="/guides/en/install-apps/">How to install the apps</a>.'),
 ('What if we don’t have internet at church?','Each app keeps working offline on a device where it was opened once with internet. Changes made offline sync when the internet comes back. Live updates between devices and phones following the TV need internet.'),
 ('How much mobile data do the apps use?','Little, and mostly once. The first open of each app downloads about 1 to 2 MB; after that the songs, lineups, slides and Bibles stay on the device and showing them uses no data. A member following the TV uses about 0.5 MB in a whole service. See <a href="/guides/en/mobile-data/">How much mobile data the apps use</a>.'),
]
INTRO_FAQ_EN+=[
 ('The church laptop died, was replaced, or someone cleared the browser data. Is our library gone?','Not if your songs are in a team. Open Awitan on the new laptop, choose Add a team library and paste the editor link from the card you printed (or ask the editor to share the worship team link). Everything comes back from the team server. Only a library that was never made into a team (“My songs (this device)”) lives on that one device, so for that one, use Awitan › Team › Backup to a file now and then.'),
 ('We lost the editor link card. Can we get back in?','If a leader’s phone still opens the team as editor, open Awitan › Team › Team links there and save the editor card again. If no device has it anymore, the team cannot be recovered (there are no accounts to reset), so start a new team and bring the songs over from any phone’s backup file or Excel export. This is why the card goes in the church files.'),
 ('Something looks stuck or old on the laptop. What is the quickest fix?','At the bottom of each app, click 🔄 Reload the app. It fetches fresh files and keeps your songs, lineups and settings. If the Presenter still misbehaves, restart the browser, then run the <a href="/sunday-test/">Sunday test</a>.'),
]
INTRO_FAQ_FIL=[
 ('Aling app ang unang bubuksan?','Ang Awitan. Ito ang gumagawa ng team link na nagdudugtong sa tatlong app. Iisang team ang gamit ng Awitan Presenter at Pangaral, kaya i-setup muna ang team sa Awitan bago ikabit ang dalawa.'),
 ('Kailangan bang gamitin ang tatlong app?','Hindi. Gumagana ang bawat app kahit mag-isa. Awitan lang ang kailangan ng cell group na phones lang ang gamit. Puwedeng Pangaral lang ang gamitin ng church na verse slides lang ang kailangan. Gamitin ang tatlo kapag gusto ninyo ng iisang lineup para sa buong service.'),
 ('May bayad ba o kailangan ng account?','Wala. Libre sila, walang sign-up, walang email at walang password. Huwag lang alisin ang “Made by Dunong” at huwag silang ibenta.'),
 ('Puwede bang i-install ang apps sa phones at sa laptop ng church?','Oo, diretso sa browser, walang app store. Buksan ang app sa Chrome o Safari (hindi sa loob ng Messenger) at piliin ang Install o Add to Home Screen. Tingnan ang <a href="/guides/install-apps/">Paano i-install ang apps</a>.'),
 ('Paano kung walang internet sa church?','Gumagana offline ang bawat app sa device na nabuksan na ito nang may internet. Magsi-sync ang changes na ginawa offline pagbalik ng internet. Kailangan ng internet ang live updates sa pagitan ng devices at ang pagsunod ng phones sa TV.'),
 ('Gaano kalaking data ang nagagamit ng apps?','Kaunti, at halos isang beses lang. Mga 1 hanggang 2 MB ang unang bukas ng bawat app; pagkatapos noon nasa device na ang songs, lineups, slides at Bibles at walang data ang pagpapakita nito. Mga 0.5 MB ang nagagamit ng member na sumusunod sa TV sa buong service. Tingnan ang <a href="/guides/mobile-data/">Gaano kalaking data ang nagagamit ng apps</a>.'),
]
INTRO_FAQ_FIL+=[
 ('Nasira o napalitan ang laptop ng church, o may bumura ng browser data. Nawala ba ang library namin?','Hindi, kung nasa team ang songs ninyo. Buksan ang Awitan sa bagong laptop, piliin ang Magdagdag ng team library at i-paste ang editor link mula sa card na in-print ninyo (o hingin sa editor ang worship team link). Babalik ang lahat mula sa team server. Ang library lang na hindi ginawang team (“My songs (this device)”) ang nasa isang device lang, kaya para doon, gamitin paminsan-minsan ang Awitan › Team › Backup to a file.'),
 ('Nawala ang editor link card namin. Makakapasok pa ba kami?','Kung may phone pa ng leader na bumubukas sa team bilang editor, buksan doon ang Awitan › Team › Team links at i-save ulit ang editor card. Kung wala nang device na may hawak nito, hindi na maibabalik ang team (walang account na puwedeng i-reset), kaya gumawa ng bagong team at ilipat ang songs mula sa backup file o Excel export ng kahit anong phone. Kaya nga sa files ng church itinatago ang card.'),
 ('Parang stuck o luma ang itsura sa laptop. Ano ang pinakamabilis na ayos?','Sa ibaba ng bawat app, i-click ang 🔄 I-reload ang app. Kukuha ito ng bagong files at mananatili ang songs, lineups at settings ninyo. Kung sumasablay pa rin ang Presenter, i-restart ang browser, at patakbuhin ang <a href="/sunday-test/">Sunday test</a>.'),
]
page('worship-service-suite',
 'Worship Service Suite: Paano Gamitin Nang Sabay ang Awitan, Awitan Presenter at Pangaral · Gabay',
 'Tatlong libreng app para sa worship service: sermon na kusang nagiging slides, lineup na pinapatakbo mula sa phone ng leader, lyrics sa TV, sa livestream (OBS) at sa phones. Walang kailangang i-install, walang account. Simulan dito.',
 'Worship Service Suite: simulan dito',
 'Mula sa sermon ng pastor at phone ng worship leader, diretso sa TV, sa livestream at sa phone ng bawat member. Walang kailangang i-install, walang account, libre. Unahin ang Awitan.',
 'Gabay · Worship Service Suite · Version '+VERSION,
 [('bakit','Bakit iba ito'),('mag-isa','Kahit mag-isa'),('sama-sama','Kapag magkakasama'),('una','Simulan sa Awitan'),('tungkulin','Sino ang gagawa ng ano'),('walang-signal','Walang signal?'),('version','Versions'),('faq','FAQ')],
 INTRO_FIL,INTRO_FAQ_FIL,lang='fil',ser=cta(False))
page('worship-service-suite',
 'Worship Service Suite: How Awitan, Awitan Presenter and Pangaral Work Together · Guide',
 'Three free apps for the worship service: the sermon turns itself into slides, the leader’s phone runs the lineup, and lyrics show on the TV, the livestream (OBS) and phones. Nothing you have to install, no accounts. Start here.',
 'Worship Service Suite: start here',
 'From the pastor’s sermon and the worship leader’s phone, straight to the TV, the livestream and every member’s phone. Nothing you have to install, no accounts, free. Start with Awitan.',
 'Guide · Worship Service Suite · Version '+VERSION,
 [('why','What makes it different'),('alone','On its own'),('together','Together'),('first','Start with Awitan'),('roles','Who does what'),('nosignal','No signal?'),('version','Versions'),('faq','FAQ')],
 INTRO_EN,INTRO_FAQ_EN,lang='en',ser=cta(True))

# ======================= 2. What's new =======================
NEW_EN=f'''
<p>The Worship Service Suite is <b>Awitan</b>, <b>Awitan Presenter</b> and <b>Pangaral</b>. The three apps get one version number together, because a change in one often touches the others. To see which version you have, look at the bottom of each app’s page or its help.</p>
<h2 id="v1-1-1">Version 1.1.1 · December 7, 2026</h2>
<p>A small release about one thing: being ready for a Sunday when the internet, the laptop or the server misbehaves.</p>
<ul>
<li>✅ <b><a href="/sunday-test/">Sunday test</a>:</b> a 30-second check on the church laptop before the service. It confirms that the apps open without internet, that the team server and your team link answer, that the TV window opens on the TV, that sound plays, and that a phone can open the link. Linked from the Presenter’s help (?) and from <a href="/guides/en/worship-service-suite/">Start here</a>.</li>
<li>📴 <b>A plain offline line in Awitan Presenter.</b> When the team server cannot be reached, a line under the top bar says that the TV still works from the saved copy, that changes from Awitan will come in when the signal returns, and how many fixes are waiting to be sent. The red dot alone was too easy to miss or to misread.</li>
<li>🔄 <b>Reload the app</b> at the bottom of Awitan, Awitan Presenter and Pangaral (and in the Presenter’s help): fetches fresh files when an old version seems stuck. Songs, lineups and settings stay.</li>
<li>📘 <b>Guides:</b> <a href="/guides/en/worship-service-suite/#nosignal">No signal on Sunday?</a> (what keeps working, what pauses), a pilot note with the report channel, and answers for a dead laptop, cleared browser data or a lost editor card. New: <a href="/guides/en/outage-notice/">When sync is down: what to tell the church</a>, with a message ready to paste.</li>
<li>📶 <b>Less mobile data</b> (December 8): Awitan and the Presenter no longer download the last big batch of songs again while they sit open; phones following the TV no longer download the whole lineup at every slide; Pangaral downloads each Bible once instead of twice. New guide: <a href="/guides/en/mobile-data/">How much mobile data the apps use</a>.</li>
<li>📱 <b>The screen stays on</b> (December 9): Start worship in Awitan and the lineup link on members’ phones keep the phone screen from dimming or locking mid-song.</li>
<li>🖼 <b>Logo screen fix</b> (December 9): the Logo button now shows the church logo and name even when nothing else is on the TV yet, before the service.</li>
<li>🧹 Fixes: the Presenter’s help said version 1.0; Pangaral showed ** marks in a title pasted from plain-text notes.</li>
</ul>
<h2 id="v1-1">Version 1.1 · December 7, 2026</h2>
<p>Everything added since version 1.0, from reports, questions and testing on the first day.</p>
<h3>Whole suite</h3>
<ul>
<li>🎥 <b>Lyrics on the livestream.</b> Awitan Presenter puts the words over the camera in OBS, vMix or Streamlabs, in step with the church TV. See <a href="/guides/en/obs-lyrics-overlay/">Lyrics over the camera in OBS</a>.</li>
<li>🌐 <b>The whole Dunong Agapay site in Tagalog,</b> with one English / Tagalog toggle that every page and app remembers.</li>
<li>📲 <b>Install icons fixed:</b> each app shows its own icon when the phone offers to install it. Links shared on Messenger and Facebook show an Awitan or Presenter picture instead of the Certificate Maker’s.</li>
<li>⚡ <b>Faster sync.</b> A change saved in one app reaches the TV and the other phones in 1 to 2 seconds (other phones used to take up to a minute). Phones that opened the lineup link early start following the moment the operator begins.</li>
<li>📘 <b>New guides:</b> <a href="/guides/en/which-app/">Which app does what?</a>, <a href="/guides/en/install-apps/">How to install the apps</a> (including links from Messenger), <a href="/guides/en/obs-lyrics-overlay/">Lyrics over the camera in OBS</a>, and “What makes it different” in <a href="/guides/en/worship-service-suite/#why">Start here</a>.</li>
<li>💬 <b>Report a problem or share an idea</b> from every app, on Facebook or by email.</li>
</ul>
<h3>Awitan</h3>
<ul>
<li><b>Team links show which is which:</b> they end in /editor, /worship-team or the group’s name. Share adds a short message saying who the link is for, and joining says which link was used.</li>
<li><b>A worship team link and a small group link on one phone</b> become two libraries instead of replacing each other. <b>+ Add another team…</b> in the library menu starts a separate team, for example for another church.</li>
<li><b>Start worship asks Singers or Musicians.</b> Musicians get every tool and their own key on their phone; the tools fold away so they don’t cover the title. Words never break in the middle, and chords move with their word.</li>
<li><b>More lyrics fonts</b> (Nunito, Source Sans, Montserrat, Merriweather, Oswald) with a preview in Settings.</li>
<li><b>Share songs with another church as Excel</b> too (songs only, no lineups).</li>
<li><b>The editor can empty the library</b> (songs go to Recently deleted and can be restored) <b>or delete the whole team</b> (asks twice and needs DELETE typed).</li>
<li>A <b>reminder when Awitan is opened inside Messenger or Facebook,</b> with Copy link, so the team is saved in the phone’s browser.</li>
<li>Menus never run off a phone screen, and switching tabs starts at the top.</li>
</ul>
<h3>Awitan Presenter</h3>
<ul>
<li><b>🎥 Livestream</b> with its own look: font, size, color, one or two lines, top or bottom, band style, with a live preview.</li>
<li><b>Stop (X)</b> takes everything off the TV, stops a video and stops phones from following.</li>
<li><b>Edit slides</b> is a simple text box: each line is one line on the TV, Enter splits a line, Backspace joins it to the one above, and an empty line starts a new slide. The TV changes as you type.</li>
<li><b>Fix a typo from the Presenter:</b> type over the wrong word in Edit slides. With the editor or worship team link, the fix is saved to the song for the whole team (Awitan, TV, phones, livestream), with the chords kept on their words.</li>
<li><b>Bigger really means bigger:</b> A+ (or the + key) keeps making a slide bigger, wrapping long lines onto more lines, until the words fill the screen; then it says so.</li>
<li><b>Slide boxes shaped like the TV,</b> so lines break the same way as on the screen.</li>
<li><b>Opens faster,</b> starting from the songs Awitan already keeps on that computer, and the top bar fits any window size.</li>
</ul>
<h3>Pangaral</h3>
<ul>
<li><b>Join a team by pasting the team link</b> right in “Send to Awitan Presenter”. This is needed for Pangaral installed on an iPhone, which keeps its own storage.</li>
<li>A link to install help next to the Install button.</li>
</ul>
<h3>Team links</h3>
<ul>
<li><b>The Presenter link in Awitan › Team is now safe to hand to media volunteers:</b> it carries the worship team link, even when copied from the editor’s phone.</li>
</ul>
<h2 id="v1-0">Version 1.0 · December 6, 2026</h2>
<p>The first release of the suite.</p>
<h3>🎵 Awitan: lyrics and chords</h3>
<ul>
<li>Chord charts with the chords above the words; transpose, capo, chords as numbers (1 4 5) and chord diagrams for guitar, ukulele and piano.</li>
<li>Import songs from PDF songbooks (even two-column, numbered songbooks), Word, Google Docs, ChordPro files, screenshots and photos.</li>
<li>Lineups with their own keys and song order. Send a lineup to the group chat with one link; phones need no app and no sign-up.</li>
<li>Team links with no account: editor, worship team and small group links, locked songs for cell groups, and an editor link card to keep safe.</li>
<li>📡 Lead group and Follow the leader: phones move with the song leader.</li>
<li>Sermon slides from Pangaral sit in the lineup and can be read on phones, between the songs. Copy as text for Messenger includes the verses.</li>
<li>Simple and Full modes, a first-time setup guide, offline use, backup to a file or Excel / Google Sheets, and the free Awitan Library of public domain hymns.</li>
</ul>
<h3>📺 Awitan Presenter: lyrics on the church TV</h3>
<ul>
<li>Shows the lineup from Awitan on the TV, and takes in changes from the worship team within seconds, even on the slide that is on the TV.</li>
<li>Bible verses (BSB, KJV, MSB, WEB, Ang Biblia 1905, Ang Salita ng Diyos), announcements, countdown, scrolling notice, logo screen and black screen.</li>
<li>Media tab: PDF slides from PowerPoint, Google Slides or Canva, photos and videos with sound, kept on the laptop and working offline.</li>
<li>Stage screen for singers and band, with chords in the lineup’s key, the next part and messages from the media table.</li>
<li>📱 Phones: the lineup link and a QR code, which can be shown on the TV. Phones follow the TV, songs and sermon slides alike.</li>
<li>Look: fonts, colors, backgrounds (pictures and videos), transitions, and a Bottom position for livestreams. Sermon slides can keep the look they were made with, or match the songs.</li>
<li>Reorder, remove and add lineup items right from the Presenter; works with keyboard shortcuts and clickers.</li>
</ul>
<h3>📖 Pangaral: sermon verse slides</h3>
<ul>
<li>Upload a sermon (Word, PDF, OpenDocument or text) and every Bible verse becomes a slide, in order. Bold main points get their own slides.</li>
<li>BSB, KJV, MSB, WEB, Ang Biblia 1905 and Ang Salita ng Diyos built in, or two versions on one slide. NKJV and other versions by typing the verses in italics in the sermon.</li>
<li>Teacher mode: big bold headers stay on top while the points and verses change below.</li>
<li>Present on the TV, or download PowerPoint or PDF. Works offline.</li>
<li>Send to Awitan Presenter: the slides join the worship team’s lineup and update when sent again. If the lineup already has slides made on another device, Pangaral asks whether to replace them.</li>
</ul>
<h3>🔗 Working together</h3>
<ul>
<li>One team link from Awitan joins all three apps.</li>
<li>Each app has its own icon on the browser tab and the phone’s home screen.</li>
</ul>
<h2 id="numbers">How the versions are numbered</h2>
<p><b>1.0</b> is this first release. Bug fixes and small improvements will be <b>1.1, 1.2</b> and so on. Big changes, like a new way the apps work together, will be <b>2.0</b>. The apps update by themselves: reload the page to get the newest version. If something looks wrong, please mention the version number when you report it.</p>
<h2 id="report">Report a problem or share an idea</h2>
<p><a href="{FB}" target="_blank" rel="noopener">Message us on Facebook</a> or email {MA}. Tell us the version number, which app you were using (Awitan, Awitan Presenter or Pangaral), your phone or computer and browser, and what happened. A screenshot helps a lot. Fixes come in the next version.</p>
'''
NEW_FIL=f'''
<p>Ang Worship Service Suite ay ang <b>Awitan</b>, <b>Awitan Presenter</b> at <b>Pangaral</b>. Iisa ang version number ng tatlong app, dahil madalas na naaapektuhan ng pagbabago sa isa ang iba pa. Para malaman ang version ninyo, tingnan ang ibaba ng page ng bawat app o ang help nito.</p>
<h2 id="v1-1-1">Version 1.1.1 · December 7, 2026</h2>
<p>Maliit na release tungkol sa iisang bagay: pagiging handa sa Linggo kapag nagloko ang internet, ang laptop o ang server.</p>
<ul>
<li>✅ <b><a href="/sunday-test/">Sunday test</a>:</b> 30-segundong check sa laptop ng church bago ang service. Tinitiyak nito na bumubukas ang apps kahit walang internet, na sumasagot ang team server at ang team link ninyo, na bumubukas sa TV ang TV window, na may tunog, at na mabubuksan ng phone ang link. Naka-link sa help (?) ng Presenter at sa <a href="/guides/worship-service-suite/">Simulan dito</a>.</li>
<li>📴 <b>Simpleng offline na linya sa Awitan Presenter.</b> Kapag hindi maabot ang team server, may linya sa ilalim ng top bar na nagsasabing gumagana pa rin ang TV mula sa naka-save na kopya, na papasok ang changes mula sa Awitan pagbalik ng signal, at kung ilang fix ang naghihintay na maipadala. Madaling makaligtaan o maintindihang mali ang pulang tuldok lang.</li>
<li>🔄 <b>I-reload ang app</b> sa ibaba ng Awitan, Awitan Presenter at Pangaral (at sa help ng Presenter): kumukuha ng bagong files kapag parang stuck ang lumang version. Nananatili ang songs, lineups at settings.</li>
<li>📘 <b>Gabay:</b> <a href="/guides/worship-service-suite/#walang-signal">Walang signal sa Linggo?</a> (ano ang gumagana pa rin, ano ang naghihintay), paalala na pilot ito kasama ang report channel, at sagot para sa sirang laptop, naburang browser data o nawalang editor card. Bago: <a href="/guides/outage-notice/">Kapag down ang sync: ano ang sasabihin sa church</a>, may mensaheng handa nang i-paste.</li>
<li>📶 <b>Mas tipid sa data</b> (December 8): hindi na dina-download ulit ng Awitan at ng Presenter ang huling malaking batch ng songs habang nakabukas lang; hindi na dina-download ng phones na sumusunod sa TV ang buong lineup sa bawat slide; isang beses na lang dina-download ng Pangaral ang bawat Bible sa halip na dalawa. Bagong gabay: <a href="/guides/mobile-data/">Gaano kalaking data ang nagagamit ng apps</a>.</li>
<li>📱 <b>Hindi na namamatay ang screen</b> (December 9): pinipigilan ng Simulan ang worship sa Awitan at ng lineup link sa phones ng members na dumilim o mag-lock ang screen sa gitna ng song.</li>
<li>🖼 <b>Ayos sa logo screen</b> (December 9): ipinapakita na ng Logo button ang logo at pangalan ng church kahit wala pang ibang nasa TV, bago ang service.</li>
<li>🧹 Mga ayos: version 1.0 ang nakasulat sa help ng Presenter; nagpapakita ang Pangaral ng ** sa title na pinaste mula sa plain-text notes.</li>
</ul>
<h2 id="v1-1">Version 1.1 · December 7, 2026</h2>
<p>Lahat ng idinagdag mula version 1.0, mula sa reports, tanong at testing sa unang araw.</p>
<h3>Buong suite</h3>
<ul>
<li>🎥 <b>Lyrics sa livestream.</b> Inilalagay ng Awitan Presenter ang words sa ibabaw ng camera sa OBS, vMix o Streamlabs, kasabay ng TV ng church. Tingnan ang <a href="/guides/obs-lyrics-overlay/">Lyrics sa ibabaw ng camera sa OBS</a>.</li>
<li>🌐 <b>Tagalog na ang buong Dunong Agapay site,</b> may iisang English / Tagalog toggle na natatandaan ng bawat page at app.</li>
<li>📲 <b>Naayos ang install icons:</b> sariling icon na ng bawat app ang lumalabas kapag nag-alok ang phone na i-install ito. Larawan ng Awitan o Presenter na ang lumalabas sa links na shini-share sa Messenger at Facebook, hindi na ang sa Certificate Maker.</li>
<li>⚡ <b>Mas mabilis na sync.</b> Dumarating sa TV at sa ibang phones sa loob ng 1 hanggang 2 segundo ang change na na-save sa isang app (dati, umaabot ng isang minuto sa ibang phones). Agad sumusunod ang phones na maagang nagbukas ng lineup link pagsimula ng operator.</li>
<li>📘 <b>Bagong gabay:</b> <a href="/guides/which-app/">Aling app ang gagamitin?</a>, <a href="/guides/install-apps/">Paano i-install ang apps</a> (kasama ang links mula sa Messenger), <a href="/guides/obs-lyrics-overlay/">Lyrics sa ibabaw ng camera sa OBS</a>, at “Bakit iba ito” sa <a href="/guides/worship-service-suite/#bakit">Simulan dito</a>.</li>
<li>💬 <b>Mag-report ng problema o magbahagi ng idea</b> mula sa bawat app, sa Facebook o email.</li>
</ul>
<h3>Awitan</h3>
<ul>
<li><b>Makikita kung aling team link ang alin:</b> nagtatapos ang mga ito sa /editor, /worship-team o pangalan ng grupo. May kasamang maikling mensahe ang Share kung para kanino ang link, at sinasabi kapag sumali kung aling link ang ginamit.</li>
<li><b>Worship team link at small group link sa iisang phone</b> ay nagiging dalawang library sa halip na magpalitan. Ang <b>+ Add another team…</b> sa library menu ay gumagawa ng hiwalay na team, halimbawa para sa ibang church.</li>
<li><b>Nagtatanong ang Start worship kung Singers o Musicians.</b> Nasa musicians ang lahat ng tools at sariling key sa phone nila; natitiklop ang tools para hindi matakpan ang title. Hindi na nahahati sa gitna ang salita, at sumusunod ang chords sa salita nila.</li>
<li><b>Dagdag na lyrics fonts</b> (Nunito, Source Sans, Montserrat, Merriweather, Oswald) na may preview sa Settings.</li>
<li><b>I-share ang songs sa ibang church bilang Excel</b> din (songs lang, walang lineups).</li>
<li><b>Kayang burahin ng editor ang laman ng library</b> (napupunta sa Recently deleted at puwedeng ibalik) <b>o ang buong team</b> (dalawang beses nagtatanong at kailangang i-type ang DELETE).</li>
<li>May <b>paalala kapag binuksan ang Awitan sa loob ng Messenger o Facebook,</b> may Copy link, para sa browser ng phone ma-save ang team.</li>
<li>Hindi na lumalampas sa screen ng phone ang menus, at sa itaas nagsisimula ang paglipat ng tab.</li>
</ul>
<h3>Awitan Presenter</h3>
<ul>
<li><b>🎥 Livestream</b> na may sariling itsura: font, laki, kulay, isa o dalawang line, itaas o ibaba, band, may live preview.</li>
<li><b>Stop (X)</b>: inaalis ang lahat sa TV, pinapahinto ang video at ang pagsunod ng phones.</li>
<li>Simpleng text box na ang <b>Ayusin ang slides</b>: isang line sa TV ang bawat line, hinahati ng Enter ang line, isinasama ito ng Backspace sa nasa itaas, at bagong slide ang walang lamang line. Nagbabago ang TV habang nagta-type.</li>
<li><b>Ayusin ang typo mula sa Presenter:</b> i-type sa ibabaw ng maling salita sa Ayusin ang slides. Gamit ang editor o worship team link, naka-save ang ayos sa song para sa buong team (Awitan, TV, phones, livestream), at nananatili ang chords sa salita nila.</li>
<li><b>Talagang lumalaki:</b> patuloy na pinalalaki ng A+ (o ng + key) ang slide, hinahati sa mas maraming line ang mahahabang line, hanggang mapuno ng words ang screen; saka nito sasabihin.</li>
<li><b>Slide boxes na hugis TV,</b> kaya pareho ang hati ng lines sa nasa screen.</li>
<li><b>Mas mabilis magbukas,</b> mula sa songs na nasa Awitan na ng computer na iyon, at kasya ang top bar sa kahit anong laki ng window.</li>
</ul>
<h3>Pangaral</h3>
<ul>
<li><b>Sumali sa team sa pag-paste ng team link</b> mismo sa “Ipadala sa Awitan Presenter”. Kailangan ito sa Pangaral na naka-install sa iPhone, na may sariling storage.</li>
<li>Link sa tulong sa pag-install katabi ng Install button.</li>
</ul>
<h3>Team links</h3>
<ul>
<li><b>Ligtas nang ibigay sa media volunteers ang Presenter link sa Awitan › Team:</b> worship team link ang dala nito, kahit kinopya sa phone ng editor.</li>
</ul>
<h2 id="v1-0">Version 1.0 · December 6, 2026</h2>
<p>Ang unang release ng suite.</p>
<h3>🎵 Awitan: lyrics at chords</h3>
<ul>
<li>Chord charts na nasa itaas ng salita ang chords; transpose, capo, chords bilang numbers (1 4 5) at chord diagrams para sa gitara, ukulele at piano.</li>
<li>Mag-import ng songs mula sa PDF songbooks (kahit dalawang column at may song numbers), Word, Google Docs, ChordPro files, screenshots at litrato.</li>
<li>Lineups na may sariling keys at order ng songs. Ipadala ang lineup sa group chat gamit ang isang link; walang app at walang sign-up sa phones.</li>
<li>Team links na walang account: editor, worship team at small group links, naka-lock na songs para sa cell groups, at editor link card na dapat ingatan.</li>
<li>📡 Lead group at Follow the leader: sumasabay ang phones sa song leader.</li>
<li>Nasa lineup ang sermon slides mula sa Pangaral at nababasa ito sa phones, sa pagitan ng songs. Kasama ang verses sa Kopyahin bilang text para sa Messenger.</li>
<li>Simple at Full modes, setup guide sa unang bukas, gumagana offline, backup sa file o Excel / Google Sheets, at ang libreng Awitan Library ng public domain hymns.</li>
</ul>
<h3>📺 Awitan Presenter: lyrics sa TV ng church</h3>
<ul>
<li>Inilalabas sa TV ang lineup mula sa Awitan, at natatanggap ang changes ng worship team sa loob ng ilang segundo, kahit sa slide na nasa TV.</li>
<li>Bible verses (BSB, KJV, MSB, WEB, Ang Biblia 1905, Ang Salita ng Diyos), announcements, countdown, scrolling notice, logo screen at black screen.</li>
<li>Media tab: PDF slides mula sa PowerPoint, Google Slides o Canva, photos at videos na may tunog, nakatago sa laptop at gumagana offline.</li>
<li>Stage screen para sa singers at band, may chords sa key ng lineup, ang susunod na bahagi at messages mula sa media table.</li>
<li>📱 Phones: ang lineup link at QR code, na puwedeng ilabas sa TV. Sumusunod sa TV ang phones, songs man o sermon slides.</li>
<li>Itsura: fonts, kulay, backgrounds (pictures at videos), transitions, at Bottom position para sa livestream. Puwedeng manatili ang itsura ng sermon slides gaya ng pagkagawa, o gawing kapareho ng songs.</li>
<li>Ilipat, alisin at magdagdag ng items sa lineup mula mismo sa Presenter; gumagana sa keyboard shortcuts at clickers.</li>
</ul>
<h3>📖 Pangaral: sermon verse slides</h3>
<ul>
<li>I-upload ang sermon (Word, PDF, OpenDocument o text) at magiging slide ang bawat Bible verse, ayon sa pagkakasunod. May sariling slide din ang naka-bold na main points.</li>
<li>May BSB, KJV, MSB, WEB, Ang Biblia 1905 at Ang Salita ng Diyos, o dalawang version sa isang slide. Ang NKJV at ibang versions ay sa pag-type ng verses nang naka-italic sa sermon.</li>
<li>Teacher mode: nananatili sa itaas ang malalaking bold na headers habang nagpapalit sa ibaba ang points at verses.</li>
<li>Ilabas sa TV, o i-download bilang PowerPoint o PDF. Gumagana offline.</li>
<li>Ipadala sa Awitan Presenter: papasok ang slides sa lineup ng worship team at mag-a-update kapag ipinadala ulit. Kung may slides na ang lineup na ginawa sa ibang device, tatanungin ng Pangaral kung papalitan ito.</li>
</ul>
<h3>🔗 Magkakasama</h3>
<ul>
<li>Iisang team link mula sa Awitan ang nagdudugtong sa tatlong app.</li>
<li>May sariling icon ang bawat app sa browser tab at sa home screen ng phone.</li>
</ul>
<h2 id="numbers">Paano binibilang ang versions</h2>
<p>Ang <b>1.0</b> ang unang release na ito. Ang bug fixes at maliliit na improvements ay magiging <b>1.1, 1.2</b> at iba pa. Ang malalaking pagbabago, gaya ng bagong paraan ng pagtutulungan ng apps, ay magiging <b>2.0</b>. Kusang nag-a-update ang apps: i-reload lang ang page para makuha ang pinakabagong version. Kapag may napansing mali, pakibanggit ang version number sa pag-report.</p>
<h2 id="report">Mag-report ng problema o magbigay ng mungkahi</h2>
<p><a href="{FB}" target="_blank" rel="noopener">Mag-message sa amin sa Facebook</a> o mag-email sa {MA}. Sabihin ang version number, aling app ang gamit mo (Awitan, Awitan Presenter o Pangaral), ang phone o computer at browser mo, at kung ano ang nangyari. Malaking tulong ang screenshot. Lalabas ang ayos sa susunod na version.</p>
'''
page('whats-new',
 'Ano ang Bago sa Worship Service Suite (Awitan, Awitan Presenter, Pangaral) · Version '+VERSION,
 'Ang mga pagbabago sa bawat version ng Awitan, Awitan Presenter at Pangaral. Version 1.1.1: Sunday test, offline na linya sa Presenter, I-reload ang app. Version 1.1: lyrics sa livestream (OBS), buong site sa Tagalog, team links na may pangalan, Singers o Musicians, Stop at Ayusin ang slides sa Presenter, at iba pa.',
 'Ano ang bago',
 'Ang nagbago sa bawat version ng Awitan, Awitan Presenter at Pangaral.',
 'Worship Service Suite · Version '+VERSION,
 [('v1-1-1','Version 1.1.1'),('v1-1','Version 1.1'),('v1-0','Version 1.0'),('numbers','Paano binibilang ang versions'),('report','Mag-report ng problema')],
 NEW_FIL,None,lang='fil',ser=cta(False))
page('whats-new',
 'What\'s New in the Worship Service Suite (Awitan, Awitan Presenter, Pangaral) · Version '+VERSION,
 'What changed in each version of Awitan, Awitan Presenter and Pangaral. Version 1.1.1: Sunday test, offline line in the Presenter, Reload the app. Version 1.1: lyrics on the livestream (OBS), the whole site in Tagalog, named team links, Singers or Musicians, Stop and Edit slides in the Presenter, and more.',
 'What’s new',
 'What changed in each version of Awitan, Awitan Presenter and Pangaral.',
 'Worship Service Suite · Version '+VERSION,
 [('v1-1-1','Version 1.1.1'),('v1-1','Version 1.1'),('v1-0','Version 1.0'),('numbers','How versions are numbered'),('report','Report a problem')],
 NEW_EN,None,lang='en',ser=cta(True))

# ======================= Outage notice: what to tell the church =======================
OUT_EN=f"""
<p>Some Sunday the team server may not answer: the church’s internet is down, the server is being updated, or something broke on our side. The apps are built for this: <b>the TV keeps working from the saved copy</b>, and changes made in Awitan wait on the phone and are sent later. What people need in that moment is one calm message, not a search for the cause. This page has that message ready.</p>
<h2 id="first">First, in 20 seconds</h2>
<ol class="steps">
<li><b>Look at the Presenter.</b> If it shows a line under the top bar saying it is offline or cannot reach the team server, the laptop is fine: keep running the service from it. Nothing is lost.</li>
<li><b>Check the church’s internet</b> on any phone (open any website). If the phone has no internet either, it is the church’s connection, not the apps. The service goes on; the lyrics and the sermon slides are already on the laptop.</li>
<li><b>If phones have internet but the Presenter still says it cannot reach the server</b>, open the <a href="/sunday-test/">Sunday test</a>. If the Team server line is ❌ there too, it is on our side. Send the message below to your team, and tell us.</li>
</ol>
<p class="tip">Members following on their phones will see the last lineup they opened. Tell the song leader to say the song titles aloud; the words are in the lineup link they already have.</p>
<h2 id="team">Message for the worship team and media volunteers</h2>
<p>For the team’s Messenger group. Copy, adjust the first line, send.</p>
<div class="ex"><span class="lb">Messenger · worship team</span>
<p>Team, the Awitan sync is down right now (date, time). The TV keeps working from the saved copy, so the service goes on as usual from the laptop. Any lyric or lineup change you make in Awitan is saved on your phone and will be sent by itself when the sync is back; no need to retype. If you need the TV changed right away, tell (media volunteer’s name) and they will fix it on the laptop. Members can keep using the lineup link they already opened.</p></div>
<div class="ex"><span class="lb">Messenger · worship team (Tagalog)</span>
<p>Team, down ngayon ang Awitan sync (petsa, oras). Gumagana pa rin ang TV mula sa naka-save na kopya, kaya tuloy ang service gaya ng dati mula sa laptop. Naka-save sa phone ninyo ang kahit anong pagbabago sa lyrics o lineup sa Awitan at kusang maipapadala pagbalik ng sync; hindi na kailangang i-type ulit. Kung kailangang baguhin agad ang TV, sabihin kay (pangalan ng media volunteer) at aayusin niya sa laptop. Puwedeng gamitin pa rin ng members ang lineup link na nabuksan na nila.</p></div>
<h2 id="church">Message for the whole church</h2>
<p>Only needed when members follow on their phones and the service is still some minutes away. For the church’s Facebook page or group chat.</p>
<div class="ex"><span class="lb">Facebook · church page or group</span>
<p>Good morning, church! A heads-up for today’s service: the live lyrics sync is down for the moment, so your phone may not follow the TV. The words are still on the TV, and the lineup link we sent still opens with today’s songs. We will say the song titles as we go. See you at (time)!</p></div>
<div class="ex"><span class="lb">Facebook · church page or group (Tagalog)</span>
<p>Magandang umaga, church! Paalala para sa service ngayon: pansamantalang down ang live lyrics sync, kaya baka hindi sumunod sa TV ang phone ninyo. Nasa TV pa rin ang lyrics, at bubukas pa rin ang lineup link na ipinadala namin na may songs ngayong araw. Sasabihin namin ang titles ng songs habang nagpapatuloy. Kita-kits sa (oras)!</p></div>
<h2 id="us">Tell us, in one message</h2>
<p>If the Sunday test says the team server is down while phones have internet, it is on our side and we want to know the minute it happens. <a href="{FB}" target="_blank" rel="noopener">Message the Dunong page on Facebook</a> or email {MA} with this; it is all we need:</p>
<div class="ex"><span class="lb">Email or Messenger · to Dunong</span>
<p>Subject: Team server down. Church: (name). Time: (date and time, Philippine time). Sunday test says: Team server ❌, phones have internet. Team link type: (editor / worship team). App version: {VERSION}.</p></div>
<p>We post updates about outages on the same Facebook page, so that is also the place to check whether it is already known.</p>
<h2 id="after">After the service</h2>
<ul>
<li>Open Awitan on the leader’s phone and the Presenter on the laptop with internet on. The line under the Presenter’s top bar disappears, and the fixes that were waiting are sent by themselves.</li>
<li>If a song or lineup was fixed on two devices during the outage, the later fix wins. Glance at next Sunday’s lineup once.</li>
<li>If the sync was down because of the church’s connection, nothing else to do. If it was on our side, you will see a note in <a href="/guides/en/whats-new/">What’s new</a> about what happened and what changed.</li>
</ul>
"""
OUT_FIL=f"""
<p>May Linggo na baka hindi sumagot ang team server: down ang internet ng church, ina-update ang server, o may nasira sa amin. Ginawa ang apps para dito: <b>gumagana pa rin ang TV mula sa naka-save na kopya</b>, at naghihintay sa phone ang changes na ginawa sa Awitan at ipapadala mamaya. Ang kailangan ng mga tao sa sandaling iyon ay isang kalmadong mensahe, hindi paghahanap ng dahilan. Nandito na ang mensaheng iyon.</p>
<h2 id="una">Una, sa loob ng 20 segundo</h2>
<ol class="steps">
<li><b>Tingnan ang Presenter.</b> Kung may linya sa ilalim ng top bar na nagsasabing offline ito o hindi maabot ang team server, ayos ang laptop: ituloy ang service mula rito. Walang mawawala.</li>
<li><b>Tingnan ang internet ng church</b> sa kahit anong phone (magbukas ng kahit anong website). Kung wala ring internet ang phone, ang koneksyon ng church ang problema, hindi ang apps. Tuloy ang service; nasa laptop na ang lyrics at ang sermon slides.</li>
<li><b>Kung may internet ang phones pero sinasabi pa rin ng Presenter na hindi maabot ang server</b>, buksan ang <a href="/sunday-test/">Sunday test</a>. Kung ❌ din doon ang Team server, sa amin ang problema. Ipadala sa team ang mensahe sa ibaba, at sabihin sa amin.</li>
</ol>
<p class="tip">Makikita ng members na sumusunod sa phone ang huling lineup na nabuksan nila. Sabihin sa song leader na banggitin ang titles ng songs; nasa lineup link na hawak na nila ang lyrics.</p>
<h2 id="team">Mensahe para sa worship team at media volunteers</h2>
<p>Para sa Messenger group ng team. Kopyahin, ayusin ang unang linya, ipadala.</p>
<div class="ex"><span class="lb">Messenger · worship team</span>
<p>Team, down ngayon ang Awitan sync (petsa, oras). Gumagana pa rin ang TV mula sa naka-save na kopya, kaya tuloy ang service gaya ng dati mula sa laptop. Naka-save sa phone ninyo ang kahit anong pagbabago sa lyrics o lineup sa Awitan at kusang maipapadala pagbalik ng sync; hindi na kailangang i-type ulit. Kung kailangang baguhin agad ang TV, sabihin kay (pangalan ng media volunteer) at aayusin niya sa laptop. Puwedeng gamitin pa rin ng members ang lineup link na nabuksan na nila.</p></div>
<div class="ex"><span class="lb">Messenger · worship team (English)</span>
<p>Team, the Awitan sync is down right now (date, time). The TV keeps working from the saved copy, so the service goes on as usual from the laptop. Any lyric or lineup change you make in Awitan is saved on your phone and will be sent by itself when the sync is back; no need to retype. If you need the TV changed right away, tell (media volunteer’s name) and they will fix it on the laptop. Members can keep using the lineup link they already opened.</p></div>
<h2 id="church">Mensahe para sa buong church</h2>
<p>Kailangan lang kapag sumusunod ang members sa phones at may ilang minuto pa bago ang service. Para sa Facebook page o group chat ng church.</p>
<div class="ex"><span class="lb">Facebook · church page o group</span>
<p>Magandang umaga, church! Paalala para sa service ngayon: pansamantalang down ang live lyrics sync, kaya baka hindi sumunod sa TV ang phone ninyo. Nasa TV pa rin ang lyrics, at bubukas pa rin ang lineup link na ipinadala namin na may songs ngayong araw. Sasabihin namin ang titles ng songs habang nagpapatuloy. Kita-kits sa (oras)!</p></div>
<div class="ex"><span class="lb">Facebook · church page o group (English)</span>
<p>Good morning, church! A heads-up for today’s service: the live lyrics sync is down for the moment, so your phone may not follow the TV. The words are still on the TV, and the lineup link we sent still opens with today’s songs. We will say the song titles as we go. See you at (time)!</p></div>
<h2 id="kami">Sabihin sa amin, sa isang mensahe</h2>
<p>Kung sinasabi ng Sunday test na down ang team server habang may internet ang phones, sa amin ang problema at gusto naming malaman agad. <a href="{FB}" target="_blank" rel="noopener">Mag-message sa Dunong page sa Facebook</a> o mag-email sa {MA} nito; ito lang ang kailangan namin:</p>
<div class="ex"><span class="lb">Email o Messenger · para sa Dunong</span>
<p>Subject: Team server down. Church: (pangalan). Oras: (petsa at oras, Philippine time). Sabi ng Sunday test: Team server ❌, may internet ang phones. Uri ng team link: (editor / worship team). App version: {VERSION}.</p></div>
<p>Sa parehong Facebook page kami nagpo-post ng updates tungkol sa outages, kaya doon din puwedeng tingnan kung alam na namin ito.</p>
<h2 id="pagkatapos">Pagkatapos ng service</h2>
<ul>
<li>Buksan ang Awitan sa phone ng leader at ang Presenter sa laptop habang may internet. Mawawala ang linya sa ilalim ng top bar ng Presenter, at kusang maipapadala ang fixes na naghintay.</li>
<li>Kung inayos ang isang song o lineup sa dalawang device habang down, mananalo ang mas huling ayos. Tingnan nang isang beses ang lineup sa susunod na Linggo.</li>
<li>Kung down ang sync dahil sa koneksyon ng church, wala nang gagawin. Kung sa amin ang dahilan, makikita ninyo sa <a href="/guides/whats-new/">Ano ang bago</a> ang paliwanag kung ano ang nangyari at ano ang binago.</li>
</ul>
"""
page('outage-notice',
 'Kapag Down ang Sync: Ano ang Sasabihin sa Church · Worship Service Suite',
 'Kapag hindi sumagot ang team server sa Linggo: gumagana pa rin ang TV mula sa naka-save na kopya. Handa nang mensahe para sa worship team at sa buong church (Tagalog at English), paano i-check, at ano ang sasabihin sa Dunong.',
 'Kapag down ang sync: ano ang sasabihin sa church',
 'Gumagana pa rin ang TV. Narito ang 20-segundong check at ang mensaheng handa nang i-paste sa Messenger o Facebook.',
 'Gabay · Worship Service Suite · Version '+VERSION,
 [('una','Una, sa 20 segundo'),('team','Para sa team'),('church','Para sa church'),('kami','Sabihin sa amin'),('pagkatapos','Pagkatapos ng service')],
 OUT_FIL,None,lang='fil',ser=cta(False,'presenter'))
page('outage-notice',
 'When Sync Is Down: What to Tell the Church · Worship Service Suite',
 'When the team server does not answer on a Sunday: the TV keeps working from the saved copy. A ready message for the worship team and for the whole church (English and Tagalog), how to check, and what to tell Dunong.',
 'When sync is down: what to tell the church',
 'The TV keeps working. Here is the 20-second check and the message ready to paste into Messenger or Facebook.',
 'Guide · Worship Service Suite · Version '+VERSION,
 [('first','First, in 20 seconds'),('team','For the team'),('church','For the church'),('us','Tell us'),('after','After the service')],
 OUT_EN,None,lang='en',ser=cta(True,'presenter'))


# ======================= Which app does what =======================
# Each row: (task EN, task FIL, Awitan, Presenter, Pangaral). A cell is '✅', '❌', '👁' or '—', optionally with a note: ('✅','note EN','note FIL').
WA=[
 ('start','simula','Getting started','Pagsisimula',[
  ('Free, no sign-up, no password','Libre, walang sign-up, walang password','✅','✅','✅'),
  ('Make the church’s team','Gumawa ng team ng church','✅','❌','❌'),
  ('Make, renew or turn off team links','Gumawa, mag-renew o mag-off ng team links','✅','❌','❌'),
  ('Join a team with a team link','Sumali sa team gamit ang team link','✅','✅',('✅','paste it in Send to Awitan Presenter','i-paste sa Ipadala sa Awitan Presenter')),
  ('Works offline after the first visit','Gumagana offline pagkatapos ng unang bukas','✅','✅','✅'),
  ('Install like an app on phone or laptop','I-install na parang app sa phone o laptop','✅','✅','✅'),
  ('Tagalog and English','Tagalog at English','✅','✅','✅')]),
 ('songs','songs','Songs','Songs',[
  ('Type a new song','Mag-type ng bagong song','✅','❌','❌'),
  ('Import from PDF, Word, Google Docs, ChordPro, screenshots or photos','Mag-import mula sa PDF, Word, Google Docs, ChordPro, screenshots o litrato','✅','❌','❌'),
  ('Free public domain hymns','Libreng public domain hymns','✅','❌','❌'),
  ('Edit lyrics, chords and song order (V1 C V2…)','I-edit ang lyrics, chords at order ng song (V1 C V2…)','✅',('❌','edits from Awitan arrive in seconds','dumarating sa ilang segundo ang edits mula sa Awitan'),'❌'),
  ('Fix a typo in the words, even during the service','Ayusin ang typo sa words, kahit habang nagse-service','✅',('✅','Edit slides, editor or worship team link','Ayusin ang slides, editor o worship team link'),'❌'),
  ('Split, join and cut lines into slides for the TV','Hatiin, pagsamahin at gawing slides ang lines para sa TV','❌',('✅','Edit slides, on that laptop','Ayusin ang slides, sa laptop na iyon'),'❌'),
  ('Search songs by title or lyrics','Maghanap ng song ayon sa title o lyrics','✅','✅','❌'),
  ('Show a song that isn’t in the lineup','Ipakita ang song na wala sa lineup','—','✅','❌')]),
 ('lineups','lineups','Lineups','Lineups',[
  ('Make a new lineup (date, worship team or cell group)','Gumawa ng bagong lineup (petsa, worship team o cell group)','✅','❌','❌'),
  ('Set each song’s key','Itakda ang key ng bawat song','✅','❌','❌'),
  ('Add an existing song to the lineup','Magdagdag ng song na nasa library sa lineup','✅','✅','❌'),
  ('Move songs up or down, remove a song','Ilipat pataas o pababa, alisin ang song','✅','✅','❌'),
  ('Put sermon slides into the lineup','Ilagay ang sermon slides sa lineup','👁','👁',('✅','Send to Awitan Presenter','Ipadala sa Awitan Presenter')),
  ('Replace the sermon slides with a new version','Palitan ang sermon slides ng bagong bersyon','❌','❌','✅')]),
 ('sermon','sermon','Sermon and Bible verses','Sermon at Bible verses',[
  ('Read a sermon file and make a slide for every verse','Basahin ang sermon file at gawan ng slide ang bawat verse','❌','❌','✅'),
  ('English and Tagalog references (Juan 3:16, Mga Gawa 2:38)','English at Tagalog na references (Juan 3:16, Mga Gawa 2:38)','❌',('✅','typed one at a time','isa-isang tina-type'),('✅','found in the sermon','hinahanap sa sermon')),
  ('Slides for the bold main points','Slides para sa naka-bold na main points','❌','👁','✅'),
  ('Teacher mode','Teacher mode','❌','👁','✅'),
  ('BSB, KJV, MSB, WEB, Ang Biblia 1905, Ang Salita ng Diyos','BSB, KJV, MSB, WEB, Ang Biblia 1905, Ang Salita ng Diyos','❌','✅','✅'),
  ('Two versions on one slide','Dalawang version sa isang slide','❌','❌','✅'),
  ('NKJV or NIV (verses typed in the sermon)','NKJV o NIV (verses na naka-type sa sermon)','❌','👁','✅'),
  ('Download PowerPoint or PDF','I-download bilang PowerPoint o PDF','❌','❌','✅'),
  ('Read the sermon verses on phones','Basahin ang sermon verses sa phones',('✅','in the lineup link','sa lineup link'),'👁','❌')]),
 ('tv','tv','On the church TV','Sa TV ng church',[
  ('Lyrics on the TV or projector','Lyrics sa TV o projector','❌','✅','❌'),
  ('Sermon slides on the TV','Sermon slides sa TV','❌','✅',('✅','its own TV screen','sariling TV screen nito')),
  ('Announcements, countdown, scrolling notice','Announcements, countdown, scrolling notice','❌','✅','❌'),
  ('Pictures, videos, PDF slides from PowerPoint or Canva','Pictures, videos, PDF slides mula sa PowerPoint o Canva','❌','✅','❌'),
  ('Black screen, hide words, logo screen','Black screen, itago ang words, logo screen','❌','✅','❌'),
  ('Fonts, colors and backgrounds','Fonts, kulay at backgrounds','❌','✅','✅'),
  ('Clickers and keyboard shortcuts','Clickers at keyboard shortcuts','❌','✅','✅')]),
 ('phones','phones','Members’ phones','Phones ng members',[
  ('Lineup link for the group chat (no app needed)','Lineup link para sa group chat (walang app)','✅','✅','❌'),
  ('QR code on the TV','QR code sa TV','❌','✅','❌'),
  ('Phones follow the song leader’s phone','Sumusunod ang phones sa phone ng song leader',('✅','📡 Lead group','📡 Lead group'),'❌','❌'),
  ('Phones follow the church TV','Sumusunod ang phones sa TV ng church','❌',('✅','📱 Phones','📱 Phones'),'❌'),
  ('Copy the lineup as text for Messenger','Kopyahin ang lineup bilang text para sa Messenger','✅','❌','❌')]),
 ('band','band','Musicians and singers','Musicians at singers',[
  ('Chord charts on each musician’s phone','Chord charts sa phone ng bawat musician','✅','❌','❌'),
  ('Transpose, capo, chords as numbers, chord diagrams','Transpose, capo, chords bilang numbers, chord diagrams','✅','❌','❌'),
  ('Stage screen with chords in the lineup’s key and the next part','Stage screen na may chords sa key ng lineup at ang susunod na bahagi','❌','✅','❌'),
  ('Messages from the media table (“Repeat chorus”)','Messages mula sa media table (“Ulitin ang chorus”)','❌','✅','❌')]),
 ('stream','livestream','Livestream','Livestream',[
  ('Lyrics, verses and sermon points over the camera in OBS or vMix','Lyrics, verses at sermon points sa ibabaw ng camera sa OBS o vMix','❌','✅','❌'),
  ('A separate look for the stream (lines, top or bottom, band)','Hiwalay na itsura para sa stream (lines, itaas o ibaba, band)','❌','✅','❌'),
  ('Lineup link pinned in Facebook Live or YouTube comments','Lineup link na naka-pin sa comments ng Facebook Live o YouTube','✅','✅','❌')]),
 ('saving','pag-save','Saving and backup','Pag-save at backup',[
  ('Changes saved to the team for everyone','Naka-save sa team para sa lahat ang changes','✅',('✅','lineup order','order ng lineup'),('✅','sermon slides','sermon slides')),
  ('Backup to a file, Excel or Google Sheets','Backup sa file, Excel o Google Sheets','✅','❌','❌'),
  ('Pictures and videos kept on the laptop','Pictures at videos na nakatago sa laptop','❌','✅','❌')]),
]
def wa_body(EN):
    def cell(c):
        if isinstance(c,tuple):return f'{c[0]}<small>{c[1] if EN else c[2]}</small>'
        return c
    H=('Task','Awitan','Presenter','Pangaral') if EN else ('Gawain','Awitan','Presenter','Pangaral')
    o=['<style>.wa td:not(:first-child),.wa th:not(:first-child){text-align:center;width:17%}.wa td small{display:block;font-size:13px;color:var(--soft);line-height:1.3;margin-top:2px}.wa td:first-child{font-weight:500}.walg{display:flex;flex-wrap:wrap;gap:6px 18px;margin:10px 0 4px;font-size:15px}@media(max-width:600px){.wa{font-size:14.5px}.wa td:first-child{width:46%}.wa td:not(:first-child),.wa th:not(:first-child){width:auto;padding:6px 3px}.wa th{font-size:12.5px}.wa td small{font-size:11.5px}}</style>']
    if EN:
        o.append('<p>The three apps of the Worship Service Suite share one team, but each has its own job. This page lists what each one can do, from the most important topics down, so you know which app to open for each task.</p>')
        o.append('<p class="walg"><span>✅ does it</span><span>👁 shows it, but it is made in another app</span><span>❌ can’t</span><span>— not needed</span></p>')
    else:
        o.append('<p>Iisang team ang gamit ng tatlong app ng Worship Service Suite, pero may sariling trabaho ang bawat isa. Nakalista rito ang kaya ng bawat app, mula sa pinakamahalagang topic pababa, para alam mo kung aling app ang bubuksan sa bawat gawain.</p>')
        o.append('<p class="walg"><span>✅ kaya</span><span>👁 ipinapakita, pero sa ibang app ginagawa</span><span>❌ hindi kaya</span><span>— hindi kailangan</span></p>')
    o.append('<div class="tip">'+('<b>In short:</b> <b>Awitan</b> prepares (songs, keys, lineups, team links). <b>Pangaral</b> writes the sermon slides. <b>Awitan Presenter</b> runs Sunday (TV, stage screen, phones, livestream).' if EN else '<b>Sa madaling salita:</b> <b>Awitan</b> ang naghahanda (songs, keys, lineups, team links). <b>Pangaral</b> ang gumagawa ng sermon slides. <b>Awitan Presenter</b> ang nagpapatakbo sa Linggo (TV, stage screen, phones, livestream).')+'</div>')
    for ie,ifl,te,tf,rows in WA:
        o.append(f'<h2 id="{ie if EN else ifl}">{te if EN else tf}</h2>')
        o.append('<table class="tbl wa"><thead><tr>'+''.join(f'<th scope="col">{h}</th>' for h in H)+'</tr></thead><tbody>')
        for r in rows:o.append(f'<tr><td>{r[0] if EN else r[1]}</td><td>{cell(r[2])}</td><td>{cell(r[3])}</td><td>{cell(r[4])}</td></tr>')
        o.append('</tbody></table>')
    if EN:
        o.append('<h2 id="people">Who opens which app</h2><table class="tbl"><tr><th>Person</th><th>Opens</th><th>Link to use</th></tr><tr><td>Song leader</td><td>Awitan</td><td>Worship team link (or the editor link if they set up the team)</td></tr><tr><td>Pastor</td><td>Pangaral</td><td>Worship team link, pasted once in Pangaral</td></tr><tr><td>Media volunteer</td><td>Awitan Presenter</td><td>Presenter link from Awitan › Team (it carries the worship team link)</td></tr><tr><td>Musicians</td><td>Awitan</td><td>Worship team link</td></tr><tr><td>Cell group leader</td><td>Awitan (and the Presenter if there is a TV)</td><td>Small group link</td></tr><tr><td>Livestream operator</td><td>OBS or vMix</td><td>🎥 Livestream link from the Presenter (shows words only)</td></tr><tr><td>Members</td><td>No app</td><td>Lineup link or the QR code on the TV</td></tr></table>')
        o.append('<p>New here? Read <a href="/guides/en/worship-service-suite/">Start here</a>, then see the suite in action in <a href="/guides/en/worship-workflows/">4 real-life workflows</a>.</p>')
    else:
        o.append('<h2 id="sino">Sino ang nagbubukas ng aling app</h2><table class="tbl"><tr><th>Sino</th><th>Binubuksan</th><th>Link na gagamitin</th></tr><tr><td>Song leader</td><td>Awitan</td><td>Worship team link (o editor link kung siya ang nag-setup ng team)</td></tr><tr><td>Pastor</td><td>Pangaral</td><td>Worship team link, i-paste nang isang beses sa Pangaral</td></tr><tr><td>Media volunteer</td><td>Awitan Presenter</td><td>Presenter link mula sa Awitan › Team (worship team link ang dala nito)</td></tr><tr><td>Musicians</td><td>Awitan</td><td>Worship team link</td></tr><tr><td>Cell group leader</td><td>Awitan (at Presenter kung may TV)</td><td>Small group link</td></tr><tr><td>Livestream operator</td><td>OBS o vMix</td><td>🎥 Livestream link mula sa Presenter (words lang ang ipinapakita)</td></tr><tr><td>Members</td><td>Walang app</td><td>Lineup link o QR code sa TV</td></tr></table>')
        o.append('<p>Bago ka rito? Basahin ang <a href="/guides/worship-service-suite/">Simulan dito</a>, tapos tingnan ang suite sa totoong buhay sa <a href="/guides/worship-workflows/">4 na workflow</a>.</p>')
    return '\n'.join(o)
WA_FAQ_EN=[('Do we have to use all three apps?','No. Each app works on its own. Use the tables to see what you need: a cell group with phones only needs Awitan; a church that only wants verse slides can use Pangaral by itself.'),
 ('Can the Presenter add new songs?','Not yet. Songs are typed or imported in Awitan, and they show up in the Presenter within seconds. In the Presenter you can search songs, add them to the lineup, reorder and remove them.'),
 ('Which link should the church laptop use?','The worship team link, not the editor link. It can show and fix lineups but cannot change team settings or links.')]
WA_FAQ_FIL=[('Kailangan bang gamitin ang tatlong app?','Hindi. Gumagana ang bawat app kahit mag-isa. Tingnan sa tables kung ano ang kailangan ninyo: Awitan lang ang kailangan ng cell group na phones lang ang gamit; puwedeng Pangaral lang ang gamitin ng church na verse slides lang ang kailangan.'),
 ('Puwede bang magdagdag ng bagong song sa Presenter?','Hindi pa. Sa Awitan tina-type o ini-import ang songs, at lumalabas ang mga ito sa Presenter sa loob ng ilang segundo. Sa Presenter, puwede kang maghanap ng songs, idagdag sa lineup, ilipat at alisin.'),
 ('Aling link ang gagamitin ng laptop ng church?','Ang worship team link, hindi ang editor link. Kaya nitong ipakita at ayusin ang lineups pero hindi nito mababago ang team settings o links.')]
page('which-app',
 'Aling App ang Gagamitin? Awitan, Awitan Presenter at Pangaral, Ikinumpara · Gabay',
 'Talaan ng kaya ng Awitan, Awitan Presenter at Pangaral: songs, lineups, sermon slides, TV, phones, musicians, livestream at backup. Alamin kung aling app ang bubuksan sa bawat gawain.',
 'Aling app ang gagamitin?',
 'Ang kaya ng Awitan, Awitan Presenter at Pangaral, ayon sa topic at kahalagahan.',
 'Gabay · Worship Service Suite · Version '+VERSION,
 [(ifl,tf) for ie,ifl,te,tf,rows in WA]+[('sino','Sino ang nagbubukas'),('faq','FAQ')],
 wa_body(False),WA_FAQ_FIL,lang='fil',ser=cta(False))
page('which-app',
 'Which App Does What? Awitan, Awitan Presenter and Pangaral Compared · Guide',
 'A feature table for Awitan, Awitan Presenter and Pangaral: songs, lineups, sermon slides, the TV, phones, musicians, livestream and backup. See which app to open for each task.',
 'Which app does what?',
 'What Awitan, Awitan Presenter and Pangaral can each do, by topic and importance.',
 'Guide · Worship Service Suite · Version '+VERSION,
 [(ie,te) for ie,ifl,te,tf,rows in WA]+[('people','Who opens which app'),('faq','FAQ')],
 wa_body(True),WA_FAQ_EN,lang='en',ser=cta(True))


# ======================= Install the apps =======================
APPL='<ul class="chk"><li><b>Awitan</b>: <a href="/songs/">agapay.dunong.org/songs/</a></li><li><b>Awitan Presenter</b>: <a href="/presenter/">agapay.dunong.org/presenter/</a></li><li><b>Pangaral</b>: <a href="/sermon-slides/">agapay.dunong.org/sermon-slides/</a></li></ul>'
INST_EN=f'''<p>Awitan, Awitan Presenter and Pangaral are web apps. You install them straight from the browser, with no Play Store, no App Store and no account. Once installed, each one gets its own icon, opens full screen like any app, starts faster and keeps working without internet.</p>
<div class="tip"><b>Before you start:</b> open the app in <b>Chrome</b> (Android, Windows, Mac) or <b>Safari</b> (iPhone, iPad), with internet, and wait for the page to finish loading. Not inside Messenger or Facebook: <a href="#messenger">see why</a>.</div>
<p>Each app installs on its own, so you can have one, two or all three icons:</p>
{APPL}
<div class="tip"><b>Easiest way:</b> each app has <span class="ui">📲 Install on home screen</span>. In <b>Awitan</b>, it is in the <span class="ui">⋯</span> menu at the top right (and in <span class="ui">⋯</span> › <span class="ui">Settings</span>). In <b>Awitan Presenter</b>, open the <span class="ui">More</span> tab › <span class="ui">Settings and help</span>. In <b>Pangaral</b>, it is in step 4, <span class="ui">Use it without internet</span>. It opens the browser’s own Install box when the browser offers one, or shows the steps for your phone or computer.</div>
<h2 id="android">Android phone or tablet</h2>
<ol class="steps">
<li>Open the app’s link in <b>Chrome</b>.</li>
<li>If a bar or pop-up says <span class="ui">Install app</span>, tap it. If not, tap <span class="ui">⋮</span> at the top right, then <span class="ui">Add to home screen</span> › <span class="ui">Install</span>.</li>
<li>The icon appears on the home screen and in the app drawer. Open the app from there from now on.</li>
</ol>
<p class="note">In <b>Samsung Internet</b>, tap <span class="ui">☰</span> › <span class="ui">Add page to</span> › <span class="ui">Home screen</span>.</p>
<h2 id="iphone">iPhone or iPad</h2>
<ol class="steps">
<li>Open the app’s link in <b>Safari</b>.</li>
<li>Tap the Share button <span class="ui">⬆︎</span>. On iOS 26, it may be inside the <span class="ui">⋯</span> menu next to the address bar.</li>
<li>Scroll down and tap <span class="ui">Add to Home Screen</span>. Keep <span class="ui">Open as Web App</span> turned on, then tap <span class="ui">Add</span>.</li>
</ol>
<div class="tip"><b>Important on iPhone and iPad:</b> an app on the home screen keeps its own storage, separate from Safari. So after installing, <b>open the app from its icon and join your team again</b>:
<ul>
<li><b>Awitan:</b> Team tab › <span class="ui">Join a team</span> › paste the team link.</li>
<li><b>Awitan Presenter:</b> the library list at the top left › <span class="ui">+ Add a team library…</span> › paste the team link.</li>
<li><b>Pangaral:</b> <span class="ui">Send to Awitan Presenter</span> › paste the team link under <i>Or paste the team link here</i>.</li>
</ul>Songs you kept only in Safari (not in a team) stay in Safari. Put them in the team first, or back them up and restore them in the app.</div>
<p class="note">Chrome on iPhone can also add to the home screen: tap <span class="ui">Share</span> › <span class="ui">Add to Home Screen</span>.</p>
<h2 id="computer">Windows, Mac or Chromebook (the church laptop)</h2>
<p>Installing the <b>Presenter</b> on the laptop connected to the TV is the most useful: it opens in its own window, without tabs and the address bar, and the TV screen still opens as a second window.</p>
<ol class="steps">
<li><b>Chrome:</b> click the install icon at the right end of the address bar. Or click <span class="ui">⋮</span> › <span class="ui">Cast, save, and share</span> › <span class="ui">Install page as app</span>.</li>
<li><b>Microsoft Edge:</b> click <span class="ui">⋯</span> › <span class="ui">Apps</span> › <span class="ui">Install this site as an app</span>.</li>
<li><b>Safari on a Mac:</b> <span class="ui">File</span> › <span class="ui">Add to Dock</span>.</li>
</ol>
<p>The app appears in the Start menu or Applications folder. Right-click its icon on the taskbar or Dock to keep it there.</p>
<h2 id="messenger">Links sent through Messenger or Facebook</h2>
<p>When you tap a link in Messenger, Facebook, Instagram or similar apps, it opens in <b>that app’s own small browser</b>, not in Chrome or Safari. The apps still work there for a quick look, but:</p>
<ul>
<li>you <b>cannot install</b> from inside Messenger or Facebook;</li>
<li>a <b>team link opened there is saved only inside Messenger</b>, so Chrome, Safari and the installed app will not have your team;</li>
<li>downloads such as PowerPoint and PDF from Pangaral may not save.</li>
</ul>
<p>Open the link in your phone’s browser first:</p>
<ol class="steps">
<li>Tap the link in Messenger.</li>
<li>Tap <span class="ui">⋮</span> (Android) or <span class="ui">⋯</span> (iPhone) at the top of the page that opens.</li>
<li>Choose <span class="ui">Open in browser</span>, <span class="ui">Open in Chrome</span> or <span class="ui">Open in Safari</span>. Then install as above.</li>
</ol>
<p class="note">No such button? Long-press the link in Messenger, choose <span class="ui">Copy</span>, open Chrome or Safari, and paste it in the address bar. Awitan and Pangaral show a reminder at the bottom of the screen when they are opened inside Messenger or Facebook, with a <span class="ui">Copy link</span> button.</p>
<div class="tip"><b>When you send a team link to your worship team,</b> add one line: “Open this in Chrome or Safari, not in Messenger.”</div>
<h2 id="update">Updates</h2>
<p>The apps update themselves. When a new version comes out, it is used the next time the app is opened with internet. If something still looks old, close the app completely and open it again. On a computer, Chrome may show <span class="ui">App update available</span> at the top right of the app window: click it to update the name or icon.</p>
<h2 id="remove">Removing an app</h2>
<p>Long-press the icon and choose <span class="ui">Uninstall</span>, <span class="ui">Remove</span> or <span class="ui">Delete</span>. On a computer, open the app, click <span class="ui">⋮</span> at the top right and choose <span class="ui">Uninstall</span>, and leave “Also delete data” unticked unless you really mean it. Songs and lineups in a team stay safe on the team server; songs kept only on that device can be lost, so back them up first.</p>
'''
INST_FIL=f'''<p>Web apps ang Awitan, Awitan Presenter at Pangaral. Diretso silang ini-install mula sa browser, walang Play Store, walang App Store at walang account. Kapag na-install na, may sariling icon ang bawat isa, bumubukas nang full screen gaya ng ibang apps, mas mabilis magbukas at gumagana kahit walang internet.</p>
<div class="tip"><b>Bago magsimula:</b> buksan ang app sa <b>Chrome</b> (Android, Windows, Mac) o <b>Safari</b> (iPhone, iPad), habang may internet, at hintaying matapos mag-load ang page. Hindi sa loob ng Messenger o Facebook: <a href="#messenger">alamin kung bakit</a>.</div>
<p>Hiwalay na ini-install ang bawat app, kaya puwedeng isa, dalawa o tatlong icon ang ilagay:</p>
{APPL}
<div class="tip"><b>Pinakamadaling paraan:</b> may <span class="ui">📲 Ilagay sa home screen</span> ang bawat app. Sa <b>Awitan</b>, nasa <span class="ui">⋯</span> menu ito sa kanang itaas (at sa <span class="ui">⋯</span> › <span class="ui">Settings</span>). Sa <b>Awitan Presenter</b>, buksan ang <span class="ui">Iba pa</span> tab › <span class="ui">Settings at tulong</span>. Sa <b>Pangaral</b>, nasa step 4 ito, <span class="ui">Gamitin kahit walang internet</span>. Bubuksan nito ang sariling Install box ng browser kung mayroon, o ipapakita ang steps para sa phone o computer mo.</div>
<h2 id="android">Android phone o tablet</h2>
<ol class="steps">
<li>Buksan ang link ng app sa <b>Chrome</b>.</li>
<li>Kung may bar o pop-up na <span class="ui">Install app</span>, i-tap ito. Kung wala, i-tap ang <span class="ui">⋮</span> sa kanang itaas, tapos <span class="ui">Add to home screen</span> › <span class="ui">Install</span>.</li>
<li>Lalabas ang icon sa home screen at sa app drawer. Doon na buksan ang app mula ngayon.</li>
</ol>
<p class="note">Sa <b>Samsung Internet</b>, i-tap ang <span class="ui">☰</span> › <span class="ui">Add page to</span> › <span class="ui">Home screen</span>.</p>
<h2 id="iphone">iPhone o iPad</h2>
<ol class="steps">
<li>Buksan ang link ng app sa <b>Safari</b>.</li>
<li>I-tap ang Share button <span class="ui">⬆︎</span>. Sa iOS 26, puwedeng nasa loob ito ng <span class="ui">⋯</span> menu sa tabi ng address bar.</li>
<li>Mag-scroll pababa at i-tap ang <span class="ui">Add to Home Screen</span>. Iwanang naka-on ang <span class="ui">Open as Web App</span>, tapos i-tap ang <span class="ui">Add</span>.</li>
</ol>
<div class="tip"><b>Mahalaga sa iPhone at iPad:</b> may sariling storage ang app sa home screen, hiwalay sa Safari. Kaya pagkatapos mag-install, <b>buksan ang app mula sa icon nito at sumali ulit sa team</b>:
<ul>
<li><b>Awitan:</b> Team tab › <span class="ui">Sumali sa team</span> › i-paste ang team link.</li>
<li><b>Awitan Presenter:</b> listahan ng library sa kaliwang itaas › <span class="ui">+ Magdagdag ng team library…</span> › i-paste ang team link.</li>
<li><b>Pangaral:</b> <span class="ui">Ipadala sa Awitan Presenter</span> › i-paste ang team link sa <i>O i-paste dito ang team link</i>.</li>
</ul>Mananatili sa Safari ang songs na sa Safari lang naka-save (wala sa team). Ilagay muna ang mga ito sa team, o i-backup at i-restore sa app.</div>
<p class="note">Kaya rin ng Chrome sa iPhone na magdagdag sa home screen: i-tap ang <span class="ui">Share</span> › <span class="ui">Add to Home Screen</span>.</p>
<h2 id="computer">Windows, Mac o Chromebook (laptop ng church)</h2>
<p>Pinakakapaki-pakinabang na i-install ang <b>Presenter</b> sa laptop na nakakabit sa TV: bumubukas ito sa sariling window, walang tabs at address bar, at bumubukas pa rin ang TV screen bilang pangalawang window.</p>
<ol class="steps">
<li><b>Chrome:</b> i-click ang install icon sa dulong kanan ng address bar. O i-click ang <span class="ui">⋮</span> › <span class="ui">Cast, save, and share</span> › <span class="ui">Install page as app</span>.</li>
<li><b>Microsoft Edge:</b> i-click ang <span class="ui">⋯</span> › <span class="ui">Apps</span> › <span class="ui">Install this site as an app</span>.</li>
<li><b>Safari sa Mac:</b> <span class="ui">File</span> › <span class="ui">Add to Dock</span>.</li>
</ol>
<p>Lalabas ang app sa Start menu o sa Applications folder. I-right-click ang icon nito sa taskbar o Dock para manatili ito roon.</p>
<h2 id="messenger">Links na ipinadala sa Messenger o Facebook</h2>
<p>Kapag nag-tap ka ng link sa Messenger, Facebook, Instagram o katulad na apps, bumubukas ito sa <b>sariling maliit na browser ng app na iyon</b>, hindi sa Chrome o Safari. Gumagana pa rin doon ang apps para sa mabilisang tingin, pero:</p>
<ul>
<li><b>hindi ka makakapag-install</b> mula sa loob ng Messenger o Facebook;</li>
<li><b>sa loob lang ng Messenger mase-save ang team link na binuksan doon</b>, kaya hindi makikita ng Chrome, Safari at ng naka-install na app ang team ninyo;</li>
<li>puwedeng hindi ma-save ang downloads gaya ng PowerPoint at PDF mula sa Pangaral.</li>
</ul>
<p>Buksan muna ang link sa browser ng phone:</p>
<ol class="steps">
<li>I-tap ang link sa Messenger.</li>
<li>I-tap ang <span class="ui">⋮</span> (Android) o <span class="ui">⋯</span> (iPhone) sa itaas ng page na bumukas.</li>
<li>Piliin ang <span class="ui">Open in browser</span>, <span class="ui">Open in Chrome</span> o <span class="ui">Open in Safari</span>. Tapos mag-install gaya ng nasa itaas.</li>
</ol>
<p class="note">Walang ganoong button? I-long-press ang link sa Messenger, piliin ang <span class="ui">Copy</span>, buksan ang Chrome o Safari, at i-paste sa address bar. Nagpapakita ang Awitan at Pangaral ng paalala sa ibaba ng screen kapag binuksan sila sa loob ng Messenger o Facebook, may <span class="ui">Kopyahin ang link</span> button.</p>
<div class="tip"><b>Kapag nagpadala ka ng team link sa worship team,</b> magdagdag ng isang linya: “Buksan ito sa Chrome o Safari, hindi sa Messenger.”</div>
<h2 id="update">Updates</h2>
<p>Kusang nag-a-update ang apps. Kapag may bagong version, gagamitin ito sa susunod na pagbukas ng app habang may internet. Kung luma pa rin ang itsura, isara nang tuluyan ang app at buksan ulit. Sa computer, puwedeng magpakita ang Chrome ng <span class="ui">App update available</span> sa kanang itaas ng window ng app: i-click ito para ma-update ang pangalan o icon.</p>
<h2 id="remove">Pag-alis ng app</h2>
<p>I-long-press ang icon at piliin ang <span class="ui">Uninstall</span>, <span class="ui">Remove</span> o <span class="ui">Delete</span>. Sa computer, buksan ang app, i-click ang <span class="ui">⋮</span> sa kanang itaas at piliin ang <span class="ui">Uninstall</span>, at huwag i-tsek ang “Also delete data” maliban kung sigurado ka. Ligtas sa team server ang songs at lineups na nasa team; puwedeng mawala ang songs na sa device lang naka-save, kaya i-backup muna.</p>
'''
IF_EN=[
 ('Installing','fix-install',[
  ('There is no Install or Add to Home Screen option.','Check three things. 1) You are in Chrome or Safari, not inside Messenger or Facebook (see <a href="#messenger">above</a>). 2) You are not in a private or incognito tab. 3) The page finished loading with internet. If the app is already installed, the browser may hide the option: look for the icon on your home screen or app list.'),
  ('The install icon still shows a star instead of the app’s icon.','Your phone kept an old copy. Open the app’s page in Chrome, close the tab, and open it again. If the star stays, clear the site’s data in Chrome (⋮ › tap the icon next to the address › Site settings › Delete data). If the app is already installed with the star, remove it and install it again. Back up songs that are not in a team first.'),
  ('I installed it, but it opens in the browser with the address bar.','On iPhone, “Open as Web App” was turned off: remove the icon and add it again with the switch on. On a computer, you may have made a shortcut instead of installing: use “Install page as app” (Chrome) or “Install this site as an app” (Edge).'),
  ('Can I install it from the Play Store or App Store?','No, and you do not need to. The apps install from the browser and are always the newest version.')]),
 ('Team and songs','fix-team',[
  ('After installing, my team or songs are missing.','On iPhone and iPad, the installed app has its own storage, separate from Safari: open the app and join with the team link again (see <a href="#iphone">iPhone or iPad</a>). If you first opened the team link inside Messenger, the team was saved only in Messenger: open the team link in Chrome or Safari. Ask your team’s editor for the link, or copy it from the Team tab on another device.'),
  ('Pangaral says this device has not joined a worship team.','Paste the worship team link right there, under “Or paste the team link here”, and tap Join.'),
  ('I opened the team link and now there are two teams.','You made a new team instead of joining. In Awitan, use the team link from the person who made the first team, and remove the extra team from this device in Team › Remove or delete.')]),
 ('Offline, updates and screens','fix-other',[
  ('It does not work without internet.','Each app has to be opened once with internet on that device so it can save itself. After that it opens offline. Live updates between devices, phones following the leader and the OBS livestream link still need internet.'),
  ('I see an old version, or a change from the team does not show.','Close the app completely (swipe it away) and open it again with internet. On a computer, press Ctrl + Shift + R (Cmd + Shift + R on a Mac) in the browser.'),
  ('The Presenter’s TV window does not open.','The browser blocked the pop-up. Click the blocked pop-up icon at the right of the address bar and allow pop-ups for agapay.dunong.org. When Chrome or Edge asks to “manage windows on all your displays”, click Allow so the TV window can go straight to the TV.'),
  ('The TV window opens on the laptop screen, not on the TV.','Set the displays to Extend: on Windows press Windows key + P › Extend; on a Mac open Displays and turn off mirroring. Then drag the window to the TV and click it to fill the screen.'),
  ('Pangaral’s PowerPoint or PDF download does nothing.','You are probably inside Messenger or Facebook. Open Pangaral in Chrome or Safari, then download again.'),
  ('Members’ phones do not follow the TV or the leader.','Check that the phones have internet, that they opened the lineup link (not a screenshot), and that “Follow the leader” is on. In the Presenter, 📱 Phones must be on; in Awitan, the leader taps 📡 Lead group.')])]
IF_FIL=[
 ('Pag-install','fix-install',[
  ('Walang Install o Add to Home Screen.','Tingnan ang tatlong bagay. 1) Nasa Chrome o Safari ka, hindi sa loob ng Messenger o Facebook (tingnan sa <a href="#messenger">itaas</a>). 2) Hindi ka nasa private o incognito tab. 3) Natapos mag-load ang page habang may internet. Kung naka-install na ang app, puwedeng itago ng browser ang option: hanapin ang icon sa home screen o sa listahan ng apps.'),
  ('Star pa rin ang icon sa install sa halip na icon ng app.','May lumang kopya ang phone mo. Buksan ang page ng app sa Chrome, isara ang tab, at buksan ulit. Kung star pa rin, i-clear ang data ng site sa Chrome (⋮ › i-tap ang icon sa tabi ng address › Site settings › Delete data). Kung naka-install na ito na may star, alisin ito at i-install ulit. I-backup muna ang songs na wala sa team.'),
  ('Na-install ko na, pero bumubukas sa browser na may address bar.','Sa iPhone, naka-off ang “Open as Web App”: alisin ang icon at idagdag ulit nang naka-on ang switch. Sa computer, baka shortcut ang nagawa sa halip na install: gamitin ang “Install page as app” (Chrome) o “Install this site as an app” (Edge).'),
  ('Puwede bang i-install mula sa Play Store o App Store?','Hindi, at hindi na kailangan. Sa browser ini-install ang apps at laging pinakabagong version ang gamit.')]),
 ('Team at songs','fix-team',[
  ('Pagkatapos mag-install, nawala ang team o songs ko.','Sa iPhone at iPad, may sariling storage ang naka-install na app, hiwalay sa Safari: buksan ang app at sumali ulit gamit ang team link (tingnan ang <a href="#iphone">iPhone o iPad</a>). Kung sa loob ng Messenger mo unang binuksan ang team link, sa Messenger lang na-save ang team: buksan ang team link sa Chrome o Safari. Hingin ang link sa editor ng team, o kopyahin ito sa Team tab ng ibang device.'),
  ('Sinasabi ng Pangaral na hindi pa sumasali sa worship team ang device na ito.','I-paste ang worship team link doon mismo, sa “O i-paste dito ang team link”, at i-tap ang Sumali.'),
  ('Binuksan ko ang team link at dalawa na ang team.','Gumawa ka ng bagong team sa halip na sumali. Sa Awitan, gamitin ang team link mula sa taong gumawa ng unang team, at alisin ang sobrang team sa device na ito sa Team › Alisin o burahin.')]),
 ('Offline, updates at screens','fix-other',[
  ('Hindi gumagana kapag walang internet.','Kailangang mabuksan nang isang beses habang may internet ang bawat app sa device na iyon para ma-save nito ang sarili. Pagkatapos, bubukas na ito offline. Kailangan pa rin ng internet ang live updates sa pagitan ng devices, ang pagsunod ng phones sa leader at ang OBS livestream link.'),
  ('Luma ang version na nakikita ko, o hindi lumalabas ang change mula sa team.','Isara nang tuluyan ang app (i-swipe palayo) at buksan ulit habang may internet. Sa computer, pindutin ang Ctrl + Shift + R (Cmd + Shift + R sa Mac) sa browser.'),
  ('Hindi bumubukas ang TV window ng Presenter.','Hinarangan ng browser ang pop-up. I-click ang icon ng blocked pop-up sa kanan ng address bar at payagan ang pop-ups para sa agapay.dunong.org. Kapag nagtanong ang Chrome o Edge kung puwedeng “manage windows on all your displays”, i-click ang Allow para diretsong mapunta sa TV ang TV window.'),
  ('Sa screen ng laptop bumubukas ang TV window, hindi sa TV.','Gawing Extend ang displays: sa Windows pindutin ang Windows key + P › Extend; sa Mac buksan ang Displays at i-off ang mirroring. Tapos i-drag ang window sa TV at i-click para mapuno ang screen.'),
  ('Walang nangyayari sa PowerPoint o PDF download ng Pangaral.','Malamang nasa loob ka ng Messenger o Facebook. Buksan ang Pangaral sa Chrome o Safari, tapos mag-download ulit.'),
  ('Hindi sumusunod sa TV o sa leader ang phones ng members.','Tingnan kung may internet ang phones, kung binuksan nila ang lineup link (hindi screenshot), at kung naka-on ang “Follow the leader”. Sa Presenter, dapat naka-on ang 📱 Phones; sa Awitan, i-tap ng leader ang 📡 Lead group.')])]
page('install-apps',
 'Paano I-install ang Awitan, Awitan Presenter at Pangaral sa Phone at Laptop · Gabay',
 'I-install ang Awitan, Awitan Presenter at Pangaral sa Android, iPhone, Windows, Mac o Chromebook nang walang Play Store. Paano buksan ang links mula sa Messenger, at ano ang gagawin kapag hindi gumagana.',
 'Paano i-install ang apps',
 'Sa Android, iPhone, Windows, Mac at Chromebook, walang Play Store at walang account. Kasama ang links mula sa Messenger at mga sagot kapag hindi gumagana.',
 'Gabay · Worship Service Suite · Version '+VERSION,
 [('android','Android'),('iphone','iPhone o iPad'),('computer','Windows, Mac, Chromebook'),('messenger','Links mula sa Messenger'),('update','Updates'),('remove','Pag-alis'),('fix-install','Kapag ayaw mag-install'),('fix-team','Team at songs'),('fix-other','Offline, updates at screens')],
 INST_FIL,IF_FIL,lang='fil',ser=cta(False))
page('install-apps',
 'How to Install Awitan, Awitan Presenter and Pangaral on Phones and Laptops · Guide',
 'Install Awitan, Awitan Presenter and Pangaral on Android, iPhone, Windows, Mac or Chromebook with no app store. How to open links from Messenger, and what to do when something is not working.',
 'How to install the apps',
 'On Android, iPhone, Windows, Mac and Chromebook, with no app store and no account. Includes links from Messenger and answers for when something is not working.',
 'Guide · Worship Service Suite · Version '+VERSION,
 [('android','Android'),('iphone','iPhone or iPad'),('computer','Windows, Mac, Chromebook'),('messenger','Links from Messenger'),('update','Updates'),('remove','Removing'),('fix-install','When it won’t install'),('fix-team','Team and songs'),('fix-other','Offline, updates and screens')],
 INST_EN,IF_EN,lang='en',ser=cta(True))


# ======================= Lyrics over the camera in OBS =======================
OBS_IMG='<figure style="margin:16px 0"><img src="/guides/img/obs-lyrics-overlay.jpg" width="1200" height="675" loading="lazy" alt="{alt}" style="width:100%;height:auto;border-radius:14px;border:1px solid var(--mat)"><figcaption class="note" style="margin-top:6px">{cap}</figcaption></figure>'
OBS_EN='''<p>Viewers at home see the worship team on camera, with the lyrics, Bible verses and sermon points along the bottom, like a TV broadcast. The church TV keeps its own big words. Both are run from one <a href="/presenter/">Awitan Presenter</a>, so the stream never falls out of step with the room.</p>
'''+OBS_IMG.format(alt='A livestream picture of a worship team with two lines of lyrics on a dark box at the bottom',cap='Sample: camera picture in OBS with the Presenter’s lyrics on top. Everything except the words is see-through.')+'''
<h2 id="need">What you need</h2>
<ul class="chk"><li><b>OBS Studio</b> (free), vMix, Streamlabs or any streaming app that can show a web page or capture a window</li><li><b>Awitan Presenter</b> running the service on the church laptop</li><li>For Way A: the Presenter using a <b>team library</b> from Awitan, and internet on both computers</li></ul>
<h2 id="way-a">Way A: OBS browser source (best)</h2>
<ol class="steps">
<li>In the Presenter, click <span class="ui">🎥 Livestream</span> and copy the link. Sending turns on by itself.</li>
<li>In OBS, open your camera scene. Click <span class="ui">+</span> under Sources › <span class="ui">Browser</span>. Paste the link as the URL, set Width <b>1920</b> and Height <b>1080</b>, click OK.</li>
<li>In the Sources list, keep the browser source <b>above</b> the camera.</li>
<li>Click a lyric slide in the Presenter. The words appear on the OBS preview about a second later. Go live as usual: Facebook or YouTube receives the camera and the lyrics as one picture.</li>
</ol>
<h2 id="way-b">Way B: green window (offline, no team)</h2>
<ol class="steps">
<li>In the Presenter, click <span class="ui">🎥 Livestream</span> › <span class="ui">Open livestream window</span>.</li>
<li>In OBS, add <span class="ui">+</span> › <span class="ui">Window Capture</span> › <b>Awitan Presenter · Livestream</b>.</li>
<li>Right-click the source › <span class="ui">Filters</span> › add <span class="ui">Chroma Key</span> (green).</li>
</ol>
<p class="note">Way B works only when OBS runs on the <b>same computer</b> as the Presenter. With two computers, use Way A.</p>
<h2 id="look">Make the words look right</h2>
<p>The livestream has its own look, separate from the TV. In the 🎥 Livestream window, with a live preview:</p>
<table class="tbl"><tr><th>Setting</th><th>Choices</th></tr>
<tr><td>Font, size, color</td><td>8 fonts, size slider, any color; bold, shadow, outline, ALL CAPS</td></tr>
<tr><td>Lines on screen</td><td>Same as each TV slide, two lines, or one line (the slide’s lines are joined, so the operator clicks the same number of times)</td></tr>
<tr><td>Place</td><td>Bottom or top, and how far from the edge</td></tr>
<tr><td>Behind the words</td><td>Wide band, box around the words, or nothing (shadow only), and how dark</td></tr>
<tr><td>Alignment</td><td>Center or left</td></tr></table>
<p class="note">For one line, set lines per slide to 2 in 🎨 Look so the letters don’t get too small.</p>
<h2 id="service">During the service</h2>
<table class="tbl"><tr><th>On the Presenter</th><th>On the livestream</th></tr>
<tr><td>Song lyrics, Bible verses, announcement and text slides</td><td>✅ Shown in the livestream look</td></tr>
<tr><td>Sermon slides from Pangaral</td><td>✅ As text (main points and verses)</td></tr>
<tr><td>Scrolling notice</td><td>✅</td></tr>
<tr><td>Black, hide words, logo screen, Stop</td><td>Words leave the stream; only the camera shows</td></tr>
<tr><td>Videos, pictures, PDF slides, countdown, QR code</td><td>❌ Not sent (see <a href="#video">videos</a>)</td></tr>
<tr><td>Song credits and the verse label</td><td>❌ Kept off the stream</td></tr></table>
<h2 id="two">Two computers, cables and internet</h2>
<ul>
<li><b>No cable is needed</b> between the Presenter computer and the OBS computer for Way A. Each just needs internet; they can even be on different Wi-Fi networks.</li>
<li><b>Data:</b> the words use about 2 MB in a 2-hour service. A 720p stream uses about 3.6 GB. The words won’t slow the stream down.</li>
<li><b>The real risk is a crowded Wi-Fi.</b> Keep the streaming computer on a cable to the router or on its own network, and check the upload speed before going live (at least about 5 Mbps for 720p).</li>
<li><b>If the internet drops,</b> the words in OBS stop changing until it returns. The church TV keeps working.</li>
<li><b>No internet at all with two computers?</b> Show the green livestream window on a second HDMI output of the Presenter computer, feed it into a capture card on the OBS computer, and use Chroma Key.</li>
</ul>
<h2 id="video">Videos on the livestream</h2>
<p>Videos play on the church TV from the laptop itself (no internet needed), but the overlay carries words only. To show a video on the stream:</p>
<ul>
<li><b>Best:</b> put the same video file on the OBS computer, add it as a <b>Media Source</b> in its own scene, and switch to that scene when the video starts on the TV. Viewers get a sharp picture and clean sound.</li>
<li><b>Same computer:</b> add a <b>Window Capture</b> of the Presenter’s TV window and Desktop Audio, and switch to it during the video.</li>
<li><b>Separate computers:</b> feed the TV’s HDMI into a capture card on the OBS computer.</li>
</ul>
<div class="tip">A video licensed for showing inside the church is not always cleared for streaming online. Facebook and YouTube may mute or block the stream.</div>
'''
OBS_FIL='''<p>Nakikita ng viewers sa bahay ang worship team sa camera, at nasa ibaba ang lyrics, Bible verses at sermon points, gaya ng TV broadcast. Malaki pa rin ang words sa TV ng church. Iisang <a href="/presenter/">Awitan Presenter</a> ang nagpapatakbo sa dalawa, kaya hindi nahuhuli ang stream sa nangyayari sa loob ng church.</p>
'''+OBS_IMG.format(alt='Larawan ng livestream ng worship team na may dalawang line ng lyrics sa madilim na box sa ibaba',cap='Halimbawa: camera sa OBS na may lyrics mula sa Presenter sa ibabaw. See-through ang lahat maliban sa words.')+'''
<h2 id="kailangan">Ano ang kailangan</h2>
<ul class="chk"><li><b>OBS Studio</b> (libre), vMix, Streamlabs o kahit anong streaming app na kayang magpakita ng web page o mag-capture ng window</li><li><b>Awitan Presenter</b> na nagpapatakbo ng service sa laptop ng church</li><li>Para sa Paraan A: Presenter na gumagamit ng <b>team library</b> mula sa Awitan, at internet sa dalawang computer</li></ul>
<h2 id="paraan-a">Paraan A: OBS browser source (pinakamaganda)</h2>
<ol class="steps">
<li>Sa Presenter, i-click ang <span class="ui">🎥 Livestream</span> at kopyahin ang link. Kusang mao-on ang pagpapadala.</li>
<li>Sa OBS, buksan ang scene ng camera. I-click ang <span class="ui">+</span> sa Sources › <span class="ui">Browser</span>. I-paste ang link sa URL, gawing <b>1920</b> ang Width at <b>1080</b> ang Height, i-click ang OK.</li>
<li>Sa listahan ng Sources, panatilihing <b>nasa itaas</b> ng camera ang browser source.</li>
<li>Mag-click ng lyric slide sa Presenter. Lalabas ang words sa preview ng OBS mga isang segundo pagkatapos. Mag-live gaya ng dati: iisang larawan ang matatanggap ng Facebook o YouTube, camera at lyrics.</li>
</ol>
<h2 id="paraan-b">Paraan B: green na window (offline, walang team)</h2>
<ol class="steps">
<li>Sa Presenter, i-click ang <span class="ui">🎥 Livestream</span> › <span class="ui">Buksan ang livestream window</span>.</li>
<li>Sa OBS, magdagdag ng <span class="ui">+</span> › <span class="ui">Window Capture</span> › <b>Awitan Presenter · Livestream</b>.</li>
<li>I-right-click ang source › <span class="ui">Filters</span> › magdagdag ng <span class="ui">Chroma Key</span> (green).</li>
</ol>
<p class="note">Gumagana lang ang Paraan B kapag nasa <b>parehong computer</b> ang OBS at ang Presenter. Kung dalawang computer, gamitin ang Paraan A.</p>
<h2 id="itsura">Ayusin ang itsura ng words</h2>
<p>May sariling itsura ang livestream, hiwalay sa TV. Sa 🎥 Livestream window, may live preview:</p>
<table class="tbl"><tr><th>Setting</th><th>Pagpipilian</th></tr>
<tr><td>Font, laki, kulay</td><td>8 fonts, slider ng laki, kahit anong kulay; bold, shadow, outline, ALL CAPS</td></tr>
<tr><td>Lines sa screen</td><td>Kapareho ng bawat slide sa TV, dalawang line, o isang line (pinagdudugtong ang lines ng slide, kaya pareho pa rin ang dami ng pindot ng operator)</td></tr>
<tr><td>Puwesto</td><td>Ibaba o itaas, at gaano kalayo sa gilid</td></tr>
<tr><td>Sa likod ng words</td><td>Malapad na band, box sa paligid ng words, o wala (shadow lang), at gaano kadilim</td></tr>
<tr><td>Alignment</td><td>Gitna o kaliwa</td></tr></table>
<p class="note">Para sa isang line, gawing 2 ang lines bawat slide sa 🎨 Look para hindi lumiit nang husto ang letters.</p>
<h2 id="service">Habang nagse-service</h2>
<table class="tbl"><tr><th>Sa Presenter</th><th>Sa livestream</th></tr>
<tr><td>Lyrics, Bible verses, announcement at text slides</td><td>✅ Lumalabas sa itsura ng livestream</td></tr>
<tr><td>Sermon slides mula sa Pangaral</td><td>✅ Bilang text (main points at verses)</td></tr>
<tr><td>Scrolling notice</td><td>✅</td></tr>
<tr><td>Black, itago ang words, logo screen, Stop</td><td>Nawawala ang words sa stream; camera na lang ang makikita</td></tr>
<tr><td>Videos, pictures, PDF slides, countdown, QR code</td><td>❌ Hindi ipinapadala (tingnan ang <a href="#video">videos</a>)</td></tr>
<tr><td>Song credits at label ng verse</td><td>❌ Hindi lumalabas sa stream</td></tr></table>
<h2 id="dalawa">Dalawang computer, cables at internet</h2>
<ul>
<li><b>Walang cable na kailangan</b> sa pagitan ng Presenter computer at OBS computer sa Paraan A. Internet lang ang kailangan ng bawat isa; puwede pa silang nasa magkaibang Wi-Fi.</li>
<li><b>Data:</b> mga 2 MB lang ang gamit ng words sa 2 oras na service. Mga 3.6 GB ang 720p na stream. Hindi pababagalin ng words ang stream.</li>
<li><b>Ang totoong panganib ay siksikang Wi-Fi.</b> Ikabit ang streaming computer sa router gamit ang cable o sa sariling network, at i-check ang upload speed bago mag-live (mga 5 Mbps man lang para sa 720p).</li>
<li><b>Kapag nawala ang internet,</b> titigil sa pagbabago ang words sa OBS hanggang bumalik ito. Tuloy pa rin ang TV ng church.</li>
<li><b>Walang internet at dalawang computer?</b> Ilabas ang green na livestream window sa pangalawang HDMI output ng Presenter computer, ipasok ito sa capture card ng OBS computer, at gamitin ang Chroma Key.</li>
</ul>
<h2 id="video">Videos sa livestream</h2>
<p>Sa laptop mismo nagpe-play ang videos sa TV ng church (walang internet na kailangan), pero words lang ang dala ng overlay. Para ipakita ang video sa stream:</p>
<ul>
<li><b>Pinakamaganda:</b> ilagay ang parehong video file sa OBS computer, idagdag bilang <b>Media Source</b> sa sariling scene, at lumipat sa scene na iyon kapag nagsimula ang video sa TV. Malinaw ang larawan at tunog para sa viewers.</li>
<li><b>Parehong computer:</b> magdagdag ng <b>Window Capture</b> ng TV window ng Presenter at Desktop Audio, at lumipat dito habang may video.</li>
<li><b>Magkaibang computer:</b> ipasok ang HDMI ng TV sa capture card ng OBS computer.</li>
</ul>
<div class="tip">Hindi laging puwedeng i-stream online ang video na lisensyado para ipakita sa loob ng church. Puwedeng i-mute o i-block ng Facebook at YouTube ang stream.</div>
'''
OBS_FAQ_EN=[
 ('Can the lyrics be only an overlay on the camera?','Yes. That is exactly what the 🎥 Livestream link does: only the words are drawn, and everything else is see-through, so the worship team shows behind them.'),
 ('Does the OBS laptop need a LAN cable, HDMI or a video switcher to the Presenter computer?','No, not for Way A. Each computer only needs internet. Way B (green window) needs OBS on the same computer as the Presenter.'),
 ('Will the lyrics eat up our internet?','No. About 2 MB for a whole service, against gigabytes for the video stream. Keep other people off the streaming computer’s Wi-Fi instead.'),
 ('Does OBS pick up everything the Presenter shows?','Only the text: lyrics, verses, sermon points, announcement slides and the scrolling notice. Videos, pictures, PDF slides and the countdown stay on the TV. For those, capture the TV window or use OBS Media Sources.'),
 ('Can the stream look different from the TV?','Yes. Font, size, color, one or two lines, top or bottom, distance from the edge and the band are set in the 🎥 Livestream window, separate from 🎨 Look.'),
 ('I added the browser source before an update. Do I need to do anything?','Right-click the browser source in OBS › Refresh cache of current page, once.'),
 ('Is the livestream link safe to give the OBS operator?','Yes. It shows only the words on the TV and cannot open or change anything.')]
OBS_FAQ_FIL=[
 ('Puwede bang overlay lang sa camera ang lyrics?','Oo. Iyan mismo ang ginagawa ng 🎥 Livestream link: words lang ang iginuguhit, at see-through ang lahat ng iba, kaya nakikita ang worship team sa likod nila.'),
 ('Kailangan bang may LAN cable, HDMI o video switcher ang OBS laptop papunta sa Presenter computer?','Hindi, sa Paraan A. Internet lang ang kailangan ng bawat computer. Kailangan ng Paraan B (green na window) na nasa parehong computer ang OBS at Presenter.'),
 ('Uubusin ba ng lyrics ang internet namin?','Hindi. Mga 2 MB lang sa buong service, kumpara sa gigabytes para sa video stream. Mas mabuting ilayo ang ibang tao sa Wi-Fi ng streaming computer.'),
 ('Nakukuha ba ng OBS ang lahat ng ipinapakita ng Presenter?','Text lang: lyrics, verses, sermon points, announcement slides at scrolling notice. Sa TV lang ang videos, pictures, PDF slides at countdown. Para sa mga iyon, i-capture ang TV window o gumamit ng Media Source sa OBS.'),
 ('Puwede bang iba ang itsura ng stream sa TV?','Oo. Sa 🎥 Livestream window inaayos ang font, laki, kulay, isa o dalawang line, itaas o ibaba, layo sa gilid at band, hiwalay sa 🎨 Look.'),
 ('Nadagdag ko ang browser source bago ang update. May kailangan ba akong gawin?','I-right-click ang browser source sa OBS › Refresh cache of current page, isang beses.'),
 ('Ligtas bang ibigay sa OBS operator ang livestream link?','Oo. Words lang ng nasa TV ang ipinapakita nito at wala itong nabubuksan o nababago.')]
page('obs-lyrics-overlay',
 'Libreng Lyrics Overlay sa OBS para sa Church Livestream (Awitan Presenter) · Gabay',
 'Ilagay ang lyrics, Bible verses at sermon points sa ibaba ng camera sa OBS, vMix o Streamlabs, kasabay ng TV ng church. Libre, walang install. Setup, itsura, dalawang computer, internet at videos.',
 'Lyrics sa ibabaw ng camera sa OBS',
 'Libreng lyrics overlay para sa livestream ng church, kasabay ng TV, mula sa Awitan Presenter.',
 'Gabay · Worship Service Suite · Version '+VERSION,
 [('kailangan','Ano ang kailangan'),('paraan-a','Paraan A: browser source'),('paraan-b','Paraan B: green na window'),('itsura','Itsura ng words'),('service','Habang nagse-service'),('dalawa','Dalawang computer at internet'),('video','Videos'),('faq','FAQ')],
 OBS_FIL,OBS_FAQ_FIL,lang='fil',ser=cta(False,'presenter'))
page('obs-lyrics-overlay',
 'Free OBS Lyrics Overlay for Church Livestreams (Awitan Presenter) · Guide',
 'Put the lyrics, Bible verses and sermon points low on the camera picture in OBS, vMix or Streamlabs, in step with the church TV. Free, no install. Setup, look, two computers, internet and videos.',
 'Lyrics over the camera in OBS',
 'A free lyrics overlay for your church livestream, in step with the TV, from Awitan Presenter.',
 'Guide · Worship Service Suite · Version '+VERSION,
 [('need','What you need'),('way-a','Way A: browser source'),('way-b','Way B: green window'),('look','The look of the words'),('service','During the service'),('two','Two computers and internet'),('video','Videos'),('faq','FAQ')],
 OBS_EN,OBS_FAQ_EN,lang='en',ser=cta(True,'presenter'))

# ======================= Mobile data: how much the apps use =======================
# Numbers measured on version 1.1.1 (December 8, 2026) in Chrome, counting every download and upload with
# the extra bytes each request carries, then rounded up. The measuring setup is described in the guide.
DATA_EN=f"""
<p><b>The short answer:</b> each app downloads itself once. After that, the songs, lineups, sermon slides and Bibles stay on the phone or laptop, and reading, scrolling, transposing and showing them on the TV use <b>no data at all</b>. Data is used only for three things: the first open, the changes your team makes, and phones following the TV live.</p>
<h2 id="sunday">A typical Sunday, in numbers</h2>
<table class="tbl"><tr><th>Who</th><th>The first time</th><th>A usual Sunday after that</th></tr>
<tr><td>📱 A member following the lineup on a phone</td><td>about 1.3 MB</td><td>about 0.5 MB</td></tr>
<tr><td>🎵 Song leader or musician with Awitan (team of 100 songs)</td><td>about 1 MB</td><td>under 0.3 MB</td></tr>
<tr><td>📺 Church laptop with Awitan Presenter, 2 hours, phones following</td><td>about 1 MB, plus about 1.2 MB for each Bible version used in the Bible tab</td><td>under 1 MB</td></tr>
<tr><td>📖 Pastor making slides in Pangaral</td><td>about 2 MB, plus about 1.2 MB for each Bible version used</td><td>a few KB</td></tr>
</table>
<p class="tip">1 MB is 1,000 KB. For a sense of size: the whole 100-song library of a church downloads as about 50 KB, the size of one small photo.</p>
<h2 id="stays">Once it is loaded, it stays on the device</h2>
<p>The apps work like a songbook you carry: the first time, the pages are printed onto your phone or laptop. These use <b>no data</b>, with or without signal:</p>
<ul>
<li><b>Awitan:</b> opening songs, chords, Key and Capo, Lyrics only, Auto-scroll, font size, search, Print or save as PDF, and Copy as text for Messenger.</li>
<li><b>Awitan Presenter:</b> showing on the TV, next slide, the clicker, black screen and logo, the look of the slides, the stage screen, videos and PDF slides from the laptop, and Bible verses once that version is saved.</li>
<li><b>Pangaral:</b> reading the sermon file, finding the verses, making the slides, downloading PowerPoint and PDF, and showing them.</li>
<li><b>Members’ phones:</b> scrolling and zooming the lineup, and opening it again later.</li>
</ul>
<p>With no signal at all, everything already on the device keeps working, and changes wait on the device until the signal returns. See <a href="/guides/en/worship-service-suite/#nosignal">No signal on Sunday?</a></p>
<h2 id="awitan">Awitan</h2>
<table class="tbl"><tr><th>What you do</th><th>Data used</th></tr>
<tr><td>First open on this phone or computer</td><td>about 1 MB, once. It includes the 65 built-in hymns and what Awitan needs to open without signal.</td></tr>
<tr><td>Each open after that</td><td>about 5 KB, to check for a newer version. None without signal.</td></tr>
<tr><td>Joining a team (the team’s songs come in)</td><td>about 0.5 KB per song, once: 100 songs ≈ 50 KB, 500 songs ≈ 250 KB</td></tr>
<tr><td>A song or lineup someone changed</td><td>1 to 2 KB each</td></tr>
<tr><td>Awitan left open on the screen with a team</td><td>about 0.25 MB per hour (a tiny “anything new?” every 22 seconds). None when the screen is off or another app is in front.</td></tr>
<tr><td>A song PDF</td><td>the size of the PDF file, once on each device</td></tr>
<tr><td>Free songs (Awitan Library)</td><td>a few KB for the list; about 0.5 KB for each song you add</td></tr>
<tr><td>Reading a screenshot or photo of lyrics</td><td>about 4.5 MB the first time only, for the text reader. Best done on Wi-Fi.</td></tr>
<tr><td>Follow the leader or Lead group</td><td>about 2 KB for each slide change</td></tr>
</table>
<h2 id="presenter">Awitan Presenter</h2>
<table class="tbl"><tr><th>What you do</th><th>Data used</th></tr>
<tr><td>First open on the church laptop</td><td>about 0.8 MB, once, plus the team’s songs (about 0.5 KB each)</td></tr>
<tr><td>Each open after that</td><td>about 10 KB</td></tr>
<tr><td>Open during the service with nothing changing</td><td>about 0.3 MB per hour</td></tr>
<tr><td>A lyric fix or lineup change from Awitan</td><td>1 to 2 KB each. Lineups appear by themselves: there is nothing to send.</td></tr>
<tr><td>Sermon slides sent from Pangaral</td><td>about 5 KB for a 25-slide sermon</td></tr>
<tr><td>Phones and the livestream following the TV</td><td>about 1 KB sent by the laptop for each slide change</td></tr>
<tr><td>Bible tab</td><td>about 1.2 MB the first time each version is used, once. Pangaral on the same laptop and browser uses the same saved copy.</td></tr>
<tr><td>Pictures put in the lineup</td><td>up to about 170 KB each. They are made small so the team’s other Presenter laptops get them too.</td></tr>
<tr><td>Videos and PDF slides in the Media tab, the TV window, the stage screen</td><td>none: they stay on the laptop and go to the TV through the cable</td></tr>
</table>
<h2 id="pangaral">Pangaral</h2>
<table class="tbl"><tr><th>What you do</th><th>Data used</th></tr>
<tr><td>First open</td><td>about 2 MB, once: the letters for the slide styles and the PowerPoint and PDF makers</td></tr>
<tr><td>Each open after that</td><td>about 1 KB</td></tr>
<tr><td>A Bible version, the first time it is used</td><td>About 1.2 to 1.4 MB for each version, once each. “Save all 7 Bibles for offline” is about 9 MB in all.</td></tr>
<tr><td>Uploading the sermon, finding verses, making slides, PowerPoint and PDF downloads</td><td>none: it all happens on the device</td></tr>
<tr><td>NKJV or other verses typed or pasted in italics</td><td>none</td></tr>
<tr><td>Send to Awitan Presenter</td><td>about 5 KB for a 25-slide sermon</td></tr>
</table>
<h2 id="phones">Members’ phones (the lineup link)</h2>
<table class="tbl"><tr><th>What the member does</th><th>Data used</th></tr>
<tr><td>Opens the lineup link the first time</td><td>about 0.8 MB, once. This also saves what the link needs to open later without signal.</td></tr>
<tr><td>Opens it again</td><td>about 5 KB</td></tr>
<tr><td>Keeps it on the screen before the service starts</td><td>about 0.2 MB per hour</td></tr>
<tr><td>Follows the TV during the service</td><td>about 2 KB for each slide change, about 0.3 to 0.5 MB for a whole service</td></tr>
<tr><td>Turns the screen off or switches to another app</td><td>none</td></tr>
</table>
<h2 id="save">Ways to use even less</h2>
<ul>
<li><b>Open each app once on Wi-Fi</b> (at home or at church) before Sunday. That first open is the biggest download, and after it the app opens even without signal.</li>
<li>In Pangaral, tap <b>Save all 7 Bibles for offline</b> on Wi-Fi.</li>
<li><b>Send the lineup link on Saturday</b>, so members open it on home Wi-Fi. On Sunday it opens from the saved copy and uses only a little data to follow the TV.</li>
<li>Read the first screenshot of lyrics in Awitan on Wi-Fi, because the text reader downloads that first time.</li>
<li>Members with very little data can read the words right in the group chat: the song leader pastes them with <b>Copy as text for Messenger</b> (lineup › ⋯).</li>
<li><b>Do not clear the browser’s data</b> for the apps. It removes the saved copy, so everything downloads again, and the team link has to be opened again on that device.</li>
</ul>
<h2 id="how">How we measured</h2>
<p>We measured version {VERSION} in December 2026 in Chrome, on a test copy of the apps and the team server that behaves like the real ones, counting every download and upload along with the extra bytes that travel with each request. The team had 100 songs, 4 lineups and a 25-slide sermon. The numbers above are rounded up, so your phone will usually show the same or a little less. Phones and browsers count data a little differently, and a new version of the apps downloads its changed files once (usually under 0.3 MB).</p>
"""
DATA_FIL=f"""
<p><b>Maikling sagot:</b> isang beses lang nagda-download ang bawat app. Pagkatapos noon, nasa phone o laptop na ang songs, lineups, sermon slides at Bibles, at <b>walang data na nagagamit</b> sa pagbasa, pag-scroll, pag-transpose at pagpapakita nito sa TV. Sa tatlong bagay lang gumagamit ng data: ang unang bukas, ang changes na ginagawa ng team ninyo, at ang phones na sumusunod sa TV habang live.</p>
<h2 id="linggo">Isang karaniwang Linggo, sa numero</h2>
<table class="tbl"><tr><th>Sino</th><th>Sa unang beses</th><th>Sa karaniwang Linggo pagkatapos</th></tr>
<tr><td>📱 Member na sumusunod sa lineup sa phone</td><td>mga 1.3 MB</td><td>mga 0.5 MB</td></tr>
<tr><td>🎵 Song leader o musician na gumagamit ng Awitan (team na may 100 songs)</td><td>mga 1 MB</td><td>kulang sa 0.3 MB</td></tr>
<tr><td>📺 Laptop ng church na may Awitan Presenter, 2 oras, may phones na sumusunod</td><td>mga 1 MB, dagdag ang mga 1.2 MB sa bawat Bible version na ginamit sa Bible tab</td><td>kulang sa 1 MB</td></tr>
<tr><td>📖 Pastor na gumagawa ng slides sa Pangaral</td><td>mga 2 MB, dagdag ang mga 1.2 MB sa bawat Bible version na ginamit</td><td>ilang KB lang</td></tr>
</table>
<p class="tip">Ang 1 MB ay 1,000 KB. Para may ideya: ang buong library ng church na may 100 songs ay mga 50 KB lang i-download, kasinlaki ng isang maliit na picture.</p>
<h2 id="naka-save">Kapag nabuksan na, nasa device na ito</h2>
<p>Parang songbook na dala-dala ang apps: sa unang beses, naiimprenta ang pages sa phone o laptop ninyo. <b>Walang data</b> ang mga ito, may signal man o wala:</p>
<ul>
<li><b>Awitan:</b> pagbukas ng songs, chords, Key at Capo, Lyrics only, Auto-scroll, laki ng font, search, Print o i-save bilang PDF, at Kopyahin bilang text para sa Messenger.</li>
<li><b>Awitan Presenter:</b> pagpapakita sa TV, next slide, ang clicker, black screen at logo, ang itsura ng slides, ang stage screen, videos at PDF slides mula sa laptop, at Bible verses kapag naka-save na ang version na iyon.</li>
<li><b>Pangaral:</b> pagbasa ng sermon file, paghanap ng verses, paggawa ng slides, pag-download ng PowerPoint at PDF, at pagpapakita nito.</li>
<li><b>Phones ng members:</b> pag-scroll at pag-zoom ng lineup, at pagbukas ulit nito mamaya.</li>
</ul>
<p>Kahit walang signal, gumagana pa rin ang lahat ng nasa device na, at naghihintay sa device ang changes hanggang bumalik ang signal. Tingnan ang <a href="/guides/worship-service-suite/#walang-signal">Walang signal sa Linggo?</a></p>
<h2 id="awitan">Awitan</h2>
<table class="tbl"><tr><th>Ginagawa mo</th><th>Data na nagagamit</th></tr>
<tr><td>Unang bukas sa phone o computer na ito</td><td>mga 1 MB, isang beses. Kasama na rito ang 65 hymns na built-in at ang kailangan ng Awitan para bumukas kahit walang signal.</td></tr>
<tr><td>Bawat bukas pagkatapos noon</td><td>mga 5 KB, para tingnan kung may bagong version. Wala kapag walang signal.</td></tr>
<tr><td>Pagsali sa team (papasok ang songs ng team)</td><td>mga 0.5 KB bawat song, isang beses: 100 songs ≈ 50 KB, 500 songs ≈ 250 KB</td></tr>
<tr><td>Song o lineup na binago ng iba</td><td>1 hanggang 2 KB bawat isa</td></tr>
<tr><td>Nakabukas ang Awitan sa screen habang may team</td><td>mga 0.25 MB bawat oras (maliit na “may bago ba?” bawat 22 segundo). Wala kapag patay ang screen o ibang app ang nasa harap.</td></tr>
<tr><td>PDF ng song</td><td>kung gaano kalaki ang PDF file, isang beses sa bawat device</td></tr>
<tr><td>Libreng songs (Awitan Library)</td><td>ilang KB para sa listahan; mga 0.5 KB sa bawat song na idinagdag</td></tr>
<tr><td>Pagbasa ng screenshot o picture ng lyrics</td><td>mga 4.5 MB sa unang beses lang, para sa pambasa ng text. Mas mabuting gawin sa Wi-Fi.</td></tr>
<tr><td>Follow the leader o Lead group</td><td>mga 2 KB sa bawat palit ng slide</td></tr>
</table>
<h2 id="presenter">Awitan Presenter</h2>
<table class="tbl"><tr><th>Ginagawa mo</th><th>Data na nagagamit</th></tr>
<tr><td>Unang bukas sa laptop ng church</td><td>mga 0.8 MB, isang beses, dagdag ang songs ng team (mga 0.5 KB bawat isa)</td></tr>
<tr><td>Bawat bukas pagkatapos noon</td><td>mga 10 KB</td></tr>
<tr><td>Nakabukas habang service at walang nagbabago</td><td>mga 0.3 MB bawat oras</td></tr>
<tr><td>Lyric fix o pagbabago sa lineup mula sa Awitan</td><td>1 hanggang 2 KB bawat isa. Kusang lumalabas ang lineups: walang kailangang ipadala.</td></tr>
<tr><td>Sermon slides na ipinadala mula sa Pangaral</td><td>mga 5 KB para sa sermon na may 25 slides</td></tr>
<tr><td>Phones at livestream na sumusunod sa TV</td><td>mga 1 KB na ipinapadala ng laptop sa bawat palit ng slide</td></tr>
<tr><td>Bible tab</td><td>mga 1.2 MB sa unang gamit ng bawat version, isang beses. Iisang naka-save na kopya ang gamit ng Pangaral sa parehong laptop at browser.</td></tr>
<tr><td>Pictures na inilagay sa lineup</td><td>hanggang mga 170 KB bawat isa. Pinaliliit ito para makuha rin ng ibang Presenter laptops ng team.</td></tr>
<tr><td>Videos at PDF slides sa Media tab, ang TV window, ang stage screen</td><td>wala: nananatili sa laptop at dumadaan sa cable papunta sa TV</td></tr>
</table>
<h2 id="pangaral">Pangaral</h2>
<table class="tbl"><tr><th>Ginagawa mo</th><th>Data na nagagamit</th></tr>
<tr><td>Unang bukas</td><td>mga 2 MB, isang beses: ang letters para sa itsura ng slides at ang gumagawa ng PowerPoint at PDF</td></tr>
<tr><td>Bawat bukas pagkatapos noon</td><td>mga 1 KB</td></tr>
<tr><td>Bible version, sa unang gamit nito</td><td>Mga 1.2 hanggang 1.4 MB sa bawat version, isang beses bawat isa. Mga 9 MB lahat ang “I-save ang 7 Bible para sa offline”.</td></tr>
<tr><td>Pag-upload ng sermon, paghanap ng verses, paggawa ng slides, pag-download ng PowerPoint at PDF</td><td>wala: sa device mismo ginagawa ang lahat</td></tr>
<tr><td>NKJV o ibang verses na tinype o pinaste nang naka-italic</td><td>wala</td></tr>
<tr><td>Ipadala sa Awitan Presenter</td><td>mga 5 KB para sa sermon na may 25 slides</td></tr>
</table>
<h2 id="phones">Phones ng members (ang lineup link)</h2>
<table class="tbl"><tr><th>Ginagawa ng member</th><th>Data na nagagamit</th></tr>
<tr><td>Unang bukas ng lineup link</td><td>mga 0.8 MB, isang beses. Sine-save din nito ang kailangan ng link para bumukas mamaya kahit walang signal.</td></tr>
<tr><td>Binuksan ulit</td><td>mga 5 KB</td></tr>
<tr><td>Nakabukas sa screen bago magsimula ang service</td><td>mga 0.2 MB bawat oras</td></tr>
<tr><td>Sumusunod sa TV habang service</td><td>mga 2 KB sa bawat palit ng slide, mga 0.3 hanggang 0.5 MB sa buong service</td></tr>
<tr><td>Pinatay ang screen o lumipat sa ibang app</td><td>wala</td></tr>
</table>
<h2 id="tipid">Paano pa makakatipid</h2>
<ul>
<li><b>Buksan nang isang beses ang bawat app sa Wi-Fi</b> (sa bahay o sa church) bago mag-Linggo. Ang unang bukas ang pinakamalaking download, at pagkatapos noon bumubukas na ang app kahit walang signal.</li>
<li>Sa Pangaral, i-tap ang <b>I-save ang 7 Bible para sa offline</b> habang naka-Wi-Fi.</li>
<li><b>Ipadala ang lineup link sa Sabado</b>, para mabuksan ito ng members sa Wi-Fi sa bahay. Sa Linggo, bubukas ito mula sa naka-save na kopya at kaunting data na lang ang gagamitin sa pagsunod sa TV.</li>
<li>Basahin sa Wi-Fi ang unang screenshot ng lyrics sa Awitan, dahil sa unang beses nagda-download ang pambasa ng text.</li>
<li>Puwedeng basahin ng members na kaunti lang ang data ang lyrics mismo sa group chat: ipe-paste ito ng song leader gamit ang <b>Kopyahin bilang text para sa Messenger</b> (lineup › ⋯).</li>
<li><b>Huwag i-clear ang browser data</b> ng apps. Nabubura nito ang naka-save na kopya, kaya magda-download ulit ang lahat, at kailangang buksan ulit ang team link sa device na iyon.</li>
</ul>
<h2 id="paano">Paano namin sinukat</h2>
<p>Sinukat namin ang version {VERSION} noong Disyembre 2026 sa Chrome, sa test copy ng apps at ng team server na kumikilos gaya ng totoo, at binilang ang bawat download at upload kasama ang dagdag na bytes na sumasabay sa bawat request. May 100 songs, 4 na lineups at sermon na may 25 slides ang team. Inakyat namin ang numbers sa itaas, kaya karaniwang pareho o mas kaunti ang makikita sa phone ninyo. Medyo magkakaiba ang pagbilang ng data ng bawat phone at browser, at isang beses lang nagda-download ang bagong version ng apps ng files na nagbago (karaniwang kulang sa 0.3 MB).</p>
"""
DATA_FAQ_EN=[
 ('Does the TV use data?','No. The TV window is drawn by the church laptop and goes to the TV through the HDMI cable. Only the laptop talks to the team server, and only for changes.'),
 ('Does keeping an app open use data?','A little, only while it is on the screen and joined to a team: it asks the team server “anything new?” about every 22 seconds, about 0.2 to 0.3 MB per hour. With the screen off or another app in front, it stops asking.'),
 ('Do updates of the apps use data?','When we release a new version, each app downloads only the files that changed, once, usually under 0.3 MB. The songs, lineups and Bibles already saved are kept.'),
]
DATA_FAQ_FIL=[
 ('Gumagamit ba ng data ang TV?','Hindi. Ang laptop ng church ang gumuguhit ng TV window at dumadaan ito sa HDMI cable papunta sa TV. Ang laptop lang ang kumakausap sa team server, at para lang sa changes.'),
 ('Gumagamit ba ng data kapag nakabukas lang ang app?','Kaunti, habang nasa screen lang ito at kasali sa team: nagtatanong ito sa team server ng “may bago ba?” mga bawat 22 segundo, mga 0.2 hanggang 0.3 MB bawat oras. Kapag patay ang screen o ibang app ang nasa harap, tumitigil ito.'),
 ('Gumagamit ba ng data ang updates ng apps?','Kapag may bagong version, ang files lang na nagbago ang dina-download ng bawat app, isang beses, karaniwang kulang sa 0.3 MB. Naiiwan ang songs, lineups at Bibles na naka-save na.'),
]
page('mobile-data',
 'Gaano Kalaking Data ang Nagagamit ng Awitan, Awitan Presenter at Pangaral',
 'Ilang MB ang unang bukas ng bawat app, ang isang karaniwang Linggo, at bakit walang data ang pagbasa at pagpapakita kapag nabuksan na ang songs at slides. May tips para makatipid.',
 'Gaano kalaking data ang nagagamit ng apps?',
 'Isang beses lang nagda-download ang bawat app. Pagkatapos noon, walang data ang pagbasa at pagpapakita ng songs at slides.',
 'Gabay · Worship Service Suite · Version '+VERSION,
 [('linggo','Isang karaniwang Linggo'),('naka-save','Nasa device na'),('awitan','Awitan'),('presenter','Awitan Presenter'),('pangaral','Pangaral'),('phones','Phones ng members'),('tipid','Paano makakatipid'),('faq','Mga tanong')],
 DATA_FIL,DATA_FAQ_FIL,lang='fil',ser=cta(False))
page('mobile-data',
 'How Much Mobile Data Awitan, Awitan Presenter and Pangaral Use',
 'How many MB each app uses on the first open and on a usual Sunday, and why reading and showing songs and slides use no data once they are loaded. With tips to use even less.',
 'How much mobile data do the apps use?',
 'Each app downloads itself once. After that, reading and showing the songs and slides use no data.',
 'Guide · Worship Service Suite · Version '+VERSION,
 [('sunday','A typical Sunday'),('stays','It stays on the device'),('awitan','Awitan'),('presenter','Awitan Presenter'),('pangaral','Pangaral'),('phones','Members’ phones'),('save','Use even less'),('faq','Questions')],
 DATA_EN,DATA_FAQ_EN,lang='en',ser=cta(True))

# ======================= 3. Awitan Presenter FAQ =======================
P_EN=[
 ('Getting started','start',[
 ('Does the Presenter use a lot of data?','No. The first open downloads about 0.8 MB, and during the service it uses about 0.3 MB per hour, plus about 1 KB for each slide change when phones follow. The TV, videos and PDF slides use none. Details: <a href="/guides/en/mobile-data/">How much mobile data the apps use</a>.'),
  ('What do we need to use Awitan Presenter?','A laptop connected to the TV or projector with an HDMI cable, and Chrome, Edge or Safari. Nothing to install and no sign-up. On Windows press Win + P and choose Extend; on a Mac, don’t mirror the displays.'),
  ('Do we need Awitan to use the Presenter?','For songs, yes: the songs and lineups come from Awitan. Without songs, the Presenter still shows Bible verses, announcements, a countdown, a scrolling notice, pictures, videos and PDF slides.'),
  ('How do we connect the Presenter to our team?','In Awitan, open the Team tab and copy the link under “Lyrics on the church TV”, then open it on the church laptop. Or, in the Presenter, choose “+ Add a team library…” at the top left and paste the team link.'),
  ('Which link should the church laptop use? Can I share our Presenter link?','Use the Presenter link from Awitan › Team, in the “Lyrics on the church TV” card. It carries the worship team link, even when copied from the editor’s phone: it can show and fix lineups and fix typos, but cannot change the team or its links. Send it only to your media volunteers, never to a public group. Members get the lineup link or the QR code. See <a href="/guides/en/awitan-team-links/#three">the same links in all three apps</a>.'),
  ('Can the media volunteer add a new song in the Presenter?','Not yet. Songs are added in Awitan and show up in the Presenter within seconds. In the Presenter you can search songs, show one that isn’t in the lineup, add, move or remove lineup items, and fix a typo in a song’s words (Edit slides).'),
  ('Can I use it without a team, on one laptop?','Yes. If the songs are in Awitan on that same laptop, choose “This laptop (Awitan)” at the top left. Live updates from other phones need a team.'),
  ('Does it work without internet?','Yes, once it was opened with internet on that laptop. The team’s songs are kept on the laptop, and media files are stored there too. Updates from the worship team come in when the internet is back.'),
 ]),
 ('During the service','service',[
  ('How do I put the words on the TV?','Click “Open TV screen” and move the window to the TV (Chrome and Edge can do this for you). Click a song in the lineup, then click a slide. Use the arrow keys or a clicker to go on; at the last slide, Next goes to the next song.'),
  ('What if the song leader changes a word or the order during the service?','The change comes in within a few seconds, even on the slide that is on the TV. The TV stays on the same part of the song.'),
  ('How do I take everything off the TV quickly?','Click Stop (or press X). The words, video and picture leave the TV and only the background stays. Phones stop following, and the livestream clears too. Click any slide to go live again.'),
  ('How do members follow on their phones?','Click 📱 Phones for the lineup link and its QR code, and show the QR code on the TV if you like. Opening 📱 Phones also turns on “Phones follow the TV”: their phones highlight the part on the TV, for songs and for sermon slides. Bible verses, announcements and media show on the TV only.'),
  ('How do I send the lineup from Awitan to the Presenter?','You don’t. Awitan and Awitan Presenter share one team library, so the songs and lineups are the same in both. A lineup made or changed in Awitan appears in the Presenter by itself within seconds. The Presenter only needs the team link once (library menu › Add a team library).'),
  ('How do I show the sermon slides?','The pastor sends them from Pangaral into the lineup. They appear as “📖” and the sermon title, between the songs. Click it like a song. If the pastor sends again after a fix, the new slides come in by themselves.'),
  ('Can the sermon slides look like the songs?','Yes. Open Look › Sermon slides and choose “Same look as the songs”. With the Bottom (livestream) position, sermon slides always use the songs’ look.'),
  ('Is there a screen for the singers and band?','Yes. Click “Stage screen” and put it on a second monitor or TV facing the stage. It shows the chords in the lineup’s key, the next part, a clock and messages you send, like “Repeat chorus”.'),
 ]),
 ('Slides, media and look','media',[
  ('Can we show a PowerPoint or Canva presentation?','Save it as a PDF first, then add the PDF in the Media tab. Every page becomes a slide. Photos and videos (MP4) can be added there too, and they stay on the laptop.'),
  ('Can we change the font, colors and background?','Yes, in Look: font, size, color, shadow, outline, capital letters, alignment and position, backgrounds from the list or your own picture or video, and the change between slides (fade, cut or slide).'),
  ('A song’s lines break badly on the TV. Can I fix it?','Yes. Open the song and click Edit slides. Each part is a text box: every line is one line on the TV, Enter splits a line, Backspace at the start of a line joins it to the one above, and an empty line starts a new slide. A− A+ beside each slide make it smaller or bigger. Line and slide changes stay on that laptop; Automatic goes back to normal.'),
  ('Can I fix a typo from the Presenter, even during the service?','Yes. In Edit slides, type over the wrong word. When you stop typing (or click outside the box), the fix is saved to the song for the whole team: Awitan, the TV, phones and the livestream, with the chords kept on their words. This needs the editor or worship team link; a small group link can change lines and slides only.'),
  ('A+ stops making the words bigger. Why?','The words already fill the screen. A+ keeps growing a slide by wrapping long lines onto more lines, and stops when nothing can grow any more, with a message. Press 0 to go back to normal size.'),
  ('We livestream the service. Can the lyrics go on the camera picture in OBS or vMix?','Yes, and the church TV keeps its normal look. Click 🎥 Livestream. Copy the link into an OBS Browser source (1920 × 1080) for see-through lyrics, or open the green livestream window and capture it with a Chroma Key filter (works offline). Only the words go to the stream, in their own look (one or two lines, top or bottom, band); Black and hiding the words clear it too. See <a href="/guides/en/obs-lyrics-overlay/">Lyrics over the camera in OBS</a>.'),
  ('Which keys and clickers work?','→, Space and Page Down go forward; ← and Page Up go back. B shows a black screen, H hides the words, L shows the logo screen, C goes to the chorus, and 1 to 9 jump to a part. Most presentation clickers send these keys.'),
  ('Can announcements, a countdown or a poster go in the lineup?','Yes, with a team library. In the More tab, click ＋ beside an announcement or sermon slides; for the countdown, click ＋ Put in the lineup; for a picture, click ＋ beside it in the Media tab. Presenter asks which lineup (today’s, a coming one or a past one), and adds it at the bottom: drag it to its place, for example the countdown before the first song and the announcements after the offering. Then Next and the next-item button go through the whole service. Announcements are saved in the team library, so every Presenter laptop of the team has them. A picture is made smaller and travels with the lineup, so another laptop shows it too. PDF slides and videos stay on the laptop that has them.'),
  ('Can we keep sermon slides for later, or move them to another lineup?','Yes. Every sermon sent from Pangaral stays in the team’s list under More › Sermon slides, even after it leaves a lineup, newest first, with a search box. Click ＋ beside one to put it in any lineup later. To move slides, an announcement, a countdown or a picture from one lineup to another, click ⇄ on its row in the Lineup tab and pick the other lineup; Undo puts it back.'),
  ('Can announcements loop by themselves before the service?','Yes. Put something on the TV and click ⟳ above the Live slides: the slides change by themselves and start over. To loop several things as one set (announcements, posters, the countdown), click a row in the Lineup tab and mark it with ⟳, then click ⟳ Start the loop above the lineup. Click ▾ beside ⟳ to set the seconds per slide, a time to stop (for example 9:00), and whether the next lineup item should then go on the TV. The loop stops when you press Next or Back, click a slide, or put a song on the TV, so it never runs over the worship.'),
  ('How do I delete an announcement, sermon slides or media?','Click 🗑 beside it: announcements and sermon slides in the More tab, pictures, PDF slides and videos in the Media tab. The Presenter asks first. Deleting an announcement or sermon slides removes them for the whole team and from the lineups that use them. To take a countdown or picture out of one lineup, click ✕ on its row in the Lineup tab.'),
 ]),
 ('More questions and comparisons','more',[
  ('Can the song title and writer show on the first slide?','Yes, and they do by default, small at the bottom of the first slide (with the CCLI number if the song has one). To hide them, untick “Song title and writer on the first slide” in 🎨 Look. “Show the part name (Verse, Chorus)” is there too.'),
  ('Can I choose where a slide breaks?','Yes. Open the song and click ✂ Edit slides. Use ✂ New slide here, Join with the slide above, or Back to automatic. These cuts are for the TV on this laptop; the song in Awitan stays as written.'),
  ('Can the words be in capital letters or bold?','Yes. In 🎨 Look, tick ALL CAPITAL LETTERS or Bold.'),
  ('Can I control a video’s sound and start it over?','Yes. While a video is on the TV, use Play or Pause, From the start, Repeat and Volume. If the TV plays it with no sound, click the TV window once.'),
  ('How do I change how slides change (fade, cut)?','In 🎨 Look › Slides, choose Fade, Cut (instant) or Slide, and the speed. See <a href="/guides/en/slide-transitions-church-tv/">slide transitions</a>.'),
  ('Why use Awitan Presenter instead of PowerPoint for lyrics?','No slides to type each week: the lineup from Awitan becomes the slides, a fix on a phone reaches the TV in seconds, phones and the livestream follow, and the song leader can change the order live. PowerPoint and Canva files can still be shown as PDF slides.'),
  ('How does it compare with ProPresenter, EasyWorship, OpenLP or Quelea?','Those are installed programs, some paid. Awitan Presenter is free and runs in the browser on any laptop, shares the songs with the team’s phones, and is simpler for volunteers. See <a href="/guides/en/quelea-openlp-alternative/">Awitan Presenter, Quelea, OpenLP or ProPresenter?</a>.'),
 ]),
]
P_FIL=[
 ('Pagsisimula','simula',[
 ('Malakas ba sa data ang Presenter?','Hindi. Mga 0.8 MB ang unang bukas, at mga 0.3 MB bawat oras habang service, dagdag ang mga 1 KB sa bawat palit ng slide kapag may phones na sumusunod. Walang data ang TV, videos at PDF slides. Detalye: <a href="/guides/mobile-data/">Gaano kalaking data ang nagagamit ng apps</a>.'),
  ('Ano ang kailangan para gamitin ang Awitan Presenter?','Laptop na nakakabit sa TV o projector gamit ang HDMI cable, at Chrome, Edge o Safari. Walang ii-install at walang sign-up. Sa Windows, pindutin ang Win + P at piliin ang Extend; sa Mac, huwag i-mirror ang displays.'),
  ('Kailangan ba ng Awitan para magamit ang Presenter?','Para sa songs, oo: galing sa Awitan ang songs at lineups. Kahit walang songs, kaya pa ring ilabas ng Presenter ang Bible verses, announcements, countdown, scrolling notice, pictures, videos at PDF slides.'),
  ('Paano ikakabit ang Presenter sa team namin?','Sa Awitan, buksan ang Team tab at kopyahin ang link sa ilalim ng “Lyrics sa TV ng church”, tapos buksan ito sa laptop ng church. O kaya, sa Presenter, piliin ang “+ Magdagdag ng team library…” sa kaliwang itaas at i-paste ang team link.'),
  ('Aling link ang gagamitin ng laptop ng church? Puwede ko bang i-share ang Presenter link namin?','Gamitin ang Presenter link mula sa Awitan › Team, sa card na “Lyrics sa TV ng church”. Worship team link ang dala nito, kahit kinopya sa phone ng editor: kaya nitong ipakita at ayusin ang lineups at ayusin ang typos, pero hindi nito mababago ang team o ang links nito. Sa media volunteers lang ito ipadala, hindi sa public group. Sa members, lineup link o QR code. Tingnan ang <a href="/guides/awitan-team-links/#tatlo">iisang links sa tatlong app</a>.'),
  ('Puwede bang magdagdag ng bagong song ang media volunteer sa Presenter?','Hindi pa. Sa Awitan dinadagdag ang songs at lumalabas sa Presenter sa loob ng ilang segundo. Sa Presenter, puwedeng maghanap ng songs, magpakita ng song na wala sa lineup, magdagdag, maglipat o mag-alis sa lineup, at ayusin ang typo sa words ng song (Ayusin ang slides).'),
  ('Puwede ba itong gamitin nang walang team, sa iisang laptop?','Oo. Kung nasa Awitan sa parehong laptop ang songs, piliin ang “Ang laptop na ito (Awitan)” sa kaliwang itaas. Kailangan ng team para sa live updates mula sa ibang phones.'),
  ('Gumagana ba ito kahit walang internet?','Oo, basta nabuksan na ito nang may internet sa laptop na iyon. Nakatago sa laptop ang songs ng team, pati ang media files. Papasok ang updates ng worship team pagbalik ng internet.'),
 ]),
 ('Habang nagse-service','service',[
  ('Paano ilalabas ang lyrics sa TV?','I-click ang “Buksan ang TV screen” at ilipat ang window sa TV (kaya itong gawin ng Chrome at Edge para sa iyo). I-click ang kanta sa lineup, tapos i-click ang slide. Gamitin ang arrow keys o clicker; sa huling slide, ang Susunod ay pupunta sa susunod na kanta.'),
  ('Paano kung binago ng song leader ang isang salita o ang order habang nagse-service?','Papasok ang pagbabago sa loob ng ilang segundo, kahit sa slide na nasa TV. Mananatili ang TV sa parehong bahagi ng kanta.'),
  ('Paano aalisin agad ang lahat sa TV?','I-click ang Stop (o pindutin ang X). Mawawala sa TV ang words, video at picture at background na lang ang matitira. Titigil ang pagsunod ng phones, at mawawala rin sa livestream. Mag-click ng kahit anong slide para mag-live ulit.'),
  ('Paano sasabay ang members sa phones nila?','I-click ang 📱 Phones para sa lineup link at QR code nito, at ilabas ang QR code sa TV kung gusto mo. Kapag binuksan ang 📱 Phones, naka-on na rin ang “Sumunod ang phones sa TV”: iha-highlight ng phones ang bahaging nasa TV, sa songs at sa sermon slides. Sa TV lang lumalabas ang Bible verses, announcements at media.'),
  ('Paano ipapadala ang lineup mula sa Awitan papunta sa Presenter?','Hindi na kailangan. Iisang team library ang gamit ng Awitan at ng Awitan Presenter, kaya pareho ang songs at lineups sa dalawa. Ang lineup na ginawa o binago sa Awitan ay kusang lalabas sa Presenter sa loob ng ilang segundo. Isang beses lang kailangan ng Presenter ang team link (library menu › Add a team library).'),
  ('Paano ilalabas ang sermon slides?','Ipinapadala ito ng pastor mula sa Pangaral papunta sa lineup. Lalabas ito bilang “📖” at ang pamagat ng sermon, sa pagitan ng songs. I-click ito gaya ng kanta. Kapag ipinadala ulit ng pastor pagkatapos mag-ayos, kusang papasok ang bagong slides.'),
  ('Puwede bang kapareho ng songs ang itsura ng sermon slides?','Oo. Buksan ang Itsura › Sermon slides at piliin ang “Kapareho ng itsura ng songs”. Kapag Ibaba (livestream) ang position, laging itsura ng songs ang gamit ng sermon slides.'),
  ('May screen ba para sa singers at band?','Oo. I-click ang “Stage screen” at ilagay ito sa pangalawang monitor o TV na nakaharap sa stage. Makikita roon ang chords sa key ng lineup, ang susunod na bahagi, orasan at messages na ipapadala mo, gaya ng “Ulitin ang chorus”.'),
 ]),
 ('Slides, media at itsura','media',[
  ('Puwede bang ilabas ang PowerPoint o Canva presentation?','I-save muna ito bilang PDF, tapos idagdag ang PDF sa Media tab. Magiging slide ang bawat page. Puwede ring magdagdag doon ng photos at videos (MP4), at nakatago sila sa laptop.'),
  ('Puwede bang palitan ang font, kulay at background?','Oo, sa Itsura: font, laki, kulay, shadow, outline, capital letters, ayos at position, backgrounds mula sa listahan o sariling picture o video, at ang palit sa pagitan ng slides (fade, cut o slide).'),
  ('Pangit ang hati ng lines ng isang song sa TV. Maaayos ko ba?','Oo. Buksan ang song at i-click ang Ayusin ang slides. Text box ang bawat bahagi: isang line sa TV ang bawat line, hinahati ng Enter ang line, isinasama ng Backspace sa simula ng line ito sa nasa itaas, at bagong slide ang walang lamang line. Pinapaliit o pinapalaki ng A− A+ sa tabi ng bawat slide. Sa laptop na iyon lang ang pagbabago sa lines at slides; ibinabalik ng Automatic sa dati.'),
  ('Puwede bang ayusin ang typo mula sa Presenter, kahit habang nagse-service?','Oo. Sa Ayusin ang slides, i-type sa ibabaw ng maling salita. Pagtigil mo sa pag-type (o pag-click sa labas ng box), naka-save ang ayos sa song para sa buong team: Awitan, TV, phones at livestream, at nananatili ang chords sa salita nila. Kailangan ang editor o worship team link; lines at slides lang ang mababago ng small group link.'),
  ('Bakit hindi na lumalaki ang words kapag pinindot ang A+?','Puno na ng words ang screen. Pinalalaki ng A+ ang slide sa paghahati ng mahahabang line sa mas maraming line, at humihinto kapag wala nang lalaki, may mensahe. Pindutin ang 0 para bumalik sa normal na laki.'),
  ('Nagla-livestream kami. Puwede bang ilagay ang lyrics sa camera sa OBS o vMix?','Oo, at hindi nagbabago ang itsura ng TV ng church. I-click ang 🎥 Livestream. Kopyahin ang link papunta sa OBS Browser source (1920 × 1080) para sa see-through na lyrics, o buksan ang green na livestream window at i-capture ito na may Chroma Key filter (gumagana offline). Words lang ang napupunta sa stream, sa sariling itsura (isa o dalawang line, itaas o ibaba, band); nawawala rin ito kapag Black o itinago ang words. Tingnan ang <a href="/guides/obs-lyrics-overlay/">Lyrics sa ibabaw ng camera sa OBS</a>.'),
  ('Anong keys at clickers ang gumagana?','Pasulong ang →, Space at Page Down; pabalik ang ← at Page Up. Black screen ang B, itinatago ng H ang lyrics, logo screen ang L, pumupunta sa chorus ang C, at tumatalon sa bahagi ng kanta ang 1 hanggang 9. Ito rin ang keys na ipinapadala ng karamihan ng presentation clickers.'),
  ('Puwede bang ilagay sa lineup ang announcements, countdown o poster?','Oo, kapag may team library. Sa More tab, i-click ang ＋ sa tabi ng announcement o sermon slides; sa countdown, i-click ang ＋ Ilagay sa lineup; sa picture, i-click ang ＋ sa tabi nito sa Media tab. Itatanong ng Presenter kung saang lineup (ngayong araw, darating, o nakaraan), at ilalagay ito sa dulo: i-drag sa tamang puwesto, halimbawa ang countdown bago ang unang song at ang announcements pagkatapos ng offering. Tapos dadaanan na ng Next at ng next-item button ang buong service. Naka-save sa team library ang announcements, kaya nasa bawat Presenter laptop ng team. Pinaliliit ang picture at sumasama sa lineup, kaya lumalabas din ito sa ibang laptop. Nasa laptop lang na may hawak ang PDF slides at videos.'),
  ('Puwede bang itabi ang sermon slides para sa susunod, o ilipat sa ibang lineup?','Oo. Nananatili sa listahan ng team sa More › Sermon slides ang bawat sermon na ipinadala mula sa Pangaral, kahit naalis na sa lineup, pinakabago sa itaas, may search box. I-click ang ＋ sa tabi nito para ilagay sa kahit anong lineup sa susunod. Para ilipat ang slides, announcement, countdown o picture mula sa isang lineup papunta sa iba, i-click ang ⇄ sa row nito sa Lineup tab at piliin ang ibang lineup; ibinabalik ito ng Undo.'),
  ('Puwede bang kusang umikot ang announcements bago mag-service?','Oo. Maglabas ng kahit ano sa TV at i-click ang ⟳ sa itaas ng Live slides: kusang magpapalit ang slides at uulit. Para paikutin ang ilang bagay bilang isang set (announcements, posters, countdown), i-click ang row sa Lineup tab at lagyan ng ⟳, tapos i-click ang ⟳ Simulan ang loop sa itaas ng lineup. I-click ang ▾ sa tabi ng ⟳ para itakda ang segundo bawat slide, oras ng paghinto (halimbawa 9:00), at kung ilalabas sa TV ang susunod sa lineup pagkatapos. Hihinto ang loop kapag pinindot ang Next o Back, nag-click ng slide, o naglabas ng song sa TV, kaya hindi ito sasabay sa worship.'),
  ('Paano burahin ang announcement, sermon slides o media?','I-click ang 🗑 sa tabi nito: sa More tab ang announcements at sermon slides, sa Media tab ang pictures, PDF slides at videos. Magtatanong muna ang Presenter. Kapag binura ang announcement o sermon slides, mawawala ito sa buong team at sa lineups na gumagamit nito. Para alisin ang countdown o picture sa isang lineup, i-click ang ✕ sa row nito sa Lineup tab.'),
 ]),
 ('Iba pang tanong at paghahambing','more',[
  ('Puwede bang ipakita ang title at sumulat ng song sa unang slide?','Oo, at naka-on na ito: maliit sa ibaba ng unang slide (kasama ang CCLI number kung mayroon ang song). Para itago, i-untick ang “Title at writer ng kanta sa unang slide” sa 🎨 Itsura. Nandoon din ang “Ipakita ang pangalan ng bahagi (Verse, Chorus)”.'),
  ('Puwede bang ako ang pumili kung saan hahatiin ang slide?','Oo. Buksan ang song at i-click ang ✂ Ayusin ang slides. Gamitin ang ✂ Bagong slide dito, Isama sa slide sa itaas, o Ibalik sa automatic. Para sa TV ng laptop na ito ang mga hati; hindi nagbabago ang song sa Awitan.'),
  ('Puwede bang naka-capital letters o bold ang salita?','Oo. Sa 🎨 Itsura, i-tsek ang LAHAT CAPITAL LETTERS o Bold.'),
  ('Makokontrol ba ang tunog ng video at maulit ito mula sa simula?','Oo. Habang nasa TV ang video, gamitin ang I-play o I-pause, Mula sa simula, Ulitin at Lakas ng tunog. Kung walang tunog sa TV, i-click nang minsan ang TV window.'),
  ('Paano palitan kung paano lumilipat ang slides (fade, cut)?','Sa 🎨 Itsura › Slides, piliin ang Fade, Cut (biglaan) o Slide, at ang bilis. Tingnan ang <a href="/guides/slide-transitions-church-tv/">paglipat ng slides</a>.'),
  ('Bakit Awitan Presenter sa halip na PowerPoint para sa lyrics?','Walang slides na ita-type bawat linggo: nagiging slides ang lineup mula sa Awitan, aabot sa TV sa loob ng ilang segundo ang ayos mula sa phone, sumusunod ang phones at ang livestream, at mababago ng song leader ang ayos nang live. Maipapakita pa rin ang PowerPoint at Canva files bilang PDF slides.'),
  ('Paano ito ikukumpara sa ProPresenter, EasyWorship, OpenLP o Quelea?','Mga program iyon na ini-install, ang ilan ay may bayad. Libre ang Awitan Presenter at tumatakbo sa browser sa kahit anong laptop, kahati ang songs sa phones ng team, at mas simple para sa volunteers. Tingnan ang <a href="/guides/quelea-openlp-alternative/">Awitan Presenter, Quelea, OpenLP o ProPresenter?</a>.'),
 ]),
]
page('awitan-presenter-faq',
 'Awitan Presenter FAQ: Mga Madalas Itanong Tungkol sa Lyrics sa TV ng Church · Gabay',
 'Mga sagot tungkol sa Awitan Presenter: pagkabit sa TV at sa team ng Awitan, sermon slides mula sa Pangaral, phones na sumusunod, stage screen, PowerPoint at media, livestream at clickers.',
 'Awitan Presenter: mga madalas itanong',
 'Mabilis na sagot tungkol sa pagkabit sa TV, sermon slides, phones, media at livestream.',
 'Gabay · Awitan Presenter FAQ',toc(P_FIL),
 '<p>Narito ang mga tanong na madalas itanong ng media volunteers at pastors tungkol sa Awitan Presenter, ang app para sa laptop na nakakabit sa TV ng church.</p>',
 P_FIL,lang='fil',ser=cta(False,'presenter'))
page('awitan-presenter-faq',
 'Awitan Presenter FAQ: Questions About Lyrics on the Church TV · Guide',
 'Answers about Awitan Presenter: connecting the TV and your Awitan team, sermon slides from Pangaral, phones that follow, the stage screen, PowerPoint and media, livestreams and clickers.',
 'Awitan Presenter: frequently asked questions',
 'Quick answers about connecting the TV, sermon slides, phones, media and livestreams.',
 'Guide · Awitan Presenter FAQ',toc(P_EN),
 '<p>Here are the questions media volunteers and pastors ask most about Awitan Presenter, the app for the laptop connected to the church TV.</p>',
 P_EN,lang='en',ser=cta(True,'presenter'))

# ======================= 4. Pangaral FAQ =======================
G_EN=[
 ('Making the slides','make',[
 ('Does Pangaral use a lot of data?','Only the first time: about 2 MB for the app and about 1.2 MB for each Bible version you use. Reading the sermon, making the slides and downloading PowerPoint or PDF happen on the device and use none. Details: <a href="/guides/en/mobile-data/">How much mobile data the apps use</a>.'),
  ('How does Pangaral find the verses?','Upload the sermon (Word .docx, PDF, OpenDocument or text) or paste it. Pangaral reads references like “John 3:16”, “Juan 3:16-18” or “Rom. 8:28” and makes one slide per verse, in the order of the sermon. Check the list in step 2: untick a verse you won’t show, or fix a reference by typing over it.'),
  ('Can main points have their own slides?','Yes. Words in bold in your sermon each get a slide, in sermon order. In Teacher mode, big bold headers stay at the top while the points and verses under them change below.'),
  ('Which Bible versions are built in?','The Berean Standard Bible, the King James Version, the Majority Standard Bible and the World English Bible in English; Ang Biblia 1905, Ang Salita ng Diyos (modern Tagalog) and the Tagalog Unlocked Literal Bible in Tagalog. You can show two at once, for example English with Tagalog below it.'),
  ('How do we use the NKJV, NIV or another version?','Those versions are copyrighted, so they can’t be built into a free tool. Type or paste the verses in italics next to their references in your sermon, like “John 3:16 (NKJV) <i>For God so loved the world…</i>”. Those exact words go on the slides. For NKJV, the required copyright line is filled in for you on the last slide.'),
  ('Is my sermon uploaded anywhere?','No. The file is read inside your browser and stays on your device. Only when you tap “Send to Awitan Presenter” are the slides themselves sent to your team’s lineup.'),
 ]),
 ('Showing the slides','show',[
  ('How do I show the slides on the TV?','With a laptop connected to the TV, tap “TV screen”, drag the new window to the TV and make it full screen. Control the slides from the Pangaral page or with a clicker. You can also download PowerPoint or PDF.'),
  ('Does it work without internet?','Yes, after it was opened once with internet on that device. Tap “Save all 7 Bibles for offline” so every version is ready.'),
  ('Can I install Pangaral on my phone or laptop?','Yes, from the browser, with no app store: Install as an app in step 4, or Add to Home Screen in Safari. Open it in Chrome or Safari, not inside Messenger. See <a href="/guides/en/install-apps/">How to install the apps</a>.'),
 ]),
 ('With Awitan and Awitan Presenter','together',[
  ('How do the slides get into the worship team’s lineup?','Tap “Send to Awitan Presenter”, pick the team and the lineup, and tap “Send to the lineup”. The first time on a device, paste the worship team link in the box there. The slides appear between the songs in Awitan and in the Presenter.'),
  ('Pangaral says this device has not joined a worship team.','Paste the worship team link right below that message, under “Or paste the team link here”, and tap Join. You only do this once per device.'),
  ('I fixed a typo after sending. Do I send again?','Yes. Sending again replaces the slides in the same place in the lineup, and the Presenter shows the new ones within seconds, even if they are on the TV.'),
  ('I started the slides on my laptop and fixed them on my phone. Will there be two sermons?','No, if you choose to replace. When the lineup already has sermon slides made on another device, Pangaral asks whether to replace them or add these as another sermon. A new sermon file, or tapping Clear, starts new slides, so last week’s slides are never changed by mistake.'),
  ('Can members read the verses on their phones?','Yes. In Awitan’s Start worship and in the lineup link, the sermon shows between the songs as easy-to-read text with the verse references. When “Phones follow the TV” is on in the Presenter’s 📱 Phones, the phones highlight the slide on the TV.'),
  ('Our church has only one laptop. Do we need a team?','No. Tap “Open in Presenter on this computer” and the slides show up in Awitan Presenter under More › Sermon slides on the same laptop.'),
 ]),
 ('More questions and comparisons','more',[
  ('Can I hide the verse numbers?','Yes. In Slide look, untick “Show verse numbers”.'),
  ('Can the text be lined up on the left?','Yes. In Slide look › Line up text, choose Left or Center.'),
  ('We use a projector, not a wide TV. Will the slides fit?','Yes. In Slide look › Screen shape, choose Projector (4:3) instead of Wide TV (16:9).'),
  ('My sermon says “verse 5” without the book. Is it found?','Yes, when it follows a full reference. Pangaral reads it as the same chapter as the verse before and marks it “Same chapter as the verse before” so you can check it.'),
  ('I quote the same verse twice. Will it show twice?','Pangaral marks it “Repeated in your sermon”. Untick it in the list if you want it only once.'),
  ('Why make sermon slides in Pangaral instead of typing them in PowerPoint?','Pangaral finds every verse in your sermon and types it for you, in your order and in up to two versions, in a minute. You can still download PowerPoint or PDF. See <a href="/guides/en/sermon-slides-powerpoint/">sermon slides in PowerPoint</a>.'),
  ('How is it different from showing verses from a Bible app?','A Bible app shows one verse at a time, and you search during the sermon. Pangaral prepares all of them beforehand, big and readable, with your main points, and sends them to the lineup.'),
 ]),
]
G_FIL=[
 ('Paggawa ng slides','make',[
 ('Malakas ba sa data ang Pangaral?','Sa unang beses lang: mga 2 MB para sa app at mga 1.2 MB sa bawat Bible version na gagamitin. Sa device mismo ginagawa ang pagbasa ng sermon, paggawa ng slides at pag-download ng PowerPoint o PDF, kaya walang data. Detalye: <a href="/guides/mobile-data/">Gaano kalaking data ang nagagamit ng apps</a>.'),
  ('Paano hinahanap ng Pangaral ang verses?','I-upload ang sermon (Word .docx, PDF, OpenDocument o text) o i-paste ito. Binabasa ng Pangaral ang references gaya ng “John 3:16”, “Juan 3:16-18” o “Rom. 8:28” at gumagawa ng isang slide bawat verse, ayon sa pagkakasunod sa sermon. I-check ang listahan sa step 2: alisin ang check sa verse na hindi ipapakita, o ayusin ang reference sa pag-type sa ibabaw nito.'),
  ('Puwede bang may sariling slide ang main points?','Oo. May sariling slide ang bawat salitang naka-bold sa sermon, ayon sa pagkakasunod. Sa Teacher mode, nananatili sa itaas ang malalaking bold na headers habang nagpapalit sa ibaba ang points at verses.'),
  ('Anong Bible versions ang kasama na?','Ang King James Version, ang Berean Standard Bible at ang Ang Biblia 1905 (Tagalog). Puwedeng sabay ang dalawa, halimbawa English na may Tagalog sa ibaba.'),
  ('Paano gagamitin ang NKJV, NIV o ibang version?','Copyrighted ang mga version na iyon, kaya hindi sila maisasama sa libreng tool. I-type o i-paste ang verses nang naka-italic sa tabi ng references sa sermon, gaya ng “John 3:16 (NKJV) <i>For God so loved the world…</i>”. Ang eksaktong mga salitang iyon ang ilalagay sa slides. Para sa NKJV, kusang inilalagay ang kailangang copyright line sa huling slide.'),
  ('Ina-upload ba kung saan ang sermon ko?','Hindi. Binabasa ang file sa loob ng browser mo at nananatili sa device mo. Kapag i-tap mo lang ang “Ipadala sa Awitan Presenter” saka ipinapadala ang slides mismo sa lineup ng team ninyo.'),
 ]),
 ('Pagpapakita ng slides','show',[
  ('Paano ilalabas ang slides sa TV?','Sa laptop na nakakabit sa TV, i-tap ang “TV screen”, i-drag ang bagong window sa TV at gawing full screen. Kontrolin ang slides mula sa Pangaral page o gamit ang clicker. Puwede ring i-download bilang PowerPoint o PDF.'),
  ('Gumagana ba kahit walang internet?','Oo, pagkatapos itong mabuksan nang isang beses nang may internet sa device na iyon. I-tap ang “I-save ang 7 Bible para sa offline” para handa ang bawat version.'),
  ('Puwede bang i-install ang Pangaral sa phone o laptop ko?','Oo, mula sa browser, walang app store: I-install bilang app sa step 4, o Add to Home Screen sa Safari. Buksan ito sa Chrome o Safari, hindi sa loob ng Messenger. Tingnan ang <a href="/guides/install-apps/">Paano i-install ang apps</a>.'),
 ]),
 ('Kasama ang Awitan at Awitan Presenter','together',[
  ('Paano papasok ang slides sa lineup ng worship team?','I-tap ang “Ipadala sa Awitan Presenter”, piliin ang team at lineup, at i-tap ang “Ipadala sa lineup”. Sa unang beses sa isang device, i-paste ang worship team link sa box doon. Lalabas ang slides sa pagitan ng songs sa Awitan at sa Presenter.'),
  ('Sinasabi ng Pangaral na hindi pa sumasali sa worship team ang device na ito.','I-paste ang worship team link sa ilalim mismo ng mensaheng iyon, sa “O i-paste dito ang team link”, at i-tap ang Sumali. Isang beses lang ito gagawin sa bawat device.'),
  ('May inayos akong typo pagkatapos magpadala. Ipapadala ko ba ulit?','Oo. Papalitan ng bagong padala ang slides sa parehong puwesto sa lineup, at ilalabas ng Presenter ang bago sa loob ng ilang segundo, kahit nasa TV na ito.'),
  ('Sinimulan ko sa laptop at inayos sa phone. Magiging dalawa ba ang sermon?','Hindi, kung pipiliin mong palitan. Kapag may sermon slides na ang lineup na ginawa sa ibang device, itatanong ng Pangaral kung papalitan ito o idadagdag bilang isa pang sermon. Ang bagong sermon file, o ang pag-tap sa Clear, ay nagsisimula ng bagong slides, kaya hindi mababago nang di-sinasadya ang slides noong nakaraang linggo.'),
  ('Mababasa ba ng members ang verses sa phones nila?','Oo. Sa Simulan ang worship ng Awitan at sa lineup link, lumalabas ang sermon sa pagitan ng songs bilang madaling basahing text kasama ang verse references. Kapag naka-on ang “Sumunod ang phones sa TV” sa 📱 Phones ng Presenter, iha-highlight ng phones ang slide na nasa TV.'),
  ('Isang laptop lang ang church namin. Kailangan ba ng team?','Hindi. I-tap ang “Buksan sa Presenter sa computer na ito” at lalabas ang slides sa Awitan Presenter sa ilalim ng Iba pa › Sermon slides sa parehong laptop.'),
 ]),
 ('Iba pang tanong at paghahambing','more',[
  ('Puwede bang itago ang verse numbers?','Oo. Sa Itsura ng slides, i-untick ang “Ipakita ang verse numbers”.'),
  ('Puwede bang nakahanay sa kaliwa ang text?','Oo. Sa Itsura ng slides › Ayos ng text, piliin ang Kaliwa o Gitna.'),
  ('Projector ang gamit namin, hindi malapad na TV. Kakasya ba ang slides?','Oo. Sa Itsura ng slides › Hugis ng screen, piliin ang Projector (4:3) sa halip na Malapad na TV (16:9).'),
  ('“Verse 5” lang ang nasa sermon ko, walang aklat. Mahahanap ba?','Oo, kapag sumunod ito sa buong reference. Babasahin ito ng Pangaral bilang parehong chapter ng naunang verse at mamarkahan ng “Kaparehong kabanata ng naunang verse” para masuri mo.'),
  ('Dalawang beses kong binanggit ang parehong verse. Dalawang beses ba itong lalabas?','Mamarkahan ito ng Pangaral ng “Naulit sa sermon mo”. I-untick ito sa listahan kung isang beses lang ang gusto mo.'),
  ('Bakit gumawa ng sermon slides sa Pangaral sa halip na i-type sa PowerPoint?','Hinahanap ng Pangaral ang bawat verse sa sermon mo at tina-type ito para sa iyo, sa ayos mo at hanggang dalawang version, sa loob ng isang minuto. Puwede pa ring i-download bilang PowerPoint o PDF. Tingnan ang <a href="/guides/sermon-slides-powerpoint/">sermon slides sa PowerPoint</a>.'),
  ('Ano ang pinagkaiba nito sa pagpapakita ng verses mula sa Bible app?','Isang verse lang bawat pagkakataon sa Bible app, at naghahanap ka habang nangangaral. Inihahanda ng Pangaral ang lahat bago pa, malaki at madaling basahin, kasama ang main points mo, at ipinapadala sa lineup.'),
 ]),
]
page('pangaral-faq',
 'Pangaral FAQ: Mga Madalas Itanong Tungkol sa Sermon Verse Slides · Gabay',
 'Mga sagot tungkol sa Pangaral: paano hinahanap ang Bible verses sa sermon, main points, Bible versions at NKJV, pagpapakita sa TV, offline, at pagpapadala sa lineup ng Awitan Presenter.',
 'Pangaral: mga madalas itanong',
 'Mabilis na sagot tungkol sa paggawa ng sermon verse slides, Bible versions, pagpapakita sa TV at pagpapadala sa Awitan Presenter.',
 'Gabay · Pangaral FAQ',toc(G_FIL),
 '<p>Narito ang mga tanong na madalas itanong ng pastors at Bible teachers tungkol sa Pangaral, ang libreng sermon verse slide maker.</p>',
 G_FIL,lang='fil',ser=cta(False,'pangaral'))
page('pangaral-faq',
 'Pangaral FAQ: Questions About Sermon Verse Slides · Guide',
 'Answers about Pangaral: how the Bible verses in a sermon are found, main points, Bible versions and NKJV, showing slides on the TV, offline use, and sending them to the Awitan Presenter lineup.',
 'Pangaral: frequently asked questions',
 'Quick answers about making sermon verse slides, Bible versions, showing them on the TV and sending them to Awitan Presenter.',
 'Guide · Pangaral FAQ',toc(G_EN),
 '<p>Here are the questions pastors and Bible teachers ask most about Pangaral, the free sermon verse slide maker.</p>',
 G_EN,lang='en',ser=cta(True,'pangaral'))
print('suite guides ok')
