# Awitan Presenter guides (Taglish + English). Run: python3 tools/presenter_guides.py, then python3 tools/build.py
# Uses page() from team_guides.py (importing it also rebuilds the Awitan Team guides, which list awitan-presenter in their series).
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import team_guides as G
page=G.page

PS=[('church-tv-lyrics','Paano ilabas ang lyrics sa TV o projector ng church'),('awitan-presenter','Lyrics sa TV, live mula sa lineup ng Awitan'),('quelea-openlp-alternative','Awitan Presenter, Quelea, OpenLP o ProPresenter?'),('awitan-presenter-faq','Awitan Presenter: mga madalas itanong'),('worship-service-suite','Worship Service Suite: simulan dito')]
PS_EN=[('church-tv-lyrics','How to put lyrics on the church TV or projector'),('awitan-presenter','Lyrics on the TV, live from the Awitan lineup'),('quelea-openlp-alternative','Awitan Presenter, Quelea, OpenLP or ProPresenter?'),('awitan-presenter-faq','Awitan Presenter: frequently asked questions'),('worship-service-suite','Worship Service Suite: start here')]
def pser(slug,EN):
    if EN:return G.series(slug,PS_EN,('📺 Series: Lyrics on the church TV','you are reading this','Guide series'),'/guides/en/')
    return G.series(slug,PS,('📺 Serye: Lyrics sa TV ng church','binabasa mo','Serye ng gabay'))
def both(slug,EN):
    """awitan-presenter belongs to the Team series and the TV series: show both"""
    return pser(slug,EN)+(G.series(slug,G.SERIES_EN,('📚 Series: Awitan Team','you are reading this','Guide series'),'/guides/en/') if EN else G.series(slug))
CTA='<div class="cta"><p>{}</p><a class="btn" href="/presenter/">Buksan ang Awitan Presenter ›</a></div>'
CTAE='<div class="cta"><p>{}</p><a class="btn" href="/presenter/">Open Awitan Presenter ›</a></div>'

