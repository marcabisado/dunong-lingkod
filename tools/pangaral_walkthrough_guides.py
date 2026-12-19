# Pangaral walkthroughs: five beginner step-by-step pages (first sermon slides, send to Sunday's lineup through the
# Awitan team link, present it yourself, Bible class, your own Bible version) plus a hub (/guides/pangaral-walkthroughs/),
# in Taglish and English. Screenshots: tools/howto_shots/pangaral_walkthrough_shots.py (run it first).
# Run: python3 tools/pangaral_walkthrough_guides.py, then python3 tools/build.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walkthrough_common import *
HUB = ('pangaral-walkthroughs', 'All Pangaral walkthroughs', 'Lahat ng Pangaral walkthroughs')
PG = '<a href="/sermon-slides/">agapay.dunong.org/sermon-slides</a>'
ALL = []
def guide(slug, icon, first_img, en, tl):
    c = {}
    for lang, d in (('en', en), ('fil', tl)): c[lang] = build('pg', 'Pangaral', HUB, slug, lang, d, first_img)
    ALL.append((slug, icon, en['meta'], tl['meta'], c['en']))
WORDS_EN = words([('Pangaral', 'The free app that turns your sermon file into Bible verse slides. It opens in Chrome or Edge, with no sign-up.'),
                  ('Main point', 'A sentence you made bold in your sermon. It gets its own slide.'),
                  ('Lineup', 'The list of songs (and now your sermon) for a service, kept in Awitan by the worship team.'),
                  ('Team link', 'The worship team link from Awitan’s Team tab. Pasting it once in Pangaral connects your laptop to the team.')])
WORDS_TL = words([('Pangaral', 'Ang libreng app na ginagawang Bible verse slides ang sermon file mo. Bumubukas ito sa Chrome o Edge, walang sign-up.'),
                  ('Main point', 'Pangungusap na ginawa mong bold sa sermon mo. May sarili itong slide.'),
                  ('Lineup', 'Ang listahan ng songs (at ngayon, ang sermon mo) para sa isang service, nasa Awitan at inaasikaso ng worship team.'),
                  ('Team link', 'Ang worship team link mula sa Team tab ng Awitan. Kapag na-paste minsan sa Pangaral, konektado na sa team ang laptop mo.')])

