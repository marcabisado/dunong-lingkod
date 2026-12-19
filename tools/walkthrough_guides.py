# Awitan walkthroughs: one long, step-by-step page per person (team coordinator, Bible study leader,
# musician or singer, cell group leader), plus a hub (/guides/awitan-walkthroughs/), in Taglish and English.
# Every step has a screenshot from tools/howto_shots/walkthrough_shots.py (run that first; it walks each
# scenario in the real app and checks it). Run: python3 tools/walkthrough_guides.py, then python3 tools/build.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import suite_guides as S
from PIL import Image
page = S.page; cta = S.cta; U = S.U; VERSION = S.VERSION
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://agapay.dunong.org'
IMG = '/guides/img/howto/'
CSS = '''<style>
.wpart{margin:34px 0 8px}.wpart small{display:block;color:var(--soft);font-size:14px;font-weight:600;letter-spacing:.04em;text-transform:uppercase}
.wstep{display:grid;grid-template-columns:minmax(0,1fr) 260px;gap:22px;align-items:start;border:1px solid var(--line);background:var(--card);border-radius:16px;padding:18px 20px;margin:14px 0}
.wstep.nopic{grid-template-columns:1fr}
.wstep h3{margin:0 0 6px;font-size:19px;line-height:1.3;display:flex;gap:10px;align-items:flex-start}
.wstep h3 .n{flex:none;width:30px;height:30px;border-radius:50%;background:var(--mat);color:#2b2414;font-weight:700;display:grid;place-items:center;font-size:15px}
.wstep p,.wstep li{font-size:16.5px}.wstep p{margin:6px 0}.wstep ul{margin:6px 0;padding-left:20px}
.wstep figure{margin:0;text-align:center}.wstep img{width:100%;max-width:260px;height:auto;border:1px solid var(--line);border-radius:14px;box-shadow:0 6px 22px rgba(43,36,20,.10);background:#fff;cursor:zoom-in}
.wstep figcaption{font-size:13.5px;color:var(--soft);margin-top:6px}
.wtip{border-left:4px solid var(--mat);background:var(--card);border-radius:0 12px 12px 0;padding:10px 14px;margin:12px 0;font-size:16px}
.wwho{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr));gap:10px;margin:14px 0}.wwho div{border:1px solid var(--line);border-radius:12px;padding:10px 14px;background:var(--card);font-size:15.5px}.wwho b{display:block}
.msg{white-space:pre-wrap;font-family:inherit;background:#fff;border:1px dashed var(--line);border-radius:10px;padding:10px 12px;font-size:15px;margin:8px 0}
.zoom{position:fixed;inset:0;background:rgba(20,16,8,.86);display:grid;place-items:center;z-index:99;cursor:zoom-out}.zoom img{max-height:94vh;max-width:94vw;border-radius:14px}
@media(max-width:640px){.wstep{grid-template-columns:1fr;padding:16px}.wstep figure{order:2}.wstep img{max-width:300px}}
</style>
<script>addEventListener('click',e=>{const i=e.target.closest('.wstep img');const z=document.querySelector('.zoom');if(z){z.remove();return}if(!i)return;const d=document.createElement('div');d.className='zoom';d.innerHTML='<img alt="">';d.firstChild.src=i.src;document.body.appendChild(d)})</script>'''

def img(name, lang, alt):
    f = f'wt-{name}-{"en" if lang == "en" else "tl"}.webp'
    w, h = Image.open(ROOT + IMG + f).size
    return f'<figure><img src="{IMG}{f}" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async"><figcaption>{alt}</figcaption></figure>'

def build(slug, lang, meta, parts, after, faq, rel, first_img):
    EN = lang == 'en'
    body = CSS + meta['intro']
    tocs = []; n = 0
    for i, (pid, ptitle, steps) in enumerate(parts, 1):
        tocs.append((pid, ptitle))
        body += f'<h2 class="wpart" id="{pid}"><small>{"Part" if EN else "Bahagi"} {i}</small>{ptitle}</h2>'
        for st in steps:
            pic, title, text = st[0], st[1], st[2]; alt = st[3] if len(st) > 3 else title
            n += 1
            body += f'<section class="wstep{"" if pic else " nopic"}"><div><h3><span class="n">{n}</span><span>{title}</span></h3>{text}</div>{img(pic, lang, alt) if pic else ""}</section>'
    if after:
        tocs.append(('check', 'Checklist' if EN else 'Checklist')); body += f'<h2 id="check">Checklist</h2>' + after
    hub = ('/guides/en/awitan-walkthroughs/', 'All Awitan walkthroughs') if EN else ('/guides/awitan-walkthroughs/', 'Lahat ng Awitan walkthroughs')
    body += f'<h2 id="related">{"Related guides" if EN else "Kaugnay na gabay"}</h2><ul>' + ''.join(f'<li><a href="{u}">{t}</a></li>' for u, t in [hub] + rel) + '</ul>'
    if faq: tocs.append(('faq', 'Questions' if EN else 'Mga tanong'))
    small = ('Walkthrough · Awitan · Version ' if EN else 'Walkthrough · Awitan · Version ') + VERSION + f' · {n} ' + ('steps' if EN else 'hakbang')
    page(slug, meta['title'], meta['desc'], meta['h1'], meta['lead'], small, tocs, body, faq, lang=lang, ser=cta(EN),
         og=B + IMG + f'wt-{first_img}-{"en" if EN else "tl"}.webp')
    return n

ALL = []
def guide(slug, icon, first_img, en, tl):
    counts = {}
    for lang, d in (('en', en), ('fil', tl)):
        counts[lang] = build(slug, lang, d['meta'], d['parts'], d.get('after', ''), d.get('faq', []), d.get('rel', []), first_img)
    ALL.append((slug, icon, en['meta'], tl['meta'], counts['en']))

def who(items): return '<div class="wwho">' + ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in items) + '</div>'
def checklist(items): return '<ul>' + ''.join(f'<li>☐ {x}</li>' for x in items) + '</ul>'
LINK = '<a href="/songs/">agapay.dunong.org/songs</a>'