# =====================================================================
# 1. Setup: lyrics on the TV
# =====================================================================
page('church-tv-lyrics',
 'Paano Ilabas ang Lyrics sa TV o Projector ng Church (HDMI, Extend, Full Screen) · Gabay',
 'Hakbang-hakbang na gabay sa pagkabit ng laptop sa TV o projector ng church, pag-Extend ng display, paglabas ng lyrics sa full screen, at pag-ayos ng karaniwang problema. Libre gamit ang Awitan Presenter.',
 'Paano ilabas ang lyrics sa TV o projector ng church',
 'Mula sa HDMI cable hanggang sa unang slide: ang tamang setup para lyrics ang nasa TV at controls ang nasa laptop.',
 'Gabay · Lyrics sa TV ng church · Bahagi 1',
 [('kailangan','Ano ang kailangan'),('kabit','1. Ikabit ang TV'),('extend','2. I-Extend ang display'),('buksan','3. Buksan ang Presenter'),('tv','4. Ilabas sa TV'),('linggo','Bago mag-umpisa ang service'),('basa','Para madaling basahin'),('problema','Kapag may problema'),('checklist','Checklist'),('faq','FAQ')],
 f'''<p>Sa maraming church, isang laptop at isang TV o projector ang gamit sa worship. Ang pinakamadalas na problema: ang nakikita ng congregation ay ang buong screen ng laptop, kasama ang mouse, ang folder at ang notifications. Ang tamang setup ay <b>dalawang screen</b>: lyrics lang sa TV, at controls sa laptop.</p>

<h2 id="kailangan">Ano ang kailangan</h2>
<ul>
<li><b>Laptop</b> na may Chrome o Microsoft Edge. Kahit lumang laptop, basta gumagana ang browser.</li>
<li><b>TV o projector</b> na may HDMI input.</li>
<li><b>HDMI cable</b> na sapat ang haba mula sa media table hanggang sa TV. Kung USB-C lang ang laptop, kailangan ng <b>USB-C to HDMI adapter</b>. Kung VGA lang ang lumang projector, kailangan ng <b>HDMI to VGA adapter</b>.</li>
<li><b>Internet</b> sa unang pagbukas at para sa updates mula sa worship team. Pagkatapos, gumagana na ito kahit offline.</li>
<li>Opsyonal: <b>presentation clicker</b> (wireless remote) para hindi nakatali sa keyboard ang operator.</li>
</ul>

<h2 id="kabit">1. Ikabit ang TV</h2>
<ol class="steps">
<li>Isaksak ang HDMI cable sa laptop at sa TV o projector.</li>
<li>Sa remote ng TV, piliin ang tamang <b>Input</b> o <b>Source</b> (halimbawa HDMI 1 o HDMI 2).</li>
<li>Dapat lumabas sa TV ang desktop ng laptop. Kung wala, subukan ang ibang HDMI port ng TV, o tanggalin at isaksak ulit ang cable.</li>
</ol>

<h2 id="extend">2. I-Extend ang display (ito ang pinakamahalaga)</h2>
<p>Kapag naka-<b>Duplicate</b> o <b>Mirror</b>, pareho ang nasa laptop at TV. Kapag naka-<b>Extend</b>, magkahiwalay na screen sila: ang TV ay parang pangalawang monitor na lalagyan ng lyrics.</p>
<table class="tbl"><tr><th>Laptop</th><th>Paano mag-Extend</th></tr>
<tr><td><b>Windows 10 at 11</b></td><td>Pindutin ang <span class="ui">⊞ Windows</span> + <span class="ui">P</span>, saka piliin ang <b>Extend</b>.</td></tr>
<tr><td><b>Mac</b></td><td>System Settings › Displays. Sa listahan ng display, piliin ang TV at itakda bilang <b>Extended display</b> (huwag Mirror).</td></tr>
<tr><td><b>Chromebook</b></td><td>Settings › Device › Displays. Huwag i-check ang <b>Mirror Built-in display</b>.</td></tr></table>
<div class="tip">Walang pangalawang screen? Puwede pa rin. Gamitin ang Mirror, buksan ang TV screen, at gawing full screen. Gumagana ang arrow keys at clicker kahit ang TV window ang nasa harap. Pindutin ang <span class="ui">Esc</span> para bumalik sa controls.</div>

<h2 id="buksan">3. Buksan ang Awitan Presenter</h2>
<ol class="steps">
<li>Sa laptop, buksan ang <a href="/presenter/">agapay.dunong.org/presenter</a> sa Chrome o Edge.</li>
<li>Sa kaliwang itaas, piliin ang <b>song library</b> ng worship team. Kung nagamit na ang <a href="/songs/">Awitan</a> sa laptop na ito, kusang lalabas ang team. Kung bagong laptop, piliin ang <span class="ui">Add a team library</span> at i-paste ang Presenter link na makukuha sa Team page ng Awitan.</li>
<li>Piliin ang <b>lineup</b>. Unang lumalabas ang lineup na may petsa ngayong araw.</li>
<li>Para hindi na hanapin tuwing Linggo, i-install ito bilang app: sa address bar ng Chrome o Edge, i-click ang install icon. Bubukas na ito na parang program, kahit offline.</li>
</ol>

<p class="tip">📲➡️📺 <b>Walang kailangang ipadala sa Presenter.</b> <b>Iisang team library</b> ang binubuksan ng Awitan at ng Awitan Presenter: parehong songs, parehong lineups. Ang lineup na ginawa o binago sa Awitan ay kusang lalabas sa Awitan Presenter sa loob ng ilang segundo. Walang export, walang file, walang “Send to TV” button; isang beses lang kailangan ng Presenter ang team link.</p>
<h2 id="tv">4. Ilabas sa TV</h2>
<ol class="steps">
<li>I-click ang <span class="ui">📺 Open TV screen</span>. Sa Chrome at Edge, puwedeng magtanong ang browser kung papayagan ang <b>window management</b>. I-allow ito para kusang mapunta ang TV window sa TV.</li>
<li>Kung sa laptop lumabas ang window, i-drag ito papunta sa TV (lampas sa gilid ng screen ng laptop).</li>
<li>Sa TV, i-click ang <span class="ui">Click here to fill the screen</span>. Mapupuno ang TV at mawawala ang mouse pointer.</li>
<li>Sa laptop, i-click ang unang kanta sa lineup, saka i-click ang slide na ilalabas. Gamitin ang <span class="ui">→</span> o ang clicker para sa susunod na slide.</li>
</ol>
<p>Sa kanang itaas ng laptop ay may maliit na kopya ng TV na may tatak na <b>ON TV</b>. Iyon ang nakikita ng congregation, kaya hindi mo na kailangang lumingon sa TV.</p>

<h2 id="linggo">Bago mag-umpisa ang service</h2>
<ul>
<li>Dumating nang 30 minuto bago ang service para i-set up at i-test ang TV.</li>
<li>Ipakita ang <b>countdown</b> (tab na More) habang naghihintay ang congregation, o ang <b>logo screen</b> (<span class="ui">L</span>).</li>
<li>Kung may PowerPoint ang pastor, i-save ito bilang PDF at idagdag sa tab na <b>Media</b> bago ang service, kasama ang videos at photos. Nasa laptop na sila at gumagana kahit walang internet.</li>
<li>I-click ang bawat kanta sa lineup at silipin ang slides. Kung may typo, i-click ang <span class="ui">Ayusin ang slides</span> at i-type sa ibabaw ng maling salita. Naka-save ito para sa buong team.</li>
<li>Patayin ang notifications ng laptop (Windows: Focus o Do not disturb; Mac: Focus). Isaksak ang charger, at itakda na hindi mag-sleep ang laptop habang nakasaksak.</li>
<li>Kung may singers sa harap na hindi nakakakita ng TV, buksan ang <span class="ui">🎤 Stage screen</span> sa pangalawang TV o sa tablet sa harap nila.</li>
</ul>

<h2 id="basa">Para madaling basahin mula sa likod</h2>
<ul>
<li><b>4 lines bawat slide</b> ang default, at bagay ito sa karamihan. Sa maliit na TV o malaking kwarto, gawing 2 o 3 sa <span class="ui">🎨 Look</span>.</li>
<li>Puting letters sa madilim na background ang pinakamalinaw. Kung picture ang background, itaas ang <b>Darken the background</b> para lumutang ang text.</li>
<li>Gamitin ang <b>Bold</b> at <b>Shadow</b>. Iwasan ang manipis na font sa projector, lalo na kung maliwanag ang kwarto.</li>
<li>Subukan mula sa pinakalikod na upuan: kung hindi mabasa doon, bawasan ang lines bawat slide.</li>
<li>Ilipat sa susunod na slide <b>bago</b> kantahin ang unang salita nito, hindi pagkatapos. Pinakamadaling sundan ito ng congregation.</li>
</ul>

<h2 id="problema">Kapag may problema</h2>
<table class="tbl"><tr><th>Problema</th><th>Gawin</th></tr>
<tr><td>Pareho ang nasa laptop at TV</td><td>Naka-Mirror pa. Pindutin ang <span class="ui">⊞ Windows</span> + <span class="ui">P</span> › Extend.</td></tr>
<tr><td>Hindi lumabas ang TV window</td><td>Hinarangan ng browser ang pop-up. I-click ang icon sa dulo ng address bar, piliin ang Always allow pop-ups para sa site, at i-click ulit ang Open TV screen.</td></tr>
<tr><td>Putol ang gilid ng lyrics sa TV</td><td>Sa settings ng TV, hanapin ang Picture size o Aspect ratio at piliin ang <b>Just Scan</b>, <b>Screen Fit</b> o <b>16:9 Original</b>.</td></tr>
<tr><td>Malabo o maliit ang text</td><td>Sa Windows display settings, itakda ang resolution ng TV sa recommended. Sa Look, itaas ang Text size o bawasan ang lines bawat slide.</td></tr>
<tr><td>Ayaw gumana ng arrow keys</td><td>I-click muna ang bakanteng bahagi ng Presenter o ng TV window. Hindi gumagana ang keys habang nasa search box o text box ang cursor.</td></tr>
<tr><td>Nawala ang internet</td><td>Tuloy lang. Naka-save sa laptop ang songs. Papasok ulit ang updates mula sa team pagbalik ng internet.</td></tr>
<tr><td>Nag-black ang TV pagkalipas ng ilang minuto</td><td>Itakda sa power settings na hindi mag-sleep ang laptop o ang display habang nakasaksak.</td></tr></table>
{CTA.format('Libre, walang install at walang sign-up. Gumagana sa Chrome at Edge.')}

<h2 id="checklist">Checklist ng media volunteer</h2>
<ul class="chk">
<li>HDMI cable at adapter, kasama ang extra</li>
<li>Charger ng laptop na nakasaksak</li>
<li>Display naka-Extend</li>
<li>Tamang song library at lineup ngayong araw</li>
<li>TV screen bukas at naka-full screen</li>
<li>Notifications at sleep naka-off</li>
<li>Bawat kanta nasilip na, at naayos ang typos</li>
<li>Countdown o logo screen bago ang service</li>
</ul>''',
 [('Kailangan bang i-install ang Awitan Presenter?','Hindi. Bubuksan lang ito sa Chrome o Edge. Puwede itong i-install bilang app mula sa browser para bumukas na parang program, kahit walang internet. Tingnan ang <a href="/guides/install-apps/#computer">Paano i-install ang apps</a>.'),
  ('Puwede ba sa Mac o Chromebook?','Oo, basta Chrome o Edge ang browser. Sa Safari at Firefox, gumagana rin ang karamihan, pero hindi kayang ilagay nang kusa ang TV window sa TV, kaya i-drag ito nang manual.'),
  ('Puwede ba kahit walang HDMI ang lumang projector?','Oo. Gumamit ng HDMI to VGA adapter. Para sa projector na VGA lang, piliin ang resolution na 1024×768 o 1280×800 sa display settings kung malabo ang text.'),
  ('Paano kung isa lang ang screen namin (Mirror)?','Buksan ang TV screen at gawing full screen. Makikita ng lahat ang lyrics, at gumagana ang arrow keys at clicker. Pindutin ang Esc kapag kailangang bumalik sa controls, habang naka-Black screen (B) para hindi makita ng congregation.'),
  ('Anong clicker ang gumagana?','Karamihan ng presentation clickers ay nagpapadala ng Page Up at Page Down, kaya gumagana sila nang walang setup. Ang Black button ng maraming clicker (B o period) ay nagbla-black din ng TV.')],
 ser=pser)

