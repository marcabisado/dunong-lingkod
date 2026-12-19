# Awitan Presenter walkthroughs: five step-by-step pages for people who are new to computers and to projection,
# starting from Awitan and its team link, plus a hub (/guides/awitan-presenter-walkthroughs/), in Taglish and English.
# Screenshots: tools/howto_shots/presenter_walkthrough_shots.py (run it first; it walks every scenario in the real
# apps and checks each step). Run: python3 tools/presenter_walkthrough_guides.py, then python3 tools/build.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import suite_guides as S
from PIL import Image
page = S.page; cta = S.cta; U = S.U; VERSION = S.VERSION
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://agapay.dunong.org'; IMG = '/guides/img/howto/'
CSS = '''<style>
.wpart{margin:36px 0 8px}.wpart small{display:block;color:var(--soft);font-size:14px;font-weight:600;letter-spacing:.04em;text-transform:uppercase}
.wpart .who{display:inline-block;margin-top:6px;font-size:14px;font-weight:600;background:var(--card);border:1px solid var(--line);border-radius:999px;padding:3px 12px;color:var(--ink)}
.wstep{border:1px solid var(--line);background:var(--card);border-radius:16px;padding:18px 20px;margin:16px 0}
.wstep h3{margin:0 0 8px;font-size:20px;line-height:1.3;display:flex;gap:10px;align-items:flex-start}
.wstep h3 .n{flex:none;width:34px;height:34px;border-radius:50%;background:var(--mat);color:#2b2414;font-weight:700;display:grid;place-items:center;font-size:16px}
.wstep p,.wstep li{font-size:17px;line-height:1.6}.wstep p{margin:6px 0}.wstep ol,.wstep ul{margin:6px 0;padding-left:22px}
.wsee{background:#eaf6ea;border-left:5px solid #3c9a4a;border-radius:0 10px 10px 0;padding:9px 13px;margin:10px 0;font-size:16.5px}
.wfix{background:#fff1e8;border-left:5px solid #d9842f;border-radius:0 10px 10px 0;padding:9px 13px;margin:10px 0;font-size:16.5px}
.wtip{border-left:5px solid var(--mat);background:#fff8e6;border-radius:0 10px 10px 0;padding:9px 13px;margin:10px 0;font-size:16.5px}
.wfig{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,1fr);gap:14px;align-items:start;margin-top:12px}
.wfig.one{grid-template-columns:1fr}.wfig.phone{grid-template-columns:minmax(0,300px)}.wfig.two{grid-template-columns:1fr 1fr}
.wfig figure{margin:0}.wfig img{width:100%;height:auto;border:1px solid var(--line);border-radius:12px;box-shadow:0 6px 22px rgba(43,36,20,.10);background:#fff;cursor:zoom-in;display:block}
.wfig figcaption{font-size:14px;color:var(--soft);margin-top:6px;line-height:1.4}
.wwho{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr));gap:10px;margin:14px 0}.wwho div{border:1px solid var(--line);border-radius:12px;padding:10px 14px;background:var(--card);font-size:15.5px}.wwho b{display:block}
.words{border:1px solid var(--line);border-radius:14px;padding:12px 16px;background:var(--card);margin:14px 0}.words dt{font-weight:700;margin-top:6px}.words dd{margin:0 0 4px 0;font-size:16px}
.msg{white-space:pre-wrap;font-family:inherit;background:#fff;border:1px dashed var(--line);border-radius:10px;padding:10px 12px;font-size:15px;margin:8px 0}
.zoom{position:fixed;inset:0;background:rgba(20,16,8,.88);display:grid;place-items:center;z-index:99;cursor:zoom-out}.zoom img{max-height:94vh;max-width:96vw;border-radius:12px}
@media(max-width:700px){.wfig,.wfig.two{grid-template-columns:1fr}.wstep{padding:16px}}
</style>
<script>addEventListener('click',e=>{const i=e.target.closest('.wfig img');const z=document.querySelector('.zoom');if(z){z.remove();return}if(!i)return;const d=document.createElement('div');d.className='zoom';d.innerHTML='<img alt="">';d.firstChild.src=i.src;document.body.appendChild(d)})</script>'''

def _img(f, alt):
    w, h = Image.open(ROOT + IMG + f).size
    return f'<img src="{IMG}{f}" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">'
def fig(names, lang, alt, EN):
    L = 'en' if lang == 'en' else 'tl'
    names = names if isinstance(names, (list, tuple)) else [names]
    main = names[0]; full = f'pw-{main}-full-{L}.webp'
    if os.path.exists(ROOT + IMG + full):
        return (f'<div class="wfig"><figure>{_img(f"pw-{main}-{L}.webp", alt)}<figcaption>{alt}</figcaption></figure>'
                f'<figure>{_img(full, "")}<figcaption>{"Where it is on the screen" if EN else "Kung nasaan ito sa screen"}</figcaption></figure></div>')
    if len(names) == 2:
        cap2 = 'What the church TV shows' if EN else 'Ang makikita sa TV ng church'
        return (f'<div class="wfig two"><figure>{_img(f"pw-{names[0]}-{L}.webp", alt)}<figcaption>{alt}</figcaption></figure>'
                f'<figure>{_img(f"pw-{names[1]}-{L}.webp", cap2)}<figcaption>{cap2}</figcaption></figure></div>')
    w, _ = Image.open(ROOT + IMG + f'pw-{main}-{L}.webp').size
    return f'<div class="wfig {"phone" if w <= 560 else "one"}"><figure>{_img(f"pw-{main}-{L}.webp", alt)}<figcaption>{alt}</figcaption></figure></div>'

def see(t, EN): return f'<div class="wsee">✅ <b>{"What you should see" if EN else "Ang dapat mong makita"}:</b> {t}</div>'
def fix(t, EN): return f'<div class="wfix">⚠ <b>{"If it does not work" if EN else "Kung hindi gumana"}:</b> {t}</div>'
def tip(t): return f'<div class="wtip">💡 {t}</div>'

def build(slug, lang, d, first_img):
    EN = lang == 'en'; m = d['meta']
    body = CSS + m['intro']; tocs = []; n = 0
    for i, part in enumerate(d['parts'], 1):
        pid, ptitle, who, steps = part
        tocs.append((pid, ptitle))
        body += f'<h2 class="wpart" id="{pid}"><small>{"Part" if EN else "Bahagi"} {i}</small>{ptitle}' + (f'<br><span class="who">👤 {who}</span>' if who else '') + '</h2>'
        for st in steps:
            pic, title, text = st[0], st[1], st[2]; alt = st[3] if len(st) > 3 else title; n += 1
            body += f'<section class="wstep"><h3><span class="n">{n}</span><span>{title}</span></h3>{text}{fig(pic, lang, alt, EN) if pic else ""}</section>'
    if d.get('after'):
        tocs.append(('check', 'Checklist')); body += '<h2 id="check">Checklist</h2>' + d['after']
    hub = ('/guides/en/awitan-presenter-walkthroughs/', 'All Awitan Presenter walkthroughs') if EN else ('/guides/awitan-presenter-walkthroughs/', 'Lahat ng Awitan Presenter walkthroughs')
    body += f'<h2 id="related">{"Related guides" if EN else "Kaugnay na gabay"}</h2><ul>' + ''.join(f'<li><a href="{u}">{t}</a></li>' for u, t in [hub] + d.get('rel', [])) + '</ul>'
    if d.get('faq'): tocs.append(('faq', 'Questions' if EN else 'Mga tanong'))
    small = 'Walkthrough · Awitan Presenter · Version ' + VERSION + f' · {n} ' + ('steps' if EN else 'hakbang')
    page(slug, m['title'], m['desc'], m['h1'], m['lead'], small, tocs, body, d.get('faq', []), lang=lang, ser=cta(EN),
         og=B + IMG + f'pw-{first_img}-{"en" if EN else "tl"}.webp')
    return n

ALL = []
def guide(slug, icon, first_img, en, tl):
    c = {}
    for lang, d in (('en', en), ('fil', tl)): c[lang] = build(slug, lang, d, first_img)
    ALL.append((slug, icon, en['meta'], tl['meta'], c['en']))
def who(items): return '<div class="wwho">' + ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in items) + '</div>'
def words(items): return '<dl class="words">' + ''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in items) + '</dl>'
def checklist(items): return '<ul>' + ''.join(f'<li>☐ {x}</li>' for x in items) + '</ul>'
PL = '<a href="/presenter/">agapay.dunong.org/presenter</a>'
WORDS_EN = words([('Awitan', 'The songbook app on the worship team’s phones. The songs and lineups are made here.'),
                  ('Awitan Presenter', 'The app on the church laptop that shows the lyrics on the TV. It reads the same songs and lineups.'),
                  ('Presenter link', 'A special link from Awitan’s Team tab. Opening it once on the church laptop connects the Presenter to your team.'),
                  ('TV screen', 'A second window that the Presenter opens. You move it to the TV. It is what the church sees.'),
                  ('Preview and Live', 'Preview (middle of the laptop) is only for you to look. Live (right side) is what is on the TV now.')])
WORDS_TL = words([('Awitan', 'Ang songbook app sa phones ng worship team. Dito ginagawa ang songs at lineups.'),
                  ('Awitan Presenter', 'Ang app sa laptop ng church na naglalabas ng lyrics sa TV. Binabasa nito ang parehong songs at lineups.'),
                  ('Presenter link', 'Espesyal na link mula sa Team tab ng Awitan. Kapag nabuksan ito minsan sa laptop ng church, konektado na ang Presenter sa team ninyo.'),
                  ('TV screen', 'Pangalawang window na binubuksan ng Presenter. Inililipat mo ito sa TV. Ito ang nakikita ng church.'),
                  ('Preview at Live', 'Ang Preview (gitna ng laptop) ay para sa iyo lang tingnan. Ang Live (kanang bahagi) ang nasa TV ngayon.')])