# =====================================================================
# 1. TEAM COORDINATOR
# =====================================================================
guide('awitan-walkthrough-team-coordinator', '🧑‍💼', 'coord-team', dict(
meta=dict(
 title='Awitan Walkthrough for the Worship Team Coordinator: Set Up Your Team Songbook · Step by Step',
 desc='From zero to a working team songbook: start the team, save the editor link, add, upload and edit songs, send the team links, and make and change lineups. 27 steps with a picture of each screen.',
 h1='Walkthrough: the worship team coordinator sets up the team songbook',
 lead='Follow along with your phone in hand. Every step shows the exact screen you will see.',
 intro=f'''<p class="story">Kuya Jun coordinates the worship team of Grace Community Church. The songs live in a thick folder, in old Word files and in screenshots scattered across the group chat. He wants one songbook that every singer and musician has on their phone, always up to date. Here is everything he does, from the first tap to Sunday.</p>
{who([('Who this is for','The worship leader, music director or pastor who manages the songs and lineups'),('What you need','A phone or laptop with internet (Chrome or Safari), and your church’s song files if you have them'),('How long','About 20 minutes for the setup. Adding songs depends on how many you have.'),('What it costs','Nothing. No sign-up, no password, no app store.')])}'''),
parts=[
 ('start', 'Start the team library (once)', [
  ('coord-lang', 'Open Awitan and choose your language',
   f'<p>Open {LINK} in Chrome (Android, computer) or Safari (iPhone). The first time, a short setup guide appears. Choose {U("English")} or {U("Tagalog")}, then tap {U("Next ›")}.</p><p>Didn’t see the setup guide? Tap ⋯ at the top right and choose {U("Setup guide")}.</p>'),
  ('coord-role', 'Say how you will use Awitan',
   f'<p>Choose {U("I lead worship or play in the worship team")} and tap {U("Next ›")}.</p>'),
  ('coord-mode', 'Choose Simple or Full',
   f'<p>{U("Simple")} shows only the buttons most people need. {U("Full")} shows every tool (capo, columns, song order and more). Start with Simple; you can switch any time in the ⋯ menu.</p>'),
  ('coord-team', 'Name your team and start the library',
   f'<p>Type your church or group name, for example “Grace Community Church Worship Team”, then tap {U("Start our team library")}.</p><p>The songs already on this phone come along, so nothing is lost.</p>'),
  ('coord-card', 'Save the editor link card right away',
   f'<p>Tap {U("💾 Save the editor link (card)")}. A picture with your editor link and a QR code is saved to your phone. Print it or keep it in the church files.</p><div class="wtip">⚠ The editor link controls everything: songs, lineups and every other link. Awitan has no accounts, so a lost editor link <b>cannot be recovered</b>. Do not post it in a group chat.</div>'),
  ('coord-ready', 'Finish the setup',
   f'<p>Tap {U("Next ›")}, then {U("Start using Awitan")}. (The setup guide also offers {U("📤 Send the worship team link")}. You can do that now, or later in Part 4.)</p>'),
  ('coord-name', 'Put your name on your changes',
   f'<p>Tap {U("Team")} at the bottom. Under {U("👋 Your name on changes")}, type the name your team knows you by, for example “Kuya Jun”.</p><p>When you add or change a song or lineup, the team sees “Last changed by Kuya Jun”. Awitan asks for a name before your changes are shared with the team.</p>'),
 ]),
 ('songs', 'Fill the songbook', [
  ('coord-free', 'Start with the free hymns',
   f'<p>Awitan already comes with 65 public domain hymns with chords. Delete any you don’t need. For more, tap {U("Free songs")} and use {U("Add to my songs")} on one song, or {U("+ Add all songs with lyrics")}.</p>'),
  ('coord-newsong', 'Type or paste a new song',
   f'<p>Tap {U("Songs")}, then {U("+ New song")}. Fill in the {U("Title")}, the {U("Artist")} and the {U("Key")}.</p><p>In {U("Lyrics and chords")}, write each chord on the line above the words, right over the syllable where it is played. Put part names on their own line: Verse 1, Chorus, Bridge. You can paste a song from Word or Messenger as it is. Tap {U("Save")}.</p>'),
  ('coord-import', 'Upload the song files you already have',
   f'<p>Tap {U("From files")}. If one file holds many songs (a whole songbook), tick {U("One file has many songs…")}. Tap {U("Choose files")} and pick your files: PDF, Word, Excel, text, ChordPro, or even a screenshot or photo of a song.</p>'),
  ('coord-import-check', 'Check each imported song',
   f'<p>Each song opens in the editor so you can check the title, key and chords. Tap {U("Save and next")} for each, {U("Skip this song")} for one you don’t want, or {U("Save all")} when they all look right.</p><p>New songs appear on every phone of the team within seconds. There is nothing to send.</p>'),
 ]),
 ('edit', 'Edit songs', [
  ('coord-song', 'Open a song and tap Edit',
   f'<p>Tap {U("Songs")}, search for the song and open it. Tap {U("Edit")} to fix a wrong word or a chord in the wrong place, then {U("Save")}. Everyone gets the fix.</p>'),
  ('coord-order', 'Set the order your church sings it',
   f'<p>In the editor, open {U("More details (capo, tempo, tags, song order, CCLI)")}. Under {U("Order (optional)")}, tap the parts in the order you sing them, for example V1 V2 V4 to skip verse 3, or C again to repeat the chorus. Tap {U("Save")}.</p>'),
  ('coord-key', 'Change the key for the whole team',
   f'<p>On the song, tap ♭ or ♯ until it is in your key. Then tap ⋯ beside {U("Edit")} and choose {U("Make this the song key")}. The chords are rewritten in the new key for everyone.</p><p>Only need a different key for one Sunday? Set it in the lineup instead (step 21). The song keeps its own key.</p>'),
  (None, 'Deleted a song by mistake?',
   f'<p>Tap ⋯ at the top right and open {U("Recently deleted")}. Deleted songs and lineups stay there for 30 days. Tap {U("Restore")} and it comes back for everyone.</p>'),
 ]),
 ('invite', 'Invite the team', [
  ('coord-links', 'Send the worship team link to singers and musicians',
   f'<p>Tap {U("Team")} and scroll to {U("🔐 Team links")}. Under {U("Worship team link")}, tap {U("Share")} and pick Messenger or Viber, or {U("Copy")} and paste it in your worship team’s group chat. (If you see {U("Make the link")}, tap it first.)</p><p>You can send this message with it:</p><div class="msg">Hi team! From now on our songs, chords and Sunday lineups are in Awitan. Please open this link on your phone. It’s free and there’s no sign-up. Save it to your home screen, and please don’t share it outside the team. 🙏</div><div class="wtip">Send the <b>worship team link</b>, not the editor link. Singers and musicians can add and fix songs and lineups with it, but cannot change the team’s settings or links.</div>'),
  ('coord-qr', 'Or show the QR code at practice',
   f'<p>Tap {U("QR code")}. Members point their phone camera at it and Awitan opens with the team’s songs.</p>'),
  ('coord-group', 'Give each cell group its own link',
   f'<p>Under {U("Small groups")}, type the group’s name, for example “Cell Group Tondo (Friday)”, and tap {U("+ Add small group")}. Its link appears right away. Tap {U("Share")} and send it to that group’s song leader only.</p><p>With a small group link, the leader picks from the church songs (locked, so nothing gets changed by accident) and makes lineups for that group only. See the <a href="/guides/en/awitan-walkthrough-cell-group-leader/">cell group leader walkthrough</a>.</p>'),
 ]),
 ('lineup', 'Make the Sunday lineup', [
  ('coord-lineup-new', 'Start a new lineup',
   f'<p>Tap {U("Lineups")}, then {U("+ New lineup")}. Type the {U("Lineup name")} (for example “Sunday Worship”) and pick the {U("Date")}.</p>'),
  ('coord-lineup-pick', 'Add the songs',
   f'<p>Tap {U("+ Add songs")}. Search by title or a line of the lyrics, tick each song, then tap {U("Done")}.</p>'),
  ('coord-lineup-keys', 'Set each key and the order',
   f'<p>Pick the key of each song from its key menu. This key is for this lineup only. Use ↑ and ↓ to change the order, ⧉ to sing a song again, and ✕ to take a song out.</p><p>There is no Save button: the lineup saves by itself, and the team sees it within seconds.</p>'),
  ('coord-announce', 'Announce the new lineup to the team',
   f'<p>Tap {U("📣 Announce")}. Awitan writes the message for you: the lineup name, the date, each song with its key, and a link. Tap {U("💬 Messenger, Viber…")} or {U("Copy")} and send it to your worship team’s chat.</p>'),
  ('coord-send', 'Send the lyrics to the whole church',
   f'<p>Tap {U("🔗 Send to group")}, then {U("Copy")} or {U("Share")}, and post the link in the church’s group chat. Members open the lyrics in big letters, with no app and no sign-up.</p><p>The link stays the same: change the lineup later and everyone sees the change.</p>'),  (None, 'Show it on the church TV',
   '<p>The same lineup can go on the church TV with Awitan Presenter, on the laptop connected to the TV. Copy the Presenter link from the Team tab (📺 Lyrics on the church TV) and send it to your media volunteer. Follow the <a href="/guides/en/presenter-walkthrough-first-setup/">first-time setup walkthrough</a> together, step by step.</p>'),
 ]),
 ('change', 'Change lineups later', [
  ('coord-dup', 'Edit, copy or move a lineup',
   f'<p>Open the lineup from {U("Lineups")} and change anything: swap a song, change a key, move a song up, change the date. Changes reach every phone, the church TV and the lineup link within seconds.</p><p>Same songs next week? Tap ⋯ and choose {U("Duplicate")}, then change the name and date.</p><p>Lineups dated before yesterday move to {U("Archives")} at the bottom of Lineups. They still open, and changing the date brings one back.</p>'),
 ]),
 ('safe', 'Keep it safe', [
  ('coord-backup', 'Save a copy once a month',
   f'<p>The team’s songs are already online, so losing a phone does not lose them. For an extra copy, tap ⋯ at the top right, then {U("Save a copy (backup)")} and download the file. Keep it in Google Drive.</p>'),
  (None, 'When someone leaves the team',
   f'<p>Tap {U("Team")}, and under the {U("Worship team link")} tap {U("New link")}. The old link stops working. Send the new link to the members who stay. Songs and lineups are not touched.</p><p>A new member? Just send the same worship team link.</p>'),
 ]),
],
after=checklist(['Team library started', 'Editor link card saved and printed', 'Your name set on the Team tab', 'Songs added: free hymns, typed, and uploaded from files', 'Worship team link sent to singers and musicians', 'Small group links sent to cell group leaders', 'First lineup made, announced and sent to the church', 'Backup saved in Google Drive']),
faq=[('Do my members need an account or an app?', 'No. They open the link in their phone’s browser. They can add it to the home screen so it opens like an app.'),
     ('I lost the editor link. What now?', 'If it is still open on any phone or laptop, open Team there and save the card again. If it is lost from every device, it cannot be recovered; start a new team and bring the songs over with a backup file.'),
     ('Can two people manage the team?', 'Yes. Give the editor link to a second leader (for example the pastor). Both can do everything.'),
     ('Does it work without internet?', 'Yes. Songs and lineups opened once stay on the phone. Changes made offline are sent when the internet comes back.')],
rel=[('/guides/en/awitan-team-links/', 'Team links: editor, worship team and small groups'), ('/guides/en/import-songs-pdf-word/', 'How to import songs from PDF, Word or Google Docs'), ('/guides/en/awitan-presenter/', 'Show the lineup on the church TV with Awitan Presenter'), ('/guides/en/who-is-serving-lineup/', 'Show who is serving in each lineup (Takda)')]),
dict(
meta=dict(
 title='Awitan Walkthrough para sa Worship Team Coordinator: I-setup ang Songbook ng Team · Hakbang-hakbang',
 desc='Mula sa wala hanggang may gumaganang songbook ang team: simulan ang team, i-save ang editor link, magdagdag, mag-upload at mag-edit ng songs, ipadala ang team links, at gumawa at magbago ng lineups. 27 hakbang na may picture ng bawat screen.',
 h1='Walkthrough: ang worship team coordinator ay nagse-setup ng songbook ng team',
 lead='Sabayan ito habang hawak ang phone. Ipinapakita ng bawat hakbang ang mismong screen na makikita mo.',
 intro=f'''<p class="story">Si Kuya Jun ang coordinator ng worship team ng Grace Community Church. Nasa makapal na folder ang songs, nasa lumang Word files, at nakakalat ang screenshots sa group chat. Gusto niya ng iisang songbook na nasa phone ng bawat singer at musician, laging updated. Ito ang lahat ng ginagawa niya, mula sa unang tap hanggang Linggo.</p>
{who([('Para kanino ito','Sa worship leader, music director o pastor na nag-aasikaso ng songs at lineups'),('Ano ang kailangan','Phone o laptop na may internet (Chrome o Safari), at ang song files ng church kung mayroon'),('Gaano katagal','Mga 20 minuto para sa setup. Depende sa dami ng songs ang pagdagdag.'),('Magkano','Libre. Walang sign-up, walang password, walang app store.')])}'''),
parts=[
 ('simula', 'Simulan ang team library (isang beses lang)', [
  ('coord-lang', 'Buksan ang Awitan at piliin ang wika',
   f'<p>Buksan ang {LINK} sa Chrome (Android, computer) o Safari (iPhone). Sa unang beses, lalabas ang maikling setup guide. Piliin ang {U("Tagalog")} o {U("English")}, tapos i-tap ang {U("Susunod ›")}.</p><p>Hindi lumabas ang setup guide? I-tap ang ⋯ sa kanang itaas at piliin ang {U("Setup guide")}.</p>'),
  ('coord-role', 'Sabihin kung paano mo gagamitin ang Awitan',
   f'<p>Piliin ang {U("Nagli-lead ako ng worship o tumutugtog sa worship team")} at i-tap ang {U("Susunod ›")}.</p>'),
  ('coord-mode', 'Piliin ang Simple o Full',
   f'<p>Sa {U("Simple")}, ang buttons lang na kailangan ng karamihan ang makikita. Sa {U("Full")}, lahat ng tools (capo, columns, ayos ng song at iba pa). Magsimula sa Simple; puwedeng palitan anumang oras sa ⋯ menu.</p>'),
  ('coord-team', 'Pangalanan ang team at simulan ang library',
   f'<p>I-type ang pangalan ng church o grupo, halimbawa “Grace Community Church Worship Team”, tapos i-tap ang {U("Simulan ang team library namin")}.</p><p>Kasama ang songs na nasa phone na ito, kaya walang mawawala.</p>'),
  ('coord-card', 'I-save agad ang editor link card',
   f'<p>I-tap ang {U("💾 I-save ang editor link (card)")}. Mase-save sa phone ang picture na may editor link at QR code. I-print ito o itago sa files ng church.</p><div class="wtip">⚠ Hawak ng editor link ang lahat: songs, lineups at bawat ibang link. Walang account ang Awitan, kaya kapag nawala ang editor link, <b>hindi na ito maibabalik</b>. Huwag itong i-post sa group chat.</div>'),
  ('coord-ready', 'Tapusin ang setup',
   f'<p>I-tap ang {U("Susunod ›")}, tapos {U("Simulang gamitin ang Awitan")}. (May {U("📤 Ipadala ang worship team link")} din sa setup guide. Puwede mo na itong gawin ngayon, o mamaya sa Bahagi 4.)</p>'),
  ('coord-name', 'Ilagay ang pangalan mo sa changes',
   f'<p>I-tap ang {U("Team")} sa ibaba. Sa {U("👋 Pangalan mo sa changes")}, i-type ang pangalang kilala ka ng team, halimbawa “Kuya Jun”.</p><p>Kapag nagdagdag o nagbago ka ng song o lineup, makikita ng team ang “Last changed by Kuya Jun”. Hihingin ng Awitan ang pangalan bago maibahagi sa team ang changes mo.</p>'),
 ]),
 ('songs', 'Punuin ang songbook', [
  ('coord-free', 'Magsimula sa libreng hymns',
   f'<p>May kasama nang 65 public domain hymns na may chords ang Awitan. Burahin ang hindi kailangan. Para sa iba pa, i-tap ang {U("Libreng songs")} at gamitin ang {U("Idagdag sa songs ko")} sa isang song, o {U("+ Idagdag lahat ng songs na may lyrics")}.</p>'),
  ('coord-newsong', 'Mag-type o mag-paste ng bagong song',
   f'<p>I-tap ang {U("Songs")}, tapos {U("+ Bagong song")}. Punan ang {U("Title")}, ang {U("Artist")} at ang {U("Key")}.</p><p>Sa {U("Lyrics at chords")}, isulat ang bawat chord sa linya sa itaas ng lyrics, sa tapat mismo ng pantig kung saan ito tinutugtog. Ilagay sa sariling linya ang pangalan ng bahagi: Verse 1, Chorus, Bridge. Puwedeng i-paste ang song mula sa Word o Messenger nang ganoon lang. I-tap ang {U("I-save")}.</p>'),
  ('coord-import', 'I-upload ang song files na mayroon na kayo',
   f'<p>I-tap ang {U("Mula sa file")}. Kung maraming song sa iisang file (buong songbook), i-tsek ang {U("Maraming song sa isang file…")}. I-tap ang {U("Pumili ng files")} at piliin ang files: PDF, Word, Excel, text, ChordPro, o kahit screenshot o litrato ng song.</p>'),
  ('coord-import-check', 'Suriin ang bawat na-import na song',
   f'<p>Bubukas sa editor ang bawat song para masuri mo ang title, key at chords. I-tap ang {U("I-save at susunod")} sa bawat isa, {U("Laktawan ang song na ito")} sa ayaw mo, o {U("I-save lahat")} kapag maayos na ang lahat.</p><p>Lalabas ang bagong songs sa bawat phone ng team sa loob ng ilang segundo. Walang kailangang ipadala.</p>'),
 ]),
 ('edit', 'Mag-edit ng songs', [
  ('coord-song', 'Buksan ang song at i-tap ang I-edit',
   f'<p>I-tap ang {U("Songs")}, hanapin ang song at buksan ito. I-tap ang {U("I-edit")} para ayusin ang maling salita o chord na wala sa tamang lugar, tapos {U("I-save")}. Makukuha ng lahat ang ayos.</p>'),
  ('coord-order', 'Itakda ang ayos kung paano ito kinakanta ng church',
   f'<p>Sa editor, buksan ang {U("Iba pang detalye (capo, tempo, tags, ayos ng song, CCLI)")}. Sa {U("Ayos ng song (optional)")}, i-tap ang bahagi ayon sa pagkakakanta ninyo, halimbawa V1 V2 V4 para laktawan ang verse 3, o C ulit para ulitin ang chorus. I-tap ang {U("I-save")}.</p>'),
  ('coord-key', 'Palitan ang key para sa buong team',
   f'<p>Sa song, i-tap ang ♭ o ♯ hanggang nasa key na ninyo. Tapos i-tap ang ⋯ sa tabi ng {U("I-edit")} at piliin ang {U("Gawin itong key ng song")}. Isusulat ulit ang chords sa bagong key para sa lahat.</p><p>Ibang key lang para sa isang Linggo? Sa lineup na lang ito itakda (hakbang 21). Hindi magbabago ang sariling key ng song.</p>'),
  (None, 'Nabura ang song nang hindi sinasadya?',
   f'<p>I-tap ang ⋯ sa kanang itaas at buksan ang {U("Kamakailang binura")}. Nandoon ang binurang songs at lineups sa loob ng 30 araw. I-tap ang {U("I-restore")} at babalik ito para sa lahat.</p>'),
 ]),
 ('imbita', 'Imbitahan ang team', [
  ('coord-links', 'Ipadala ang worship team link sa singers at musicians',
   f'<p>I-tap ang {U("Team")} at mag-scroll sa {U("🔐 Team links")}. Sa {U("Worship team link")}, i-tap ang {U("I-share")} at piliin ang Messenger o Viber, o {U("Kopyahin")} at i-paste sa group chat ng worship team. (Kung {U("Gawin ang link")} ang nakikita mo, i-tap muna iyon.)</p><p>Puwedeng isama ang message na ito:</p><div class="msg">Hi team! Simula ngayon, nasa Awitan na ang songs, chords at Sunday lineups natin. Pakibuksan ang link na ito sa phone ninyo. Libre ito at walang sign-up. I-save sa home screen, at pakiusap, huwag i-share sa labas ng team. 🙏</div><div class="wtip">Ang <b>worship team link</b> ang ipadala, hindi ang editor link. Puwedeng magdagdag at mag-ayos ng songs at lineups ang singers at musicians gamit ito, pero hindi nila mababago ang settings at links ng team.</div>'),
  ('coord-qr', 'O ipakita ang QR code sa practice',
   f'<p>I-tap ang {U("QR code")}. Itututok ng members ang camera ng phone nila at bubukas ang Awitan na may songs ng team.</p>'),
  ('coord-group', 'Bigyan ng sariling link ang bawat cell group',
   f'<p>Sa {U("Small groups")}, i-type ang pangalan ng grupo, halimbawa “Cell Group Tondo (Biyernes)”, at i-tap ang {U("+ Magdagdag ng small group")}. Lalabas agad ang link nito. I-tap ang {U("I-share")} at ipadala sa song leader ng grupong iyon lang.</p><p>Sa small group link, pipili ang leader mula sa songs ng church (naka-lock, kaya walang mababago nang hindi sinasadya) at gagawa ng lineups para sa grupong iyon lang. Tingnan ang <a href="/guides/awitan-walkthrough-cell-group-leader/">walkthrough para sa cell group leader</a>.</p>'),
 ]),
 ('lineup', 'Gawin ang lineup para sa Linggo', [
  ('coord-lineup-new', 'Magsimula ng bagong lineup',
   f'<p>I-tap ang {U("Lineups")}, tapos {U("+ Bagong lineup")}. I-type ang {U("Pangalan ng lineup")} (halimbawa “Sunday Worship”) at piliin ang {U("Petsa")}.</p>'),
  ('coord-lineup-pick', 'Idagdag ang songs',
   f'<p>I-tap ang {U("+ Magdagdag ng songs")}. Maghanap ayon sa title o isang linya ng lyrics, i-tsek ang bawat song, tapos i-tap ang {U("Tapos na")}.</p>'),
  ('coord-lineup-keys', 'Itakda ang key at ayos ng bawat isa',
   f'<p>Piliin ang key ng bawat song sa key menu nito. Para sa lineup na ito lang ang key na ito. Gamitin ang ↑ at ↓ para baguhin ang ayos, ⧉ para kantahin ulit ang song, at ✕ para alisin ang song.</p><p>Walang Save button: kusang nase-save ang lineup, at makikita ito ng team sa loob ng ilang segundo.</p>'),
  ('coord-announce', 'I-announce sa team ang bagong lineup',
   f'<p>I-tap ang {U("📣 I-announce")}. Isusulat ng Awitan ang message para sa iyo: pangalan ng lineup, petsa, bawat song at key nito, at link. I-tap ang {U("💬 Messenger, Viber…")} o {U("Copy")} at ipadala sa chat ng worship team.</p>'),
  ('coord-send', 'Ipadala ang lyrics sa buong church',
   f'<p>I-tap ang {U("🔗 Ipadala sa grupo")}, tapos {U("Kopyahin")} o {U("I-share")}, at i-post ang link sa group chat ng church. Mabubuksan ng members ang lyrics sa malalaking letra, walang app at walang sign-up.</p><p>Hindi nagbabago ang link: baguhin man ang lineup mamaya, makikita ng lahat ang pagbabago.</p>'),  (None, 'Ipakita ito sa TV ng church',
   '<p>Puwedeng ilabas ang parehong lineup sa TV ng church gamit ang Awitan Presenter, sa laptop na nakakabit sa TV. Kopyahin ang Presenter link mula sa Team tab (📺 Lyrics sa TV ng church) at ipadala sa media volunteer ninyo. Sundan nang magkasama ang <a href="/guides/presenter-walkthrough-first-setup/">walkthrough para sa first-time setup</a>, hakbang-hakbang.</p>'),
 ]),
 ('baguhin', 'Baguhin ang lineups mamaya', [
  ('coord-dup', 'I-edit, kopyahin o ilipat ang lineup',
   f'<p>Buksan ang lineup mula sa {U("Lineups")} at baguhin ang kahit ano: palitan ang song, ang key, iakyat ang song, palitan ang petsa. Makakarating ang pagbabago sa bawat phone, sa TV ng church at sa lineup link sa loob ng ilang segundo.</p><p>Parehong songs sa susunod na linggo? I-tap ang ⋯ at piliin ang {U("Gumawa ng kopya")}, tapos palitan ang pangalan at petsa.</p><p>Lilipat sa {U("Archives")} sa ibaba ng Lineups ang lineups na may petsang bago pa kahapon. Nabubuksan pa rin ang mga ito, at maibabalik ang isa kapag pinalitan ang petsa.</p>'),
 ]),
 ('ingat', 'Panatilihing ligtas', [
  ('coord-backup', 'Mag-save ng kopya buwan-buwan',
   f'<p>Naka-online na ang songs ng team, kaya hindi mawawala kahit mawala ang phone. Para sa dagdag na kopya, i-tap ang ⋯ sa kanang itaas, tapos {U("Mag-save ng kopya (backup)")} at i-download ang file. Itago ito sa Google Drive.</p>'),
  (None, 'Kapag may umalis sa team',
   f'<p>I-tap ang {U("Team")}, at sa {U("Worship team link")} i-tap ang {U("Bagong link")}. Hihinto ang lumang link. Ipadala ang bagong link sa members na mananatili. Hindi magagalaw ang songs at lineups.</p><p>May bagong member? Ipadala lang ang parehong worship team link.</p>'),
 ]),
],
after=checklist(['Nasimulan ang team library', 'Na-save at na-print ang editor link card', 'Nakalagay ang pangalan mo sa Team tab', 'Naidagdag ang songs: libreng hymns, tinype, at in-upload mula sa files', 'Naipadala ang worship team link sa singers at musicians', 'Naipadala ang small group links sa cell group leaders', 'Nagawa, na-announce at naipadala sa church ang unang lineup', 'Naka-save ang backup sa Google Drive']),
faq=[('Kailangan ba ng account o app ng members?', 'Hindi. Bubuksan nila ang link sa browser ng phone. Puwede nila itong idagdag sa home screen para bumukas na parang app.'),
     ('Nawala ang editor link. Paano na?', 'Kung bukas pa ito sa kahit anong phone o laptop, buksan doon ang Team at i-save ulit ang card. Kung nawala na sa lahat ng device, hindi na ito maibabalik; gumawa ng bagong team at ilipat ang songs gamit ang backup file.'),
     ('Puwede bang dalawa ang mag-asikaso ng team?', 'Oo. Ibigay ang editor link sa pangalawang leader (halimbawa sa pastor). Pareho nilang magagawa ang lahat.'),
     ('Gumagana ba ito kahit walang internet?', 'Oo. Naiiwan sa phone ang songs at lineups na nabuksan na. Ipapadala ang changes na ginawa offline pagbalik ng internet.')],
rel=[('/guides/awitan-team-links/', 'Team links: editor, worship team at small groups'), ('/guides/import-songs-pdf-word/', 'Paano mag-import ng songs mula sa PDF, Word o Google Docs'), ('/guides/awitan-presenter/', 'Ipakita ang lineup sa TV ng church gamit ang Awitan Presenter'), ('/guides/who-is-serving-lineup/', 'Ipakita kung sino ang maglilingkod sa bawat lineup (Takda)')]))