page('church-tv-lyrics',
 'How to Put Lyrics on the Church TV or Projector (HDMI, Extend, Full Screen) · Guide',
 'A step-by-step guide to connecting a laptop to the church TV or projector, extending the display, putting lyrics on full screen and fixing the usual problems. Free with Awitan Presenter.',
 'How to put lyrics on the church TV or projector',
 'From the HDMI cable to the first slide: the right setup so the lyrics are on the TV and the controls stay on the laptop.',
 'Guide · Lyrics on the church TV · Part 1',
 [('need','What you need'),('connect','1. Connect the TV'),('extend','2. Extend the display'),('open','3. Open the Presenter'),('tv','4. Put it on the TV'),('before','Before the service'),('read','Easy to read'),('problems','When something goes wrong'),('checklist','Checklist'),('faq','FAQ')],
 f'''<p>Many churches worship with one laptop and one TV or projector. The most common problem: the congregation sees the whole laptop screen, with the mouse, the folders and the notifications. The right setup is <b>two screens</b>: only lyrics on the TV, and the controls on the laptop.</p>

<h2 id="need">What you need</h2>
<ul>
<li>A <b>laptop</b> with Chrome or Microsoft Edge. Even an old laptop works, as long as the browser runs.</li>
<li>A <b>TV or projector</b> with an HDMI input.</li>
<li>An <b>HDMI cable</b> long enough to reach from the media table to the TV. If the laptop only has USB-C, get a <b>USB-C to HDMI adapter</b>. If an old projector only has VGA, get an <b>HDMI to VGA adapter</b>.</li>
<li><b>Internet</b> the first time and for updates from the worship team. After that it also works offline.</li>
<li>Optional: a <b>presentation clicker</b> (wireless remote) so the operator is not tied to the keyboard.</li>
</ul>

<h2 id="connect">1. Connect the TV</h2>
<ol class="steps">
<li>Plug the HDMI cable into the laptop and the TV or projector.</li>
<li>With the TV remote, choose the right <b>Input</b> or <b>Source</b> (for example HDMI 1 or HDMI 2).</li>
<li>The laptop's desktop should appear on the TV. If not, try another HDMI port on the TV, or unplug and plug the cable in again.</li>
</ol>

<h2 id="extend">2. Extend the display (the most important step)</h2>
<p>With <b>Duplicate</b> or <b>Mirror</b>, the laptop and the TV show the same thing. With <b>Extend</b>, they are separate screens: the TV becomes a second monitor for the lyrics.</p>
<table class="tbl"><tr><th>Laptop</th><th>How to extend</th></tr>
<tr><td><b>Windows 10 and 11</b></td><td>Press <span class="ui">⊞ Windows</span> + <span class="ui">P</span>, then choose <b>Extend</b>.</td></tr>
<tr><td><b>Mac</b></td><td>System Settings › Displays. Choose the TV and set it as an <b>Extended display</b> (not Mirror).</td></tr>
<tr><td><b>Chromebook</b></td><td>Settings › Device › Displays. Untick <b>Mirror Built-in display</b>.</td></tr></table>
<div class="tip">Only one screen? It still works. Use Mirror, open the TV screen and make it full screen. The arrow keys and the clicker work even with the TV window in front. Press <span class="ui">Esc</span> to get back to the controls.</div>

<h2 id="open">3. Open Awitan Presenter</h2>
<ol class="steps">
<li>On the laptop, open <a href="/presenter/">agapay.dunong.org/presenter</a> in Chrome or Edge.</li>
<li>At the top left, choose the worship team's <b>song library</b>. If <a href="/songs/">Awitan</a> has been used on this laptop, the team shows up by itself. On a new laptop, choose <span class="ui">Add a team library</span> and paste the Presenter link from Awitan's Team page.</li>
<li>Choose the <b>lineup</b>. Today's lineup comes first.</li>
<li>To find it quickly every Sunday, install it as an app: click the install icon in the Chrome or Edge address bar. It then opens like a program, even offline.</li>
</ol>

<p class="tip">📲➡️📺 <b>Nothing to send to the Presenter.</b> Awitan and Awitan Presenter open the <b>same team library</b>: the same songs and the same lineups. A lineup made or changed in Awitan appears in Awitan Presenter by itself, within seconds. No export, no file, no “Send to TV” button; the Presenter only needs the team link once.</p>
<h2 id="tv">4. Put it on the TV</h2>
<ol class="steps">
<li>Click <span class="ui">📺 Open TV screen</span>. Chrome and Edge may ask to allow <b>window management</b>. Allow it so the TV window goes to the TV by itself.</li>
<li>If the window opens on the laptop, drag it over to the TV (past the edge of the laptop screen).</li>
<li>On the TV, click <span class="ui">Click here to fill the screen</span>. The TV fills up and the mouse pointer disappears.</li>
<li>On the laptop, click the first song in the lineup, then click the slide to show. Use <span class="ui">→</span> or the clicker for the next slide.</li>
</ol>
<p>At the top right of the laptop is a small copy of the TV marked <b>ON TV</b>. That is what the congregation sees, so you do not need to turn around to check.</p>

<h2 id="before">Before the service starts</h2>
<ul>
<li>Arrive 30 minutes before the service to set up and test the TV.</li>
<li>Show a <b>countdown</b> (More tab) while people arrive, or the <b>logo screen</b> (<span class="ui">L</span>).</li>
<li>If the pastor has a PowerPoint, save it as PDF and add it in the <b>Media</b> tab before the service, with any videos and photos. They are kept on the laptop and work without internet.</li>
<li>Click through every song in the lineup. If you see a typo, click <span class="ui">Edit slides</span> and type over the wrong word. It is saved for the whole team.</li>
<li>Turn off the laptop's notifications (Windows: Focus or Do not disturb; Mac: Focus). Plug in the charger and set the laptop not to sleep while plugged in.</li>
<li>If singers in front cannot see the TV, open the <span class="ui">🎤 Stage screen</span> on a second TV or a tablet in front of them.</li>
</ul>

<h2 id="read">Easy to read from the back</h2>
<ul>
<li><b>4 lines per slide</b> is the default and suits most rooms. For a small TV or a big room, set 2 or 3 in <span class="ui">🎨 Look</span>.</li>
<li>White letters on a dark background are clearest. With a picture background, raise <b>Darken the background</b> so the text stands out.</li>
<li>Use <b>Bold</b> and <b>Shadow</b>. Avoid thin fonts on projectors, especially in a bright room.</li>
<li>Test from the last row: if the words cannot be read there, use fewer lines per slide.</li>
<li>Move to the next slide <b>before</b> its first word is sung, not after. That is easiest for the congregation to follow.</li>
</ul>

<h2 id="problems">When something goes wrong</h2>
<table class="tbl"><tr><th>Problem</th><th>What to do</th></tr>
<tr><td>The laptop and the TV show the same thing</td><td>It is still on Mirror. Press <span class="ui">⊞ Windows</span> + <span class="ui">P</span> › Extend.</td></tr>
<tr><td>The TV window does not open</td><td>The browser blocked the pop-up. Click the icon at the end of the address bar, choose Always allow pop-ups for the site, and click Open TV screen again.</td></tr>
<tr><td>The edges of the lyrics are cut off</td><td>In the TV settings, find Picture size or Aspect ratio and choose <b>Just Scan</b>, <b>Screen Fit</b> or <b>16:9 Original</b>.</td></tr>
<tr><td>Text is blurry or small</td><td>In Windows display settings, set the TV to its recommended resolution. In Look, raise Text size or use fewer lines per slide.</td></tr>
<tr><td>Arrow keys do nothing</td><td>Click an empty part of the Presenter or the TV window first. Keys do not work while the cursor is in a search or text box.</td></tr>
<tr><td>The internet went out</td><td>Keep going. The songs are saved on the laptop. Updates from the team come in again when the internet is back.</td></tr>
<tr><td>The TV goes black after a few minutes</td><td>Set the power settings so the laptop and the display do not sleep while plugged in.</td></tr></table>
{CTAE.format('Free, nothing to install and no sign-up. Works in Chrome and Edge.')}

<h2 id="checklist">Media volunteer checklist</h2>
<ul class="chk">
<li>HDMI cable and adapter, plus a spare</li>
<li>Laptop charger plugged in</li>
<li>Display set to Extend</li>
<li>The right song library and today's lineup</li>
<li>TV screen open and full screen</li>
<li>Notifications and sleep turned off</li>
<li>Every song checked, typos fixed</li>
<li>Countdown or logo screen before the service</li>
</ul>''',
 [('Do I need to install Awitan Presenter?','No. Open it in Chrome or Edge. You can install it as an app from the browser so it opens like a program, even without internet. See <a href="/guides/en/install-apps/#computer">How to install the apps</a>.'),
  ('Does it work on a Mac or Chromebook?','Yes, in Chrome or Edge. Most of it also works in Safari and Firefox, but they cannot move the TV window to the TV by themselves, so drag it there.'),
  ('Does it work with an old projector without HDMI?','Yes. Use an HDMI to VGA adapter. For a VGA-only projector, choose 1024×768 or 1280×800 in the display settings if the text looks blurry.'),
  ('What if we only have one screen (Mirror)?','Open the TV screen and make it full screen. Everyone sees the lyrics, and the arrow keys and clicker still work. Press Esc when you need the controls, ideally with the screen on Black (B) so the congregation does not see the laptop.'),
  ('Which clickers work?','Most presentation clickers send Page Up and Page Down, so they work without setup. The black button on many clickers (B or period) also blacks out the TV.')],
 lang='en',ser=pser)