# =====================================================================
# 1. FIRST-TIME SETUP: FROM AWITAN TO THE CHURCH TV
# =====================================================================
guide('presenter-walkthrough-first-setup', '🔌', 'setup-tv', dict(
meta=dict(
 title='Awitan Presenter Walkthrough: Connect Awitan to the Church TV for the First Time · Step by Step',
 desc='For beginners: copy the Presenter link in Awitan, connect the laptop to the TV, open Awitan Presenter, put the TV screen on the TV and show the first song. Every step with a picture and what you should see.',
 h1='Walkthrough: connect Awitan to the church TV for the first time',
 lead='Do this once, together, a few days before Sunday. Go slowly: every step tells you what you should see.',
 intro=f'''<p class="story">Kuya Jun already keeps the church songs and lineups in Awitan (see the <a href="/guides/en/awitan-walkthrough-team-coordinator/">coordinator walkthrough</a>). Bro. Ben runs the church laptop that is connected to the TV. Today they sit down together for half an hour so that Bro. Ben can show the lyrics on the TV. Bro. Ben is not used to computers, so they take it one small step at a time.</p>
{who([('Who this is for','The worship team coordinator and the media (TV) volunteer, together'),('What you need','The church laptop with Chrome or Edge, the TV, an HDMI cable, internet, and Kuya Jun’s phone with Awitan'),('How long','About 30 minutes the first time. After this, 5 minutes every Sunday.'),('What it costs','Nothing. No sign-up, no password.')])}
<h2 id="words">Words to know first</h2>{WORDS_EN}'''),
parts=[
 ('awitan', 'In Awitan: get the Presenter link', 'Kuya Jun, on his phone', [
  ('setup-awlink', 'Open Awitan and copy the Presenter link',
   f'<ol><li>Open Awitan on your phone.</li><li>Tap {U("Team")} at the bottom.</li><li>Scroll down until you see <b>📺 Lyrics on the church TV</b>.</li><li>Tap {U("Copy")} beside the link.</li></ol>'
   + see('A small note says the link was copied.', True)
   + fix('No “Lyrics on the church TV” card? Your phone is not on a team library yet. Do Part 1 of the <a href="/guides/en/awitan-walkthrough-team-coordinator/">coordinator walkthrough</a> first.', True), 'Awitan › Team › Lyrics on the church TV › Copy'),
  (None, 'Send the link to the media volunteer',
   '<p>Open Messenger (or Viber, or email) and paste the link in a private message to Bro. Ben. You can send this with it:</p><div class="msg">Hi Bro. Ben! This is the link for the church TV. Please open it on the church laptop in Chrome. You only need to open it once.</div>'
   + tip('The Presenter link is not the editor link. With it, the laptop can show songs and fix lineups, but it cannot change the team or its links. It is safe for the media volunteer to have.')),
  ('setup-awtv', 'Using Awitan on the church laptop itself? Use the TV button',
   f'<p>If Awitan is already open on the same laptop that goes to the TV, you don’t need the link: open the lineup and click {U("📺 TV")}. The Presenter opens with that lineup.</p>', 'The 📺 TV button on a lineup in Awitan'),
 ]),
 ('cable', 'Connect the laptop to the TV', 'Bro. Ben, at the church laptop', [
  (None, 'Plug in the HDMI cable',
   '<ol><li>Turn on the TV.</li><li>Plug one end of the HDMI cable into the laptop and the other end into the TV.</li><li>Plug the laptop into its charger, so it does not run out of battery during the service.</li></ol>'
   + fix('The laptop has no HDMI hole? Use a USB-C to HDMI adapter. An old projector with only a blue VGA hole needs an HDMI to VGA adapter.', True)),
  (None, 'Choose the right input on the TV',
   '<p>Take the TV remote and press <b>Input</b> or <b>Source</b> (sometimes a button with an arrow going into a box). Choose the HDMI you plugged into, for example <b>HDMI 1</b> or <b>HDMI 2</b>.</p>'
   + see('The laptop’s picture appears on the TV.', True)
   + fix('Still nothing? Try the other HDMI numbers, or unplug the cable and plug it in again firmly.', True)),
  (None, 'Make the TV a separate screen (Extend)',
   '<p>Right now the TV probably shows exactly the same thing as the laptop. We want the TV to be a <b>separate</b> screen, so the church sees only the lyrics, not your clicking.</p><ul><li><b>Windows:</b> hold the <b>⊞ Windows</b> key and press <b>P</b>. A menu opens on the side. Click <b>Extend</b>.</li><li><b>Mac:</b> Apple menu › System Settings › Displays. Click the TV and choose to use it as an extended display (not Mirror).</li><li><b>Chromebook:</b> Settings › Device › Displays, and untick Mirror built-in display.</li></ul>'
   + see('The TV shows only the desktop picture (wallpaper), with no windows on it. The laptop looks the same as before.', True)
   + fix('Only one screen, or Extend is not possible? It still works: choose Duplicate. Later, the TV window will cover the laptop screen; press Esc to see the controls again.', True)),
 ]),
 ('open', 'Open Awitan Presenter on the laptop', 'Bro. Ben', [
  ('setup-help', 'Open the link from Kuya Jun',
   '<ol><li>On the church laptop, open Messenger in <b>Chrome</b> (or Microsoft Edge) and click the link Kuya Jun sent.</li><li>Awitan Presenter opens. The first time, a help window explains the basics.</li><li>Read it, then click <b>Got it</b>. (At the top of this window there is also a link back to these walkthroughs.)</li></ol>'
   + fix('The link opened inside Messenger’s own window, or in another browser? Copy the link, open Chrome, paste it in the address bar at the top and press Enter.', True), 'The help window the first time, with Got it'),
  ('setup-team', 'Check that the Presenter found your team',
   '<p>Look at the top left. It shows your church’s team name, for example “Grace Community Church”. Beside it is a green dot or the words <b>Updated just now</b>.</p>'
   + see('Your team name, and “Updated”. This means the laptop is connected to Awitan.', True)
   + fix('It shows something else? Click the name and choose your team. If you see a red note, check the laptop’s internet (Wi-Fi), then wait a few seconds.', True), 'Your team name and Updated at the top left'),
  ('setup-lineup', 'Find today’s lineup',
   '<p>On the left, under <b>Lineup</b>, today’s lineup is chosen for you, with its songs listed below it in order.</p><p>To see another lineup, click the lineup name and choose from the list.</p>', 'The lineup and its songs, on the left'),
  (None, 'Optional: install it like a program',
   '<p>So you can find it easily every Sunday: in the address bar at the top of Chrome or Edge, click the small install icon (a screen with a down arrow) and then <b>Install</b>. From now on, open <b>Awitan Presenter</b> from the Start menu or the desktop, even without internet.</p>'),
 ]),
 ('tv', 'Put the lyrics on the TV', 'Bro. Ben', [
  ('setup-opentv', 'Click Open TV screen',
   f'<p>At the top, click {U("📺 Open TV screen")}. A new window opens.</p>'
   + fix('Chrome or Edge asks to allow “window management”? Click Allow. Then the window goes to the TV by itself.', True), 'Open TV screen, at the top'),
  ('setup-tvgo', 'Move the window to the TV and fill the screen',
   '<ol><li>If the new window opened on the laptop, drag it to the TV: hold the window’s top bar with the mouse and move it past the right edge of the laptop screen.</li><li>On the TV, click the big button <b>Click here to fill the screen</b>.</li></ol>'
   + see('The TV is filled with a dark background. The mouse pointer disappears from the TV.', True)
   + fix('The window will not go to the TV? Extend is not on yet: do step 6 again. To get out of full screen on the TV, press Esc.', True), 'The TV screen window, before it fills the screen'),
  ('setup-preview', 'Click the first song',
   '<p>Back on the laptop, click the first song in the lineup. Its slides appear in the middle. This is the <b>Preview</b>: only you see it. Nothing is on the TV yet.</p>', 'Click a song: its slides appear in the middle'),
  (['setup-live', 'setup-tv'], 'Click the first slide to show it on the TV',
   '<p>Click the first slide in the middle. It goes on the TV.</p><p>At the top right of the laptop, a small copy of the TV now says <b>ON TV</b>. That is exactly what the church sees, so you never have to turn around and check.</p>'
   + see('The first lines of the song on the TV, in big white letters.', True), 'The slide is on the TV; the small copy says ON TV'),
  ('setup-next', 'Go to the next slide',
   f'<p>Click {U("Next ▶")}, or press the <b>→</b> arrow key on the keyboard (or the button of a clicker). To go back, click {U("◀ Back")} or press <b>←</b>.</p><p>At the last slide of a song, Next goes to the next song by itself.</p>', 'Next and Back'),
 ]),
 ('test', 'Test it together', 'Kuya Jun and Bro. Ben', [
  ('setup-fix', 'Fix a word in Awitan and watch the TV change',
   '<p>While a slide is on the TV, Kuya Jun opens the same song in Awitan on his phone, taps Edit, changes a word, and taps Save.</p><p>Within a few seconds the TV shows the new word, and a note on the laptop says <b>Updated from Awitan</b>. Bro. Ben does not have to do anything.</p>'
   + tip('This is how it works every Sunday: songs and lineups are made and fixed in Awitan, and the Presenter follows by itself. There is nothing to send or export.'), 'Updated from Awitan, on the laptop'),
  (None, 'Finish the test',
   f'<ol><li>Click {U("⏹ Stop")} so nothing is on the TV.</li><li>Close the TV window (move the mouse to the TV, press Esc, then close the window).</li><li>Next Sunday, just open Awitan Presenter again. The team and the lineup will already be there.</li></ol>'),
 ]),
],
after=checklist(['Kuya Jun copied the Presenter link from Awitan’s Team tab and sent it', 'HDMI cable connected, the TV on the right input', 'Extend is on (the TV is a separate screen)', 'The Presenter link opened in Chrome or Edge on the church laptop', 'The team name and “Updated” show at the top left', 'The TV screen window is on the TV and fills it', 'A slide showed on the TV, and Next worked', 'A fix in Awitan reached the TV']),
faq=[('Do we need to open the Presenter link every Sunday?', 'No, only once on each laptop. After that, open Awitan Presenter and your team is there.'),
     ('Does it work without internet?', 'Yes. The songs and lineups opened once stay on the laptop. Changes from Awitan come in again when the internet is back.'),
     ('Can I use a different laptop next time?', 'Yes. Open the same Presenter link on that laptop once.'),
     ('The church TV is far from the laptop.', 'Use a longer HDMI cable (10 to 15 meters is common), or a wireless HDMI kit.')],
rel=[('/guides/en/church-tv-lyrics/', 'How to put lyrics on the church TV or projector'), ('/guides/en/awitan-presenter/', 'Awitan Presenter: how it works with Awitan'), ('/guides/en/presenter-walkthrough-sunday-service/', 'Walkthrough: show the songs during the Sunday service')]),
dict(
meta=dict(
 title='Awitan Presenter Walkthrough: Ikonekta ang Awitan sa TV ng Church sa Unang Beses · Hakbang-hakbang',
 desc='Para sa nagsisimula: kopyahin ang Presenter link sa Awitan, ikabit ang laptop sa TV, buksan ang Awitan Presenter, ilagay ang TV screen sa TV at ipakita ang unang kanta. May picture ang bawat hakbang at kung ano ang dapat makita.',
 h1='Walkthrough: ikonekta ang Awitan sa TV ng church sa unang beses',
 lead='Isang beses lang ito gagawin, magkasama, ilang araw bago ang Linggo. Dahan-dahan lang: sinasabi ng bawat hakbang kung ano ang dapat mong makita.',
 intro=f'''<p class="story">Nasa Awitan na ang songs at lineups ng church na inaasikaso ni Kuya Jun (tingnan ang <a href="/guides/awitan-walkthrough-team-coordinator/">walkthrough para sa coordinator</a>). Si Bro. Ben ang may hawak ng laptop ng church na nakakabit sa TV. Ngayon, uupo sila nang kalahating oras para mailabas ni Bro. Ben ang lyrics sa TV. Hindi sanay si Bro. Ben sa computer, kaya isa-isang maliit na hakbang ang gagawin nila.</p>
{who([('Para kanino ito','Sa worship team coordinator at sa media (TV) volunteer, magkasama'),('Ano ang kailangan','Ang laptop ng church na may Chrome o Edge, ang TV, HDMI cable, internet, at ang phone ni Kuya Jun na may Awitan'),('Gaano katagal','Mga 30 minuto sa unang beses. Pagkatapos, 5 minuto na lang tuwing Linggo.'),('Magkano','Libre. Walang sign-up, walang password.')])}
<h2 id="words">Mga salitang dapat munang malaman</h2>{WORDS_TL}'''),
parts=[
 ('awitan', 'Sa Awitan: kunin ang Presenter link', 'Kuya Jun, sa phone niya', [
  ('setup-awlink', 'Buksan ang Awitan at kopyahin ang Presenter link',
   f'<ol><li>Buksan ang Awitan sa phone mo.</li><li>I-tap ang {U("Team")} sa ibaba.</li><li>Mag-scroll pababa hanggang makita ang <b>📺 Lyrics sa TV ng church</b>.</li><li>I-tap ang {U("Kopyahin")} sa tabi ng link.</li></ol>'
   + see('May maliit na note na nakopya na ang link.', False)
   + fix('Walang “Lyrics sa TV ng church”? Wala pa sa team library ang phone mo. Gawin muna ang Bahagi 1 ng <a href="/guides/awitan-walkthrough-team-coordinator/">walkthrough para sa coordinator</a>.', False), 'Awitan › Team › Lyrics sa TV ng church › Kopyahin'),
  (None, 'Ipadala ang link sa media volunteer',
   '<p>Buksan ang Messenger (o Viber, o email) at i-paste ang link sa private message kay Bro. Ben. Puwedeng isama ito:</p><div class="msg">Hi Bro. Ben! Ito ang link para sa TV ng church. Pakibuksan sa laptop ng church gamit ang Chrome. Isang beses mo lang ito kailangang buksan.</div>'
   + tip('Hindi editor link ang Presenter link. Sa link na ito, kaya ng laptop na magpakita ng songs at mag-ayos ng lineups, pero hindi nito mababago ang team o ang links nito. Ligtas itong ibigay sa media volunteer.')),
  ('setup-awtv', 'Nasa laptop ng church mismo ang Awitan? Gamitin ang TV button',
   f'<p>Kung bukas na ang Awitan sa mismong laptop na nakakabit sa TV, hindi mo na kailangan ang link: buksan ang lineup at i-click ang {U("📺 TV")}. Bubukas ang Presenter na may lineup na iyon.</p>', 'Ang 📺 TV button sa lineup sa Awitan'),
 ]),
 ('cable', 'Ikabit ang laptop sa TV', 'Bro. Ben, sa laptop ng church', [
  (None, 'Isaksak ang HDMI cable',
   '<ol><li>I-on ang TV.</li><li>Isaksak ang isang dulo ng HDMI cable sa laptop at ang kabilang dulo sa TV.</li><li>Isaksak ang laptop sa charger nito, para hindi maubos ang battery habang service.</li></ol>'
   + fix('Walang HDMI na butas ang laptop? Gumamit ng USB-C to HDMI adapter. Ang lumang projector na may asul na VGA lang ay kailangan ng HDMI to VGA adapter.', False)),
  (None, 'Piliin ang tamang input sa TV',
   '<p>Kunin ang remote ng TV at pindutin ang <b>Input</b> o <b>Source</b> (minsan button na may arrow na papasok sa kahon). Piliin ang HDMI na sinaksakan mo, halimbawa <b>HDMI 1</b> o <b>HDMI 2</b>.</p>'
   + see('Lumalabas sa TV ang nasa screen ng laptop.', False)
   + fix('Wala pa rin? Subukan ang ibang HDMI number, o tanggalin ang cable at isaksak ulit nang mahigpit.', False)),
  (None, 'Gawing hiwalay na screen ang TV (Extend)',
   '<p>Malamang pareho ngayon ang nasa TV at nasa laptop. Gusto nating maging <b>hiwalay</b> na screen ang TV, para lyrics lang ang makita ng church, hindi ang pag-click mo.</p><ul><li><b>Windows:</b> pindutin nang matagal ang <b>⊞ Windows</b> key at pindutin ang <b>P</b>. May lalabas na menu sa gilid. I-click ang <b>Extend</b>.</li><li><b>Mac:</b> Apple menu › System Settings › Displays. I-click ang TV at piliing gamitin ito bilang extended display (hindi Mirror).</li><li><b>Chromebook:</b> Settings › Device › Displays, at alisin ang tsek sa Mirror built-in display.</li></ul>'
   + see('Desktop picture (wallpaper) lang ang nasa TV, walang windows. Ang laptop ay gaya pa rin ng dati.', False)
   + fix('Isa lang ang screen, o hindi puwede ang Extend? Gagana pa rin: piliin ang Duplicate. Mamaya, tatakpan ng TV window ang screen ng laptop; pindutin ang Esc para makita ulit ang controls.', False)),
 ]),
 ('open', 'Buksan ang Awitan Presenter sa laptop', 'Bro. Ben', [
  ('setup-help', 'Buksan ang link mula kay Kuya Jun',
   '<ol><li>Sa laptop ng church, buksan ang Messenger sa <b>Chrome</b> (o Microsoft Edge) at i-click ang link na ipinadala ni Kuya Jun.</li><li>Bubukas ang Awitan Presenter. Sa unang beses, may help window na nagpapaliwanag ng basics.</li><li>Basahin ito, tapos i-click ang <b>Sige</b>. (Sa itaas ng window na ito, may link din pabalik sa mga walkthrough na ito.)</li></ol>'
   + fix('Bumukas ang link sa loob ng sariling window ng Messenger, o sa ibang browser? Kopyahin ang link, buksan ang Chrome, i-paste sa address bar sa itaas at pindutin ang Enter.', False), 'Ang help window sa unang beses, may Sige'),
  ('setup-team', 'Tingnan kung nahanap ng Presenter ang team ninyo',
   '<p>Tumingin sa kaliwang itaas. Nandoon ang pangalan ng team ng church, halimbawa “Grace Community Church”. Sa tabi nito may berdeng tuldok o ang salitang <b>Updated</b>.</p>'
   + see('Ang pangalan ng team, at “Updated”. Ibig sabihin, konektado na ang laptop sa Awitan.', False)
   + fix('Iba ang nakalagay? I-click ang pangalan at piliin ang team ninyo. Kung may pulang note, tingnan ang internet (Wi-Fi) ng laptop, tapos maghintay ng ilang segundo.', False), 'Ang pangalan ng team at Updated sa kaliwang itaas'),
  ('setup-lineup', 'Hanapin ang lineup ngayong araw',
   '<p>Sa kaliwa, sa ilalim ng <b>Lineup</b>, napili na ang lineup ngayong araw, at nakalista sa ibaba ang songs nito ayon sa ayos.</p><p>Para makita ang ibang lineup, i-click ang pangalan ng lineup at pumili sa listahan.</p>', 'Ang lineup at songs nito, sa kaliwa'),
  (None, 'Optional: i-install na parang program',
   '<p>Para madaling mahanap tuwing Linggo: sa address bar sa itaas ng Chrome o Edge, i-click ang maliit na install icon (screen na may arrow pababa) tapos <b>Install</b>. Mula ngayon, buksan ang <b>Awitan Presenter</b> mula sa Start menu o desktop, kahit walang internet.</p>'),
 ]),
 ('tv', 'Ilabas ang lyrics sa TV', 'Bro. Ben', [
  ('setup-opentv', 'I-click ang Buksan ang TV screen',
   f'<p>Sa itaas, i-click ang {U("📺 Buksan ang TV screen")}. May bagong window na bubukas.</p>'
   + fix('Nagtatanong ang Chrome o Edge kung papayagan ang “window management”? I-click ang Allow. Kusang mapupunta sa TV ang window.', False), 'Buksan ang TV screen, sa itaas'),
  ('setup-tvgo', 'Ilipat ang window sa TV at punuin ang screen',
   '<ol><li>Kung sa laptop bumukas ang bagong window, i-drag ito sa TV: hawakan ng mouse ang bar sa itaas ng window at ilipat lampas sa kanang gilid ng screen ng laptop.</li><li>Sa TV, i-click ang malaking button na <b>I-click dito para mapuno ang screen</b>.</li></ol>'
   + see('Puno ng madilim na background ang TV. Nawawala ang mouse pointer sa TV.', False)
   + fix('Ayaw pumunta sa TV ng window? Hindi pa naka-Extend: gawin ulit ang hakbang 6. Para umalis sa full screen sa TV, pindutin ang Esc.', False), 'Ang TV screen window, bago mapuno ang screen'),
  ('setup-preview', 'I-click ang unang kanta',
   '<p>Balik sa laptop, i-click ang unang kanta sa lineup. Lalabas ang slides nito sa gitna. Ito ang <b>Preview</b>: ikaw lang ang nakakakita. Wala pang lumalabas sa TV.</p>', 'I-click ang kanta: lalabas ang slides sa gitna'),
  (['setup-live', 'setup-tv'], 'I-click ang unang slide para lumabas sa TV',
   '<p>I-click ang unang slide sa gitna. Lalabas ito sa TV.</p><p>Sa kanang itaas ng laptop, may maliit na kopya ng TV na may nakasulat na <b>NASA TV</b>. Iyon mismo ang nakikita ng church, kaya hindi mo na kailangang lumingon para tingnan.</p>'
   + see('Ang unang mga linya ng kanta sa TV, sa malalaking puting letra.', False), 'Nasa TV na ang slide; nakasulat sa maliit na kopya ang NASA TV'),
  ('setup-next', 'Pumunta sa susunod na slide',
   f'<p>I-click ang {U("Susunod ▶")}, o pindutin ang <b>→</b> na arrow key sa keyboard (o ang button ng clicker). Para bumalik, i-click ang {U("◀ Bumalik")} o pindutin ang <b>←</b>.</p><p>Sa huling slide ng kanta, kusang pupunta sa susunod na kanta ang Susunod.</p>', 'Susunod at Bumalik'),
 ]),
 ('test', 'Subukan nang magkasama', 'Kuya Jun at Bro. Ben', [
  ('setup-fix', 'Mag-ayos ng salita sa Awitan at panoorin ang pagbabago sa TV',
   '<p>Habang may slide sa TV, bubuksan ni Kuya Jun ang parehong kanta sa Awitan sa phone niya, ita-tap ang I-edit, papalitan ang isang salita, at ita-tap ang I-save.</p><p>Sa loob ng ilang segundo, lalabas sa TV ang bagong salita, at may note sa laptop na <b>Na-update mula sa Awitan</b>. Walang kailangang gawin si Bro. Ben.</p>'
   + tip('Ganito ito gumagana tuwing Linggo: sa Awitan ginagawa at inaayos ang songs at lineups, at kusang sumusunod ang Presenter. Walang ipapadala o ie-export.'), 'Na-update mula sa Awitan, sa laptop'),
  (None, 'Tapusin ang pagsubok',
   f'<ol><li>I-click ang {U("⏹ Stop")} para walang nasa TV.</li><li>Isara ang TV window (ilipat ang mouse sa TV, pindutin ang Esc, tapos isara ang window).</li><li>Sa susunod na Linggo, buksan lang ulit ang Awitan Presenter. Nandoon na ang team at lineup.</li></ol>'),
 ]),
],
after=checklist(['Nakopya ni Kuya Jun ang Presenter link mula sa Team tab ng Awitan at naipadala', 'Nakakabit ang HDMI cable, nasa tamang input ang TV', 'Naka-Extend (hiwalay na screen ang TV)', 'Nabuksan ang Presenter link sa Chrome o Edge sa laptop ng church', 'Nasa kaliwang itaas ang pangalan ng team at “Updated”', 'Nasa TV ang TV screen window at puno ito', 'May slide na lumabas sa TV, at gumana ang Susunod', 'Nakarating sa TV ang ayos na ginawa sa Awitan']),
faq=[('Kailangan bang buksan ang Presenter link tuwing Linggo?', 'Hindi, isang beses lang sa bawat laptop. Pagkatapos, buksan lang ang Awitan Presenter at nandoon na ang team ninyo.'),
     ('Gumagana ba ito kahit walang internet?', 'Oo. Naiiwan sa laptop ang songs at lineups na nabuksan na. Darating ulit ang changes mula sa Awitan pagbalik ng internet.'),
     ('Puwede bang ibang laptop ang gamitin sa susunod?', 'Oo. Buksan minsan ang parehong Presenter link sa laptop na iyon.'),
     ('Malayo ang TV ng church sa laptop.', 'Gumamit ng mas mahabang HDMI cable (karaniwan ang 10 hanggang 15 metro), o wireless HDMI kit.')],
rel=[('/guides/church-tv-lyrics/', 'Paano ilabas ang lyrics sa TV o projector ng church'), ('/guides/awitan-presenter/', 'Awitan Presenter: paano ito gumagana kasama ang Awitan'), ('/guides/presenter-walkthrough-sunday-service/', 'Walkthrough: ipakita ang songs habang Sunday service')]))