# =====================================================================
# 2. BIBLE STUDY LEADER
# =====================================================================
guide('awitan-walkthrough-bible-study-leader', '📖', 'study-keys', dict(
meta=dict(
 title='Awitan Walkthrough for the Bible Study Song Leader: Make, Send and Lead a Lineup · Step by Step',
 desc='A worship leader prepares the songs for Wednesday Bible study: make the lineup, set the keys, send the link to the group chat, and lead so every phone follows. With a picture of each screen.',
 h1='Walkthrough: the song leader prepares worship for the Bible study',
 lead='The night before, a few taps. During the Bible study, everyone’s phone follows you.',
 intro=f'''<p class="story">Bro. Mark plays guitar in the worship team. This Wednesday he leads the songs at the Bible study in a member’s home. There is no TV, but everyone has a phone. He already joined the team with the worship team link Kuya Jun sent (see the <a href="/guides/en/awitan-walkthrough-musician/">musician walkthrough</a>).</p>
{who([('Who this is for','A worship leader or musician leading songs at a Bible study, prayer meeting or fellowship'),('What you need','Awitan with your team’s worship team link (or your own songs on your phone)'),('How long','5 minutes the night before'),('Your members need','Only a phone with a browser. No app, no sign-up.')])}'''),
parts=[
 ('before', 'The night before: make the lineup', [
  ('study-open', 'Open Awitan on your team',
   f'<p>Open Awitan from your home screen. Your team’s name is at the top, with a green dot when it is synced. If you have more than one library, tap the name to switch.</p>'),
  ('study-lineups', 'Start a new lineup',
   f'<p>Tap {U("Lineups")}, then {U("+ New lineup")}. Type a name like “Wednesday Bible Study” and pick the {U("Date")}.</p>'),
  ('study-pick', 'Choose 3 to 5 songs',
   f'<p>Tap {U("+ Add songs")}. Type part of the title or a line of the lyrics to find a song, tick it, and search for the next one. Tap {U("Done")}.</p><p>A good flow for a Bible study: one or two upbeat songs, then one or two quieter songs before prayer or the study.</p><p>Song not there yet? Add it first with {U("+ New song")} in {U("Songs")}, or from {U("Free songs")}.</p>'),
  ('study-keys', 'Set keys the group can sing',
   f'<p>Pick a key for each song from its key menu. A living room of mixed voices usually sings better a step or two lower than the recording. Use ↑ and ↓ to change the order.</p><p>The key here is for this lineup only. The song keeps its own key for Sunday.</p>'),
 ]),
 ('send', 'Send it to the group chat', [
  ('study-send', 'Tap Send to group and copy the link',
   f'<p>Tap {U("🔗 Send to group")}, then {U("Copy")} (or {U("Share")}), and post it in the Bible study group chat. Pin the message so it is easy to find.</p><p>Send it the night before: members who open it while they have internet keep a copy on the phone for the day itself.</p>'),
  ('study-member', 'What your members see',
   f'<p>Members tap the link and the whole lineup opens in their browser in big letters: song titles at the top, {U("A−")} {U("A+")} for the text size, {U("Chords")} for the guitarist, and 🌙 for a dark screen.</p>', 'The lineup link on a member’s phone'),
  ('study-text', 'For members with very little data',
   f'<p>Tap {U("Copy as text for Messenger")} to copy all the lyrics as one message. Paste it in the chat; it can be read even in Messenger Lite.</p>'),
 ]),
 ('during', 'During the Bible study: lead the songs', [
  ('study-start', 'Start worship',
   f'<p>Open the lineup and tap {U("▶ Start worship")}. Choose {U("🎤 Singers")} for big lyrics, or {U("🎸 Musicians")} if you play and want the chords and tools.</p>'),
  ('study-lead', 'Tap Lead group',
   f'<p>Tap the screen to show the options, then tap {U("📡 Lead group")}. Awitan says you are leading.</p><p>Now tap the part you are singing (V1, V2, C…) at the top of the song, or go to the next song. Every phone with the lineup link follows you.</p>'),
  ('study-follow', 'Members’ phones follow by themselves',
   f'<p>On members’ phones, the part being sung is highlighted and scrolls into view. Nobody has to search for the song or the verse. A member who wants to look around taps {U("Stop following")}.</p>', 'A member’s phone, following the leader to verse 2'),
  (None, 'Changing a song at the last minute',
   f'<p>Open the lineup, swap the song or change its key. The same link updates on everyone’s phone. There is no need to send a new link.</p><p>When the songs are done, tap {U("📡 Lead group")} again to stop leading.</p>'),
 ]),
 ('after', 'After the Bible study', [
  (None, 'Next week',
   f'<p>Open the lineup, tap ⋯ and choose {U("Duplicate")}. Change the date and swap a song or two. Old lineups move to {U("Archives")} by themselves.</p>'),
 ]),
],
after=checklist(['3 to 5 songs in a dated lineup', 'Keys set for group singing', 'Link sent and pinned in the group chat the night before', 'Text copy for members with little data', 'Lead group on during worship']),
faq=[('Do I need the team link to lead?', 'Yes. Lead group needs a team library. Without one, Send to group still works, but as a one-time link: after a change, send a new link.'),
     ('Can I lead from the same phone I use to play guitar?', 'Yes. Choose Musicians in Start worship to see the chords while you lead.'),
     ('How much data does it use for members?', 'About 0.8 MB the first time they open the link, then very little while following.')],
rel=[('/guides/en/worship-without-tv/', 'Cell group worship with no TV, only phones'), ('/guides/en/lead-group-follow-leader/', 'How to lead the group so everyone’s phone follows you'), ('/guides/en/make-worship-lineup/', 'How to make a worship lineup')]),
dict(
meta=dict(
 title='Awitan Walkthrough para sa Song Leader ng Bible Study: Gumawa, Magpadala at Mag-lead ng Lineup · Hakbang-hakbang',
 desc='Inihahanda ng worship leader ang songs para sa Bible study sa Miyerkules: gawin ang lineup, itakda ang keys, ipadala ang link sa group chat, at mag-lead para sumunod ang bawat phone. May picture ng bawat screen.',
 h1='Walkthrough: inihahanda ng song leader ang worship para sa Bible study',
 lead='Ilang tap lang sa gabi bago ang Bible study. Habang kumakanta, susunod sa iyo ang phone ng lahat.',
 intro=f'''<p class="story">Tumutugtog ng gitara si Bro. Mark sa worship team. Ngayong Miyerkules, siya ang magli-lead ng songs sa Bible study sa bahay ng isang member. Walang TV, pero may phone ang lahat. Nakasali na siya sa team gamit ang worship team link na ipinadala ni Kuya Jun (tingnan ang <a href="/guides/awitan-walkthrough-musician/">walkthrough para sa musician</a>).</p>
{who([('Para kanino ito','Sa worship leader o musician na nagli-lead ng songs sa Bible study, prayer meeting o fellowship'),('Ano ang kailangan','Awitan na may worship team link ng team ninyo (o sarili mong songs sa phone)'),('Gaano katagal','5 minuto sa gabi bago ang Bible study'),('Kailangan ng members','Phone na may browser lang. Walang app, walang sign-up.')])}'''),
parts=[
 ('bago', 'Sa gabi bago ang Bible study: gawin ang lineup', [
  ('study-open', 'Buksan ang Awitan ng team ninyo',
   f'<p>Buksan ang Awitan mula sa home screen. Nasa itaas ang pangalan ng team, may berdeng tuldok kapag naka-sync. Kung higit sa isa ang library mo, i-tap ang pangalan para lumipat.</p>'),
  ('study-lineups', 'Magsimula ng bagong lineup',
   f'<p>I-tap ang {U("Lineups")}, tapos {U("+ Bagong lineup")}. I-type ang pangalan, halimbawa “Wednesday Bible Study”, at piliin ang {U("Petsa")}.</p>'),
  ('study-pick', 'Pumili ng 3 hanggang 5 songs',
   f'<p>I-tap ang {U("+ Magdagdag ng songs")}. I-type ang bahagi ng title o isang linya ng lyrics para mahanap ang song, i-tsek ito, at hanapin ang susunod. I-tap ang {U("Tapos na")}.</p><p>Magandang daloy sa Bible study: isa o dalawang masiglang song, tapos isa o dalawang mas tahimik bago ang prayer o ang study.</p><p>Wala pa ang song? Idagdag muna gamit ang {U("+ Bagong song")} sa {U("Songs")}, o mula sa {U("Libreng songs")}.</p>'),
  ('study-keys', 'Itakda ang key na kaya ng grupo',
   f'<p>Pumili ng key ng bawat song sa key menu nito. Sa sala na halo-halo ang boses, kadalasang mas maganda ang isa o dalawang hakbang na mas mababa kaysa sa recording. Gamitin ang ↑ at ↓ para baguhin ang ayos.</p><p>Para sa lineup na ito lang ang key dito. Hindi nagbabago ang sariling key ng song para sa Linggo.</p>'),
 ]),
 ('padala', 'Ipadala sa group chat', [
  ('study-send', 'I-tap ang Ipadala sa grupo at kopyahin ang link',
   f'<p>I-tap ang {U("🔗 Ipadala sa grupo")}, tapos {U("Kopyahin")} (o {U("I-share")}), at i-post sa group chat ng Bible study. I-pin ang message para madaling mahanap.</p><p>Ipadala sa gabi bago ang araw: ang members na magbubukas nito habang may internet ay may kopya na sa phone para sa mismong araw.</p>'),
  ('study-member', 'Ang makikita ng members',
   f'<p>I-tap ng members ang link at bubukas ang buong lineup sa browser nila sa malalaking letra: titles ng songs sa itaas, {U("A−")} {U("A+")} para sa laki ng letra, {U("Chords")} para sa gitarista, at 🌙 para sa madilim na screen.</p>', 'Ang lineup link sa phone ng member'),
  ('study-text', 'Para sa members na kaunti ang data',
   f'<p>I-tap ang {U("Kopyahin bilang text para sa Messenger")} para makopya ang lahat ng lyrics bilang isang message. I-paste sa chat; mababasa ito kahit sa Messenger Lite.</p>'),
 ]),
 ('habang', 'Habang Bible study: i-lead ang songs', [
  ('study-start', 'Simulan ang worship',
   f'<p>Buksan ang lineup at i-tap ang {U("▶ Simulan ang worship")}. Piliin ang {U("🎤 Singers")} para sa malaking lyrics, o {U("🎸 Musicians")} kung tumutugtog ka at gusto mo ang chords at tools.</p>'),
  ('study-lead', 'I-tap ang I-lead ang grupo',
   f'<p>I-tap ang screen para lumabas ang options, tapos i-tap ang {U("📡 I-lead ang grupo")}. Sasabihin ng Awitan na ikaw ang nagli-lead.</p><p>Ngayon, i-tap ang bahaging kinakanta (V1, V2, C…) sa itaas ng song, o lumipat sa susunod na song. Susunod sa iyo ang bawat phone na may lineup link.</p>'),
  ('study-follow', 'Kusang sumusunod ang phone ng members',
   f'<p>Sa phone ng members, naka-highlight at kusang lumalabas sa screen ang bahaging kinakanta. Walang kailangang maghanap ng song o verse. Ang member na gustong tumingin sa iba ay magta-tap ng {U("Huwag nang sundan")}.</p>', 'Phone ng member, sumusunod sa leader sa verse 2'),
  (None, 'Pagpapalit ng song sa huling minuto',
   f'<p>Buksan ang lineup, palitan ang song o ang key nito. Mag-a-update ang parehong link sa phone ng lahat. Hindi na kailangang magpadala ng bagong link.</p><p>Kapag tapos na ang songs, i-tap ulit ang {U("📡 I-lead ang grupo")} para tumigil sa pag-lead.</p>'),
 ]),
 ('pagkatapos', 'Pagkatapos ng Bible study', [
  (None, 'Sa susunod na linggo',
   f'<p>Buksan ang lineup, i-tap ang ⋯ at piliin ang {U("Gumawa ng kopya")}. Palitan ang petsa at isa o dalawang song. Kusang lilipat sa {U("Archives")} ang lumang lineups.</p>'),
 ]),
],
after=checklist(['3 hanggang 5 songs sa lineup na may petsa', 'Naitakda ang keys para sa grupong kumakanta', 'Naipadala at na-pin ang link sa group chat sa gabi bago', 'May text copy para sa members na kaunti ang data', 'Naka-on ang I-lead ang grupo habang worship']),
faq=[('Kailangan ko ba ng team link para mag-lead?', 'Oo. Kailangan ng team library ang I-lead ang grupo. Kung wala, gumagana pa rin ang Ipadala sa grupo, pero bilang one-time link: kapag may binago, magpadala ng bagong link.'),
     ('Puwede ba akong mag-lead sa parehong phone na ginagamit ko sa gitara?', 'Oo. Piliin ang Musicians sa Simulan ang worship para makita ang chords habang nagli-lead.'),
     ('Gaano kalaking data ang nagagamit ng members?', 'Mga 0.8 MB sa unang pagbukas ng link, tapos kakaunti na lang habang sumusunod.')],
rel=[('/guides/worship-without-tv/', 'Worship sa cell group na walang TV, phones lang'), ('/guides/lead-group-follow-leader/', 'Paano i-lead ang grupo para sumunod sa iyo ang phone ng lahat'), ('/guides/make-worship-lineup/', 'Paano gumawa ng worship lineup')]))