# =====================================================================
# 2. Team series: the Presenter with Awitan
# =====================================================================
page('awitan-presenter',
 'Awitan Presenter: Lyrics sa TV ng Church, Live mula sa Lineup ng Worship Team · Gabay',
 'Paano gumagana nang sabay ang Awitan at Awitan Presenter: inihahanda ng song leader ang lineup sa phone, at lumalabas ito sa TV ng church sa loob ng ilang segundo, kahit habang nagse-service. May stage screen, Bible verses at Phones follow.',
 'Lyrics sa TV, live mula sa lineup ng Awitan',
 'Inihahanda ng song leader ang lineup. Nagpe-present ang media volunteer. Hindi na kailangang magpasahan ng file.',
 'Gabay · Awitan Team · Bahagi 6',
 [('kilala','Pamilyar ba ito?'),('paano','Paano ito gumagana'),('tungkulin','Sino ang gagawa ng ano'),('kabit','Ikabit ang Presenter sa team'),('linggo','Isang Linggo, hakbang-hakbang'),('live','Pagbabago habang nagse-service'),('sermon','Sermon slides sa lineup'),('dagdag','Iba pang magagawa'),('faq','FAQ')],
 f'''<h2 id="kilala">Pamilyar ba ito?</h2>
<p class="story">Linggo ng umaga, alas-otso. Nasa media table ang volunteer, hawak ang PowerPoint na ginawa noong Sabado. Biglang nag-message ang song leader: “Pinalitan ko ang song number 2, at nag-add tayo ng isa pagkatapos ng offering.” Kailangang hanapin ang lyrics, i-type sa bagong slide, at sana walang typo. Sampung minuto na lang bago ang worship.</p>
<p>Ito ang inaayos ng <b>Awitan Presenter</b>. Ang lineup sa TV ay ang mismong lineup sa <a href="/songs/">Awitan</a> ng worship team. Kapag may binago ang song leader sa phone niya, lalabas ito sa laptop ng media sa loob ng ilang segundo, handa nang ilabas sa TV.</p>

<h2 id="paano">Paano ito gumagana</h2>
<div class="feat">
<div><span class="i">🎤</span><b>Sa Awitan: ang song leader</b><p>Gumagawa ng lineup, pumipili ng key bawat kanta, nag-aayos ng lyrics at song order, gamit ang phone o laptop.</p></div>
<div><span class="i">🔄</span><b>Kusang sync</b><p>Bawat save sa Awitan ay pumapasok sa Presenter sa loob ng mga 3 hanggang 5 segundo. Walang file na ipapasa.</p></div>
<div><span class="i">📺</span><b>Sa Presenter: ang media volunteer</b><p>Pinipili ang kanta, sinisilip ang slides, at inilalabas sa TV. Hindi niya mababago ang songs, kaya walang magkakapatong na edit.</p></div>
<div><span class="i">📶</span><b>Kahit mawalan ng internet</b><p>Naka-save sa laptop ang songs. Tuloy ang service, at papasok ulit ang updates pagbalik ng internet.</p></div>
</div>

<p class="tip">📲➡️📺 <b>Walang kailangang ipadala sa Presenter.</b> <b>Iisang team library</b> ang binubuksan ng Awitan at ng Awitan Presenter: parehong songs, parehong lineups. Ang lineup na ginawa o binago sa Awitan ay kusang lalabas sa Awitan Presenter sa loob ng ilang segundo. Walang export, walang file, walang “Send to TV” button; isang beses lang kailangan ng Presenter ang team link.</p>
<h2 id="tungkulin">Sino ang gagawa ng ano</h2>
<table class="tbl"><tr><th></th><th>Song leader (Awitan)</th><th>Media volunteer (Presenter)</th></tr>
<tr><td>Pumili at mag-ayos ng songs</td><td>✓</td><td></td></tr>
<tr><td>Gumawa ng lineup at pumili ng key</td><td>✓</td><td></td></tr>
<tr><td>Ayusin ang typo sa lyrics</td><td>✓</td><td>✓ sa Ayusin ang slides</td></tr>
<tr><td>Itsura ng TV: font, background, logo</td><td></td><td>✓</td></tr>
<tr><td>Bible verses, announcements, countdown</td><td></td><td>✓</td></tr>
<tr><td>Ilipat ang slides habang kumakanta</td><td></td><td>✓</td></tr></table>

<h2 id="kabit">Ikabit ang Presenter sa team (isang beses lang)</h2>
<ol class="steps">
<li>Ang song leader: sa Awitan, buksan ang tab na <span class="ui">Team</span>. Sa card na <b>📺 Lyrics on the church TV</b>, i-copy ang <b>Presenter link</b> at ipadala sa media volunteer.</li>
<li>Ang media volunteer: buksan ang link sa laptop na nakakabit sa TV, gamit ang Chrome o Edge. Kusang mapupunta ang team library sa Presenter.</li>
<li>Kung iisang laptop ang gamit ng song leader at ng media, hindi na kailangan ng link. Sa lineup sa Awitan, i-click lang ang <span class="ui">📺 TV</span>.</li>
</ol>
<div class="tip">Worship team link ang dala ng Presenter link: kaya nitong ipakita at ayusin ang lineups, pero hindi nito mababago ang team o ang links nito. Sa media volunteer lang ito ipadala, hindi sa public group.</div>
<p>Para sa pagkabit ng HDMI, pag-Extend ng display at full screen, basahin ang <a href="/guides/church-tv-lyrics/">Paano ilabas ang lyrics sa TV o projector ng church</a>.</p>

<h2 id="linggo">Isang Linggo, hakbang-hakbang</h2>
<ol class="steps">
<li><b>Huwebes:</b> gagawa ang song leader ng lineup sa Awitan na may petsa ng Linggo. Lalabas na ito sa Presenter.</li>
<li><b>Sabado:</b> pagkatapos ng practice, papalitan ang key ng isang kanta at aayusin ang order. Kusang sumusunod ang Presenter. Ang chords sa stage screen ay nasa bagong key na rin.</li>
<li><b>Linggo, 30 minuto bago:</b> bubuksan ng media ang Presenter at ang TV screen, at ipapakita ang countdown.</li>
<li><b>Worship:</b> i-click ang unang kanta, at gamitin ang <span class="ui">→</span> o ang clicker. Sa huling slide, ang Next ay lilipat sa susunod na kanta sa lineup.</li>
<li><b>Preaching:</b> ilabas ang Bible verses mula sa tab na Bible, o i-black ang screen (<span class="ui">B</span>) habang nagdarasal.</li>
</ol>

<h2 id="live">Pagbabago habang nagse-service</h2>
<p>Napansin ng song leader na mali ang isang salita sa chorus? Aayusin niya ito sa Awitan at ise-save. Sa loob ng ilang segundo, magbabago ang slide, <b>kahit nasa TV na ito</b>, at mananatili ang TV sa parehong bahagi ng kanta. May lalabas na maliit na notice sa laptop ng media: “Updated from Awitan”.</p>
<p>Kapag inilipat ang order o nagdagdag ng kanta, magbabago rin ang lineup sa Presenter. Hindi nito gagalawin ang nasa TV hanggang i-click ng media ang susunod.</p>

<h2 id="sermon">Sermon slides sa parehong lineup</h2>
<p>Gagawin ng pastor ang sermon slides sa <a href="/sermon-slides/">Pangaral: Sermon Verse Slides</a>: i-upload ang Word file, at magiging slide ang bawat Bible verse at naka-bold na main point. Pagkatapos, i-tap ang <b>Ipadala sa Awitan Presenter</b>, piliin ang team at lineup (halimbawa “Linggo 9 AM”), at i-tap ang <b>Ipadala sa lineup</b>.</p>
<p>Lalabas ang sermon sa lineup bilang isang item, “📖” at ang pamagat nito, kasama ng songs. Ilipat ito sa Awitan sa tamang puwesto, halimbawa pagkatapos ng worship songs. Sa Presenter, i-click ito gaya ng kanta: lalabas ang slides sa TV kung paano ito ginawa ng pastor, pareho ang kulay, letra at pagkakahati ng verses, at gagana ang clicker. Pagkatapos ng huling sermon slide, susunod na ang kasunod na item sa lineup.</p>
<p>Kung may inayos ang pastor bago mag-service, ipadala lang ulit. Papalitan nito ang slides sa parehong puwesto, at lalabas ang bago sa Presenter sa loob ng ilang segundo. Iisang laptop lang ang gamit? Sa Pangaral, i-tap na lang ang <b>Buksan sa Presenter sa computer na ito</b>; lalabas din ang slides sa “Iba pa › Sermon slides”. Wala pang lineup? Piliin ang <b>I-save sa sermon slides ng team (walang lineup)</b> sa itaas ng listahan. Makikita ito ng media team sa Awitan Presenter › Iba pa › Sermon slides, at idadagdag nila sa lineup pagkatapos.</p>
<p>Sinimulan ang slides sa ibang phone o computer? Sa pagpapadala, makikita ng Pangaral na may sermon slides na ang lineup at itatanong kung <b>papalitan</b> ito, kaya iisang sermon pa rin ang nasa puwesto nito. Magtatanong din ito kapag bagong sermon (bagong file, o pagkatapos ng <b>Clear</b>), kaya hindi mababago nang di-sinasadya ang slides noong nakaraang linggo.</p>
<p>Gusto mong kapareho ng songs ang itsura ng sermon? Sa Presenter, buksan ang <b>Itsura › Sermon slides › Kapareho ng itsura ng songs</b>. Kapag <b>Ibaba (livestream)</b>, laging itsura ng songs ang gamit ng sermon slides, kaya nasa ibaba ang mga salita, sa ibabaw ng kuha ng camera.</p>
<p>Cell group na phones lang ang gamit? Lalabas din sa phones ang sermon: sa <b>Simulan ang worship</b> ng Awitan, nasa pagitan ito ng songs bilang madaling basahing text kasama ang verses, at kasama rin ito sa lineup link mula sa <b>Ipadala sa grupo</b> at sa <b>Kopyahin bilang text para sa Messenger</b>. Kapag naka-on ang <b>Sumunod ang phones sa TV</b> (sa 📱 Phones), iha-highlight ng phones ang slide na nasa TV.</p>
<p class="note">Para maipadala sa lineup, kailangan ang na-update na Awitan team server (Disyembre 6, 2026). Ang nag-set up nito ang magpe-paste ng bagong <code>worker.js</code> nang isang beses, gaya ng dati.</p>

<h2 id="dagdag">Iba pang magagawa</h2>
<div class="feat">
<div><span class="i">🎸</span><b>Stage screen</b><p>Para sa singers at band: chords sa key ng lineup, ang susunod na bahagi, orasan, at message mula sa media gaya ng “Ulitin ang chorus”.</p></div>
<div><span class="i">📱</span><b>Lyrics sa phones</b><p>I-click ang 📱 Phones para sa lineup link at QR code. Puwede ring ilabas ang QR code sa TV para i-scan ng congregation. Makikita sa phone nila kung aling bahagi ang nasa TV.</p></div>
<div><span class="i">📖</span><b>Bible verses</b><p>I-type ang Juan 3:16 o John 3:16-18. May BSB, KJV, MSB, WEB, Ang Biblia 1905 at Ang Salita ng Diyos.</p></div>
<div><span class="i">🗒</span><b>Sermon slides</b><p>Nasa lineup kasama ng songs ang slides mula sa Pangaral, at lumalabas ito kung paano ito ginawa ng pastor.</p></div>
<div><span class="i">⏱</span><b>Countdown at notices</b><p>Countdown bago ang service, announcement slides, pictures, at text na tumatakbo sa ibaba ng screen.</p></div>
<div><span class="i">🎥</span><b>Lyrics sa livestream</b><p>Words sa ibaba ng camera sa OBS o vMix, kasabay ng TV, may sariling itsura. <a href="/guides/obs-lyrics-overlay/">Paano</a>.</p></div>
<div><span class="i">✂️</span><b>Ayusin ang slides</b><p>Text box: Enter para sa bagong line, Backspace para isama, walang lamang line para sa bagong slide, A− A+ para sa laki. I-type sa ibabaw ng maling salita para ayusin ang typo para sa buong team. Habang may service, − at + sa keyboard ang nagpapaliit o nagpapalaki ng slide na nasa TV.</p></div>
<div><span class="i">⏹</span><b>Stop</b><p>Isang click (o X) para alisin ang lahat sa TV, ihinto ang video at ang pagsunod ng phones.</p></div>
<div><span class="i">🖼</span><b>Media</b><p>PDF slides mula sa PowerPoint o Canva, pictures at videos na may tunog, nakatago sa laptop.</p></div>
</div>
{CTA.format('Libre at walang sign-up. Gamitin kasama ang team library ninyo sa Awitan.')}''',
 [('Kailangan bang may Team sa Awitan?','Para sa live sync mula sa phone ng song leader, oo. Kung iisang laptop lang ang gamit, puwede ring basahin ng Presenter ang Awitan library na nasa laptop na iyon, kahit walang Team.'),
  ('Gaano kabilis lumalabas ang pagbabago?','Karaniwang 3 hanggang 5 segundo mula nang i-save sa Awitan, basta may internet ang phone ng song leader at ang laptop ng media.'),
  ('Puwede bang mag-edit ng lyrics sa Presenter?','Hindi. Sinasadya ito para iisa lang ang pinanggagalingan ng songs, ang Awitan, at hindi magkapatong ang edits. Sabihan ang song leader, o buksan ang Awitan sa ibang tab kung ikaw rin ang nag-e-edit.'),
  ('Paano kung sabay na nagpe-present at naglead sa phones ang song leader?','Iisa lang dapat ang nagle-Lead. Kapag sumusunod ang phones sa Presenter (📱 Phones), huwag nang pindutin ng song leader ang Lead sa Awitan.')],
 ser=both)