# =====================================================================
# 2. THE SUNDAY SERVICE
# =====================================================================
guide('presenter-walkthrough-sunday-service', '⛪', 'sun-go', dict(
meta=dict(
 title='Awitan Presenter Walkthrough: Show the Songs, Verses and Sermon During the Sunday Service · Step by Step',
 desc='For the media volunteer: set up before people arrive, show each song slide by slide, the chorus, black screen, a Bible verse, the sermon slides, last-minute changes from Awitan, and finish. With a picture of every step.',
 h1='Walkthrough: show the songs, verses and sermon during the Sunday service',
 lead='Your job is simple: keep the TV one step ahead of the singers. This page walks you through a whole Sunday.',
 intro=f'''<p class="story">It is Sunday. Bro. Ben arrives 30 minutes early. The laptop was set up last week (see <a href="/guides/en/presenter-walkthrough-first-setup/">first-time setup</a>), so today he only needs to connect, open the Presenter and follow the service.</p>
{who([('Who this is for','The media or TV volunteer on Sunday'),('Before this','The first-time setup is done on this laptop'),('Arrive','30 minutes before the service'),('Easiest keys','→ next, ← back, C chorus, B black screen')])}'''),
parts=[
 ('before', 'Before people arrive', 'Bro. Ben', [
  (None, 'Connect the TV',
   '<ol><li>Turn on the TV and plug in the HDMI cable and the laptop charger.</li><li>TV remote: <b>Input</b> › the right HDMI.</li><li>Windows: ⊞ Windows + P › <b>Extend</b>.</li></ol>'
   + fix('Forgot how? Follow Part 2 of the <a href="/guides/en/presenter-walkthrough-first-setup/">first-time setup</a>.', True)),
  ('sun-check', 'Open Awitan Presenter and check two things',
   '<p>Open <b>Awitan Presenter</b> (from its icon, or open Chrome and go to ' + PL + '). Check:</p><ol><li>At the top left: your team and <b>Updated</b>.</li><li>Under Lineup: <b>today’s</b> lineup.</li></ol>'
   + fix('The lineup is from last week? Click the lineup name and choose today’s. Not there yet? Ask the worship leader to make it in Awitan; it appears within seconds.', True), 'Updated, and today’s lineup'),
  ('setup-tvgo', 'Open the TV screen',
   f'<p>Click {U("📺 Open TV screen")} at the top. On the TV, click <b>Click here to fill the screen</b>.</p>', 'The TV screen, before it fills the screen'),
  (['sun-logo', 'sun-logo-tv'], 'Show the logo while people arrive',
   f'<p>Click {U("Logo")} (or press <b>L</b>). The TV shows the church name. (You can also show a countdown or announcements; see the <a href="/guides/en/presenter-walkthrough-before-service/">before-the-service walkthrough</a>.)</p>', 'Logo is on'),
 ]),
 ('songs', 'The songs', 'Bro. Ben', [
  ('sun-go', 'When the worship leader starts, show the first song',
   '<p>In the lineup, click the <b>▶</b> on the right of the first song. Its first slide goes on the TV right away (the logo goes away by itself).</p>', '▶ beside the song shows it on the TV'),
  (None, 'Follow the singing',
   '<p>Watch the TV copy on the laptop and listen. When the singers reach the <b>last line</b> on the screen, press <b>→</b> (or click Next). Not too early, not too late: people should always see the line they are singing.</p>'
   + tip('Practice with the recording at home or during rehearsal. After two Sundays, it becomes easy.')),
  (['sun-last', 'sun-nextsong'], 'At the end of a song, Next goes to the next song',
   f'<p>On the last slide of a song, press → again. The Presenter shows the first slide of the next song in the lineup. You can also click {U("Next song")}.</p>', 'Last slide, then Next'),
  ('sun-chorus', 'They sing the chorus again? Press C',
   '<p>Press <b>C</b> on the keyboard to jump to the chorus. Or click any slide on the right (under LIVE) to jump to it. The numbers 1 to 9 also jump to the parts of the song.</p>', 'The chorus slide, under LIVE'),
  (['sun-black', 'sun-black-tv'], 'Prayer or talking? Black screen',
   f'<p>Click {U("⬛ Black")} (or press <b>B</b>). The TV goes completely dark. Press B again to bring the words back.</p>', 'Black'),
  ('sun-hide', 'Or hide only the words',
   f'<p>{U("Hide text")} (or <b>H</b>) keeps the background picture but takes away the words. Press <b>Esc</b> to bring the lyrics back.</p>', 'Hide text'),
 ]),
 ('word', 'Bible verses and the sermon', 'Bro. Ben', [
  ('sun-bible', 'Show a Bible verse',
   f'<ol><li>Click the {U("Bible")} tab on the left.</li><li>Type the verse, for example <b>John 3:16-17</b> (Tagalog book names also work, like Juan or Awit).</li><li>Choose the version (BSB, KJV, MSB, WEB, Ang Biblia 1905 or Ang Salita ng Diyos).</li><li>Click {U("Show verses")}. The slides appear in the middle.</li></ol>', 'Bible tab: type the verse, then Show verses'),
  ('sun-bible-tv', 'Click the verse slide to show it',
   '<p>Click the first verse slide in the middle. The verse goes on the TV, with its reference.</p>'),
  ('sun-sermon', 'The pastor’s sermon slides',
   '<p>If the pastor made slides in Pangaral, they are already in the lineup with a 📖. Go back to the {0} tab, click that row, then click each slide as the pastor reaches each point.</p><p>Pastor not sending them yet? Show the pastor the <a href="/guides/en/pangaral-walkthrough-send-to-lineup/">Pangaral walkthrough for sending slides to the lineup</a>.</p>'.format(U('Lineup')), 'Sermon slides from Pangaral in the lineup'),
 ]),
 ('changes', 'When something changes', 'Bro. Ben', [
  ('sun-change', 'The worship leader changes the order',
   '<p>If the worship leader moves or adds a song in Awitan during the service, the lineup on the laptop changes by itself within seconds. Just keep following the lineup on the screen.</p>', 'The lineup changed by itself'),
  ('sun-songs', 'A song that is not in the lineup',
   f'<p>The worship leader starts a song that is not in the lineup? Click the {U("Songs")} tab, type a few words of the title or the lyrics, and click <b>▶</b> beside it.</p>', 'Songs tab: search, then ▶'),
  (None, 'A wrong word on the TV',
   '<p>Keep going; don’t stop the service. Tell the worship leader after the song, and they fix it in Awitan. The fix reaches the TV by itself.</p>'),
 ]),
 ('end', 'After the service', 'Bro. Ben', [
  ('sun-stop', 'Stop and close',
   f'<ol><li>Click {U("⏹ Stop")}: nothing is on the TV any more.</li><li>Move the mouse to the TV, press Esc, and close the TV window.</li><li>Turn off the TV, unplug and put away the cable.</li></ol>', 'Stop'),
 ]),
],
after=checklist(['TV connected, Extend on', 'Presenter open: team, Updated and today’s lineup checked', 'TV screen open and full', 'Logo or countdown while people arrive', 'Songs: ▶ to start, → to follow, C for the chorus, B for prayer', 'Bible verses from the Bible tab', 'Sermon slides from the lineup', 'Stop and close after the service']),
faq=[('I pressed the wrong key and the TV went dark.', 'Press Esc to go back to the lyrics. If it is still dark, press B once.'),
     ('Can I use a clicker (wireless remote)?', 'Yes. Its buttons work like → and ←, even when the TV window is in front.'),
     ('The internet went out during the service.', 'Keep going. Everything opened before works offline. Changes from Awitan come in when the internet is back.')],
rel=[('/guides/en/presenter-keyboard-shortcuts-clicker/', 'Keyboard shortcuts and clickers'), ('/guides/en/black-hide-text-church-tv/', 'Black, hide text and logo'), ('/guides/en/show-bible-verse-on-tv/', 'Show a Bible verse on the TV'), ('/guides/en/presenter-walkthrough-before-service/', 'Walkthrough: announcements, countdown and notices before the service')]),
dict(
meta=dict(
 title='Awitan Presenter Walkthrough: Ipakita ang Songs, Verses at Sermon Habang Sunday Service · Hakbang-hakbang',
 desc='Para sa media volunteer: mag-setup bago dumating ang mga tao, ipakita ang bawat kanta slide by slide, ang chorus, black screen, Bible verse, sermon slides, biglaang pagbabago mula sa Awitan, at pagtatapos. May picture ang bawat hakbang.',
 h1='Walkthrough: ipakita ang songs, verses at sermon habang Sunday service',
 lead='Simple lang ang trabaho mo: laging isang hakbang na mas maaga ang TV kaysa sa mga kumakanta. Dadalhin ka ng page na ito sa buong Linggo.',
 intro=f'''<p class="story">Linggo na. Dumating si Bro. Ben nang 30 minuto bago ang service. Na-setup na ang laptop noong nakaraang linggo (tingnan ang <a href="/guides/presenter-walkthrough-first-setup/">first-time setup</a>), kaya ngayon, magkakabit lang siya, bubuksan ang Presenter at susundan ang service.</p>
{who([('Para kanino ito','Sa media o TV volunteer tuwing Linggo'),('Bago ito','Tapos na ang first-time setup sa laptop na ito'),('Dumating','30 minuto bago ang service'),('Pinakamadaling keys','→ susunod, ← bumalik, C chorus, B black screen')])}'''),
parts=[
 ('bago', 'Bago dumating ang mga tao', 'Bro. Ben', [
  (None, 'Ikabit ang TV',
   '<ol><li>I-on ang TV at isaksak ang HDMI cable at ang charger ng laptop.</li><li>Remote ng TV: <b>Input</b> › ang tamang HDMI.</li><li>Windows: ⊞ Windows + P › <b>Extend</b>.</li></ol>'
   + fix('Nakalimutan kung paano? Sundan ang Bahagi 2 ng <a href="/guides/presenter-walkthrough-first-setup/">first-time setup</a>.', False)),
  ('sun-check', 'Buksan ang Awitan Presenter at tingnan ang dalawang bagay',
   '<p>Buksan ang <b>Awitan Presenter</b> (mula sa icon nito, o buksan ang Chrome at pumunta sa ' + PL + '). Tingnan:</p><ol><li>Sa kaliwang itaas: ang team ninyo at <b>Updated</b>.</li><li>Sa ilalim ng Lineup: ang lineup <b>ngayong araw</b>.</li></ol>'
   + fix('Lineup noong nakaraang linggo ang nakalagay? I-click ang pangalan ng lineup at piliin ang ngayong araw. Wala pa? Hilingin sa worship leader na gawin ito sa Awitan; lalabas ito sa loob ng ilang segundo.', False), 'Updated, at ang lineup ngayong araw'),
  ('setup-tvgo', 'Buksan ang TV screen',
   f'<p>I-click ang {U("📺 Buksan ang TV screen")} sa itaas. Sa TV, i-click ang <b>I-click dito para mapuno ang screen</b>.</p>', 'Ang TV screen, bago mapuno ang screen'),
  (['sun-logo', 'sun-logo-tv'], 'Ipakita ang logo habang dumarating ang mga tao',
   f'<p>I-click ang {U("Logo")} (o pindutin ang <b>L</b>). Ipapakita ng TV ang pangalan ng church. (Puwede ring countdown o announcements; tingnan ang <a href="/guides/presenter-walkthrough-before-service/">walkthrough bago ang service</a>.)</p>', 'Naka-on ang Logo'),
 ]),
 ('songs', 'Ang songs', 'Bro. Ben', [
  ('sun-go', 'Pagsimula ng worship leader, ipakita ang unang kanta',
   '<p>Sa lineup, i-click ang <b>▶</b> sa kanan ng unang kanta. Lalabas agad sa TV ang unang slide nito (kusang mawawala ang logo).</p>', 'Ipinapakita sa TV ng ▶ sa tabi ng kanta'),
  (None, 'Sundan ang pagkanta',
   '<p>Tingnan ang kopya ng TV sa laptop at makinig. Kapag naabot ng mga kumakanta ang <b>huling linya</b> sa screen, pindutin ang <b>→</b> (o i-click ang Susunod). Hindi masyadong maaga, hindi masyadong late: dapat laging nakikita ng mga tao ang linyang kinakanta nila.</p>'
   + tip('Mag-practice gamit ang recording sa bahay o habang rehearsal. Pagkalipas ng dalawang Linggo, magiging madali na.')),
  (['sun-last', 'sun-nextsong'], 'Sa dulo ng kanta, pupunta sa susunod na kanta ang Susunod',
   f'<p>Sa huling slide ng kanta, pindutin ulit ang →. Ipapakita ng Presenter ang unang slide ng susunod na kanta sa lineup. Puwede ring i-click ang {U("Susunod na kanta")}.</p>', 'Huling slide, tapos Susunod'),
  ('sun-chorus', 'Uulitin ang chorus? Pindutin ang C',
   '<p>Pindutin ang <b>C</b> sa keyboard para tumalon sa chorus. O i-click ang kahit anong slide sa kanan (sa ilalim ng LIVE) para pumunta roon. Tumatalon din sa mga bahagi ng kanta ang numbers 1 hanggang 9.</p>', 'Ang chorus slide, sa ilalim ng LIVE'),
  (['sun-black', 'sun-black-tv'], 'Prayer o may nagsasalita? Black screen',
   f'<p>I-click ang {U("⬛ Black")} (o pindutin ang <b>B</b>). Magiging madilim nang buo ang TV. Pindutin ulit ang B para bumalik ang lyrics.</p>', 'Black'),
  ('sun-hide', 'O itago lang ang mga salita',
   f'<p>Sa {U("Itago ang text")} (o <b>H</b>), naiiwan ang background picture pero nawawala ang lyrics. Pindutin ang <b>Esc</b> para bumalik ang lyrics.</p>', 'Itago ang text'),
 ]),
 ('salita', 'Bible verses at ang sermon', 'Bro. Ben', [
  ('sun-bible', 'Magpakita ng Bible verse',
   f'<ol><li>I-click ang {U("Bible")} tab sa kaliwa.</li><li>I-type ang verse, halimbawa <b>Juan 3:16-17</b> (gumagana rin ang English na pangalan ng libro, gaya ng John o Psalm).</li><li>Piliin ang version (BSB, KJV, MSB, WEB, Ang Biblia 1905 o Ang Salita ng Diyos).</li><li>I-click ang {U("Ipakita ang verses")}. Lalabas ang slides sa gitna.</li></ol>', 'Bible tab: i-type ang verse, tapos Ipakita ang verses'),
  ('sun-bible-tv', 'I-click ang verse slide para ipakita',
   '<p>I-click ang unang verse slide sa gitna. Lalabas sa TV ang verse, kasama ang reference nito.</p>'),
  ('sun-sermon', 'Ang sermon slides ng pastor',
   '<p>Kung gumawa ang pastor ng slides sa Pangaral, nasa lineup na ito na may 📖. Bumalik sa {0} tab, i-click ang row na iyon, tapos i-click ang bawat slide habang naaabot ng pastor ang bawat punto.</p><p>Hindi pa nagpapadala ang pastor? Ipakita sa kanya ang <a href="/guides/pangaral-walkthrough-send-to-lineup/">Pangaral walkthrough para sa pagpapadala ng slides sa lineup</a>.</p>'.format(U('Lineup')), 'Sermon slides mula sa Pangaral sa lineup'),
 ]),
 ('pagbabago', 'Kapag may nagbago', 'Bro. Ben', [
  ('sun-change', 'Binago ng worship leader ang ayos',
   '<p>Kung inilipat o nagdagdag ng kanta ang worship leader sa Awitan habang service, kusang magbabago ang lineup sa laptop sa loob ng ilang segundo. Sundan lang ang lineup sa screen.</p>', 'Kusang nagbago ang lineup'),
  ('sun-songs', 'Kantang wala sa lineup',
   f'<p>May kinanta ang worship leader na wala sa lineup? I-click ang {U("Songs")} tab, i-type ang ilang salita ng title o lyrics, at i-click ang <b>▶</b> sa tabi nito.</p>', 'Songs tab: hanapin, tapos ▶'),
  (None, 'May maling salita sa TV',
   '<p>Ituloy lang; huwag ihinto ang service. Sabihan ang worship leader pagkatapos ng kanta, at aayusin nila ito sa Awitan. Kusang darating sa TV ang ayos.</p>'),
 ]),
 ('tapos', 'Pagkatapos ng service', 'Bro. Ben', [
  ('sun-stop', 'I-stop at isara',
   f'<ol><li>I-click ang {U("⏹ Stop")}: wala nang nasa TV.</li><li>Ilipat ang mouse sa TV, pindutin ang Esc, at isara ang TV window.</li><li>I-off ang TV, tanggalin at itabi ang cable.</li></ol>', 'Stop'),
 ]),
],
after=checklist(['Nakakabit ang TV, naka-Extend', 'Bukas ang Presenter: natingnan ang team, Updated at lineup ngayong araw', 'Bukas at puno ang TV screen', 'Logo o countdown habang dumarating ang mga tao', 'Songs: ▶ para magsimula, → para sumunod, C para sa chorus, B para sa prayer', 'Bible verses mula sa Bible tab', 'Sermon slides mula sa lineup', 'Stop at isara pagkatapos ng service']),
faq=[('Mali ang napindot ko at dumilim ang TV.', 'Pindutin ang Esc para bumalik sa lyrics. Kung madilim pa rin, pindutin minsan ang B.'),
     ('Puwede bang gumamit ng clicker (wireless remote)?', 'Oo. Gumagana ang buttons nito gaya ng → at ←, kahit nasa harap ang TV window.'),
     ('Nawalan ng internet habang service.', 'Ituloy lang. Gumagana offline ang lahat ng nabuksan na. Darating ang changes mula sa Awitan pagbalik ng internet.')],
rel=[('/guides/presenter-keyboard-shortcuts-clicker/', 'Keyboard shortcuts at clickers'), ('/guides/black-hide-text-church-tv/', 'Black, itago ang text at logo'), ('/guides/show-bible-verse-on-tv/', 'Magpakita ng Bible verse sa TV'), ('/guides/presenter-walkthrough-before-service/', 'Walkthrough: announcements, countdown at notices bago ang service')]))