# =====================================================================
# 1. YOUR FIRST SERMON SLIDES
# =====================================================================
guide('pangaral-walkthrough-first-slides', '📖', 'first-found', dict(
meta=dict(
 title='Pangaral Walkthrough: Make Your First Sermon Slides From a Word File · Step by Step',
 desc='For pastors new to computers: open Pangaral, choose your Word sermon, check the verses it found, add or remove a verse, choose English or Tagalog, add a title slide, pick colors, and download PowerPoint or PDF. A picture for every step.',
 h1='Walkthrough: make your first sermon slides from a Word file',
 lead='You type the sermon as usual. Pangaral finds the verses and makes the slides. Go slowly; every step shows what you should see.',
 intro=f'''<p class="story">Ptr. Ramon writes his sermons in Microsoft Word. Every Saturday night he used to copy each Bible verse into PowerPoint, one by one. This Saturday he tries Pangaral for the first time.</p>
{who([('Who this is for','Pastors, preachers and devotion leaders'),('What you need','A laptop with Chrome or Edge and internet, and your sermon in Word (.docx), PDF or text'),('How long','About 10 minutes the first time, 3 minutes after that'),('What it costs','Nothing. No sign-up. Your sermon stays on your laptop.')])}
<h2 id="words">Words to know first</h2>{WORDS_EN}
{tip('One small thing to do while writing: make your main points <b>bold</b> in Word (select the sentence, press Ctrl + B). Write the verses the usual way, for example “John 3:16” or “Juan 3:16”.')}'''),
parts=[
 ('open', 'Open Pangaral and choose your sermon', 'Ptr. Ramon, at his laptop', [
  ('first-open', 'Open Pangaral and choose Preacher',
   f'<ol><li>Open Chrome or Edge and go to {PG}.</li><li>On the right, click <b>Preacher</b> (for sermons and devotionals).</li><li>Under <b>1 Your sermon</b>, click <b>Choose your sermon file, or drop it here</b>.</li></ol>', 'Preacher, then Choose your sermon file'),
  ('first-found', 'Pick your Word file',
   '<p>A window opens. Find your sermon (often in Documents or Downloads), click it, then click <b>Open</b>.</p>'
   + see('Your file name under “Your sermon”, a line like “5 verses found · 3 main points”, and a big preview of your title slide on the left.', True)
   + fix('Nothing was found? Check that the verses are written with the book, chapter and verse, like “Romans 8:28”. Using Google Docs? Click File › Download › Microsoft Word (.docx) first.', True), 'The file is read; the verses are found'),
  ('first-bold', 'Your bold sentences become main point slides',
   '<p>Leave <b>Make slides for words in bold (main points)</b> ticked. Each bold sentence in your sermon gets its own slide, in the order of your sermon.</p>', 'Make slides for words in bold'),
  (None, 'No Word file? Paste the sermon',
   '<p>You can also copy your sermon from anywhere (Messenger, Notes, an email) and paste it in the box <b>Or paste your sermon here</b>, then click <b>Find the verses</b>.</p>'),
 ]),
 ('check', 'Check the verses', 'Ptr. Ramon', [
  ('first-list', 'Open the list of verses',
   '<p>Under <b>2 Check the verses</b>, click the line with the number of verses found (<b>Show the list</b>). Each verse and main point is shown in order, with its words from the Bible.</p>'
   + tip('Tagalog book names work too: “Juan 14:15” was found and shown as John 14:15.'), 'Each verse with its words'),
  ('first-untick', 'Don’t want a verse on the screen? Untick it',
   '<p>Click the box beside a verse to untick it. That verse stays in your sermon but gets no slide. Use ↑ ↓ to move a verse, and ✕ to remove it.</p>', 'Untick a verse you will not show'),
  ('first-add', 'Add a verse that is not in your file',
   f'<p>Under <b>Add a verse</b>, type the reference, for example <b>Hebrews 11:1</b>, and click {U("Add")}. A new slide is added.</p>', 'Add a verse'),
 ]),
 ('slides', 'Make the slides look right', 'Ptr. Ramon', [
  ('first-lang', 'English, Tagalog, or both',
   '<p>Under <b>3 Slides › Verses on the slides</b>, choose:</p><ul><li><b>English</b> (BSB, KJV, MSB or WEB)</li><li><b>English, with Tagalog below</b></li><li><b>Tagalog only</b> (Ang Biblia 1905 or Ang Salita ng Diyos)</li><li><b>Tagalog, with English below</b></li></ul>', 'Verses on the slides'),
  ('first-title', 'The title slide',
   '<p>Keep <b>Add a title slide</b> ticked. The sermon title is filled in from your file. Type your name under <b>Preacher</b>, and the date if you like.</p>', 'Sermon title and preacher'),
  ('first-look', 'Choose the colors',
   '<p>Click <b>Slide look</b> to open it. Click a color box under <b>Colors</b>. You can also choose bigger letters (<b>Less text, bigger letters</b>) for older members, and a style of letters.</p>', 'Slide look: colors'),
  ('first-preview', 'Look through your slides',
   '<p>On the left, click <b>›</b> to go to the next slide and <b>‹</b> to go back, or click any small slide in the row.</p>'
   + see('Your title slide, then your main points and verses, in the order of your sermon.', True), 'Look through the slides'),
 ]),
 ('done', 'Use your slides', 'Ptr. Ramon', [
  ('first-download', 'Download PowerPoint or PDF',
   f'<p>Click {U("Download PowerPoint")} or {U("Download PDF")}. The file goes to your Downloads folder. You can open the PowerPoint and change anything, or give the file to your media volunteer.</p>', 'Download PowerPoint, Download PDF'),
  (None, 'Next steps',
   '<p>Your sermon and settings stay on this laptop, so they are still here next time. From here you can:</p><ul><li><a href="/guides/en/pangaral-walkthrough-send-to-lineup/">Send the slides to Sunday’s lineup</a>, so the media volunteer shows them with Awitan Presenter.</li><li><a href="/guides/en/pangaral-walkthrough-present-yourself/">Show them on the TV yourself</a>.</li></ul>'),
 ]),
],
after=checklist(['Main points made bold in Word', 'Pangaral opened, Preacher chosen, sermon file picked', 'Verses checked in the list, one unticked or added if needed', 'English or Tagalog chosen', 'Title slide with your name', 'Colors chosen', 'PowerPoint or PDF downloaded, or sent to the lineup']),
faq=[('Is my sermon uploaded to the internet?', 'No. Pangaral reads your file on your own laptop. Only when you send the slides to your team’s lineup are the slides shared with your team.'),
     ('Can I use the NKJV?', 'Yes, by typing or pasting the verse yourself. See the <a href="/guides/en/pangaral-walkthrough-own-version/">own Bible version walkthrough</a>.'),
     ('Does it work without internet?', 'Yes, once the page has been opened with internet on this laptop. Click “Save all 7 Bibles for offline” to keep every Bible.')],
rel=[('/guides/en/sermon-verse-slides/', 'Sermon verse slides: how Pangaral works'), ('/guides/en/sermon-main-points-bold/', 'Main points from bold text'), ('/guides/en/sermon-slides-powerpoint/', 'Sermon slides as PowerPoint')]),
dict(
meta=dict(
 title='Pangaral Walkthrough: Gawin ang Unang Sermon Slides Mo Mula sa Word File · Hakbang-hakbang',
 desc='Para sa mga pastor na hindi sanay sa computer: buksan ang Pangaral, piliin ang Word sermon mo, tingnan ang verses na nahanap, magdagdag o mag-alis ng verse, pumili ng English o Tagalog, maglagay ng title slide, pumili ng kulay, at i-download bilang PowerPoint o PDF. May picture ang bawat hakbang.',
 h1='Walkthrough: gawin ang unang sermon slides mo mula sa Word file',
 lead='I-type ang sermon gaya ng dati. Ang Pangaral ang hahanap ng verses at gagawa ng slides. Dahan-dahan lang; ipinapakita ng bawat hakbang kung ano ang dapat makita.',
 intro=f'''<p class="story">Sa Microsoft Word isinusulat ni Ptr. Ramon ang sermons niya. Tuwing Sabado ng gabi, isa-isa niyang kinokopya noon ang bawat Bible verse papunta sa PowerPoint. Ngayong Sabado, susubukan niya ang Pangaral sa unang pagkakataon.</p>
{who([('Para kanino ito','Sa mga pastor, mangangaral at devotion leaders'),('Ano ang kailangan','Laptop na may Chrome o Edge at internet, at ang sermon mo sa Word (.docx), PDF o text'),('Gaano katagal','Mga 10 minuto sa unang beses, 3 minuto pagkatapos'),('Magkano','Libre. Walang sign-up. Nasa laptop mo lang ang sermon mo.')])}
<h2 id="words">Mga salitang dapat munang malaman</h2>{WORDS_TL}
{tip('Isang maliit na bagay habang nagsusulat: gawing <b>bold</b> sa Word ang main points mo (piliin ang pangungusap, pindutin ang Ctrl + B). Isulat ang verses gaya ng dati, halimbawa “Juan 3:16” o “John 3:16”.')}'''),
parts=[
 ('open', 'Buksan ang Pangaral at piliin ang sermon mo', 'Ptr. Ramon, sa laptop niya', [
  ('first-open', 'Buksan ang Pangaral at piliin ang Preacher',
   f'<ol><li>Buksan ang Chrome o Edge at pumunta sa {PG}.</li><li>Sa kanan, i-click ang <b>Preacher</b> (para sa sermons at devotionals).</li><li>Sa <b>1 Ang sermon mo</b>, i-click ang <b>Piliin ang sermon file mo, o i-drop dito</b>.</li></ol>', 'Preacher, tapos Piliin ang sermon file mo'),
  ('first-found', 'Piliin ang Word file mo',
   '<p>May window na bubukas. Hanapin ang sermon mo (madalas nasa Documents o Downloads), i-click ito, tapos i-click ang <b>Open</b>.</p>'
   + see('Ang pangalan ng file mo sa ilalim ng “Ang sermon mo”, isang linya gaya ng “5 verses found · 3 main points”, at malaking preview ng title slide mo sa kaliwa.', False)
   + fix('Walang nahanap? Tingnan kung nakasulat ang verses na may libro, chapter at verse, gaya ng “Roma 8:28”. Gumagamit ng Google Docs? I-click muna ang File › Download › Microsoft Word (.docx).', False), 'Nabasa ang file; nahanap ang verses'),
  ('first-bold', 'Magiging main point slides ang mga naka-bold',
   '<p>Hayaang naka-tsek ang <b>Gumawa ng slides para sa mga salitang naka-bold (main points)</b>. May sariling slide ang bawat naka-bold na pangungusap sa sermon mo, ayon sa pagkakasunod sa sermon.</p>', 'Gumawa ng slides para sa naka-bold'),
  (None, 'Walang Word file? I-paste ang sermon',
   '<p>Puwede ring kopyahin ang sermon mo mula kahit saan (Messenger, Notes, email) at i-paste sa box na <b>O i-paste dito ang sermon mo</b>, tapos i-click ang <b>Hanapin ang verses</b>.</p>'),
 ]),
 ('check', 'Tingnan ang verses', 'Ptr. Ramon', [
  ('first-list', 'Buksan ang listahan ng verses',
   '<p>Sa <b>2 Tingnan ang verses</b>, i-click ang linya na may bilang ng nahanap na verses (<b>Ipakita ang listahan</b>). Ipinapakita ang bawat verse at main point ayon sa ayos, kasama ang mga salita mula sa Bible.</p>'
   + tip('Gumagana ang Tagalog na pangalan ng libro: nahanap ang “Juan 14:15” at ipinakita bilang John 14:15 sa English.'), 'Bawat verse at ang mga salita nito'),
  ('first-untick', 'Ayaw ipakita ang isang verse? Alisin ang tsek',
   '<p>I-click ang box sa tabi ng verse para alisin ang tsek. Nasa sermon mo pa rin ang verse pero wala itong slide. Gamitin ang ↑ ↓ para ilipat ang verse, at ✕ para alisin ito.</p>', 'Alisin ang tsek sa verse na hindi ipapakita'),
  ('first-add', 'Magdagdag ng verse na wala sa file mo',
   f'<p>Sa <b>Magdagdag ng verse</b>, i-type ang reference, halimbawa <b>Hebreo 11:1</b>, at i-click ang {U("Idagdag")}. May bagong slide na madadagdag.</p>', 'Magdagdag ng verse'),
 ]),
 ('slides', 'Ayusin ang itsura ng slides', 'Ptr. Ramon', [
  ('first-lang', 'English, Tagalog, o pareho',
   '<p>Sa <b>3 Slides › Verses sa slides</b>, piliin:</p><ul><li><b>English</b> (BSB, KJV, MSB o WEB)</li><li><b>English, may Tagalog sa ilalim</b></li><li><b>Tagalog lang</b> (Ang Biblia 1905 o Ang Salita ng Diyos)</li><li><b>Tagalog, may English sa ilalim</b></li></ul>', 'Verses sa slides'),
  ('first-title', 'Ang title slide',
   '<p>Hayaang naka-tsek ang <b>Magdagdag ng title slide</b>. Nakuha na mula sa file mo ang pamagat ng sermon. I-type ang pangalan mo sa <b>Mangangaral</b>, at ang petsa kung gusto mo.</p>', 'Pamagat ng sermon at mangangaral'),
  ('first-look', 'Pumili ng kulay',
   '<p>I-click ang <b>Itsura ng slides</b> para buksan ito. I-click ang isang kulay sa <b>Kulay</b>. Puwede ring pumili ng mas malaking letra (<b>Kaunting text, malalaking letra</b>) para sa nakatatandang members, at istilo ng letra.</p>', 'Itsura ng slides: kulay'),
  ('first-preview', 'Tingnan ang slides mo',
   '<p>Sa kaliwa, i-click ang <b>›</b> para sa susunod na slide at <b>‹</b> para bumalik, o i-click ang kahit anong maliit na slide sa hanay.</p>'
   + see('Ang title slide mo, tapos ang main points at verses, ayon sa ayos ng sermon mo.', False), 'Tingnan ang slides'),
 ]),
 ('done', 'Gamitin ang slides mo', 'Ptr. Ramon', [
  ('first-download', 'I-download bilang PowerPoint o PDF',
   f'<p>I-click ang {U("I-download ang PowerPoint")} o {U("I-download ang PDF")}. Mapupunta ang file sa Downloads folder mo. Puwede mong buksan ang PowerPoint at baguhin ang kahit ano, o ibigay ang file sa media volunteer mo.</p>', 'I-download ang PowerPoint, I-download ang PDF'),
  (None, 'Susunod na hakbang',
   '<p>Nasa laptop na ito ang sermon at settings mo, kaya nandito pa rin sa susunod. Mula rito, puwede mong:</p><ul><li><a href="/guides/pangaral-walkthrough-send-to-lineup/">Ipadala ang slides sa lineup ngayong Linggo</a>, para ipakita ito ng media volunteer gamit ang Awitan Presenter.</li><li><a href="/guides/pangaral-walkthrough-present-yourself/">Ikaw mismo ang magpakita nito sa TV</a>.</li></ul>'),
 ]),
],
after=checklist(['Naka-bold ang main points sa Word', 'Nabuksan ang Pangaral, napili ang Preacher at ang sermon file', 'Natingnan ang verses sa listahan, may inalis o idinagdag kung kailangan', 'Napili ang English o Tagalog', 'Title slide na may pangalan mo', 'Napili ang kulay', 'Na-download ang PowerPoint o PDF, o naipadala sa lineup']),
faq=[('Naa-upload ba sa internet ang sermon ko?', 'Hindi. Sa laptop mo mismo binabasa ng Pangaral ang file mo. Kapag ipinadala mo lang ang slides sa lineup ng team, saka ito naibabahagi sa team mo.'),
     ('Puwede ko bang gamitin ang NKJV?', 'Oo, kung ikaw ang magta-type o magpe-paste ng verse. Tingnan ang <a href="/guides/pangaral-walkthrough-own-version/">walkthrough para sa sariling Bible version</a>.'),
     ('Gumagana ba ito kahit walang internet?', 'Oo, kapag nabuksan na ang page nang may internet sa laptop na ito. I-click ang “I-save ang 7 Bible para sa offline” para maitago ang lahat ng Bible.')],
rel=[('/guides/sermon-verse-slides/', 'Sermon verse slides: paano gumagana ang Pangaral'), ('/guides/sermon-main-points-bold/', 'Main points mula sa naka-bold na text'), ('/guides/sermon-slides-powerpoint/', 'Sermon slides bilang PowerPoint')]))