page('awitan-presenter',
 'Awitan Presenter: Lyrics on the Church TV, Live from the Worship Team\'s Lineup · Guide',
 'How Awitan and Awitan Presenter work together: the song leader prepares the lineup on a phone, and it shows up on the church TV within seconds, even during the service. With a stage screen, Bible verses and Phones follow.',
 'Lyrics on the TV, live from the Awitan lineup',
 'The song leader prepares the lineup. The media volunteer presents. No more passing files around.',
 'Guide · Awitan Team · Part 6',
 [('familiar','Sound familiar?'),('how','How it works'),('roles','Who does what'),('connect','Connect the Presenter to the team'),('sunday','One Sunday, step by step'),('live','Changes during the service'),('sermon','Sermon slides in the lineup'),('more','What else it does'),('faq','FAQ')],
 f'''<h2 id="familiar">Sound familiar?</h2>
<p class="story">Sunday, 8 a.m. The media volunteer sits at the media table with the PowerPoint made on Saturday. Then the song leader messages: “I changed song number 2, and we're adding one after the offering.” Now someone has to find the lyrics, type a new slide and hope there are no typos. Ten minutes to go before worship.</p>
<p>That is what <b>Awitan Presenter</b> fixes. The lineup on the TV is the worship team's own lineup in <a href="/songs/">Awitan</a>. When the song leader changes something on a phone, it shows up on the media laptop within seconds, ready to put on the TV.</p>

<h2 id="how">How it works</h2>
<div class="feat">
<div><span class="i">🎤</span><b>In Awitan: the song leader</b><p>Makes the lineup, chooses each song's key, fixes lyrics and the song order, on a phone or a laptop.</p></div>
<div><span class="i">🔄</span><b>Automatic sync</b><p>Every save in Awitan reaches the Presenter in about 3 to 5 seconds. No files to send.</p></div>
<div><span class="i">📺</span><b>In the Presenter: the media volunteer</b><p>Picks the song, checks the slides and puts them on the TV. The Presenter cannot change songs, so edits never clash.</p></div>
<div><span class="i">📶</span><b>Even if the internet goes out</b><p>The songs are saved on the laptop. The service goes on, and updates come in again when the internet is back.</p></div>
</div>

<p class="tip">📲➡️📺 <b>Nothing to send to the Presenter.</b> Awitan and Awitan Presenter open the <b>same team library</b>: the same songs and the same lineups. A lineup made or changed in Awitan appears in Awitan Presenter by itself, within seconds. No export, no file, no “Send to TV” button; the Presenter only needs the team link once.</p>
<h2 id="roles">Who does what</h2>
<table class="tbl"><tr><th></th><th>Song leader (Awitan)</th><th>Media volunteer (Presenter)</th></tr>
<tr><td>Choose and edit songs</td><td>✓</td><td></td></tr>
<tr><td>Make the lineup and choose keys</td><td>✓</td><td></td></tr>
<tr><td>Fix a typo in the lyrics</td><td>✓</td><td>✓ in Edit slides</td></tr>
<tr><td>TV look: font, background, logo</td><td></td><td>✓</td></tr>
<tr><td>Bible verses, announcements, countdown</td><td></td><td>✓</td></tr>
<tr><td>Move the slides while singing</td><td></td><td>✓</td></tr></table>

<h2 id="connect">Connect the Presenter to the team (once)</h2>
<ol class="steps">
<li>The song leader: in Awitan, open the <span class="ui">Team</span> tab. In the <b>📺 Lyrics on the church TV</b> card, copy the <b>Presenter link</b> and send it to the media volunteer.</li>
<li>The media volunteer: open the link on the laptop connected to the TV, in Chrome or Edge. The team library is added to the Presenter by itself.</li>
<li>If the song leader and the media use the same laptop, no link is needed. In the Awitan lineup, just click <span class="ui">📺 TV</span>.</li>
</ol>
<div class="tip">The Presenter link carries the worship team link: it can show and fix lineups, but cannot change the team or its links. Send it only to the media volunteer, never to a public group.</div>
<p>For the HDMI cable, extending the display and full screen, read <a href="/guides/en/church-tv-lyrics/">How to put lyrics on the church TV or projector</a>.</p>

<h2 id="sunday">One Sunday, step by step</h2>
<ol class="steps">
<li><b>Thursday:</b> the song leader makes a lineup in Awitan dated Sunday. It already shows up in the Presenter.</li>
<li><b>Saturday:</b> after practice, one song's key changes and the order is adjusted. The Presenter follows by itself, and the stage screen's chords are in the new key too.</li>
<li><b>Sunday, 30 minutes before:</b> the media volunteer opens the Presenter and the TV screen, and shows the countdown.</li>
<li><b>Worship:</b> click the first song, then use <span class="ui">→</span> or the clicker. At the last slide, Next goes to the next song in the lineup.</li>
<li><b>Preaching:</b> show Bible verses from the Bible tab, or black out the screen (<span class="ui">B</span>) during prayer.</li>
</ol>

<h2 id="live">Changes during the service</h2>
<p>The song leader spots a wrong word in the chorus? Fix it in Awitan and save. Within seconds the slide changes, <b>even if it is already on the TV</b>, and the TV stays on the same part of the song. A small notice appears on the media laptop: “Updated from Awitan”.</p>
<p>When the order changes or a song is added, the Presenter's lineup changes too. It does not touch what is on the TV until the media volunteer moves on.</p>

<h2 id="sermon">Sermon slides in the same lineup</h2>
<p>The pastor makes the sermon slides in <a href="/sermon-slides/">Pangaral: Sermon Verse Slides</a>: upload the Word file, and every Bible verse and bold main point becomes a slide. Then tap <b>Send to Awitan Presenter</b>, pick the team and the lineup (for example “Sunday 9 AM”), and tap <b>Send to the lineup</b>.</p>
<p>The sermon appears in the lineup as one item, “📖” and its title, between the songs. Move it in Awitan to where it belongs, for example after the worship set. In the Presenter, click it like a song: the slides show on the TV exactly as the pastor made them, with the same colors, letters and verse splits, and the clicker moves through them. After the last sermon slide, the next item in the lineup comes up.</p>
<p>If the pastor fixes something before the service, sending again replaces the slides in the same place, and the Presenter shows the new ones within seconds. One laptop for everything? In Pangaral, tap <b>Open in Presenter on this computer</b> instead; the slides also appear under “More › Sermon slides”. No lineup yet? Pick <b>Save to the team’s sermon slides (no lineup)</b> at the top of the list. The media team finds them in Awitan Presenter › More › Sermon slides and adds them to the lineup later.</p>
<p>Started the slides on another phone or computer? When you send, Pangaral sees that the lineup already has sermon slides and asks whether to <b>replace</b> them, so the lineup keeps one sermon in its place. A new sermon (a new file, or after <b>Clear</b>) asks too, so last week’s slides are never changed by mistake.</p>
<p>Want the sermon to look like the songs? In the Presenter, open <b>Look › Sermon slides › Same look as the songs</b>. With <b>Bottom (livestream)</b>, sermon slides always use the songs’ look, so the words sit low over the camera picture.</p>
<p>Cell group with phones only? The sermon shows on the phones too: in Awitan’s <b>Start worship</b> it comes between the songs as easy-to-read text with the verses, and it is in the lineup link from <b>Send to group</b> and in <b>Copy as text for Messenger</b>. When <b>Phones follow the TV</b> is on (in 📱 Phones), the phones highlight the slide that is on the TV.</p>
<p class="note">Sending to a lineup needs the updated Awitan team server (December 6, 2026). Whoever set it up pastes the new <code>worker.js</code> once, the same way as before.</p>

<h2 id="more">What else it does</h2>
<div class="feat">
<div><span class="i">🎸</span><b>Stage screen</b><p>For singers and band: chords in the lineup's key, the next part, a clock and messages from the media table like “Repeat chorus”.</p></div>
<div><span class="i">📱</span><b>Lyrics on phones</b><p>Click 📱 Phones for the lineup link and a QR code. You can also put the QR code on the TV for the congregation to scan. Their phones show which part is on the TV.</p></div>
<div><span class="i">📖</span><b>Bible verses</b><p>Type John 3:16 or Juan 3:16-18. BSB, KJV, MSB, WEB, Ang Biblia 1905 and Ang Salita ng Diyos are built in.</p></div>
<div><span class="i">🗒</span><b>Sermon slides</b><p>Slides from Pangaral sit in the lineup with the songs and show exactly as the pastor made them.</p></div>
<div><span class="i">⏱</span><b>Countdown and notices</b><p>A countdown before the service, announcement slides, pictures, and text that scrolls along the bottom of the screen.</p></div>
<div><span class="i">🎥</span><b>Lyrics on the livestream</b><p>Words low on the camera picture in OBS or vMix, in step with the TV, with their own look. <a href="/guides/en/obs-lyrics-overlay/">How</a>.</p></div>
<div><span class="i">✂️</span><b>Edit slides</b><p>A text box: Enter for a new line, Backspace to join, an empty line for a new slide, A− A+ for size. Type over a wrong word to fix the typo for the whole team. During the service, the − and + keys make the slide on the TV smaller or bigger.</p></div>
<div><span class="i">⏹</span><b>Stop</b><p>One click (or X) takes everything off the TV and stops the video and the phones following.</p></div>
<div><span class="i">🖼</span><b>Media</b><p>PDF slides from PowerPoint or Canva, pictures and videos with sound, kept on the laptop.</p></div>
</div>
{CTAE.format('Free with no sign-up. Use it with your team library in Awitan.')}''',
 [('Do we need a Team in Awitan?','For live sync from the song leader\'s phone, yes. If only one laptop is used, the Presenter can also read the Awitan library on that laptop, without a Team.'),
  ('How fast do changes show up?','Usually 3 to 5 seconds after saving in Awitan, as long as the song leader\'s phone and the media laptop have internet.'),
  ('Can I edit lyrics in the Presenter?','No. This is on purpose, so the songs have one source, Awitan, and edits never clash. Tell the song leader, or open Awitan in another tab if you edit the songs yourself.'),
  ('What if the song leader also leads the phones?','Only one person should lead. When phones follow the Presenter (📱 Phones), the song leader should not also tap Lead in Awitan.')],
 lang='en',ser=both)

