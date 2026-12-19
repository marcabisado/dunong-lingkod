"""Screenshots for the Awitan Presenter walkthroughs (tools/presenter_walkthrough_guides.py).
Run node tools/tests/server.mjs first, then: python3 tools/howto_shots/presenter_walkthrough_shots.py [en|tl]
One Awitan team is made; the coordinator uses Awitan on a phone, the media volunteer uses the Presenter on a
1366×768 laptop with the TV and stage windows at 1280×720. Every step is checked (PASS/FAIL) and saved as
guides/img/howto/pw-<step>-<en|tl>.webp."""
import sys, os, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from demo import *
import demo; demo.DSF = 2
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = ROOT + '/guides/img/howto/'; RAW = '/tmp/pw-raw/'; os.makedirs(RAW, exist_ok=True)
TMP = tempfile.mkdtemp(); RES = {}
LANGS = [a for a in sys.argv[1:] if a in ('en', 'tl')] or ['en', 'tl']
def ok(name, cond, info=''):
    RES[name] = bool(cond); print(('PASS ' if cond else 'FAIL ') + name + ('' if cond else '  ' + str(info)[:300]), flush=True)
HL = "outline:4px solid #e0442f!important;outline-offset:3px!important;box-shadow:0 0 0 9px rgba(224,68,47,.25)!important;border-radius:8px"
def mark(p, sel, nth=0):
    return p.evaluate("""([s,n,st])=>{const e=[...document.querySelectorAll(s)].filter(x=>x.offsetParent||x.getClientRects().length)[n];if(!e)return false;
      e.dataset.css0=e.style.cssText;e.setAttribute('data-hl','1');e.style.cssText+=';'+st;return true}""", [sel, nth, HL])
def unmark(p): p.evaluate("document.querySelectorAll('[data-hl]').forEach(e=>{e.removeAttribute('data-hl');e.style.cssText=e.dataset.css0||''})")
def shot(p, name, lang, hl=None, nth=0, width=1100, scroll=True, crop=None):
    """Saves pw-<name>-<lang>.webp. On the laptop (wide pages) with a red circle, that is a close-up around the circled
    controls, and the whole screen is saved too as pw-<name>-full-<lang>.webp (to show where they are)."""
    sels = hl if isinstance(hl, list) else ([hl] if hl else [])
    if sels and scroll:
        p.evaluate("""([s,n])=>{const e=[...document.querySelectorAll(s)].filter(x=>x.offsetParent||x.getClientRects().length)[n];if(e)e.scrollIntoView({block:'nearest'})}""", [sels[0], nth]); p.wait_for_timeout(250)
    p.evaluate(r"""()=>{document.querySelectorAll('input').forEach(i=>{if(i.value.includes('localhost:8800'))i.value=i.value.replace(/https?:\/\/localhost:8800/g,'https://agapay.dunong.org')});
      const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode())if(n.nodeValue.includes('localhost:8800'))n.nodeValue=n.nodeValue.replace(/https?:\/\/localhost:8800/g,'https://agapay.dunong.org').replace(/localhost:8800/g,'agapay.dunong.org')}""")
    found = all(mark(p, s, nth if i == 0 else 0) for i, s in enumerate(sels)); p.wait_for_timeout(150)
    vw = p.viewport_size['width']
    if crop is None: crop = bool(sels) and vw >= 1300
    box = p.evaluate("""()=>{const r=[...document.querySelectorAll('[data-hl]')].map(e=>e.getBoundingClientRect()).filter(r=>r.width&&r.height);if(!r.length)return null;
      return [Math.min(...r.map(x=>x.left)),Math.min(...r.map(x=>x.top)),Math.max(...r.map(x=>x.right)),Math.max(...r.map(x=>x.bottom))]}""") if crop else None
    raw = RAW + f'pw-{name}-{lang}.png'; p.screenshot(path=raw); unmark(p)
    im = Image.open(raw).convert('RGB'); sc = im.width / vw
    def save(img, path, w):
        if img.width > w: img = img.resize((w, round(img.height * w / img.width)), Image.LANCZOS)
        img.save(path, 'WEBP', quality=82, method=6)
    if box:
        vh = p.viewport_size['height']; x0, y0, x1, y1 = box
        cw = max(x1 - x0 + 220, 640); ch = max(y1 - y0 + 160, cw * 0.56)
        cw = max(cw, ch / 0.75)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        L = min(max(0, cx - cw / 2), max(0, vw - cw)); T = min(max(0, cy - ch / 2), max(0, vh - ch))
        R = min(vw, L + cw); Bt = min(vh, T + ch)
        save(im.crop((round(L * sc), round(T * sc), round(R * sc), round(Bt * sc))), OUT + f'pw-{name}-{lang}.webp', 1000)
        full = im.copy(); d = ImageDraw.Draw(full); d.rectangle((round(L * sc), round(T * sc), round(R * sc), round(Bt * sc)), outline='#e0442f', width=round(6 * sc))
        save(full, OUT + f'pw-{name}-full-{lang}.webp', 520)
    else:
        save(im, OUT + f'pw-{name}-{lang}.webp', width)
    if sels and not found: ok(f'[{lang}] {name}: highlight found', False, sels)