# =====================================================================
# 2. SEND TO SUNDAY'S LINEUP (Awitan team link → Presenter)
# =====================================================================
guide('pangaral-walkthrough-send-to-lineup', '🎵', 'send-pick', dict(
meta=dict(
 title='Pangaral Walkthrough: Send Your Sermon Slides to Sunday’s Lineup in Awitan and the Church TV · Step by Step',
 desc='Start in Awitan: the coordinator sends the worship team link, the pastor pastes it once in Pangaral, then sends the slides to Sunday’s lineup. They appear in Awitan and in Awitan Presenter on the church TV.',
 h1='Walkthrough: send your sermon slides to Sunday’s lineup',
 lead='No more USB sticks on Sunday morning. The pastor sends the slides from home; the media volunteer finds them in the lineup.',
 intro=f'''<p class="story">Ptr. Ramon made his slides (see <a href="/guides/en/pangaral-walkthrough-first-slides/">your first sermon slides</a>). Bro. Ben runs the church TV with Awitan Presenter. Instead of passing a file, they connect Pangaral to the worship team once. Kuya Jun, who keeps the songs in Awitan, gives the pastor the team link.</p>
{who([('Who this is for','The pastor, with the worship team coordinator'),('Before this','The church uses Awitan for the songs (see the <a href="/guides/en/awitan-walkthrough-team-coordinator/">coordinator walkthrough</a>)'),('How long','5 minutes the first time, 1 minute after that'),('What it does','Puts the sermon slides in the lineup, after the songs, for Awitan, the Presenter and members’ phones')])}'''),
parts=[
 ('awitan', 'In Awitan: get the team link', 'Kuya Jun, on his phone', [
  ('send-awlink', 'Copy the worship team link',
   f'<ol><li>Open Awitan and tap {U("Team")} at the bottom.</li><li>Under <b>Team links › Worship team link</b>, tap {U("Copy")}.</li><li>Send it to the pastor in a private message.</li></ol>'
   + tip('Send the worship team link, not the editor link. With it, the pastor can add sermon slides to lineups but cannot change the team’s settings.'), 'Awitan › Team › Worship team link › Copy'),
 ]),
 ('join', 'In Pangaral: connect once', 'Ptr. Ramon, at his laptop', [
  ('send-paste', 'Open Send to Awitan Presenter and paste the link',
   f'<ol><li>In Pangaral, with your slides ready, click {U("🎵 Send to Awitan Presenter")} on the left, under the slide.</li><li>A box opens below it. Click in <b>Or paste the team link here</b> and paste the link from Kuya Jun (right-click › Paste, or Ctrl + V).</li><li>Click {U("Join")}.</li></ol>'
   + fix('You already opened the team link in Awitan on this same laptop and browser? Then Pangaral knows the team already, and you skip this step.', True), 'Paste the team link, then Join'),
 ]),
 ('send', 'Send the slides', 'Ptr. Ramon', [
  ('send-pick', 'Choose the lineup and send',
   f'<ol><li><b>Team</b> shows your church’s team.</li><li>Under <b>Lineup</b>, choose Sunday’s lineup, for example “Sunday Worship”.</li><li>Click {U("Send to the lineup")}.</li></ol>'
   + fix('“This team has no lineup yet”? Ask the worship leader to make Sunday’s lineup in Awitan first, then come back. Or choose “Save to the team’s sermon slides (no lineup)”.', True), 'Team, Lineup, Send to the lineup'),
  ('send-done', 'The slides are sent',
   '<p>A note says the slides were sent to the lineup.</p>'
   + see('“Sent to the lineup …”.', True), 'Sent'),
 ]),
 ('where', 'Where the slides show up', 'Everyone', [
  ('send-awitan', 'In Awitan, at the end of the lineup',
   '<p>On every phone of the team, the lineup now has a 📖 row with the sermon title and the number of slides. The worship leader can move it with ↑ ↓, for example after the songs.</p>', 'The 📖 sermon row in the Awitan lineup'),
  ('send-presenter', 'In Awitan Presenter, ready for the TV',
   '<p>On the church laptop, the same 📖 row is in the lineup. Bro. Ben clicks it, and the slides are in the middle, ready to click one by one as you preach. (See the <a href="/guides/en/presenter-walkthrough-sunday-service/">Sunday service walkthrough</a>.)</p>', 'The sermon in the Presenter lineup'),
 ]),
 ('change', 'Changing the slides later', 'Ptr. Ramon', [
  (None, 'Fix something and send again',
   '<p>Change your sermon in Pangaral (for example add a verse), then click Send to Awitan Presenter and Send to the lineup again. Pangaral asks whether to <b>replace</b> the slides already in the lineup: choose Replace. The church laptop gets the new slides within seconds.</p>'),
 ]),
],
after=checklist(['Kuya Jun sent the worship team link', 'The link pasted in Pangaral, Join clicked (once)', 'Sunday’s lineup chosen, Send to the lineup', 'The 📖 sermon row seen in Awitan and in the Presenter']),
faq=[('Do I need to paste the link every week?', 'No. Pangaral remembers the team on this laptop. Next week, just click Send to Awitan Presenter and choose the lineup.'),
     ('Can members see the sermon slides on their phones?', 'Yes: the lineup link (Send to group) shows the sermon slides too, and they follow the TV when Phones follow is on.'),
     ('Our church does not use Awitan.', 'You can still download PowerPoint or PDF, or show the slides yourself; see <a href="/guides/en/pangaral-walkthrough-present-yourself/">present it yourself</a>.')],
rel=[('/guides/en/send-sermon-slides-to-presenter/', 'Send sermon slides to Awitan Presenter'), ('/guides/en/sermon-slides-library-presenter/', 'The team’s sermon slides library'), ('/guides/en/awitan-presenter-walkthroughs/', 'Awitan Presenter walkthroughs')]),
dict(
meta=dict(
 title='Pangaral Walkthrough: Ipadala ang Sermon Slides sa Lineup sa Awitan at sa TV ng Church · Hakbang-hakbang',
 desc='Magsisimula sa Awitan: ipapadala ng coordinator ang worship team link, ipe-paste ito minsan ng pastor sa Pangaral, tapos ipapadala ang slides sa lineup ngayong Linggo. Lalabas ito sa Awitan at sa Awitan Presenter sa TV ng church.',
 h1='Walkthrough: ipadala ang sermon slides mo sa lineup ngayong Linggo',
 lead='Wala nang USB tuwing Linggo ng umaga. Mula sa bahay ipapadala ng pastor ang slides; makikita ito ng media volunteer sa lineup.',
 intro=f'''<p class="story">Nagawa na ni Ptr. Ramon ang slides niya (tingnan ang <a href="/guides/pangaral-walkthrough-first-slides/">unang sermon slides mo</a>). Si Bro. Ben ang may hawak ng TV ng church gamit ang Awitan Presenter. Sa halip na magpasa ng file, ikokonekta nila minsan ang Pangaral sa worship team. Si Kuya Jun, na nag-aasikaso ng songs sa Awitan, ang magbibigay ng team link sa pastor.</p>
{who([('Para kanino ito','Sa pastor, kasama ang worship team coordinator'),('Bago ito','Awitan ang gamit ng church para sa songs (tingnan ang <a href="/guides/awitan-walkthrough-team-coordinator/">walkthrough para sa coordinator</a>)'),('Gaano katagal','5 minuto sa unang beses, 1 minuto pagkatapos'),('Ano ang ginagawa nito','Inilalagay ang sermon slides sa lineup, pagkatapos ng songs, para sa Awitan, Presenter at phones ng members')])}'''),
parts=[
 ('awitan', 'Sa Awitan: kunin ang team link', 'Kuya Jun, sa phone niya', [
  ('send-awlink', 'Kopyahin ang worship team link',
   f'<ol><li>Buksan ang Awitan at i-tap ang {U("Team")} sa ibaba.</li><li>Sa <b>Team links › Worship team link</b>, i-tap ang {U("Kopyahin")}.</li><li>Ipadala ito sa pastor sa private message.</li></ol>'
   + tip('Ang worship team link ang ipadala, hindi ang editor link. Gamit ito, makakapagdagdag ang pastor ng sermon slides sa lineups pero hindi niya mababago ang settings ng team.'), 'Awitan › Team › Worship team link › Kopyahin'),
 ]),
 ('join', 'Sa Pangaral: ikonekta minsan', 'Ptr. Ramon, sa laptop niya', [
  ('send-paste', 'Buksan ang Ipadala sa Awitan Presenter at i-paste ang link',
   f'<ol><li>Sa Pangaral, habang handa na ang slides mo, i-click ang {U("🎵 Ipadala sa Awitan Presenter")} sa kaliwa, sa ilalim ng slide.</li><li>May box na bubukas sa ibaba nito. I-click ang <b>O i-paste dito ang team link</b> at i-paste ang link mula kay Kuya Jun (right-click › Paste, o Ctrl + V).</li><li>I-click ang {U("Sumali")}.</li></ol>'
   + fix('Nabuksan mo na ang team link sa Awitan sa parehong laptop at browser? Kilala na ng Pangaral ang team, kaya lalaktawan mo ang hakbang na ito.', False), 'I-paste ang team link, tapos Sumali'),
 ]),
 ('send', 'Ipadala ang slides', 'Ptr. Ramon', [
  ('send-pick', 'Piliin ang lineup at ipadala',
   f'<ol><li>Nakalagay sa <b>Team</b> ang team ng church ninyo.</li><li>Sa <b>Lineup</b>, piliin ang lineup ngayong Linggo, halimbawa “Sunday Worship”.</li><li>I-click ang {U("Ipadala sa lineup")}.</li></ol>'
   + fix('“Wala pang lineup ang team na ito”? Hilingin muna sa worship leader na gawin ang lineup sa Awitan, saka bumalik. O piliin ang pag-save sa sermon slides ng team (walang lineup).', False), 'Team, Lineup, Ipadala sa lineup'),
  ('send-done', 'Naipadala na ang slides',
   '<p>May note na naipadala na ang slides sa lineup.</p>'
   + see('Isang note na naipadala na sa lineup.', False), 'Naipadala na'),
 ]),
 ('where', 'Kung saan lumalabas ang slides', 'Lahat', [
  ('send-awitan', 'Sa Awitan, sa dulo ng lineup',
   '<p>Sa bawat phone ng team, may 📖 row na ngayon ang lineup, may pamagat ng sermon at bilang ng slides. Kayang ilipat ito ng worship leader gamit ang ↑ ↓, halimbawa pagkatapos ng songs.</p>', 'Ang 📖 sermon row sa lineup sa Awitan'),
  ('send-presenter', 'Sa Awitan Presenter, handa para sa TV',
   '<p>Sa laptop ng church, nasa lineup din ang parehong 📖 row. I-click ito ni Bro. Ben, at nasa gitna na ang slides, handang i-click isa-isa habang nangangaral ka. (Tingnan ang <a href="/guides/presenter-walkthrough-sunday-service/">walkthrough para sa Sunday service</a>.)</p>', 'Ang sermon sa lineup sa Presenter'),
 ]),
 ('change', 'Pagbabago ng slides mamaya', 'Ptr. Ramon', [
  (None, 'Mag-ayos at ipadala ulit',
   '<p>Baguhin ang sermon mo sa Pangaral (halimbawa magdagdag ng verse), tapos i-click ulit ang Ipadala sa Awitan Presenter at Ipadala sa lineup. Itatanong ng Pangaral kung <b>papalitan</b> ang slides na nasa lineup na: piliin ang Palitan. Makukuha ng laptop ng church ang bagong slides sa loob ng ilang segundo.</p>'),
 ]),
],
after=checklist(['Naipadala ni Kuya Jun ang worship team link', 'Na-paste ang link sa Pangaral, na-click ang Sumali (minsan lang)', 'Napili ang lineup ngayong Linggo, Ipadala sa lineup', 'Nakita ang 📖 sermon row sa Awitan at sa Presenter']),
faq=[('Kailangan ko bang i-paste ang link bawat linggo?', 'Hindi. Natatandaan ng Pangaral ang team sa laptop na ito. Sa susunod na linggo, i-click lang ang Ipadala sa Awitan Presenter at piliin ang lineup.'),
     ('Nakikita ba ng members ang sermon slides sa phones nila?', 'Oo: ipinapakita rin ng lineup link (Ipadala sa grupo) ang sermon slides, at sumusunod ito sa TV kapag naka-on ang Phones follow.'),
     ('Hindi Awitan ang gamit ng church namin.', 'Puwede pa ring i-download ang PowerPoint o PDF, o ikaw mismo ang magpakita ng slides; tingnan ang <a href="/guides/pangaral-walkthrough-present-yourself/">ikaw mismo ang magpakita</a>.')],
rel=[('/guides/send-sermon-slides-to-presenter/', 'Ipadala ang sermon slides sa Awitan Presenter'), ('/guides/sermon-slides-library-presenter/', 'Ang sermon slides library ng team'), ('/guides/awitan-presenter-walkthroughs/', 'Awitan Presenter walkthroughs')]))