# =====================================================================
# 3. BEFORE THE SERVICE: ANNOUNCEMENTS, COUNTDOWN, NOTICE, PICTURES
# =====================================================================
guide('presenter-walkthrough-before-service', '📢', 'pre-cd-tv', dict(
meta=dict(
 title='Awitan Presenter Walkthrough: Announcements, Countdown, Scrolling Notice and Pictures Before the Service · Step by Step',
 desc='For beginners: make an announcement and put it in the lineup, show a countdown before the service, run a scrolling notice, add a poster picture or PDF, loop them, and set the church name for the logo screen.',
 h1='Walkthrough: announcements, countdown, notices and pictures before the service',
 lead='Make the waiting time useful. Each step is small, and the picture shows exactly where to click.',
 intro=f'''<p class="story">The church has a fellowship lunch after the service. Before the service, Bro. Ben wants the TV to show the announcement, a countdown to the start, and a reminder to silence phones.</p>
{who([('Who this is for','The media volunteer or church secretary'),('Before this','The <a href="/guides/en/presenter-walkthrough-first-setup/">first-time setup</a> is done'),('Where','The More and Media tabs on the left of Awitan Presenter'),('Kept where','Announcements and countdowns put in the lineup are shared with the team; pictures and PDFs stay on this laptop')])}'''),
parts=[
 ('ann', 'An announcement', 'Bro. Ben', [
  ('pre-ann', 'Type the announcement',
   f'<ol><li>Click the {U("More")} tab on the left.</li><li>Under <b>📢 Announcement</b>, type a short <b>Title</b>, for example “Fellowship Lunch”.</li><li>In the big box, type the text. <b>Leave an empty line</b> where you want a new slide.</li><li>Click {U("Save announcement")}.</li></ol>'
   + tip('Short is better: 2 or 3 lines per slide, so people at the back can read it.'), 'More tab › Announcement'),
  ('pre-ann-saved', 'Put it in the lineup',
   '<p>The slides appear in the middle. To put the announcement in the lineup, click the <b>＋</b> beside it under Announcement.</p>', '＋ puts the announcement in a lineup'),
  ('pre-ann-pick', 'Choose the lineup',
   '<p>Click today’s lineup in the list.</p>', 'Choose which lineup'),
  ('pre-ann-lineup', 'It is now in the lineup',
   '<p>Go back to the Lineup tab. The announcement is at the end of the lineup, with 📢. The worship leader sees it in Awitan too, and can move it to the right place.</p>', 'The announcement in the lineup'),
  ('pre-ann-tv', 'Show it on the TV',
   '<p>Click the announcement in the lineup, then click its first slide, like a song. Press → for the next slide.</p>'),
 ]),
 ('cd', 'A countdown', 'Bro. Ben', [
  (['pre-cd', 'pre-cd-tv'], 'Count down to the start of the service',
   f'<ol><li>{U("More")} tab, <b>⏱ Countdown</b>.</li><li>Type the <b>Minutes</b> (for example 10), or a time in <b>Or until</b> (for example 10:00).</li><li>Change the words above it if you like.</li><li>Click {U("▶ Show countdown")}.</li></ol><p>{U("＋ Put in the lineup")} adds it to the lineup instead, so it is ready every Sunday.</p>', 'Countdown: minutes, then Show countdown'),
 ]),
 ('notice', 'A scrolling notice', 'Bro. Ben', [
  (['pre-notice', 'pre-notice-tv'], 'A line of text that moves across the bottom',
   f'<ol><li>{U("More")} tab, <b>📜 Scrolling notice</b>.</li><li>Type the notice, for example “Please silence your phones”.</li><li>Click {U("Show")}. Click it again (it now says {U("Stop")}) to take it off.</li></ol><p>It stays at the bottom even while songs are on the TV, so use it only before the service.</p>', 'Scrolling notice'),
 ]),
 ('media', 'Pictures and PDF slides', 'Bro. Ben', [
  ('pre-media', 'Add a poster, photos or a PDF',
   f'<p>Click the {U("Media")} tab, then {U("＋ Add PDF, photos or videos")}. Choose the file from the laptop. A PowerPoint must first be saved as PDF.</p>', 'Media tab › Add'),
  ('pre-media-list', 'Show it',
   '<p>The picture appears in the list. Click it, then click its slide to show it on the TV. Pictures and PDFs stay on this laptop and work without internet.</p>', 'The picture in the Media list'),
 ]),
 ('loop', 'Let them change by themselves', 'Bro. Ben', [
  ('pre-loop', 'Loop the announcements',
   '<p>Show the first announcement or picture on the TV, then click <b>⟳</b> above the LIVE slides. The slides change by themselves every few seconds and start over. Click ▾ beside it to change the seconds or set a stop time. Pressing → or clicking a slide stops the loop.</p>', '⟳ Loop'),
 ]),
 ('look', 'The look of the TV', 'Bro. Ben', [
  ('pre-look', 'Background and church name',
   f'<p>Click {U("🎨")} (Look) at the top. Choose a background color or picture, and type the <b>Church name</b> shown on the logo screen. Click {U("Done")}. You only need to do this once.</p>', 'Look: background and church name'),
 ]),
],
after=checklist(['Announcement typed, saved and put in the lineup', 'Countdown to the start', 'Scrolling notice shown and stopped before the songs', 'Poster or PDF in the Media tab', 'Loop for the waiting time', 'Church name set for the logo screen']),
faq=[('Do the announcements show on members’ phones?', 'Announcements in the lineup show on the lineup link too. Pictures and PDFs show only on the TV.'),
     ('Can I prepare these at home?', 'Announcements and countdowns put in the lineup: yes, from any laptop on the team. Pictures and PDFs: add them on the church laptop.')],
rel=[('/guides/en/add-announcements-church-tv/', 'Add announcements to the church TV'), ('/guides/en/countdown-timer-church-tv/', 'Countdown timer on the church TV'), ('/guides/en/loop-announcements-before-service/', 'Loop announcements before the service'), ('/guides/en/show-videos-pdf-on-church-tv/', 'Show videos and PDFs on the church TV')]),
dict(
meta=dict(
 title='Awitan Presenter Walkthrough: Announcements, Countdown, Tumatakbong Notice at Pictures Bago ang Service · Hakbang-hakbang',
 desc='Para sa nagsisimula: gumawa ng announcement at ilagay sa lineup, magpakita ng countdown bago ang service, magpatakbo ng notice, magdagdag ng poster picture o PDF, i-loop ang mga ito, at ilagay ang pangalan ng church sa logo screen.',
 h1='Walkthrough: announcements, countdown, notices at pictures bago ang service',
 lead='Gawing kapaki-pakinabang ang oras ng paghihintay. Maliit ang bawat hakbang, at ipinapakita ng picture kung saan mismo iki-click.',
 intro=f'''<p class="story">May fellowship lunch ang church pagkatapos ng service. Bago ang service, gusto ni Bro. Ben na ipakita sa TV ang announcement, countdown hanggang sa simula, at paalala na i-silent ang phones.</p>
{who([('Para kanino ito','Sa media volunteer o church secretary'),('Bago ito','Tapos na ang <a href="/guides/presenter-walkthrough-first-setup/">first-time setup</a>'),('Saan','Sa Iba pa at Media tabs sa kaliwa ng Awitan Presenter'),('Saan naiipon','Naibabahagi sa team ang announcements at countdowns na nasa lineup; nasa laptop na ito lang ang pictures at PDFs')])}'''),
parts=[
 ('ann', 'Isang announcement', 'Bro. Ben', [
  ('pre-ann', 'I-type ang announcement',
   f'<ol><li>I-click ang {U("Iba pa")} tab sa kaliwa.</li><li>Sa <b>📢 Announcement</b>, i-type ang maikling <b>Title</b>, halimbawa “Fellowship Lunch”.</li><li>Sa malaking box, i-type ang text. <b>Mag-iwan ng blangkong linya</b> kung saan mo gusto ng bagong slide.</li><li>I-click ang {U("I-save ang announcement")}.</li></ol>'
   + tip('Mas maganda ang maikli: 2 o 3 linya bawat slide, para mabasa ng nasa likod.'), 'Iba pa tab › Announcement'),
  ('pre-ann-saved', 'Ilagay sa lineup',
   '<p>Lalabas ang slides sa gitna. Para ilagay ang announcement sa lineup, i-click ang <b>＋</b> sa tabi nito sa ilalim ng Announcement.</p>', 'Inilalagay ng ＋ ang announcement sa lineup'),
  ('pre-ann-pick', 'Piliin ang lineup',
   '<p>I-click ang lineup ngayong araw sa listahan.</p>', 'Piliin kung aling lineup'),
  ('pre-ann-lineup', 'Nasa lineup na ito',
   '<p>Bumalik sa Lineup tab. Nasa dulo ng lineup ang announcement, may 📢. Nakikita rin ito ng worship leader sa Awitan, at kaya niya itong ilipat sa tamang lugar.</p>', 'Ang announcement sa lineup'),
  ('pre-ann-tv', 'Ipakita sa TV',
   '<p>I-click ang announcement sa lineup, tapos i-click ang unang slide nito, gaya ng kanta. Pindutin ang → para sa susunod na slide.</p>'),
 ]),
 ('cd', 'Isang countdown', 'Bro. Ben', [
  (['pre-cd', 'pre-cd-tv'], 'Countdown hanggang magsimula ang service',
   f'<ol><li>{U("Iba pa")} tab, <b>⏱ Countdown</b>.</li><li>I-type ang <b>Minutes</b> (halimbawa 10), o oras sa <b>Or until</b> (halimbawa 10:00).</li><li>Palitan ang salita sa itaas kung gusto mo.</li><li>I-click ang {U("▶ Ipakita ang countdown")}.</li></ol><p>Ang {U("＋ Ilagay sa lineup")} ay idinadagdag ito sa lineup, para handa ito tuwing Linggo.</p>', 'Countdown: minutes, tapos Ipakita ang countdown'),
 ]),
 ('notice', 'Tumatakbong notice', 'Bro. Ben', [
  (['pre-notice', 'pre-notice-tv'], 'Isang linya ng text na tumatakbo sa ibaba',
   f'<ol><li>{U("Iba pa")} tab, <b>📜 Tumatakbong notice</b>.</li><li>I-type ang notice, halimbawa “Paki-silent ang phones”.</li><li>I-click ang {U("Ipakita")}. I-click ulit (nakasulat na ang {U("Itigil")}) para alisin.</li></ol><p>Naiiwan ito sa ibaba kahit may kanta sa TV, kaya gamitin lang ito bago ang service.</p>', 'Tumatakbong notice'),
 ]),
 ('media', 'Pictures at PDF slides', 'Bro. Ben', [
  ('pre-media', 'Magdagdag ng poster, photos o PDF',
   f'<p>I-click ang {U("Media")} tab, tapos {U("＋ Magdagdag ng PDF, photos o videos")}. Piliin ang file mula sa laptop. Ang PowerPoint ay kailangang i-save muna bilang PDF.</p>', 'Media tab › Magdagdag'),
  ('pre-media-list', 'Ipakita ito',
   '<p>Lalabas ang picture sa listahan. I-click ito, tapos i-click ang slide nito para ipakita sa TV. Nasa laptop na ito ang pictures at PDFs at gumagana kahit walang internet.</p>', 'Ang picture sa Media list'),
 ]),
 ('loop', 'Hayaang kusang magpalit', 'Bro. Ben', [
  ('pre-loop', 'I-loop ang announcements',
   '<p>Ipakita sa TV ang unang announcement o picture, tapos i-click ang <b>⟳</b> sa itaas ng LIVE slides. Kusang magpapalit ang slides bawat ilang segundo at uulit. I-click ang ▾ sa tabi nito para palitan ang segundo o maglagay ng oras ng paghinto. Humihinto ang loop kapag pinindot ang → o nag-click ng slide.</p>', '⟳ Loop'),
 ]),
 ('itsura', 'Ang itsura ng TV', 'Bro. Ben', [
  ('pre-look', 'Background at pangalan ng church',
   f'<p>I-click ang {U("🎨")} (Itsura) sa itaas. Pumili ng kulay o picture ng background, at i-type ang <b>Pangalan ng church</b> na lalabas sa logo screen. I-click ang {U("Tapos")}. Isang beses mo lang ito gagawin.</p>', 'Itsura: background at pangalan ng church'),
 ]),
],
after=checklist(['Na-type, na-save at nailagay sa lineup ang announcement', 'Countdown hanggang sa simula', 'Naipakita at naitigil ang notice bago ang songs', 'Poster o PDF sa Media tab', 'Loop habang naghihintay', 'Nakalagay ang pangalan ng church para sa logo screen']),
faq=[('Lumalabas ba sa phones ng members ang announcements?', 'Lumalabas din sa lineup link ang announcements na nasa lineup. Sa TV lang ang pictures at PDFs.'),
     ('Puwede ko bang ihanda ito sa bahay?', 'Ang announcements at countdowns na nasa lineup: oo, mula sa kahit anong laptop ng team. Ang pictures at PDFs: idagdag sa laptop ng church.')],
rel=[('/guides/add-announcements-church-tv/', 'Magdagdag ng announcements sa TV ng church'), ('/guides/countdown-timer-church-tv/', 'Countdown timer sa TV ng church'), ('/guides/loop-announcements-before-service/', 'I-loop ang announcements bago ang service'), ('/guides/show-videos-pdf-on-church-tv/', 'Magpakita ng videos at PDFs sa TV ng church')]))