def tx(lang, en, tl): return en if lang == 'en' else tl
def tvtext(tv): return tv.evaluate("(()=>{const l=[...document.querySelectorAll('.aw-layer')].pop();return l?l.innerText:''})()")

POSTER = TMP + '/poster.png'
im = Image.new('RGB', (1280, 720), '#1d3b5c'); d = ImageDraw.Draw(im)
try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 84); f2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 44)
except Exception: F = f2 = ImageFont.load_default()
d.text((640, 300), 'Fellowship Lunch', font=F, fill='#ffe9a8', anchor='mm'); d.text((640, 420), 'After the service · Everyone is welcome', font=f2, fill='white', anchor='mm'); im.save(POSTER)

def phone_awitan(br, lang, link):
    c = ctx(br, lang); c.add_init_script("try{if(!localStorage.getItem('songs-prefs'))localStorage.setItem('songs-prefs',JSON.stringify({setupDone:1,mode:'simple',myName:'Kuya Jun',nameAsked:1}))}catch(e){}")
    c.add_init_script("addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='#toast{display:none!important}';document.head.appendChild(s)})")
    p = c.new_page(); p.goto(link); p.wait_for_timeout(4000); return c, p

def walk(br, lang):
    t, songs = make_team('Grace Community Church')
    A_c, A = phone_awitan(br, lang, B + f"/songs/#join={t['id']}.{t['key']}")
    errs = []
    # ===================== 1. SETUP: from Awitan to the church TV =====================
    A.evaluate("location.hash='#/team'"); A.wait_for_timeout(2500)
    A.evaluate("document.querySelector('#presLink').scrollIntoView({block:'center'})"); A.wait_for_timeout(300)
    plink = A.get_attribute('#presLink [data-act=copyurl]', 'data-u')
    ok(f'[{lang}] setup: Awitan Team tab shows the Presenter link', plink and '/presenter/#join=' in plink, plink)
    shot(A, 'setup-awlink', lang, '#presLink [data-act=copyurl]', width=560, scroll=False)
    A.evaluate("location.hash='#/set/set1'"); A.wait_for_timeout(1500)
    shot(A, 'setup-awtv', lang, 'main [data-act=tv]', width=560)
    ok(f'[{lang}] setup: lineup has the 📺 TV button', A.locator('main [data-act=tv]').count() == 1)
    m = ctx(br, lang, mobile=False); M = m.new_page(); M.on('pageerror', lambda e: errs.append(str(e)))
    M.goto(plink.replace('https://agapay.dunong.org', B)); M.wait_for_timeout(3500)
    ok(f'[{lang}] setup: first time, the help window opens', M.locator('#hOk').count() == 1)
    shot(M, 'setup-help', lang, '#hOk', crop=False)
    M.click('#hOk'); M.wait_for_timeout(700)
    ok(f'[{lang}] setup: joined the team from the Presenter link', M.input_value('#src') == t['id'], M.input_value('#src'))
    shot(M, 'setup-team', lang, ['#src', '#sync'], scroll=False)
    ok(f'[{lang}] setup: today\'s lineup is picked', M.input_value('#setSel') == 'set1')
    shot(M, 'setup-lineup', lang, ['#setSel', '#lineup'], scroll=False)
    shot(M, 'setup-opentv', lang, '#openTV', scroll=False)
    with M.expect_popup() as pp: M.click('#openTV')
    tv = pp.value; tv.set_viewport_size({'width': 1280, 'height': 720}); tv.wait_for_timeout(1000)
    ok(f'[{lang}] setup: TV window asks to fill the screen', tv.locator('#go').is_visible())
    shot(tv, 'setup-tvgo', lang, '#go', width=960, scroll=False, crop=False)
    tv.click('#go'); tv.wait_for_timeout(500)
    M.click('#lineup li[data-i="0"]'); M.wait_for_timeout(700)
    shot(M, 'setup-preview', lang, ['#lineup li[data-i="0"]', '#pv .sl[data-i="0"]'], scroll=False)
    M.click('#pv .sl[data-i="0"]'); M.wait_for_timeout(1200)
    ok(f'[{lang}] setup: first slide is on the TV', 'Amazing grace' in tvtext(tv), tvtext(tv)[:80])
    ok(f'[{lang}] setup: the small copy says ON TV', M.inner_text('#mstat').strip() in ('ON TV', 'NASA TV'), M.inner_text('#mstat'))
    shot(M, 'setup-live', lang, ['#mstat', '#pv .sl[data-i="0"]'], scroll=False)
    shot(tv, 'setup-tv', lang, width=960)
    M.click('#next'); M.wait_for_timeout(900)
    ok(f'[{lang}] setup: Next shows the next slide', 'Twas grace' in tvtext(tv) or "'Twas" in tvtext(tv), tvtext(tv)[:80])
    shot(M, 'setup-next', lang, '#next', scroll=False)
    # the coordinator fixes a word in Awitan while it is on the TV
    sid = 'h00'
    A.evaluate(f"location.hash='#/edit/{sid}'"); A.wait_for_timeout(1500)
    body = A.input_value('#body'); new = body.replace("feared", "trusted") if 'feared' in body else body
    nb = body.replace("And grace my fears relieved", "And grace my fears relieved!") if "fears relieved" in body else body + ' '
    A.fill('#body', nb); A.locator('main button:visible').filter(has_text=tx(lang, 'Save', 'I-save')).first.click()
    got = False
    for _ in range(40):
        M.wait_for_timeout(400)
        if 'relieved!' in tvtext(tv): got = True; break
    ok(f'[{lang}] setup: a fix in Awitan reaches the TV by itself', got, tvtext(tv)[:120])
    M.wait_for_timeout(300)
    shot(M, 'setup-fix', lang, '#toast', scroll=False)
    # ===================== 2. SUNDAY SERVICE =====================
    M.keyboard.press('Escape'); M.click('#bStop'); M.wait_for_timeout(600)
    shot(M, 'sun-check', lang, ['#sync', '#setSel'], scroll=False)
    M.click('#bLogo'); M.wait_for_timeout(900)
    ok(f'[{lang}] sunday: Logo is on', M.get_attribute('#bLogo', 'aria-pressed') == 'true')
    shot(M, 'sun-logo', lang, '#bLogo', scroll=False); shot(tv, 'sun-logo-tv', lang, width=960)
    M.keyboard.press('Escape'); M.wait_for_timeout(400)
    M.click('#lineup li[data-i="0"]'); M.wait_for_timeout(300)
    shot(M, 'sun-go', lang, '#lineup [data-go="0"]', scroll=False)
    M.click('#lineup [data-go="0"]'); M.wait_for_timeout(900)
    ok(f'[{lang}] sunday: ▶ puts the first song on the TV', 'Amazing grace' in tvtext(tv), tvtext(tv)[:60])
    M.keyboard.press('End'); M.wait_for_timeout(400)
    shot(M, 'sun-last', lang, ['#lv .sl.cur', '#next'], scroll=False)
    M.click('#next'); M.wait_for_timeout(900)
    ok(f'[{lang}] sunday: Next on the last slide goes to the next song', 'Be Thou' in M.inner_text('#lvTitle'), M.inner_text('#lvTitle'))
    shot(M, 'sun-nextsong', lang, '#lvTitle', scroll=False)
    M.click('#lineup [data-go="2"]'); M.wait_for_timeout(800)
    M.keyboard.press('c'); M.wait_for_timeout(700)
    cur = M.inner_text('#lv .sl.cur') if M.locator('#lv .sl.cur').count() else ''
    ok(f'[{lang}] sunday: C jumps to the chorus', 'story' in cur.lower() or 'chorus' in cur.lower() or 'koro' in cur.lower(), cur[:80])
    shot(M, 'sun-chorus', lang, '#lv .sl.cur', scroll=True)
    M.click('#bBlack'); M.wait_for_timeout(700)
    ok(f'[{lang}] sunday: Black covers the TV', tv.locator('.aw-black.on').count() == 1)
    shot(M, 'sun-black', lang, '#bBlack', scroll=False); shot(tv, 'sun-black-tv', lang, width=960)
    M.click('#bBlack'); M.wait_for_timeout(500)
    M.click('#bClear'); M.wait_for_timeout(600)
    shot(M, 'sun-hide', lang, '#bClear', scroll=False)
    M.keyboard.press('Escape'); M.wait_for_timeout(400)
    M.click('.tabs [data-tab=bible]'); M.fill('#bref', 'John 3:16-17'); M.select_option('#bver', 'kjv' if lang == 'en' else M.evaluate("[...document.querySelectorAll('#bver option')].map(o=>o.value).find(v=>/1905|tl|ab/i.test(v))||'kjv'"))
    M.locator('#bf button.gold').click(); M.wait_for_timeout(1800)
    pv = M.inner_text('#pv')
    ok(f'[{lang}] sunday: Bible verses become slides', 'John 3:16' in M.inner_text('#pvTitle') or 'Juan 3:16' in M.inner_text('#pvTitle'), M.inner_text('#pvTitle'))
    shot(M, 'sun-bible', lang, ['#bref', '#bf button.gold'], scroll=False)
    M.click('#pv .sl[data-i="0"]'); M.wait_for_timeout(1000)
    ok(f'[{lang}] sunday: verse is on the TV', tv.locator('.aw-ref').count() > 0, tvtext(tv)[:80])
    shot(tv, 'sun-bible-tv', lang, width=960)
    M.click('.tabs [data-tab=lineup]'); M.wait_for_timeout(300)
    M.click('#lineup li[data-i="3"]'); M.wait_for_timeout(800)
    ok(f'[{lang}] sunday: sermon slides from Pangaral are in the lineup', M.locator('#pv .sl').count() >= 3, M.locator('#pv .sl').count())
    shot(M, 'sun-sermon', lang, ['#lineup li[data-i="3"]', '#pv'], scroll=False)
    M.click('.tabs [data-tab=songs]'); M.fill('#q', 'sweet to trust'); M.wait_for_timeout(400)
    shot(M, 'sun-songs', lang, ['#q', '#songl li [data-go]'], scroll=False)
    M.fill('#q', ''); M.click('.tabs [data-tab=lineup]'); M.wait_for_timeout(300)
    # the worship leader moves a song in Awitan during the service
    A.evaluate("location.hash='#/set/set1'"); A.wait_for_timeout(1500); A.click('main [data-act=up][data-i="4"]')
    moved = False
    for _ in range(40):
        M.wait_for_timeout(400)
        nm = M.locator('#lineup li .t b').all_inner_texts()
        if len(nm) > 3 and nm[3].startswith('Holy'): moved = True; break
    ok(f'[{lang}] sunday: a lineup change in Awitan shows by itself', moved, M.locator('#lineup li .t b').all_inner_texts())
    shot(M, 'sun-change', lang, '#lineup li[data-i="3"]', scroll=False)
    shot(M, 'sun-stop', lang, '#bStop', scroll=False)
    M.click('#bStop'); M.wait_for_timeout(500)
    ok(f'[{lang}] sunday: Stop takes everything off the TV', tvtext(tv).strip() == '', tvtext(tv)[:60])
    # ===================== 3. BEFORE THE SERVICE =====================
    M.click('.tabs [data-tab=more]'); M.wait_for_timeout(400)
    M.fill('#annT', tx(lang, 'Fellowship Lunch', 'Fellowship Lunch')); M.fill('#annB', tx(lang, 'Right after the service, in the church hall.\n\nEveryone is welcome. Bring a friend!', 'Pagkatapos ng service, sa church hall.\n\nWelcome ang lahat. Magsama ng kaibigan!'))
    shot(M, 'pre-ann', lang, ['#annT', '#annF button.gold'])
    M.locator('#annF button.gold').click(); M.wait_for_timeout(800)
    ok(f'[{lang}] before: announcement makes 2 slides', M.locator('#pv .sl').count() == 2, M.locator('#pv .sl').count())
    addb = M.locator('li[data-x] [data-add]')
    shot(M, 'pre-ann-saved', lang, ['li[data-x] [data-add]' if addb.count() else 'li[data-x]', '#pv .sl[data-i="0"]'])
    M.click('#pv .sl[data-i="0"]'); M.wait_for_timeout(1000); shot(tv, 'pre-ann-tv', lang, width=960)
    if addb.count():
        addb.first.click(); M.wait_for_timeout(800)
        dl = M.locator('#dlgIn')
        if dl.is_visible():
            shot(M, 'pre-ann-pick', lang, '#dlgIn li, #dlgIn button', scroll=False)
            dl.locator('li, button').filter(has_text='Sunday Worship').first.click(); M.wait_for_timeout(1200)
    M.click('.tabs [data-tab=lineup]'); M.wait_for_timeout(500)
    ok(f'[{lang}] before: announcement is in the lineup', 'Fellowship Lunch' in M.inner_text('#lineup'), M.inner_text('#lineup')[:300])
    shot(M, 'pre-ann-lineup', lang, '#lineup li:last-child', scroll=True)
    M.click('.tabs [data-tab=more]'); M.wait_for_timeout(300)
    M.fill('#cdM', '10'); M.fill('#cdL', tx(lang, 'The service starts in', 'Magsisimula ang service sa loob ng'))
    shot(M, 'pre-cd', lang, ['#cdM', '#cdGo'])
    M.click('#cdGo'); M.wait_for_timeout(1500)
    ok(f'[{lang}] before: countdown on the TV', '10:00' in tvtext(tv) or '9:5' in tvtext(tv), tvtext(tv)[:80])
    shot(tv, 'pre-cd-tv', lang, width=960)
    M.fill('#ntx', tx(lang, 'Please silence your phones · Fellowship lunch after the service', 'Paki-silent ang phones · May fellowship lunch pagkatapos ng service'))
    shot(M, 'pre-notice', lang, ['#ntx', '#ntGo'])
    M.click('#ntGo'); M.wait_for_timeout(1200)
    ok(f'[{lang}] before: scrolling notice on the TV', tv.locator('.aw-notice.on').count() == 1)
    shot(tv, 'pre-notice-tv', lang, width=960)
    M.click('#ntGo'); M.wait_for_timeout(400)
    M.click('.tabs [data-tab=media]'); M.wait_for_timeout(400)
    shot(M, 'pre-media', lang, '#mIn + *, label[for=mIn], .left label:has(#mIn)', scroll=False)
    M.set_input_files('#mIn', POSTER); M.wait_for_timeout(1800)
    ok(f'[{lang}] before: picture added in Media', M.locator('#mlist li').count() == 1)
    shot(M, 'pre-media-list', lang, '#mlist li', scroll=False)
    M.click('.tabs [data-tab=lineup]'); M.wait_for_timeout(300)
    shot(M, 'pre-loop', lang, '#loopBtn', scroll=False)
    M.click('#lookBtn'); M.wait_for_timeout(700)
    M.fill('#cname', 'Grace Community Church'); M.locator('#cname').dispatch_event('input'); M.wait_for_timeout(300)
    shot(M, 'pre-look', lang, ['#dlgIn [data-bg=preset][data-v=night]', '#cname'], scroll=False)
    M.click('#lookOk'); M.wait_for_timeout(400)
    # ===================== 4. STAGE SCREEN =====================
    shot(M, 'st-btn', lang, '#openStage', scroll=False)
    with M.expect_popup() as pp: M.click('#openStage')
    st = pp.value; st.set_viewport_size({'width': 1280, 'height': 720}); st.wait_for_timeout(900); st.click('#go'); st.wait_for_timeout(400)
    M.click('#lineup [data-go="0"]'); M.wait_for_timeout(1000)
    stt = st.locator('.aw-stage').inner_text() if st.locator('.aw-stage').count() else ''
    ok(f'[{lang}] stage: chords and next part on the stage screen', 'Amazing' in stt and ('G' in stt), stt[:120])
    shot(st, 'st-screen', lang, width=960)
    M.fill('#stageMsg', tx(lang, 'Repeat the last verse', 'Ulitin ang huling verse')); M.press('#stageMsg', 'Enter'); M.wait_for_timeout(700)
    ok(f'[{lang}] stage: message to the singers shows', tx(lang, 'Repeat', 'Ulitin') in st.locator('.aw-st-msgr').inner_text())
    shot(M, 'st-msg', lang, ['#stageMsg', '#stageClr'])
    shot(st, 'st-msg-screen', lang, '.aw-st-msgr', width=960, scroll=False, crop=False)
    M.click('#stageClr'); M.wait_for_timeout(300)
    # ===================== 5. PHONES FOLLOW THE TV =====================
    shot(M, 'ph-btn', lang, '#phonesBtn', scroll=False)
    M.click('#phonesBtn'); M.wait_for_selector('#phUrl'); M.wait_for_timeout(1200)
    url = M.input_value('#phUrl')
    ok(f'[{lang}] phones: the lineup link and QR code show', '/songs/live/#' in url and M.locator('#dlgIn .qrw svg').count() == 1, url)
    shot(M, 'ph-dlg', lang, ['#phCopy', '#phFol', '#phTV'], scroll=False)
    M.click('#phTV'); M.wait_for_timeout(1200)
    ok(f'[{lang}] phones: QR code on the TV', tv.locator('.aw-qr img').count() == 1)
    shot(tv, 'ph-qr-tv', lang, width=960)
    if M.locator('#phOk').is_visible(): M.click('#phOk')
    M.wait_for_timeout(300)
    pc = ctx(br, lang); P = pc.new_page(); P.goto(url.replace('https://agapay.dunong.org', B)); P.wait_for_timeout(3500)
    M.click('#lineup [data-go="0"]'); M.wait_for_timeout(600); M.click('#lv .sl[data-i="1"]')
    fol = False
    for _ in range(30):
        P.wait_for_timeout(500)
        if P.locator('.sec.cur').count() and 'grace' in P.inner_text('.sec.cur').lower(): fol = True; break
    ok(f'[{lang}] phones: phone follows the part on the TV', fol, P.locator('.sec.cur').count())
    shot(P, 'ph-phone', lang, '.sec.cur', width=560, scroll=False)
    ok(f'[{lang}] no page errors', not errs, errs[:3])
    pc.close(); m.close(); A_c.close()

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for lang in LANGS:
        try: walk(br, lang)
        except Exception as e:
            import traceback; traceback.print_exc(); ok(f'[{lang}] walk (crashed)', False, str(e)[:900])
    br.close()
print('\nPASSED', sum(RES.values()), 'of', len(RES))
for k, v in RES.items():
    if not v: print('  failed:', k)