# =====================================================================
# 3. MUSICIAN OR SINGER
# =====================================================================
guide('awitan-walkthrough-musician', '🎸', 'music-capo', dict(
meta=dict(
 title='Awitan Walkthrough for Singers and Musicians: Join the Team, Practice and Play on Sunday · Step by Step',
 desc='For worship team members: open the team link, install Awitan, find the lineup, use capo, chord diagrams and number chords, and follow the worship leader during the service. With a picture of each screen.',
 h1='Walkthrough: singers and musicians join the team and play on Sunday',
 lead='Your leader sent a link. Here is everything you can do with it, from the first tap to the last song.',
 intro=f'''<p class="story">Ate Joy plays keys, and her brother plays guitar with a capo. Kuya Jun just posted the worship team link in the group chat. No more asking “what key?” on Saturday night: the lineup, the keys and the chords are on their phones.</p>
{who([('Who this is for','Singers, guitarists, keyboardists, bassists and drummers in the worship team'),('What you need','The worship team link from your leader, and a phone, tablet or laptop'),('How long','2 minutes to join'),('Works offline','Yes, once the songs are opened with internet')])}'''),
parts=[
 ('join', 'Join the team', [
  (None, 'Tap the link your leader sent',
   f'<p>Tap the worship team link in your group chat. Awitan opens with your team’s songs and lineups. Nothing to sign up for.</p><p>If it opened inside Messenger or Facebook, tap ⋮ or ⋯ and choose <b>Open in browser</b> (Chrome or Safari), so the songs stay on your phone and you can install it.</p>'),
  ('music-name', 'Put your name in',
   f'<p>Tap {U("Team")}. Under {U("👋 Your name on changes")}, type the name your team knows you by. Below it, Awitan says which link you joined with: the worship team link lets you add and fix songs and worship team lineups.</p>'),
  ('music-install', 'Install it on your home screen',
   f'<p>Tap ⋯ at the top right and choose {U("📲 Install on home screen")}.</p>'),
  ('music-install-steps', 'Follow the steps for your phone',
   f'<p>Awitan shows the steps for your phone. On Android in Chrome: ⋮ › <b>Add to home screen</b> › <b>Install</b>. On iPhone in Safari: Share › <b>Add to Home Screen</b>. From now on, open Awitan from its icon.</p><div class="wtip">On iPhone, the installed app keeps its own storage. Open it from the icon and tap the team link once more inside it.</div>'),
 ]),
 ('practice', 'Before practice', [
  ('music-lineup', 'Open this Sunday’s lineup',
   f'<p>Tap {U("Lineups")} and open the lineup. You see every song in order with the key it will be played in. If your team uses Takda for the schedule, the lineup also shows who is serving, and you can pick your name once to see your own dates.</p>'),
  ('music-capo', 'Capo, chord diagrams and number chords',
   f'<p>Tap a song, then {U("⋯ More tools")}:</p><ul><li><b>Capo</b>: pick a fret and Awitan shows the shapes to play, while the song still sounds in its key.</li><li><b>Diagrams</b>: guitar, ukulele or piano diagrams of every chord in the song.</li><li><b>1 4 5</b>: chords as numbers, handy when the key changes at the last minute.</li><li><b>♭ ♯</b>: try another key on your phone only.</li></ul><p>These views are for your phone only. They don’t change the song for the team.</p>', 'Capo 2 with guitar diagrams'),
  (None, 'Found a wrong chord?',
   f'<p>Open the song and tap {U("Edit")}, fix it, and {U("Save")}. The whole team gets the fix. Not sure? Tell your leader instead.</p>'),
 ]),
 ('sunday', 'On Sunday', [
  ('music-start', 'Start worship as a musician',
   f'<p>Open the lineup and tap {U("▶ Start worship")}. Choose {U("🎸 Musicians")} for every tool, or {U("🎤 Singers")} for big, simple lyrics.</p>'),
  ('music-tools', 'Your tools on the stage',
   f'<p>Tap the screen to show the options. {U("🎚 Tools")} has the key, capo, text size, columns, chords, 1 4 5, diagrams and ▶ auto-scroll. ⛶ fills the screen. The screen stays on while Start worship is open.</p><p>Swipe or use the button at the bottom for the next song.</p>'),
  ('music-follow', 'Follow the worship leader',
   f'<p>Tap {U("Follow the leader")}. When the leader taps {U("📡 Lead group")}, or the church TV shows the lineup, your screen jumps to the song and part being sung. Tap it again to look around on your own.</p>'),
 ]),
],
after=checklist(['Opened the worship team link in Chrome or Safari', 'Name set on the Team tab', 'Awitan installed on the home screen', 'This Sunday’s lineup opened with internet (so it works offline)', 'Capo or diagrams set the way you play', 'Follow the leader on during worship']),
faq=[('Can I change a key without changing it for everyone?', 'Yes. ♭ ♯ and Capo on a song or in Start worship change your phone only. Only “Make this the song key” changes the song for the team.'),
     ('What if there is no signal on the stage?', 'Open the lineup at home with internet. The songs stay on your phone and open offline. Follow the leader needs a little internet.'),
     ('I got a new phone.', 'Open the same worship team link on the new phone. The songs belong to the team, not to the old phone.')],
rel=[('/guides/en/start-worship-singers-musicians/', 'How to use Start worship for singers and musicians'), ('/guides/en/chord-diagrams-numbers-capo/', 'Chord diagrams, capo, number chords and the song key'), ('/guides/en/how-to-transpose-chords/', 'How to transpose chords and when to use a capo'), ('/guides/en/my-schedule-this-is-me/', 'How to see only your own serving dates')]),
dict(
meta=dict(
 title='Awitan Walkthrough para sa Singers at Musicians: Sumali sa Team, Mag-practice at Tumugtog sa Linggo · Hakbang-hakbang',
 desc='Para sa members ng worship team: buksan ang team link, i-install ang Awitan, hanapin ang lineup, gamitin ang capo, chord diagrams at number chords, at sundan ang worship leader habang service. May picture ng bawat screen.',
 h1='Walkthrough: sumasali ang singers at musicians sa team at tumutugtog sa Linggo',
 lead='May link na ipinadala ang leader ninyo. Ito ang lahat ng magagawa mo rito, mula sa unang tap hanggang sa huling song.',
 intro=f'''<p class="story">Keyboardist si Ate Joy, at nagca-capo sa gitara ang kapatid niya. Kaka-post lang ni Kuya Jun ng worship team link sa group chat. Wala nang tanungang “anong key?” sa Sabado ng gabi: nasa phone na nila ang lineup, ang keys at ang chords.</p>
{who([('Para kanino ito','Sa singers, gitarista, keyboardist, bassist at drummer ng worship team'),('Ano ang kailangan','Ang worship team link mula sa leader ninyo, at phone, tablet o laptop'),('Gaano katagal','2 minuto para sumali'),('Gumagana kahit offline','Oo, kapag nabuksan na ang songs habang may internet')])}'''),
parts=[
 ('sumali', 'Sumali sa team', [
  (None, 'I-tap ang link na ipinadala ng leader',
   f'<p>I-tap ang worship team link sa group chat. Bubukas ang Awitan na may songs at lineups ng team. Walang kailangang i-sign up.</p><p>Kung bumukas ito sa loob ng Messenger o Facebook, i-tap ang ⋮ o ⋯ at piliin ang <b>Open in browser</b> (Chrome o Safari), para manatili sa phone ang songs at ma-install mo ito.</p>'),
  ('music-name', 'Ilagay ang pangalan mo',
   f'<p>I-tap ang {U("Team")}. Sa {U("👋 Pangalan mo sa changes")}, i-type ang pangalang kilala ka ng team. Sa ibaba nito, sinasabi ng Awitan kung anong link ang ginamit mo: sa worship team link, puwede kang magdagdag at mag-ayos ng songs at worship team lineups.</p>'),
  ('music-install', 'I-install sa home screen',
   f'<p>I-tap ang ⋯ sa kanang itaas at piliin ang {U("📲 Ilagay sa home screen")}.</p>'),
  ('music-install-steps', 'Sundan ang hakbang para sa phone mo',
   f'<p>Ipapakita ng Awitan ang hakbang para sa phone mo. Sa Android, sa Chrome: ⋮ › <b>Add to home screen</b> › <b>Install</b>. Sa iPhone, sa Safari: Share › <b>Add to Home Screen</b>. Mula ngayon, buksan ang Awitan mula sa icon nito.</p><div class="wtip">Sa iPhone, may sariling storage ang na-install na app. Buksan ito mula sa icon at i-tap ulit ang team link sa loob nito.</div>'),
 ]),
 ('practice', 'Bago ang practice', [
  ('music-lineup', 'Buksan ang lineup ngayong Linggo',
   f'<p>I-tap ang {U("Lineups")} at buksan ang lineup. Makikita ang bawat song ayon sa ayos, at ang key kung saan ito tutugtugin. Kung Takda ang gamit ng team para sa schedule, makikita rin sa lineup kung sino ang maglilingkod, at puwede mong piliin ang pangalan mo minsan para makita ang sarili mong mga petsa.</p>'),
  ('music-capo', 'Capo, chord diagrams at number chords',
   f'<p>I-tap ang song, tapos {U("⋯ Iba pang tools")}:</p><ul><li><b>Capo</b>: pumili ng fret at ipapakita ng Awitan ang shapes na tutugtugin, habang nasa key pa rin ang tunog ng song.</li><li><b>Diagrams</b>: guitar, ukulele o piano diagrams ng bawat chord sa song.</li><li><b>1 4 5</b>: chords bilang numbers, sakto kapag biglang nagpalit ng key.</li><li><b>♭ ♯</b>: subukan ang ibang key sa phone mo lang.</li></ul><p>Para sa phone mo lang ang views na ito. Hindi nito binabago ang song para sa team.</p>', 'Capo 2 na may guitar diagrams'),
  (None, 'May maling chord?',
   f'<p>Buksan ang song at i-tap ang {U("I-edit")}, ayusin, at {U("I-save")}. Makukuha ng buong team ang ayos. Hindi sigurado? Sabihan na lang ang leader.</p>'),
 ]),
 ('linggo', 'Sa Linggo', [
  ('music-start', 'Simulan ang worship bilang musician',
   f'<p>Buksan ang lineup at i-tap ang {U("▶ Simulan ang worship")}. Piliin ang {U("🎸 Musicians")} para sa lahat ng tools, o {U("🎤 Singers")} para sa malaki at simpleng lyrics.</p>'),
  ('music-tools', 'Ang tools mo sa stage',
   f'<p>I-tap ang screen para lumabas ang options. Nasa {U("🎚 Tools")} ang key, capo, laki ng letra, columns, chords, 1 4 5, diagrams at ▶ auto-scroll. Pinupuno ng ⛶ ang screen. Hindi namamatay ang screen habang bukas ang Simulan ang worship.</p><p>Mag-swipe o gamitin ang button sa ibaba para sa susunod na song.</p>'),
  ('music-follow', 'Sundan ang worship leader',
   f'<p>I-tap ang {U("Sundan ang leader")}. Kapag nag-tap ang leader ng {U("📡 I-lead ang grupo")}, o ipinapakita ng TV ng church ang lineup, lilipat ang screen mo sa song at bahaging kinakanta. I-tap ulit para tumingin nang mag-isa.</p>'),
 ]),
],
after=checklist(['Nabuksan ang worship team link sa Chrome o Safari', 'Nakalagay ang pangalan sa Team tab', 'Naka-install ang Awitan sa home screen', 'Nabuksan ang lineup ngayong Linggo habang may internet (para gumana offline)', 'Naitakda ang capo o diagrams ayon sa pagtugtog mo', 'Naka-on ang Sundan ang leader habang worship']),
faq=[('Puwede ba akong magpalit ng key nang hindi napapalitan para sa lahat?', 'Oo. Ang ♭ ♯ at Capo sa song o sa Simulan ang worship ay sa phone mo lang. Ang “Gawin itong key ng song” lang ang nagpapalit ng song para sa team.'),
     ('Paano kung walang signal sa stage?', 'Buksan ang lineup sa bahay habang may internet. Maiiwan sa phone ang songs at bubukas kahit offline. Kailangan ng kaunting internet ang Sundan ang leader.'),
     ('Bago ang phone ko.', 'Buksan ang parehong worship team link sa bagong phone. Sa team nakatira ang songs, hindi sa lumang phone.')],
rel=[('/guides/start-worship-singers-musicians/', 'Paano gamitin ang Simulan ang worship para sa singers at musicians'), ('/guides/chord-diagrams-numbers-capo/', 'Chord diagrams, capo, number chords at key ng song'), ('/guides/how-to-transpose-chords/', 'Paano mag-transpose ng chords at kailan gagamit ng capo'), ('/guides/my-schedule-this-is-me/', 'Paano makita ang sarili mong mga petsa ng paglilingkod')]))