# =====================================================================
# 4. STAGE SCREEN
# =====================================================================
guide('presenter-walkthrough-stage-screen', '🎤', 'st-screen', dict(
meta=dict(
 title='Awitan Presenter Walkthrough: A Stage Screen With Chords for Singers and Musicians · Step by Step',
 desc='Put a second monitor in front of the worship team: chords over the lyrics in the song key, the next part, the clock, and messages from the media table like “Repeat the last verse”.',
 h1='Walkthrough: a stage screen with chords for the singers and musicians',
 lead='The worship team sees the chords and what comes next, without looking at their phones.',
 intro=f'''<p class="story">Ate Joy plays keys and the singers keep looking back at the TV. The church has an old monitor, so they put it on the floor facing the stage. Now the team sees the chords, the next part, and short messages from Bro. Ben.</p>
{who([('Who this is for','The media volunteer, with the music director'),('What you need','An extra monitor or TV facing the stage, connected to the same church laptop (the laptop needs a second video output or an adapter)'),('Before this','The <a href="/guides/en/presenter-walkthrough-first-setup/">first-time setup</a>'),('No extra monitor?','Musicians can follow on their phones; see the <a href="/guides/en/awitan-walkthrough-musician/">musician walkthrough</a>')])}'''),
parts=[
 ('open', 'Open the stage screen', 'Bro. Ben', [
  (None, 'Connect the stage monitor',
   '<p>Plug the stage monitor into the church laptop (a second HDMI, or a USB-C adapter). Windows: ⊞ Windows + P › <b>Extend</b>. Now the laptop has the TV and the stage monitor as extra screens.</p>'),
  ('st-btn', 'Click the 🎤 Stage screen button',
   '<p>At the top of Awitan Presenter, click <b>🎤</b>. A new window opens. Drag it to the stage monitor and click it once to fill the screen.</p>', 'The 🎤 Stage screen button'),
  ('st-screen', 'What the team sees',
   '<p>When a song is on the TV, the stage screen shows the song title and key, the chords over the words (in the lineup’s key), the next part at the bottom, and the clock. It follows the TV by itself.</p>'),
 ]),
 ('msg', 'Talk to the team during worship', 'Bro. Ben or the music director', [
  ('st-msg', 'Type a short message',
   f'<p>At the bottom right of the laptop, under <b>Message to singers</b>, type a short message, for example “Repeat the last verse”, and click {U("Send")} (or press Enter). {U("Clear")} takes it off.</p>', 'Message to singers'),
  ('st-msg-screen', 'The message shows on the stage only',
   '<p>The message appears at the top of the stage screen. The church TV does not show it.</p>'),
 ]),
],
after=checklist(['Stage monitor connected and extended', 'Stage screen opened and filling the monitor', 'Chords in the right key', 'A message sent and cleared']),
faq=[('Can the stage screen show only the words, bigger?', 'The stage screen always shows chords. Singers who want only words can follow the lineup link on a phone.')],
rel=[('/guides/en/stage-screen-for-musicians/', 'Stage screen for musicians'), ('/guides/en/awitan-walkthrough-musician/', 'Walkthrough for singers and musicians in Awitan')]),
dict(
meta=dict(
 title='Awitan Presenter Walkthrough: Stage Screen na May Chords para sa Singers at Musicians · Hakbang-hakbang',
 desc='Maglagay ng pangalawang monitor sa harap ng worship team: chords sa ibabaw ng lyrics sa key ng kanta, ang susunod na bahagi, ang oras, at messages mula sa media table gaya ng “Ulitin ang huling verse”.',
 h1='Walkthrough: stage screen na may chords para sa singers at musicians',
 lead='Nakikita ng worship team ang chords at ang susunod, nang hindi tumitingin sa phones nila.',
 intro=f'''<p class="story">Keyboardist si Ate Joy at palaging lumilingon sa TV ang singers. May lumang monitor ang church, kaya inilagay nila ito sa sahig, nakaharap sa stage. Ngayon, nakikita ng team ang chords, ang susunod na bahagi, at maiikling message mula kay Bro. Ben.</p>
{who([('Para kanino ito','Sa media volunteer, kasama ang music director'),('Ano ang kailangan','Dagdag na monitor o TV na nakaharap sa stage, nakakabit sa parehong laptop ng church (kailangan ng laptop ng pangalawang video output o adapter)'),('Bago ito','Ang <a href="/guides/presenter-walkthrough-first-setup/">first-time setup</a>'),('Walang dagdag na monitor?','Puwedeng sumunod ang musicians sa phones nila; tingnan ang <a href="/guides/awitan-walkthrough-musician/">walkthrough para sa musicians</a>')])}'''),
parts=[
 ('open', 'Buksan ang stage screen', 'Bro. Ben', [
  (None, 'Ikabit ang stage monitor',
   '<p>Isaksak ang stage monitor sa laptop ng church (pangalawang HDMI, o USB-C adapter). Windows: ⊞ Windows + P › <b>Extend</b>. Ngayon, may TV at stage monitor ang laptop bilang dagdag na screens.</p>'),
  ('st-btn', 'I-click ang 🎤 Stage screen button',
   '<p>Sa itaas ng Awitan Presenter, i-click ang <b>🎤</b>. May bagong window na bubukas. I-drag ito sa stage monitor at i-click minsan para mapuno ang screen.</p>', 'Ang 🎤 Stage screen button'),
  ('st-screen', 'Ang nakikita ng team',
   '<p>Kapag may kanta sa TV, ipinapakita ng stage screen ang title at key ng kanta, ang chords sa ibabaw ng lyrics (sa key ng lineup), ang susunod na bahagi sa ibaba, at ang oras. Kusa itong sumusunod sa TV.</p>'),
 ]),
 ('msg', 'Kausapin ang team habang worship', 'Bro. Ben o ang music director', [
  ('st-msg', 'Mag-type ng maikling message',
   f'<p>Sa kanang ibaba ng laptop, sa <b>Message sa singers</b>, mag-type ng maikling message, halimbawa “Ulitin ang huling verse”, at i-click ang {U("Ipadala")} (o pindutin ang Enter). Inaalis ito ng {U("Alisin")}.</p>', 'Message sa singers'),
  ('st-msg-screen', 'Sa stage lang lumalabas ang message',
   '<p>Lumalabas ang message sa itaas ng stage screen. Hindi ito ipinapakita ng TV ng church.</p>'),
 ]),
],
after=checklist(['Nakakabit at naka-extend ang stage monitor', 'Bukas at puno ang stage screen sa monitor', 'Nasa tamang key ang chords', 'Nakapagpadala at nakapag-alis ng message']),
faq=[('Puwede bang words lang, mas malaki, sa stage screen?', 'Laging may chords ang stage screen. Ang singers na words lang ang gusto ay puwedeng sumunod sa lineup link sa phone.')],
rel=[('/guides/stage-screen-for-musicians/', 'Stage screen para sa musicians'), ('/guides/awitan-walkthrough-musician/', 'Walkthrough para sa singers at musicians sa Awitan')]))