# =====================================================================
# 3. PRESENT IT YOURSELF
# =====================================================================
guide('pangaral-walkthrough-present-yourself', '📺', 'tv-window', dict(
meta=dict(
 title='Pangaral Walkthrough: Show Your Sermon Slides on the Church TV Yourself · Step by Step',
 desc='For small churches with one laptop and no media volunteer: connect the TV, open the TV screen from Pangaral, and change slides with the arrow keys or a clicker while you preach.',
 h1='Walkthrough: show your sermon slides on the TV yourself',
 lead='One laptop, one TV, and you. Change the slides yourself as you preach.',
 intro=f'''<p class="story">Ptr. Ramon’s outreach church has one TV and no media volunteer. He puts his laptop on the pulpit and changes the slides himself.</p>
{who([('Who this is for','A pastor or teacher who presents alone'),('What you need','A laptop, a TV or projector, an HDMI cable; a clicker (wireless remote) if you like'),('Before this','Your slides are made (see <a href="/guides/en/pangaral-walkthrough-first-slides/">your first sermon slides</a>)'),('Keys','→ next, ← back, B black screen, Esc to stop')])}'''),
parts=[
 ('tv', 'Connect the TV', 'Ptr. Ramon', [
  (None, 'Plug in and choose the TV input',
   '<ol><li>Plug the HDMI cable into the laptop and the TV. Plug in the laptop charger.</li><li>TV remote: <b>Input</b> or <b>Source</b> › the HDMI you used.</li></ol>'
   + see('The laptop’s picture on the TV.', True)),
  (None, 'Make the TV a separate screen',
   '<p><b>Windows:</b> hold ⊞ Windows and press <b>P</b>, then click <b>Extend</b>. <b>Mac:</b> System Settings › Displays, use the TV as an extended display.</p>'
   + fix('Can’t extend? Use Duplicate and the Present button (step 6) instead.', True)),
 ]),
 ('show', 'Show the slides', 'Ptr. Ramon', [
  ('tv-btn', 'Click TV screen',
   f'<p>In Pangaral, under the slide preview, click {U("TV screen")}. A new window opens.</p>', 'TV screen and Present'),
  ('tv-window', 'Put the window on the TV',
   '<p>If the window opened on the laptop, drag it by its top bar past the right edge of the laptop screen, onto the TV. Then double-click it, or press F11, to fill the TV.</p>'
   + see('Your title slide or first slide fills the TV.', True), 'The TV screen window'),
  ('tv-next', 'Change slides as you preach',
   '<p>On the laptop, press <b>→</b> (or Space, or the clicker) for the next slide, and <b>←</b> to go back. The TV follows. Press <b>B</b> for a black screen during prayer, and B again to bring the slide back.</p>', 'The next slide on the TV'),
  ('tv-present', 'Only one screen? Use Present',
   f'<p>Click {U("Present")}. The slide fills the whole screen (or the TV, if it is duplicated). Use the same keys. Press <b>Esc</b> to stop.</p>', 'Present: the slide fills the screen'),
 ]),
],
after=checklist(['TV connected and extended', 'TV screen window on the TV, filling it', '→ and ← tried, or the clicker', 'B for prayer']),
faq=[('Can I use a phone as a remote?', 'A cheap presentation clicker is easier and works offline. It acts like the → and ← keys.'),
     ('Can I have notes on the laptop and slides on the TV?', 'Yes: tick “Keep the other text as speaker notes” in step 1. The notes show under the preview on the laptop, not on the TV.')],
rel=[('/guides/en/present-sermon-slides-clicker/', 'Present sermon slides with a clicker'), ('/guides/en/church-tv-lyrics/', 'How to connect a laptop to the church TV')]),
dict(
meta=dict(
 title='Pangaral Walkthrough: Ikaw Mismo ang Magpakita ng Sermon Slides sa TV ng Church · Hakbang-hakbang',
 desc='Para sa maliliit na church na may isang laptop at walang media volunteer: ikabit ang TV, buksan ang TV screen mula sa Pangaral, at magpalit ng slides gamit ang arrow keys o clicker habang nangangaral.',
 h1='Walkthrough: ikaw mismo ang magpakita ng sermon slides sa TV',
 lead='Isang laptop, isang TV, at ikaw. Ikaw ang magpapalit ng slides habang nangangaral.',
 intro=f'''<p class="story">May isang TV ang outreach church ni Ptr. Ramon at walang media volunteer. Inilalagay niya ang laptop sa pulpito at siya mismo ang nagpapalit ng slides.</p>
{who([('Para kanino ito','Sa pastor o teacher na mag-isang nagpapakita'),('Ano ang kailangan','Laptop, TV o projector, HDMI cable; clicker (wireless remote) kung gusto'),('Bago ito','Gawa na ang slides mo (tingnan ang <a href="/guides/pangaral-walkthrough-first-slides/">unang sermon slides mo</a>)'),('Keys','→ susunod, ← bumalik, B black screen, Esc para huminto')])}'''),
parts=[
 ('tv', 'Ikabit ang TV', 'Ptr. Ramon', [
  (None, 'Isaksak at piliin ang input ng TV',
   '<ol><li>Isaksak ang HDMI cable sa laptop at sa TV. Isaksak ang charger ng laptop.</li><li>Remote ng TV: <b>Input</b> o <b>Source</b> › ang HDMI na ginamit mo.</li></ol>'
   + see('Ang nasa screen ng laptop ay nasa TV.', False)),
  (None, 'Gawing hiwalay na screen ang TV',
   '<p><b>Windows:</b> pindutin nang matagal ang ⊞ Windows at pindutin ang <b>P</b>, tapos i-click ang <b>Extend</b>. <b>Mac:</b> System Settings › Displays, gamitin ang TV bilang extended display.</p>'
   + fix('Hindi ma-extend? Gamitin ang Duplicate at ang Ipakita button (hakbang 6).', False)),
 ]),
 ('show', 'Ipakita ang slides', 'Ptr. Ramon', [
  ('tv-btn', 'I-click ang TV screen',
   f'<p>Sa Pangaral, sa ilalim ng preview ng slide, i-click ang {U("TV screen")}. May bagong window na bubukas.</p>', 'TV screen at Ipakita'),
  ('tv-window', 'Ilagay ang window sa TV',
   '<p>Kung sa laptop bumukas ang window, i-drag ito mula sa bar sa itaas lampas sa kanang gilid ng screen ng laptop, papunta sa TV. Tapos i-double-click ito, o pindutin ang F11, para mapuno ang TV.</p>'
   + see('Puno ng title slide o unang slide mo ang TV.', False), 'Ang TV screen window'),
  ('tv-next', 'Magpalit ng slides habang nangangaral',
   '<p>Sa laptop, pindutin ang <b>→</b> (o Space, o ang clicker) para sa susunod na slide, at <b>←</b> para bumalik. Sumusunod ang TV. Pindutin ang <b>B</b> para sa black screen habang prayer, at B ulit para bumalik ang slide.</p>', 'Ang susunod na slide sa TV'),
  ('tv-present', 'Isa lang ang screen? Gamitin ang Ipakita',
   f'<p>I-click ang {U("Ipakita")}. Pupunuin ng slide ang buong screen (o ang TV, kung naka-duplicate). Pareho ang keys. Pindutin ang <b>Esc</b> para huminto.</p>', 'Ipakita: puno ng slide ang screen'),
 ]),
],
after=checklist(['Nakakabit at naka-extend ang TV', 'Nasa TV ang TV screen window at puno ito', 'Nasubukan ang → at ←, o ang clicker', 'B para sa prayer']),
faq=[('Puwede bang phone ang gawing remote?', 'Mas madali ang murang presentation clicker at gumagana kahit offline. Gaya ito ng → at ← na keys.'),
     ('Puwede bang may notes sa laptop at slides sa TV?', 'Oo: i-tsek ang “Gawing speaker notes ang ibang text” sa step 1. Lumalabas ang notes sa ilalim ng preview sa laptop, hindi sa TV.')],
rel=[('/guides/present-sermon-slides-clicker/', 'Magpakita ng sermon slides gamit ang clicker'), ('/guides/church-tv-lyrics/', 'Paano ikabit ang laptop sa TV ng church')]))