# =====================================================================
# 4. CELL GROUP LEADER
# =====================================================================
guide('awitan-walkthrough-cell-group-leader', '🙏', 'group-lineup', dict(
meta=dict(
 title='Awitan Walkthrough for the Cell Group Leader: Small Group Link, Lineup and Phones Only · Step by Step',
 desc='For a cell group song leader with a small group link: open the link, make your group’s lineup from the church songs, send it to the group chat, and lead worship with phones only. With a picture of each screen.',
 h1='Walkthrough: the cell group leader leads worship with the small group link',
 lead='The church keeps the songs. You make your group’s lineup, send one link, and lead.',
 intro=f'''<p class="story">Sis. Liza leads the songs at Cell Group Tondo every Friday. Four cell groups meet at the same time, all using the same church songbook. Kuya Jun gave each group leader its own small group link, so no lineups get mixed up and no song gets changed by accident.</p>
{who([('Who this is for','The song leader of a cell group, small group or Bible study with a small group link'),('What you need','Your small group link from the worship team coordinator'),('What you can do','See all the church songs, make and change your group’s lineups, send the lineup link, and lead'),('What is locked','Songs (only the worship team can change them) and other groups’ lineups')])}'''),
parts=[
 ('link', 'Open your small group link', [
  ('group-note', 'Tap the link and add your name',
   f'<p>Tap the small group link the coordinator sent you. Awitan opens with the church’s songs. Tap {U("Team")} and type your name under {U("👋 Your name on changes")}.</p><p>Awitan tells you which link you joined with: the small group link of your group. Then install it on your home screen: ⋯ › {U("📲 Install on home screen")}.</p>'),
 ]),
 ('lineup', 'Make your group’s lineup', [
  ('group-lineups', 'Your group’s lineups only',
   f'<p>Tap {U("Lineups")}. The heading shows your group’s name, and you see only your group’s lineups. Tap {U("+ New lineup")}.</p>'),
  ('group-lineup', 'Name it, date it, add the songs and keys',
   f'<p>Type the {U("Lineup name")}, pick the {U("Date")}, then tap {U("+ Add songs")}, tick 3 to 5 songs and tap {U("Done")}. Set each key with its key menu, and the order with ↑ ↓.</p><p>The lineup belongs to your group: it says {U("Lineup for")} your group, and the worship team’s lineups are not touched.</p>'),
  ('group-locked', 'Songs are locked',
   f'<p>When you open a song, there is no {U("Edit")} button: the church’s songs are locked on a small group link. You can still change the key and the text size for yourself.</p><p>A song is missing or has a wrong chord? Message the worship team coordinator. Once it is added, it shows up for you within seconds.</p>'),
 ]),
 ('send', 'Send it to the group', [
  ('group-send', 'Send to group',
   f'<p>Open your lineup, tap {U("🔗 Send to group")}, then {U("Copy")} or {U("Share")}, and post it in your cell group’s chat. Pin it.</p><p>Members with very little data? {U("Copy as text for Messenger")} copies all the lyrics as one message.</p>'),
  ('group-member', 'What members see',
   f'<p>Members tap the link: the lyrics open in big letters, no app, no sign-up. {U("A+")} makes the letters bigger for older members, and 🌙 darkens the screen in a dim room.</p>', 'The lineup on a member’s phone'),
 ]),
 ('lead', 'Lead worship', [
  ('group-lead', 'Start worship and Lead group',
   f'<p>Open the lineup, tap {U("▶ Start worship")} and choose {U("🎤 Singers")}. Tap the screen, then {U("📡 Lead group")}. Members’ phones follow your song and part.</p><p>Every lineup has its own link and its own leader, so even when four groups meet at the same time, no phone follows the wrong leader.</p>'),
  (None, 'Next Friday',
   f'<p>Open the lineup, tap ⋯ › {U("Duplicate")}, change the date and a song or two. The new lineup also belongs to your group.</p>'),
 ]),
],
after=checklist(['Small group link opened in Chrome or Safari, name set', 'Awitan on the home screen', 'Group lineup made with date and keys', 'Link sent and pinned in the cell group chat', 'Lead group on during worship']),
faq=[('Can I add a song myself?', 'Not with a small group link: songs are locked so nothing is changed by accident. Ask the worship team coordinator to add it.'),
     ('Can the worship team see our lineups?', 'Yes, they can see them but not change them (🔒). The editor can move a lineup to another group.'),
     ('Our cell group has no TV.', 'That is what this is made for. Phones are enough. See the guide on worship without a TV.')],
rel=[('/guides/en/awitan-team-links/', 'Team links: editor, worship team and small groups'), ('/guides/en/worship-without-tv/', 'Cell group worship with no TV, only phones'), ('/guides/en/awitan-walkthrough-bible-study-leader/', 'Walkthrough: the song leader prepares worship for the Bible study')]),
dict(
meta=dict(
 title='Awitan Walkthrough para sa Cell Group Leader: Small Group Link, Lineup at Phones Lang · Hakbang-hakbang',
 desc='Para sa song leader ng cell group na may small group link: buksan ang link, gawin ang lineup ng grupo mula sa songs ng church, ipadala sa group chat, at mag-lead ng worship gamit ang phones lang. May picture ng bawat screen.',
 h1='Walkthrough: nagli-lead ng worship ang cell group leader gamit ang small group link',
 lead='Ang church ang nag-iingat ng songs. Ikaw ang gagawa ng lineup ng grupo, magpapadala ng isang link, at magli-lead.',
 intro=f'''<p class="story">Si Sis. Liza ang nagli-lead ng songs sa Cell Group Tondo tuwing Biyernes. Apat na cell group ang nagkikita nang sabay, lahat gumagamit ng iisang songbook ng church. Binigyan ni Kuya Jun ng sariling small group link ang bawat group leader, kaya walang lineups na nagkakahalo at walang song na nababago nang hindi sinasadya.</p>
{who([('Para kanino ito','Sa song leader ng cell group, small group o Bible study na may small group link'),('Ano ang kailangan','Ang small group link mula sa worship team coordinator'),('Ano ang magagawa mo','Makita ang lahat ng songs ng church, gumawa at magbago ng lineups ng grupo, ipadala ang lineup link, at mag-lead'),('Ano ang naka-lock','Ang songs (worship team lang ang makakapagbago) at lineups ng ibang grupo')])}'''),
parts=[
 ('link', 'Buksan ang small group link mo', [
  ('group-note', 'I-tap ang link at ilagay ang pangalan mo',
   f'<p>I-tap ang small group link na ipinadala ng coordinator. Bubukas ang Awitan na may songs ng church. I-tap ang {U("Team")} at i-type ang pangalan mo sa {U("👋 Pangalan mo sa changes")}.</p><p>Sasabihin ng Awitan kung anong link ang ginamit mo: ang small group link ng grupo mo. Tapos i-install ito sa home screen: ⋯ › {U("📲 Ilagay sa home screen")}.</p>'),
 ]),
 ('lineup', 'Gawin ang lineup ng grupo', [
  ('group-lineups', 'Lineups lang ng grupo mo',
   f'<p>I-tap ang {U("Lineups")}. Nasa heading ang pangalan ng grupo mo, at lineups lang ng grupo ninyo ang makikita. I-tap ang {U("+ Bagong lineup")}.</p>'),
  ('group-lineup', 'Pangalan, petsa, songs at keys',
   f'<p>I-type ang {U("Pangalan ng lineup")}, piliin ang {U("Petsa")}, tapos i-tap ang {U("+ Magdagdag ng songs")}, i-tsek ang 3 hanggang 5 songs at i-tap ang {U("Tapos na")}. Itakda ang key ng bawat isa sa key menu nito, at ang ayos gamit ang ↑ ↓.</p><p>Sa grupo mo ang lineup na ito: nakasulat ang {U("Lineup para sa")} grupo mo, at hindi nagagalaw ang lineups ng worship team.</p>'),
  ('group-locked', 'Naka-lock ang songs',
   f'<p>Kapag binuksan mo ang song, walang {U("I-edit")} button: naka-lock ang songs ng church sa small group link. Puwede mo pa ring palitan ang key at laki ng letra para sa sarili mo.</p><p>May kulang na song o maling chord? I-message ang worship team coordinator. Kapag naidagdag na, lalabas ito sa iyo sa loob ng ilang segundo.</p>'),
 ]),
 ('padala', 'Ipadala sa grupo', [
  ('group-send', 'Ipadala sa grupo',
   f'<p>Buksan ang lineup mo, i-tap ang {U("🔗 Ipadala sa grupo")}, tapos {U("Kopyahin")} o {U("I-share")}, at i-post sa chat ng cell group. I-pin ito.</p><p>May members na kaunti ang data? Kinokopya ng {U("Kopyahin bilang text para sa Messenger")} ang lahat ng lyrics bilang isang message.</p>'),
  ('group-member', 'Ang makikita ng members',
   f'<p>I-tap ng members ang link: bubukas ang lyrics sa malalaking letra, walang app, walang sign-up. Pinalalaki ng {U("A+")} ang letra para sa nakatatandang members, at pinadidilim ng 🌙 ang screen sa madilim na kuwarto.</p>', 'Ang lineup sa phone ng member'),
 ]),
 ('lead', 'Mag-lead ng worship', [
  ('group-lead', 'Simulan ang worship at I-lead ang grupo',
   f'<p>Buksan ang lineup, i-tap ang {U("▶ Simulan ang worship")} at piliin ang {U("🎤 Singers")}. I-tap ang screen, tapos {U("📡 I-lead ang grupo")}. Susunod sa song at bahagi mo ang phone ng members.</p><p>May sariling link at sariling leader ang bawat lineup, kaya kahit sabay-sabay ang apat na grupo, walang phone na susunod sa maling leader.</p>'),
  (None, 'Sa susunod na Biyernes',
   f'<p>Buksan ang lineup, i-tap ang ⋯ › {U("Gumawa ng kopya")}, palitan ang petsa at isa o dalawang song. Sa grupo mo rin ang bagong lineup.</p>'),
 ]),
],
after=checklist(['Nabuksan ang small group link sa Chrome o Safari, nakalagay ang pangalan', 'Nasa home screen ang Awitan', 'Nagawa ang lineup ng grupo na may petsa at keys', 'Naipadala at na-pin ang link sa chat ng cell group', 'Naka-on ang I-lead ang grupo habang worship']),
faq=[('Puwede ba akong magdagdag ng song?', 'Hindi sa small group link: naka-lock ang songs para walang mabago nang hindi sinasadya. Hilingin sa worship team coordinator na idagdag ito.'),
     ('Nakikita ba ng worship team ang lineups namin?', 'Oo, nakikita nila pero hindi nababago (🔒). Kayang ilipat ng editor ang lineup sa ibang grupo.'),
     ('Walang TV ang cell group namin.', 'Para diyan talaga ito ginawa. Sapat na ang phones. Tingnan ang gabay sa worship na walang TV.')],
rel=[('/guides/awitan-team-links/', 'Team links: editor, worship team at small groups'), ('/guides/worship-without-tv/', 'Worship sa cell group na walang TV, phones lang'), ('/guides/awitan-walkthrough-bible-study-leader/', 'Walkthrough: inihahanda ng song leader ang worship para sa Bible study')]))