# =====================================================================
# 5. PHONES FOLLOW THE TV
# =====================================================================
guide('presenter-walkthrough-phones-follow', '📱', 'ph-qr-tv', dict(
meta=dict(
 title='Awitan Presenter Walkthrough: Lyrics on Members’ Phones That Follow the TV · Step by Step',
 desc='For churches where the back rows, older members or the band cannot read the TV: open the 📱 button, show the QR code on the TV, and the lyrics on every phone follow the slide on the TV.',
 h1='Walkthrough: lyrics on members’ phones that follow the TV',
 lead='For the back rows, for older eyes, and for the band. Members scan once; their phones follow the TV.',
 intro=f'''<p class="story">The church is long and the TV is small. Lola Nena in the back row cannot read it. Bro. Ben shows a QR code on the TV before the service; members scan it, and the lyrics on their phones move along with the TV.</p>
{who([('Who this is for','The media volunteer'),('What you need','A team library from Awitan (the Presenter link), internet on the laptop'),('Members need','Only a phone with a camera and a browser. No app, no sign-up.'),('Data','About 0.8 MB the first time, then very little')])}'''),
parts=[
 ('qr', 'Show the QR code', 'Bro. Ben', [
  ('ph-btn', 'Click the 📱 button',
   '<p>Make sure today’s lineup is chosen. At the top, click <b>📱</b>.</p>', 'The 📱 button at the top'),
  ('ph-dlg', 'The lineup link is ready',
   f'<p>A window shows the lineup’s link and a QR code. Leave <b>{"Phones follow the TV"}</b> ticked. You can {U("Copy link")} to send it in the church group chat, and click {U("📺 Show QR code on TV")}.</p>', 'Copy link, Phones follow the TV, Show QR code on TV'),
  ('ph-qr-tv', 'Members scan the QR code on the TV',
   '<p>The TV shows the QR code with “Lyrics on your phone”. Members open the phone camera and point it at the code, then tap the link that appears.</p>'),
 ]),
 ('follow', 'During worship', 'Bro. Ben', [
  ('ph-phone', 'Phones follow by themselves',
   '<p>Click Done and show the songs as usual. On members’ phones, the part on the TV is highlighted and scrolls into view. Members can make the letters bigger with A+.</p>', 'A member’s phone following the TV'),
  (None, 'To stop',
   '<p>Click 📱 again and untick <b>Phones follow the TV</b>. The phones stay on the lyrics but stop moving.</p>'),
 ]),
],
after=checklist(['📱 opened, link ready', 'QR code shown on the TV before the service', 'Link also sent in the church group chat', 'Phones follow the TV ticked']),
faq=[('Do Bible verses and announcements follow too?', 'Songs and sermon slides in the lineup follow. Bible verses, pictures and PDFs show on the TV only.'),
     ('Is it the same link as Awitan’s Send to group?', 'Yes, the same lineup link.')],
rel=[('/guides/en/phones-follow-tv-qr-code/', 'Phones follow the TV with a QR code'), ('/guides/en/worship-without-tv/', 'Worship with no TV, only phones'), ('/guides/en/mobile-data/', 'How much mobile data the apps use')]),
dict(
meta=dict(
 title='Awitan Presenter Walkthrough: Lyrics sa Phones ng Members na Sumusunod sa TV · Hakbang-hakbang',
 desc='Para sa churches na hindi mabasa ng nasa likod, ng nakatatanda o ng band ang TV: buksan ang 📱 button, ipakita ang QR code sa TV, at susunod sa slide sa TV ang lyrics sa bawat phone.',
 h1='Walkthrough: lyrics sa phones ng members na sumusunod sa TV',
 lead='Para sa nasa likod, sa malalabo na ang mata, at sa band. Isang scan lang; susunod na sa TV ang phones nila.',
 intro=f'''<p class="story">Mahaba ang church at maliit ang TV. Hindi ito mabasa ni Lola Nena sa likod. Nagpapakita si Bro. Ben ng QR code sa TV bago ang service; ini-scan ito ng members, at sumasabay sa TV ang lyrics sa phones nila.</p>
{who([('Para kanino ito','Sa media volunteer'),('Ano ang kailangan','Team library mula sa Awitan (ang Presenter link), internet sa laptop'),('Kailangan ng members','Phone na may camera at browser lang. Walang app, walang sign-up.'),('Data','Mga 0.8 MB sa unang beses, tapos kakaunti na lang')])}'''),
parts=[
 ('qr', 'Ipakita ang QR code', 'Bro. Ben', [
  ('ph-btn', 'I-click ang 📱 button',
   '<p>Siguraduhing napili ang lineup ngayong araw. Sa itaas, i-click ang <b>📱</b>.</p>', 'Ang 📱 button sa itaas'),
  ('ph-dlg', 'Handa na ang lineup link',
   f'<p>May window na nagpapakita ng link ng lineup at QR code. Hayaang naka-tsek ang <b>Sumunod ang phones sa TV</b>. Puwede mong {U("I-copy ang link")} para ipadala sa group chat ng church, at i-click ang {U("📺 Ipakita ang QR code sa TV")}.</p>', 'I-copy ang link, Sumunod ang phones sa TV, Ipakita ang QR code sa TV'),
  ('ph-qr-tv', 'Ini-scan ng members ang QR code sa TV',
   '<p>Ipinapakita ng TV ang QR code. Bubuksan ng members ang camera ng phone at itututok sa code, tapos ita-tap ang link na lalabas.</p>'),
 ]),
 ('sunod', 'Habang worship', 'Bro. Ben', [
  ('ph-phone', 'Kusang sumusunod ang phones',
   '<p>I-click ang Tapos at ipakita ang songs gaya ng dati. Sa phones ng members, naka-highlight at kusang lumalabas sa screen ang bahaging nasa TV. Kayang palakihin ng members ang letra gamit ang A+.</p>', 'Phone ng member na sumusunod sa TV'),
  (None, 'Para ihinto',
   '<p>I-click ulit ang 📱 at alisin ang tsek sa <b>Sumunod ang phones sa TV</b>. Nasa lyrics pa rin ang phones pero hindi na gagalaw.</p>'),
 ]),
],
after=checklist(['Nabuksan ang 📱, handa ang link', 'Naipakita ang QR code sa TV bago ang service', 'Naipadala rin ang link sa group chat ng church', 'Naka-tsek ang Sumunod ang phones sa TV']),
faq=[('Sumusunod din ba ang Bible verses at announcements?', 'Sumusunod ang songs at sermon slides na nasa lineup. Sa TV lang ang Bible verses, pictures at PDFs.'),
     ('Pareho ba ito sa Ipadala sa grupo ng Awitan?', 'Oo, parehong lineup link.')],
rel=[('/guides/phones-follow-tv-qr-code/', 'Sumusunod ang phones sa TV gamit ang QR code'), ('/guides/worship-without-tv/', 'Worship na walang TV, phones lang'), ('/guides/mobile-data/', 'Gaano kalaking mobile data ang nagagamit')]))