# =====================================================================
# 3. Comparison
# =====================================================================
ROWS_FIL=[('Presyo','Libre','Libre (open source)','Libre (open source)','May bayad; subscription para sa bagong users'),
 ('Install','Wala, sa browser lang','I-install (Windows, Mac, Linux)','I-install (Windows, Mac, Linux)','I-install (Windows, Mac)'),
 ('Saan galing ang songs','Live mula sa Awitan ng worship team','Sariling song database sa computer','Sariling song database sa computer','Sariling library sa computer'),
 ('Pagbabago mula sa phone ng song leader','✓ Lumalabas sa loob ng ilang segundo','Sa remote, kung nasa iisang network','Sa remote, kung nasa iisang network','Sa remote app at ibang tools'),
 ('Lyrics sa phones ng congregation','✓ Lineup link at QR code sa TV, sumusunod kahit saan may internet','✓ Mobile Lyrics, sa iisang network','Sa stage view sa browser, sa iisang network','Sa dagdag na tools'),
 ('Stage screen na may chords','✓','✓ Stage View','✓ Stage at Chord view','✓'),
 ('Bible','BSB, KJV, MSB, WEB, Ang Biblia 1905, Ang Salita ng Diyos','Maraming version (puwedeng mag-import)','Maraming version (puwedeng mag-download o mag-import)','Maraming version (may bayad ang iba)'),
 ('PowerPoint','I-save bilang PDF, saka idagdag (bawat page ay slide)','✓ (kailangan ng PowerPoint o LibreOffice)','✓ (kailangan ng PowerPoint o LibreOffice)','✓'),
 ('Video na may tunog','✓','✓','✓','✓'),
 ('Remote control mula sa phone','Wala pa','✓ Mobile Remote','✓ Web remote at apps','✓'),
 ('Pag-import mula sa ibang software','Sa Awitan: PDF, Word, ChordPro, screenshots, spreadsheet','✓ Marami','✓ Marami','✓')]