# ============================== HUB ==============================
for lang in ('en', 'fil'):
    EN = lang == 'en'; pre = '/guides/en/' if EN else '/guides/'
    cards = ''.join(f'<a href="{pre}{s}/"><h3>{ic} {(e if EN else t)["h1"].split(": ", 1)[-1][0].upper() + (e if EN else t)["h1"].split(": ", 1)[-1][1:]}</h3><p>{(e if EN else t)["lead"]}</p><span>{n} {"steps" if EN else "hakbang"} ›</span></a>' for s, ic, e, t, n in ALL)
    body = CSS + (('<p>Pick the person you are. Each walkthrough follows one real situation from start to finish, with a picture of every screen, so you can follow along on your phone. Every step was checked in Awitan (version ' + VERSION + ').</p>') if EN else
                  ('<p>Piliin kung sino ka. Sinusundan ng bawat walkthrough ang isang totoong sitwasyon mula simula hanggang dulo, may picture ng bawat screen, kaya masasabayan mo ito sa phone. Sinubukan sa Awitan ang bawat hakbang (version ' + VERSION + ').</p>'))
    body += '<div class="scn">' + cards + '</div>'
    body += ('<h2 id="order">Which one first?</h2><p>The coordinator starts the team and sends the links. Then singers and musicians join, and song leaders of Bible studies and cell groups make their own lineups. One task only? See the <a href="/guides/en/how-to/">how-to guides</a>.</p><p>📺 <b>Showing the lyrics on the church TV?</b> The <a href="/guides/en/awitan-presenter-walkthroughs/">Awitan Presenter walkthroughs</a> go step by step from Awitan to the TV. 📖 For the pastor’s sermon slides, see the <a href="/guides/en/pangaral-walkthroughs/">Pangaral walkthroughs</a>.</p>' if EN else
             '<h2 id="order">Alin ang uunahin?</h2><p>Ang coordinator ang magsisimula ng team at magpapadala ng links. Tapos sasali ang singers at musicians, at gagawa ng sariling lineups ang song leaders ng Bible studies at cell groups. Isang gawain lang? Tingnan ang <a href="/guides/how-to/">how-to guides</a>.</p><p>📺 <b>Ilalabas ang lyrics sa TV ng church?</b> Hakbang-hakbang mula Awitan hanggang TV ang <a href="/guides/awitan-presenter-walkthroughs/">Awitan Presenter walkthroughs</a>. 📖 Para sa sermon slides ng pastor, tingnan ang <a href="/guides/pangaral-walkthroughs/">Pangaral walkthroughs</a>.</p>')
    page('awitan-walkthroughs',
         'Awitan Walkthroughs: Step by Step for Coordinators, Song Leaders and Musicians' if EN else 'Awitan Walkthroughs: Hakbang-hakbang para sa Coordinators, Song Leaders at Musicians',
         'Four complete Awitan walkthroughs with a picture of every screen: set up the team songbook, lead songs at a Bible study, join as a singer or musician, and lead a cell group.' if EN else
         'Apat na kumpletong Awitan walkthrough na may picture ng bawat screen: i-setup ang songbook ng team, mag-lead ng songs sa Bible study, sumali bilang singer o musician, at mag-lead sa cell group.',
         'Awitan walkthroughs' if EN else 'Awitan walkthroughs',
         'Step by step, from the first tap to Sunday, for each person in your church.' if EN else 'Hakbang-hakbang, mula sa unang tap hanggang Linggo, para sa bawat tao sa church ninyo.',
         ('Guides · Awitan · Version ' if EN else 'Gabay · Awitan · Version ') + VERSION,
         [('order', 'Which one first?' if EN else 'Alin ang uunahin?')], body, [], lang=lang, ser=cta(EN), og=B + IMG + f'wt-coord-team-{"en" if EN else "tl"}.webp')
print('walkthroughs ok:', [(s, n) for s, _, _, _, n in ALL])