# ============================== HUB ==============================
for lang in ('en', 'fil'):
    EN = lang == 'en'; pre = '/guides/en/' if EN else '/guides/'
    def h1x(meta):
        t = meta['h1'].split(': ', 1)[-1]; return t[0].upper() + t[1:]
    cards = ''.join(f'<a href="{pre}{s}/"><h3>{ic} {h1x(e if EN else t)}</h3><p>{(e if EN else t)["lead"]}</p><span>{n} {"steps" if EN else "hakbang"} ›</span></a>' for s, ic, e, t, n in ALL)
    body = CSS + (('<p>Awitan Presenter shows your Awitan songs and lineups on the church TV. These walkthroughs go one small step at a time, with a picture of every screen and what you should see, so anyone can learn it. Every step was checked in the apps (version ' + VERSION + ').</p>') if EN else
                  ('<p>Ipinapakita ng Awitan Presenter ang songs at lineups ninyo sa Awitan sa TV ng church. Isa-isang maliit na hakbang ang mga walkthrough na ito, may picture ng bawat screen at kung ano ang dapat makita, para matutunan ito ng kahit sino. Sinubukan sa apps ang bawat hakbang (version ' + VERSION + ').</p>'))
    body += '<div class="scn">' + cards + '</div>'
    body += ('<h2 id="order">Which one first?</h2><p>Start with <b>first-time setup</b>: it begins in Awitan, with the Presenter link from the Team tab. Then the <b>Sunday service</b>. The other three add more when you are ready. New to Awitan itself? Start with the <a href="/guides/en/awitan-walkthroughs/">Awitan walkthroughs</a>. For the pastor’s sermon slides, see the <a href="/guides/en/pangaral-walkthroughs/">Pangaral walkthroughs</a>.</p>' if EN else
             '<h2 id="order">Alin ang uunahin?</h2><p>Magsimula sa <b>first-time setup</b>: nagsisimula ito sa Awitan, sa Presenter link mula sa Team tab. Tapos ang <b>Sunday service</b>. Dagdag na lang ang tatlo pa kapag handa ka na. Bago pa lang sa Awitan mismo? Magsimula sa <a href="/guides/awitan-walkthroughs/">Awitan walkthroughs</a>. Para sa sermon slides ng pastor, tingnan ang <a href="/guides/pangaral-walkthroughs/">Pangaral walkthroughs</a>.</p>')
    page('awitan-presenter-walkthroughs',
         'Awitan Presenter Walkthroughs: Step by Step for the Church TV, From Awitan to Sunday' if EN else 'Awitan Presenter Walkthroughs: Hakbang-hakbang para sa TV ng Church, Mula Awitan Hanggang Linggo',
         'Five beginner walkthroughs for Awitan Presenter with a picture of every step: connect Awitan to the church TV, run the Sunday service, announcements and countdown, stage screen, and phones that follow the TV.' if EN else
         'Limang walkthrough para sa nagsisimula sa Awitan Presenter, may picture ng bawat hakbang: ikonekta ang Awitan sa TV ng church, patakbuhin ang Sunday service, announcements at countdown, stage screen, at phones na sumusunod sa TV.',
         'Awitan Presenter walkthroughs',
         'For the church TV, one small step at a time, starting in Awitan.' if EN else 'Para sa TV ng church, isa-isang maliit na hakbang, nagsisimula sa Awitan.',
         ('Guides · Awitan Presenter · Version ' if EN else 'Gabay · Awitan Presenter · Version ') + VERSION,
         [('order', 'Which one first?' if EN else 'Alin ang uunahin?')], body, [], lang=lang, ser=cta(EN), og=B + IMG + f'pw-setup-tv-{"en" if EN else "tl"}.webp')
print('presenter walkthroughs ok:', [(s, n) for s, _, _, _, n in ALL])