ROWS_EN=[('Price','Free','Free (open source)','Free (open source)','Paid; subscription for new users'),
 ('Install','None, runs in the browser','Install (Windows, Mac, Linux)','Install (Windows, Mac, Linux)','Install (Windows, Mac)'),
 ('Where songs come from','Live from the worship team\'s Awitan','Its own song database on the computer','Its own song database on the computer','Its own library on the computer'),
 ('Changes from the song leader\'s phone','✓ Show up within seconds','Through the remote, on the same network','Through the remote, on the same network','Through the remote app and other tools'),
 ('Lyrics on the congregation\'s phones','✓ Lineup link and QR code on the TV, follows anywhere with internet','✓ Mobile Lyrics, on the same network','Through the browser stage view, on the same network','With extra tools'),
 ('Stage screen with chords','✓','✓ Stage View','✓ Stage and Chord views','✓'),
 ('Bible','BSB, KJV, MSB, WEB, Ang Biblia 1905, Ang Salita ng Diyos','Many versions (can import)','Many versions (download or import)','Many versions (some paid)'),
 ('PowerPoint','Save as PDF, then add it (each page is a slide)','✓ (needs PowerPoint or LibreOffice)','✓ (needs PowerPoint or LibreOffice)','✓'),
 ('Video with sound','✓','✓','✓','✓'),
 ('Remote control from a phone','Not yet','✓ Mobile Remote','✓ Web remote and apps','✓'),
 ('Import from other software','In Awitan: PDF, Word, ChordPro, screenshots, spreadsheets','✓ Many','✓ Many','✓')]
def table(rows,head):
    return '<div style="overflow-x:auto"><table class="tbl"><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr>'+''.join('<tr>'+''.join((f'<td><b>{c}</b></td>' if i==0 else f'<td>{c}</td>') for i,c in enumerate(r))+'</tr>' for r in rows)+'</table></div>'

page('quelea-openlp-alternative',
 'Awitan Presenter, Quelea, OpenLP o ProPresenter: Alin ang Bagay sa Church Ninyo? · Gabay',
 'Patas na paghahambing ng libreng church lyrics software: Awitan Presenter, Quelea at OpenLP, kasama ang ProPresenter. Presyo, install, Bible, stage screen, lyrics sa phones, at kung alin ang bagay sa maliit na church sa Pilipinas.',
 'Awitan Presenter, Quelea, OpenLP o ProPresenter: alin ang bagay sa church ninyo?',
 'Lahat sila ay nakakapaglabas ng lyrics sa TV. Ang pagkakaiba ay nasa kung sino ang naghahanda ng songs, anong computer ang gamit, at gaano kalaki ang ministry.',
 'Gabay · Lyrics sa TV ng church · Bahagi 3',
 [('maikli','Ang maikling sagot'),('hambing','Paghahambing'),('awitan','Kailan ang Awitan Presenter'),('quelea','Kailan ang Quelea'),('openlp','Kailan ang OpenLP'),('pro','Kailan ang ProPresenter'),('lipat','Paglipat ng songs'),('faq','FAQ')],
 f'''<h2 id="maikli">Ang maikling sagot</h2>
<ul>
<li><b>Maliit na church, iisang laptop, song leader na naghahanda sa phone:</b> Awitan Presenter. Walang install, at ang lineup ng worship team ang mismong lumalabas sa TV.</li>
<li><b>Kailangang patakbuhin ang PowerPoint mismo (may animations), o remote control mula sa phone:</b> Quelea o OpenLP. Parehong libre at matagal nang ginagamit ng churches.</li>
<li><b>Malaking church na may livestream production at budget:</b> ProPresenter.</li>
</ul>
<p>Puwede ring pagsamahin: Awitan para sa songs at lineup ng worship team at sa phones ng cell groups, at ibang software sa TV kung kailangan ninyo ng features na wala pa sa Presenter.</p>

<h2 id="hambing">Paghahambing</h2>
{table(ROWS_FIL,['','Awitan Presenter','Quelea','OpenLP','ProPresenter'])}
<p class="note">Batay sa official websites at documentation ng bawat software noong Disyembre 2026. Puwedeng magbago ang features at presyo, kaya tingnan ang kanilang website bago magpasya.</p>

<h2 id="awitan">Kailan ang Awitan Presenter</h2>
<ul>
<li><b>Magkaiba ang naghahanda at nagpe-present.</b> Inihahanda ng song leader ang lineup sa phone; nagpe-present ang media sa laptop. Walang file na ipapasa, at lumalabas ang pagbabago sa loob ng ilang segundo, kahit habang nagse-service.</li>
<li><b>Hindi puwedeng mag-install</b> sa laptop, halimbawa hiram o school laptop, o Chromebook.</li>
<li><b>Gumagamit na ng Awitan</b> ang worship team para sa chords, kaya nandoon na ang songs.</li>
<li><b>Gusto ninyong nasa phones din ang lyrics</b> ng cell groups at ng mga nasa livestream, hindi lang sa loob ng church.</li>
</ul>
<p>Para sa PowerPoint, i-save muna ito bilang PDF, saka idagdag sa tab na Media: bawat page ay nagiging slide. Hindi kasama ang animations sa loob ng slide, gaya rin ng “import as images” ng ibang software. Ang wala pa: remote control mula sa phone, at pag-import ng songs diretso mula sa ibang presentation software. Para sa mga iyon, Quelea o OpenLP ang mas bagay sa ngayon.</p>

<h2 id="quelea">Kailan ang Quelea</h2>
<p>Libreng open-source software ang Quelea na ginawa para sa churches. Bagay ito kung gusto ninyo ng program na naka-install sa computer, na may video backgrounds, notices, stage view, Bible search, at <b>Mobile Lyrics</b> at <b>Mobile Remote</b> na gumagana sa phones na nakakonekta sa parehong Wi-Fi ng computer. Kaya rin nitong mag-import ng songs mula sa maraming ibang program.</p>

<h2 id="openlp">Kailan ang OpenLP</h2>
<p>Libre at open source din ang OpenLP, at gumagana sa Windows, Mac at Linux. Bagay ito kung kailangan ninyong magpalabas ng PowerPoint o LibreOffice presentations, at gusto ninyong kontrolin ang slides mula sa phone gamit ang web remote o ang apps nito. May stage view at chord view para sa band, at maraming paraan ng pag-import ng songs at Bibles.</p>

<h2 id="pro">Kailan ang ProPresenter</h2>
<p>Pang-propesyonal na software ang ProPresenter na ginagamit ng malalaking church at production teams: maraming screens, livestream graphics, at maraming integration. May bayad ito, at subscription na ang paraan ng pagbili para sa bagong users. Para sa karamihan ng maliliit na church sa Pilipinas, sobra ito sa kailangan.</p>

<h2 id="lipat">Paglipat ng songs papunta sa Awitan</h2>
<ul>
<li>Mula sa ibang software, i-export ang songs bilang <b>ChordPro</b>, text, PDF o Word, at i-import sa Awitan sa <span class="ui">From files</span>.</li>
<li>Kung nasa PowerPoint o Word ang lyrics, i-save bilang PDF o .docx at i-import. Babasahin ng Awitan ang title at lyrics.</li>
<li>Kung nasa Google Sheet o Excel ang listahan ng songs, gamitin ang spreadsheet import ng Awitan.</li>
</ul>
<p>Basahin ang <a href="/guides/lyrics-and-chords-app/">Paano gamitin ang Awitan</a> para sa detalye ng import.</p>
{CTA.format('Subukan nang libre ngayon. Walang install at walang sign-up.')}''',
 [('Libre ba talaga ang Awitan Presenter?','Oo. Libre at walang sign-up. Huwag lang alisin ang “Made by Dunong” at huwag itong ibenta.'),
  ('Alin ang pinakamadali para sa hindi techy na volunteer?','Para sa karamihan, ang Awitan Presenter, dahil walang install at nandoon na ang lineup na inihanda ng song leader. Ang PowerPoint ay puwedeng i-save bilang PDF at idagdag sa tab na Media.'),
  ('Puwede bang gamitin ang Awitan kasama ang Quelea o OpenLP?','Oo. Puwedeng Awitan ang gamitin para sa chords at lineup ng worship team at sa phones ng cell groups, at ibang software sa TV. I-export ang songs mula sa Awitan bilang ChordPro kung kailangang ilipat.'),
  ('Kailangan ba ng internet?','Kailangan ng internet sa unang bukas at para sa updates mula sa worship team. Pagkatapos, gumagana ang Awitan Presenter kahit offline. Ang Quelea at OpenLP ay hindi kailangan ng internet sa service, maliban sa ilang features.')],
 ser=pser)