# =====================================================================
# 4. BIBLE CLASS OR LECTURE (TEACHER)
# =====================================================================
guide('pangaral-walkthrough-bible-class', '🧑‍🏫', 'class-slides', dict(
meta=dict(
 title='Pangaral Walkthrough: Slides for a Bible Class or Lecture (Teacher Mode) · Step by Step',
 desc='For Bible class teachers: choose Teacher, write your headers in big bold letters or as Word headings, and Pangaral makes a header slide with the points and verses under it. Turn off Bible verses for a class with none.',
 h1='Walkthrough: slides for a Bible class or lecture',
 lead='Headers stay at the top while you teach the points under them. The students always know where you are.',
 intro=f'''<p class="story">Sis. Grace teaches the Sunday School adults. Her lesson has numbered sections, each with a verse or two and a key point.</p>
{who([('Who this is for','Bible class, Sunday School and Bible study teachers, and anyone giving a lecture'),('What you need','Your lesson in Word, with headers'),('Headers','Word headings (Heading 1, Heading 2) or bold text in a bigger size'),('Before this','<a href="/guides/en/pangaral-walkthrough-first-slides/">Your first sermon slides</a> shows the basics')])}'''),
parts=[
 ('teacher', 'Choose Teacher', 'Sis. Grace', [
  ('class-mode', 'Click Teacher',
   '<p>Open Pangaral and click <b>Teacher</b> (for Bible studies, class lessons and lectures) at the top right.</p>', 'Teacher'),
  (None, 'Headers in your Word file',
   '<p>In Word, make each section title a <b>Heading</b> (Home tab › Styles › Heading 2), or make it bold and bigger than the rest of the text. Bold sentences inside a section become points, and verses are found as usual.</p>'),
 ]),
 ('file', 'Make the slides', 'Sis. Grace', [
  ('class-slides', 'Choose your lesson file',
   '<p>Click <b>Choose your sermon file</b> and pick your lesson. Look through the slides with ‹ ›.</p>'
   + see('A slide for each header (for example “1. God calls Abraham”), then the points and verses of that section with the header still at the top.', True), 'The header stays on top of the point'),
  ('class-find', 'A class with no Bible verses?',
   '<p>For science, history or any class with no verses, untick <b>Find Bible verses</b>. Then only the headers and bold points become slides.</p>', 'Find Bible verses'),
  (None, 'Show or download',
   '<p>Download PowerPoint or PDF, show it with <a href="/guides/en/pangaral-walkthrough-present-yourself/">TV screen</a>, or send it to a lineup like a sermon.</p>'),
 ]),
],
after=checklist(['Teacher chosen', 'Headers made as Word headings or big bold text', 'Header slides with points and verses under them', 'Find Bible verses unticked for a class with no verses']),
faq=[('My headers were not found.', 'Make them Word headings, or bold and at least a little bigger than the rest of the text.')],
rel=[('/guides/en/lecture-bible-class-slides/', 'Lecture and Bible class slides'), ('/guides/en/sermon-slide-look-title-slide/', 'Slide look and title slide')]),
dict(
meta=dict(
 title='Pangaral Walkthrough: Slides para sa Bible Class o Lecture (Teacher Mode) · Hakbang-hakbang',
 desc='Para sa Bible class teachers: piliin ang Teacher, isulat ang headers sa malaki at bold na letra o bilang Word headings, at gagawa ang Pangaral ng header slide na may points at verses sa ilalim nito. I-off ang Bible verses para sa class na wala nito.',
 h1='Walkthrough: slides para sa Bible class o lecture',
 lead='Nananatili sa itaas ang header habang itinuturo mo ang points sa ilalim nito. Laging alam ng students kung nasaan ka na.',
 intro=f'''<p class="story">Si Sis. Grace ang nagtuturo sa Sunday School ng mga adult. May numbered sections ang aralin niya, bawat isa may isa o dalawang verse at isang mahalagang punto.</p>
{who([('Para kanino ito','Sa Bible class, Sunday School at Bible study teachers, at sa kahit sinong magle-lecture'),('Ano ang kailangan','Ang aralin mo sa Word, may headers'),('Headers','Word headings (Heading 1, Heading 2) o bold na text na mas malaki'),('Bago ito','Ipinapakita ng <a href="/guides/pangaral-walkthrough-first-slides/">unang sermon slides mo</a> ang basics')])}'''),
parts=[
 ('teacher', 'Piliin ang Teacher', 'Sis. Grace', [
  ('class-mode', 'I-click ang Teacher',
   '<p>Buksan ang Pangaral at i-click ang <b>Teacher</b> (para sa Bible studies, class lessons at lectures) sa kanang itaas.</p>', 'Teacher'),
  (None, 'Headers sa Word file mo',
   '<p>Sa Word, gawing <b>Heading</b> ang pamagat ng bawat section (Home tab › Styles › Heading 2), o gawin itong bold at mas malaki kaysa sa ibang text. Magiging points ang naka-bold na pangungusap sa loob ng section, at hahanapin ang verses gaya ng dati.</p>'),
 ]),
 ('file', 'Gawin ang slides', 'Sis. Grace', [
  ('class-slides', 'Piliin ang file ng aralin mo',
   '<p>I-click ang <b>Piliin ang sermon file mo</b> at piliin ang aralin mo. Tingnan ang slides gamit ang ‹ ›.</p>'
   + see('Isang slide para sa bawat header (halimbawa “1. Tinawag ng Diyos si Abraham”), tapos ang points at verses ng section na iyon, nasa itaas pa rin ang header.', False), 'Nananatili sa itaas ang header'),
  ('class-find', 'Class na walang Bible verses?',
   '<p>Para sa science, history o kahit anong class na walang verses, alisin ang tsek sa <b>Hanapin ang Bible verses</b>. Headers at naka-bold na points lang ang magiging slides.</p>', 'Hanapin ang Bible verses'),
  (None, 'Ipakita o i-download',
   '<p>I-download bilang PowerPoint o PDF, ipakita gamit ang <a href="/guides/pangaral-walkthrough-present-yourself/">TV screen</a>, o ipadala sa lineup gaya ng sermon.</p>'),
 ]),
],
after=checklist(['Napili ang Teacher', 'Ginawang Word headings o malaking bold text ang headers', 'May header slides na may points at verses sa ilalim', 'Inalis ang tsek sa Hanapin ang Bible verses para sa class na walang verses']),
faq=[('Hindi nahanap ang headers ko.', 'Gawin itong Word headings, o bold at kahit kaunting mas malaki kaysa sa ibang text.')],
rel=[('/guides/lecture-bible-class-slides/', 'Lecture at Bible class slides'), ('/guides/sermon-slide-look-title-slide/', 'Itsura ng slides at title slide')]))