page('quelea-openlp-alternative',
 'Awitan Presenter, Quelea, OpenLP or ProPresenter: Which Fits Your Church? · Guide',
 'A fair comparison of free church lyrics software: Awitan Presenter, Quelea and OpenLP, plus ProPresenter. Price, install, Bible, stage screen, lyrics on phones, and which fits a small church.',
 'Awitan Presenter, Quelea, OpenLP or ProPresenter: which fits your church?',
 'All of them can put lyrics on the TV. The difference is who prepares the songs, what computer you have and how big the ministry is.',
 'Guide · Lyrics on the church TV · Part 3',
 [('short','The short answer'),('compare','Comparison'),('awitan','When to choose Awitan Presenter'),('quelea','When to choose Quelea'),('openlp','When to choose OpenLP'),('pro','When to choose ProPresenter'),('move','Moving your songs'),('faq','FAQ')],
 f'''<h2 id="short">The short answer</h2>
<ul>
<li><b>A small church, one laptop, a song leader who prepares on a phone:</b> Awitan Presenter. Nothing to install, and the worship team's own lineup is what shows up on the TV.</li>
<li><b>You need to run PowerPoint itself (with animations) or remote control from a phone:</b> Quelea or OpenLP. Both are free and have served churches for years.</li>
<li><b>A large church with livestream production and a budget:</b> ProPresenter.</li>
</ul>
<p>You can also combine them: Awitan for the worship team's songs and lineups and for cell groups' phones, and other software on the TV if you need features the Presenter does not have yet.</p>

<h2 id="compare">Comparison</h2>
{table(ROWS_EN,['','Awitan Presenter','Quelea','OpenLP','ProPresenter'])}
<p class="note">Based on each program's official website and documentation in December 2026. Features and prices can change, so check their websites before you decide.</p>

<h2 id="awitan">When to choose Awitan Presenter</h2>
<ul>
<li><b>Different people prepare and present.</b> The song leader prepares the lineup on a phone; the media volunteer presents on the laptop. No files to pass around, and changes show up within seconds, even during the service.</li>
<li><b>You cannot install software</b> on the laptop, for example a borrowed or school laptop, or a Chromebook.</li>
<li><b>Your worship team already uses Awitan</b> for chords, so the songs are already there.</li>
<li><b>You want the lyrics on phones too</b>, for cell groups and people watching the livestream, not only inside the church.</li>
</ul>
<p>For PowerPoint, save it as a PDF first, then add it in the Media tab: each page becomes a slide. Animations inside a slide do not carry over, the same as other software's “import as images”. Not there yet: remote control from a phone, and importing songs straight from other presentation software. For those, Quelea or OpenLP fit better for now.</p>

<h2 id="quelea">When to choose Quelea</h2>
<p>Quelea is free, open-source software made for churches. It fits if you want a program installed on the computer, with video backgrounds, notices, a stage view, Bible search, and <b>Mobile Lyrics</b> and <b>Mobile Remote</b> for phones on the same Wi-Fi as the computer. It can also import songs from many other programs.</p>

<h2 id="openlp">When to choose OpenLP</h2>
<p>OpenLP is also free and open source, and runs on Windows, Mac and Linux. It fits if you need to show PowerPoint or LibreOffice presentations and want to control the slides from a phone with its web remote or apps. It has stage and chord views for the band and many ways to import songs and Bibles.</p>

<h2 id="pro">When to choose ProPresenter</h2>
<p>ProPresenter is professional software used by large churches and production teams: many screens, livestream graphics and lots of integrations. It is paid, and new users buy it as a subscription. For most small churches, it is more than they need.</p>

<h2 id="move">Moving your songs to Awitan</h2>
<ul>
<li>From other software, export the songs as <b>ChordPro</b>, text, PDF or Word, and import them in Awitan under <span class="ui">From files</span>.</li>
<li>If the lyrics are in PowerPoint or Word, save them as PDF or .docx and import them. Awitan reads the title and lyrics.</li>
<li>If your song list is in a Google Sheet or Excel, use Awitan's spreadsheet import.</li>
</ul>
<p>Read <a href="/guides/lyrics-and-chords-app/">how to use Awitan</a> for import details.</p>
{CTAE.format('Try it free now. Nothing to install and no sign-up.')}''',
 [('Is Awitan Presenter really free?','Yes. Free with no sign-up. Just keep the “Made by Dunong” credit and do not sell it.'),
  ('Which is easiest for a volunteer who is not techy?','For most, Awitan Presenter, because there is nothing to install and the song leader\'s lineup is already there. A PowerPoint can be saved as PDF and added in the Media tab.'),
  ('Can Awitan be used with Quelea or OpenLP?','Yes. You can use Awitan for the worship team\'s chords and lineups and for cell groups\' phones, and other software on the TV. Export songs from Awitan as ChordPro if you need to move them.'),
  ('Do we need internet?','Internet is needed the first time and for updates from the worship team. After that, Awitan Presenter works offline. Quelea and OpenLP do not need internet during the service, except for some features.')],
 lang='en',ser=pser)
print('presenter guides ok')