# =====================================================================
# 5. YOUR OWN BIBLE VERSION (NKJV AND OTHERS)
# =====================================================================
guide('pangaral-walkthrough-own-version', '✍️', 'own-italic', dict(
meta=dict(
 title='Pangaral Walkthrough: Use the NKJV or Another Bible Version on Your Slides · Step by Step',
 desc='Pangaral has the BSB, KJV, MSB, WEB, Ang Biblia 1905 and Ang Salita ng Diyos built in. For the NKJV, NIV, MBB or any other version, type the verse in italics in your sermon, or paste it in Pangaral, and add the version name and copyright line.',
 h1='Walkthrough: use the NKJV or another Bible version on your slides',
 lead='Preach from your favorite version. You type or paste the verse once; Pangaral puts it on the slide.',
 intro=f'''<p class="story">Ptr. Ramon preaches from a version that is not built into Pangaral. He writes the verse words in italics right after the reference in his sermon. (This example uses the American Standard Version; it works the same for the NKJV.)</p>
{who([('Who this is for','Pastors who preach from the NKJV, NIV, MBB or any other version'),('Built in','BSB, KJV, MSB, WEB, Ang Biblia 1905 (public domain) and Ang Salita ng Diyos (open license)'),('Other versions','You type or paste the words; Pangaral adds the version name and copyright line on a last slide'),('Before this','<a href="/guides/en/pangaral-walkthrough-first-slides/">Your first sermon slides</a>')])}'''),
parts=[
 ('italic', 'In your sermon file', 'Ptr. Ramon', [
  (None, 'Write the verse in italics after the reference',
   '<p>In Word, after the reference write the version in brackets, then the verse words in <i>italics</i> (select them, press Ctrl + I). For example: Psalm 23:1 (ASV) <i>Jehovah is my shepherd; I shall not want.</i></p>'),
  ('own-italic', 'Pangaral uses your words',
   '<p>Choose the file as usual. In the list of verses, that verse is marked as your own text, with the version name.</p>'
   + see('Your exact words on the slide, not the KJV.', True), 'The verse from your own italic text'),
 ]),
 ('paste', 'Or paste it in Pangaral', 'Ptr. Ramon', [
  ('own-text', 'Use my own text for one verse',
   '<p>For any verse in the list, click <b>Use my own text (NKJV and other versions)</b>, tick it, and paste the verse words from your Bible app. Type the version name below.</p>', 'Use my own text'),
 ]),
 ('credit', 'Name the version', 'Ptr. Ramon', [
  ('own-version', 'Version name and copyright line',
   '<p>In step 3, open <b>Your own Bible version (NKJV and others)</b>. Type the version name and its copyright line. (For the NKJV, the line is filled in for you and is required.)</p>', 'Version name and Copyright line'),
  ('own-scripture', 'The Scripture slide at the end',
   '<p>Pangaral adds a last <b>Scripture</b> slide with the version and its copyright line, as the publishers ask.</p>', 'The Scripture slide'),
 ]),
],
after=checklist(['Verse in italics after its reference, with the version in brackets', 'Or “Use my own text” for that verse', 'Version name and copyright line filled in', 'Scripture slide at the end']),
faq=[('Why aren’t the NKJV and NIV built in?', 'They are copyrighted. You may quote them in your sermon with their copyright line, but Pangaral cannot include the whole Bible.')],
rel=[('/guides/en/nkjv-verse-slides/', 'NKJV verse slides'), ('/guides/en/two-bible-versions-slides/', 'Two Bible versions on one slide')]),
dict(
meta=dict(
 title='Pangaral Walkthrough: Gamitin ang NKJV o Ibang Bible Version sa Slides Mo · Hakbang-hakbang',
 desc='May BSB, KJV, MSB, WEB, Ang Biblia 1905 at Ang Salita ng Diyos na ang Pangaral. Para sa NKJV, NIV, MBB o kahit anong version, i-type ang verse nang naka-italic sa sermon mo, o i-paste sa Pangaral, at ilagay ang pangalan ng version at copyright line.',
 h1='Walkthrough: gamitin ang NKJV o ibang Bible version sa slides mo',
 lead='Mangaral mula sa paborito mong version. Isang beses mo lang ita-type o ipe-paste ang verse; ilalagay ito ng Pangaral sa slide.',
 intro=f'''<p class="story">Nangangaral si Ptr. Ramon mula sa version na wala sa Pangaral. Isinusulat niya ang mga salita ng verse nang naka-italic, kasunod mismo ng reference sa sermon niya. (American Standard Version ang halimbawa rito; pareho rin sa NKJV.)</p>
{who([('Para kanino ito','Sa mga pastor na nangangaral mula sa NKJV, NIV, MBB o ibang version'),('Kasama na','BSB, KJV, MSB, WEB, Ang Biblia 1905 (public domain) at Ang Salita ng Diyos (open license)'),('Ibang version','Ikaw ang magta-type o magpe-paste ng salita; ilalagay ng Pangaral ang pangalan ng version at copyright line sa huling slide'),('Bago ito','<a href="/guides/pangaral-walkthrough-first-slides/">Ang unang sermon slides mo</a>')])}'''),
parts=[
 ('italic', 'Sa sermon file mo', 'Ptr. Ramon', [
  (None, 'Isulat ang verse nang naka-italic kasunod ng reference',
   '<p>Sa Word, kasunod ng reference, isulat ang version sa loob ng panaklong, tapos ang mga salita ng verse nang <i>naka-italic</i> (piliin, pindutin ang Ctrl + I). Halimbawa: Awit 23:1 (ASV) <i>Jehovah is my shepherd; I shall not want.</i></p>'),
  ('own-italic', 'Gagamitin ng Pangaral ang mga salita mo',
   '<p>Piliin ang file gaya ng dati. Sa listahan ng verses, nakamarka ang verse na iyon bilang sarili mong text, kasama ang pangalan ng version.</p>'
   + see('Ang mismong mga salita mo sa slide, hindi ang KJV.', False), 'Ang verse mula sa sarili mong naka-italic na text'),
 ]),
 ('paste', 'O i-paste sa Pangaral', 'Ptr. Ramon', [
  ('own-text', 'Gamitin ang sarili kong text para sa isang verse',
   '<p>Sa kahit anong verse sa listahan, i-click ang <b>Gamitin ang sarili kong text (NKJV at iba pang version)</b>, i-tsek ito, at i-paste ang mga salita ng verse mula sa Bible app mo. I-type ang pangalan ng version sa ibaba.</p>', 'Gamitin ang sarili kong text'),
 ]),
 ('credit', 'Pangalanan ang version', 'Ptr. Ramon', [
  ('own-version', 'Pangalan ng version at copyright line',
   '<p>Sa step 3, buksan ang <b>Sarili mong Bible version (NKJV at iba pa)</b>. I-type ang pangalan ng version at ang copyright line nito. (Para sa NKJV, nakalagay na ang line at kailangan ito.)</p>', 'Pangalan ng version at Copyright line'),
  ('own-scripture', 'Ang Scripture slide sa dulo',
   '<p>Nagdadagdag ang Pangaral ng huling <b>Scripture</b> slide na may version at copyright line nito, gaya ng hinihingi ng publishers.</p>', 'Ang Scripture slide'),
 ]),
],
after=checklist(['Naka-italic ang verse kasunod ng reference, may version sa panaklong', 'O “Gamitin ang sarili kong text” para sa verse na iyon', 'Nakalagay ang pangalan ng version at copyright line', 'May Scripture slide sa dulo']),
faq=[('Bakit wala ang NKJV at NIV?', 'May copyright ang mga ito. Puwede mo itong i-quote sa sermon mo kasama ang copyright line, pero hindi maisasama ng Pangaral ang buong Bible.')],
rel=[('/guides/nkjv-verse-slides/', 'NKJV verse slides'), ('/guides/two-bible-versions-slides/', 'Dalawang Bible version sa isang slide')]))

# ============================== HUB ==============================
for lang in ('en', 'fil'):
    EN = lang == 'en'; pre = '/guides/en/' if EN else '/guides/'
    def h1x(meta):
        t = meta['h1'].split(': ', 1)[-1]; return t[0].upper() + t[1:]
    cards = ''.join(f'<a href="{pre}{s}/"><h3>{ic} {h1x(e if EN else t)}</h3><p>{(e if EN else t)["lead"]}</p><span>{n} {"steps" if EN else "hakbang"} ›</span></a>' for s, ic, e, t, n in ALL)
    body = CSS + (('<p>Pangaral turns your sermon into Bible verse slides. These walkthroughs go one small step at a time, with a picture of every step and what you should see. Every step was checked in the apps (version ' + VERSION + ').</p>') if EN else
                  ('<p>Ginagawang Bible verse slides ng Pangaral ang sermon mo. Isa-isang maliit na hakbang ang mga walkthrough na ito, may picture ng bawat hakbang at kung ano ang dapat makita. Sinubukan sa apps ang bawat hakbang (version ' + VERSION + ').</p>'))
    body += '<div class="scn">' + cards + '</div>'
    body += ('<h2 id="order">Which one first?</h2><p>Start with <b>your first sermon slides</b>. If your church uses Awitan, then <b>send to Sunday’s lineup</b>: it starts in Awitan with the team link. See also the <a href="/guides/en/awitan-walkthroughs/">Awitan</a> and <a href="/guides/en/awitan-presenter-walkthroughs/">Awitan Presenter</a> walkthroughs.</p>' if EN else
             '<h2 id="order">Alin ang uunahin?</h2><p>Magsimula sa <b>unang sermon slides mo</b>. Kung Awitan ang gamit ng church ninyo, sunod ang <b>ipadala sa lineup ngayong Linggo</b>: nagsisimula ito sa Awitan, sa team link. Tingnan din ang <a href="/guides/awitan-walkthroughs/">Awitan</a> at <a href="/guides/awitan-presenter-walkthroughs/">Awitan Presenter</a> walkthroughs.</p>')
    page('pangaral-walkthroughs',
         'Pangaral Walkthroughs: Sermon Verse Slides Step by Step, From Your Word File to the Church TV' if EN else 'Pangaral Walkthroughs: Sermon Verse Slides Hakbang-hakbang, Mula Word File Hanggang TV ng Church',
         'Five beginner walkthroughs for Pangaral with a picture of every step: your first sermon slides, sending them to Sunday’s lineup in Awitan, presenting them yourself, Bible class slides, and the NKJV or other versions.' if EN else
         'Limang walkthrough para sa nagsisimula sa Pangaral, may picture ng bawat hakbang: unang sermon slides, pagpapadala sa lineup sa Awitan, ikaw mismo ang magpakita, Bible class slides, at NKJV o ibang version.',
         'Pangaral walkthroughs',
         'For pastors and teachers, one small step at a time.' if EN else 'Para sa mga pastor at teacher, isa-isang maliit na hakbang.',
         ('Guides · Pangaral · Version ' if EN else 'Gabay · Pangaral · Version ') + VERSION,
         [('order', 'Which one first?' if EN else 'Alin ang uunahin?')], body, [], lang=lang, ser=cta(EN), og=B + IMG + f'pg-first-found-{"en" if EN else "tl"}.webp')
print('pangaral walkthroughs ok:', [(s, n) for s, _, _, _, n in ALL])
