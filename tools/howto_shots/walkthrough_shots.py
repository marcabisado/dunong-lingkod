"""Screenshots for the Awitan walkthroughs (tools/walkthrough_guides.py).
Run node tools/tests/server.mjs first, then: python3 tools/howto_shots/walkthrough_shots.py [coord|study|music|group ...]
Each scenario is walked in the real app, from a new phone, in English and in Tagalog. Every step is checked
(PASS/FAIL) and saved as guides/img/howto/wt-<scenario>-<step>-<en|tl>.webp."""
import sys, os, json, time, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from demo import *
from playwright.sync_api import sync_playwright
from PIL import Image
import docx

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = ROOT + '/guides/img/howto/'; os.makedirs(OUT, exist_ok=True)
RAW = '/tmp/wt-raw/'; os.makedirs(RAW, exist_ok=True)
TMP = tempfile.mkdtemp()
ONLY = sys.argv[1:]; RES = {}
LANGS = [l for l in ('en', 'tl') if not any(a in ('en', 'tl') for a in ONLY) or l in ONLY]; ONLY = [a for a in ONLY if a not in ('en', 'tl')]
def ok(name, cond, info=''):
    RES[name] = bool(cond); print(('PASS ' if cond else 'FAIL ') + name + ('' if cond else '  ' + str(info)[:300]), flush=True)

HL = "outline:4px solid #e0442f!important;outline-offset:3px!important;box-shadow:0 0 0 9px rgba(224,68,47,.22)!important;border-radius:10px"
def mark(p, sel, nth=0):
    return p.evaluate("""([s,n,st])=>{const e=[...document.querySelectorAll(s)].filter(x=>x.offsetParent||x.getClientRects().length)[n];if(!e)return false;
      e.dataset.css0=e.style.cssText;e.setAttribute('data-hl','1');e.style.cssText+=';'+st;return true}""", [sel, nth, HL])
def unmark(p): p.evaluate("document.querySelectorAll('[data-hl]').forEach(e=>{e.removeAttribute('data-hl');e.style.cssText=e.dataset.css0||''})")
def into(p, sel, nth=0, block='center'):
    p.evaluate("""([s,n,b])=>{const e=[...document.querySelectorAll(s)].filter(x=>x.offsetParent||x.getClientRects().length)[n];if(e)e.scrollIntoView({block:b})}""", [sel, nth, block]); p.wait_for_timeout(350)
def shot(p, name, lang, hl=None, nth=0, scroll=True, block='center', extra=None):
    """hl: selector (or list of selectors) to circle in red. Saves the phone screen as a webp."""
    sels = hl if isinstance(hl, list) else ([hl] if hl else [])
    if sels and scroll: into(p, sels[0], nth, block)
    if extra: p.evaluate(extra); p.wait_for_timeout(250)
    found = all(mark(p, s, nth if i == 0 else 0) for i, s in enumerate(sels))
    p.wait_for_timeout(150)
    raw = RAW + f'wt-{name}-{lang}.png'; p.screenshot(path=raw); unmark(p)
    im = Image.open(raw).convert('RGB')
    if im.width > 560: im = im.resize((560, round(im.height * 560 / im.width)), Image.LANCZOS)
    im.save(OUT + f'wt-{name}-{lang}.webp', 'WEBP', quality=80, method=6)
    if sels and not found: ok(f'[{lang}] {name}: highlight found', False, sels)
def run(name, f):
    if ONLY and not any(o in name for o in ONLY): return
    try: f()
    except Exception as e:
        import traceback; traceback.print_exc(); ok(name + ' (crashed)', False, str(e)[:900])
def hide_toast(c): c.add_init_script("addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='#toast{display:none!important}';document.head.appendChild(s)})")
def go(p, h, w=1300): p.evaluate(f"location.hash='{h}'"); p.wait_for_timeout(w)
def tx(lang, en, tl): return en if lang == 'en' else tl
def click_text(p, sel, en, tl, lang):
    p.locator(sel).filter(has_text=tx(lang, en, tl)).first.click()

# ---------- files the coordinator uploads ----------
def songs_docx(path):
    d = docx.Document()
    for title, body in [('Ikaw ang Awit Ko (sample)', ['Verse 1', 'C           G       Am', 'Sa umaga at gabi, Ikaw ang awit ko', 'F          G        C', 'Sa bawat hakbang, Ikaw ang gabay ko', 'Chorus', 'F      G     C', 'Purihin ang Panginoon']),
                        ('Sa Iyong Biyaya (sample)', ['Verse 1', 'D              A     D', 'Sa Iyong biyaya ako ay buhay', 'G       D        A', 'Sa Iyong pag-ibig ako ay tapat'])]:
        p = d.add_paragraph(); r = p.add_run(title); r.bold = True
        for l in body: p = d.add_paragraph(); r = p.add_run(l); r.font.name = 'Courier New'
        d.add_page_break()
    d.save(path)
DOCX = TMP + '/Our-church-songs.docx'; songs_docx(DOCX)

def phone(br, lang):
    c = ctx(br, lang); hide_toast(c); p = c.new_page(); errs = []; p.on('pageerror', lambda e: errs.append(str(e)))
    return c, p, errs

# ======================= 1. TEAM COORDINATOR =======================
def coordinator(br, lang):
    c, p, errs = phone(br, lang)
    p.goto(B + '/songs/'); p.wait_for_timeout(3000)
    W = lambda sel: p.locator('.wz ' + sel)
    # Part 1: start the team library
    W(f'[data-lang={"en" if lang == "en" else "tl"}]').click(); p.wait_for_timeout(300)
    shot(p, 'coord-lang', lang, '.wz [data-w=next]')
    W('[data-w=next]').click(); p.wait_for_timeout(300); W('[data-role=team]').click(); p.wait_for_timeout(200)
    shot(p, 'coord-role', lang, '.wz [data-role=team]')
    W('[data-w=next]').click(); p.wait_for_timeout(300)
    shot(p, 'coord-mode', lang, '.wz [data-mode=simple]')
    W('[data-w=next]').click(); p.wait_for_timeout(300); p.fill('#wzn', 'Grace Community Church Worship Team')
    shot(p, 'coord-team', lang, ['#wzn', '.wz [data-w=make]'])
    W('[data-w=make]').click(); p.wait_for_timeout(3500)
    ok(f'[{lang}] coord: team made, editor link step shows', W('[data-w=card]').count() == 1)
    with p.expect_download() as d: W('[data-w=card]').click()
    card = TMP + '/card.png'; d.value.save_as(card); p.wait_for_timeout(700)
    ok(f'[{lang}] coord: editor link card downloads', os.path.getsize(card) > 5000)
    Image.open(card).convert('RGB').save(RAW + f'card-{lang}.png')
    shot(p, 'coord-card', lang, '.wz [data-w=card]')
    W('[data-w=next]').click(); p.wait_for_timeout(500)
    shot(p, 'coord-ready', lang, '.wz [data-w=finish]')
    W('[data-w=finish]').click(); p.wait_for_timeout(1500)
    go(p, '#/team', 2000)
    p.fill('#myn', 'Kuya Jun'); p.locator('#myn').press('Tab'); p.wait_for_timeout(800)
    shot(p, 'coord-name', lang, '#myn', block='start', extra='window.scrollBy(0,-170)')
    # Part 2: fill the songbook
    go(p, '#/library', 3000)
    shot(p, 'coord-free', lang, 'main [data-act=addall]')
    ok(f'[{lang}] coord: Free songs lists songs', p.locator('main [data-act=addall]').count() == 1)
    go(p, '#/songs', 1000); go(p, '#/edit/new', 1200)
    ins = p.locator('main input:visible'); ins.nth(0).fill('Salamat, Panginoon (sample)'); ins.nth(1).fill('Grace Community Church')
    p.locator('main select:visible').first.select_option('G')
    p.fill('#body', 'Verse 1\nG            D        Em\nSalamat, Panginoon, sa bagong araw\nC          G          D\nSalamat sa buhay na Iyong bigay\n\nChorus\nC        D       G    Em\nAawit ako, aawit ako\nC          D          G\nSa kabutihan Mo, Panginoon ko')
    p.evaluate("document.querySelector('#body').scrollLeft=0"); p.wait_for_timeout(400)
    shot(p, 'coord-newsong', lang, ['#body'], block='end', extra="document.querySelector('#body').scrollLeft=0;window.scrollBy(0,60)")
    p.locator('main button:visible').filter(has_text=tx(lang, 'Save', 'I-save')).first.click(); p.wait_for_timeout(1500)
    ok(f'[{lang}] coord: new song saved', 'Salamat, Panginoon' in p.inner_text('main'), p.inner_text('main')[:200])
    go(p, '#/import', 1500)
    p.check('#pp'); p.wait_for_timeout(200)
    shot(p, 'coord-import', lang, ['label:has(#pp)', 'main label.btn, main label[for=fi]'], extra='window.scrollTo(0,0)', scroll=False)
    p.set_input_files('#fi', DOCX); p.wait_for_timeout(5000)
    v = p.input_value('#body') if p.locator('#body').count() else ''
    ok(f'[{lang}] coord: Word file read and split into songs', 'umaga at gabi' in v, v[:200])
    sa = p.locator('main button:visible').filter(has_text=tx(lang, 'Save all', 'I-save lahat')).first
    p.evaluate("window.scrollTo(0,0)"); p.wait_for_timeout(300)
    p.evaluate("(()=>{const b=[...document.querySelectorAll('main button')].find(x=>x.offsetParent&&/^(Save all|I-save lahat)/.test(x.innerText.trim()));if(b)b.setAttribute('data-sa','1')})()")
    shot(p, 'coord-import-check', lang, '[data-sa]', block='start', extra='window.scrollBy(0,-120)')
    sa.click(); p.wait_for_timeout(2500)
    go(p, '#/songs', 1200); p.fill('main input[type=search], main input[placeholder*="ongs"]', '(sample)'); p.wait_for_timeout(800)
    lst = p.inner_text('main')
    ok(f'[{lang}] coord: all 3 new songs are in Songs', all(x in lst for x in ['Ikaw ang Awit Ko', 'Sa Iyong Biyaya', 'Salamat, Panginoon']), lst[:400])
    p.fill('main input[type=search], main input[placeholder*="ongs"]', ''); p.wait_for_timeout(500)
    # Part 3: edit a song
    sid = p.evaluate("(()=>{const a=[...document.querySelectorAll('main a[href^=\"#/song/\"]')].find(a=>/Amazing Grace/.test(a.innerText));return a?a.getAttribute('href'):''})()")
    go(p, sid, 1500)
    shot(p, 'coord-song', lang, 'main a[href^="#/edit/"]')
    go(p, sid.replace('/song/', '/edit/'), 1500)
    p.evaluate("(()=>{const s=[...document.querySelectorAll('main summary')].find(x=>/More details|Iba pang detalye/.test(x.innerText));s.parentElement.open=true;s.scrollIntoView({block:'start'})})()"); p.wait_for_timeout(500)
    fl = p.evaluate("(()=>{const l=[...document.querySelectorAll('main label')].find(l=>/Order|Ayos ng song/.test(l.innerText));return !!l})()")
    for s_ in ['V1', 'V2', 'V4']:
        p.evaluate("(t)=>{const b=[...document.querySelectorAll('main button')].find(x=>x.offsetParent&&x.innerText.trim()===t);b&&b.click()}", s_); p.wait_for_timeout(200)
    flow = p.evaluate("(()=>{const i=[...document.querySelectorAll('main input')].find(i=>/V1/.test(i.value));if(i){i.setAttribute('data-fl','1');return i.value}return ''})()")
    ok(f'[{lang}] coord: song order set by tapping parts', 'V1' in flow and 'V4' in flow, flow)
    shot(p, 'coord-order', lang, '[data-fl]')
    p.locator('main button:visible').filter(has_text=tx(lang, 'Save', 'I-save')).first.click(); p.wait_for_timeout(1500)
    ok(f'[{lang}] coord: saved song skips verse 3', 'V3' not in p.evaluate("[...document.querySelectorAll('main [data-sec]')].map(b=>b.innerText).join(' ')"))
    # key for the whole team
    p.locator('main [data-act=tr][data-d="1"]').first.click(); p.wait_for_timeout(300)
    p.locator('main details summary:visible').filter(has_text='⋯').first.click(); p.wait_for_timeout(400)
    mk = p.evaluate("(()=>{const b=[...document.querySelectorAll('main [data-act]')].find(x=>x.offsetParent&&/Make this the song key|Gawin itong key/.test(x.innerText));if(b){b.setAttribute('data-mk','1');return b.innerText.trim()}return ''})()")
    ok(f'[{lang}] coord: Make this the song key is in the ⋯ menu', bool(mk), mk)
    shot(p, 'coord-key', lang, '[data-mk]')
    p.keyboard.press('Escape'); p.wait_for_timeout(300)
    # Part 4: invite the team
    go(p, '#/team', 2000)
    shot(p, 'coord-links', lang, 'main [data-act=kshare][data-role=team]')
    ok(f'[{lang}] coord: worship team link is ready to share', p.locator('main [data-act=kshare][data-role=team]').count() == 1)
    p.locator('main [data-act=kqr]').first.click(); p.wait_for_timeout(1200)
    shot(p, 'coord-qr', lang)
    ok(f'[{lang}] coord: QR code opens', p.locator('main canvas:visible, main img[src^="data"]:visible, main svg:visible').count() > 0 or p.locator('dialog[open] canvas, dialog[open] img').count() > 0)
    p.keyboard.press('Escape'); p.wait_for_timeout(400)
    gi = p.locator('main input[placeholder*="Tondo"]').first
    gi.fill(tx(lang, 'Cell Group Tondo (Friday)', 'Cell Group Tondo (Biyernes)'))
    p.locator('main button:visible').filter(has_text=tx(lang, '+ Add small group', '+ Magdagdag ng small group')).first.click(); p.wait_for_timeout(2000)
    n = p.locator('main [data-act=kshare][data-role=group]').count()
    ok(f'[{lang}] coord: small group link made', n == 1, n)
    shot(p, 'coord-group', lang, 'main [data-act=kshare][data-role=group]')
    glink = p.get_attribute('main [data-act=kshare][data-role=group]', 'data-u'); tlink = p.get_attribute('main [data-act=kshare][data-role=team]', 'data-u')
    # Part 5: the lineup
    go(p, '#/sets', 1200)
    p.click('main [data-act=new]'); p.wait_for_timeout(1200)
    p.fill('#sn', 'Sunday Worship'); p.wait_for_timeout(300)
    shot(p, 'coord-lineup-new', lang, ['#sn', '#sd'], block='start', extra='window.scrollBy(0,-140)')
    p.click('main [data-act=add]'); p.wait_for_timeout(900)
    dlg = p.locator('dialog[open]')
    srch = dlg.locator('input[type=search], input[placeholder]').first
    for t in ['Salamat, Panginoon', 'Ikaw ang Awit Ko', 'Amazing Grace', 'Holy, Holy, Holy']:
        srch.fill(t.split(',')[0]); p.wait_for_timeout(400)
        row = dlg.locator('label:visible').filter(has_text=t).first
        if row.count(): row.locator('input').check()
    srch.fill(''); p.wait_for_timeout(300)
    p.evaluate("(()=>{const d=document.querySelector('dialog[open]');const c=[...d.querySelectorAll('input[type=checkbox]:checked')];if(c[0])c[0].scrollIntoView({block:'center'})})()"); p.wait_for_timeout(300)
    shot(p, 'coord-lineup-pick', lang, 'dialog[open] button:last-of-type', scroll=False)
    dlg.locator('button').last.click(); p.wait_for_timeout(1200)
    rows = p.locator('main [data-act=ik]').count()
    ok(f'[{lang}] coord: lineup has the 4 songs', rows == 4, rows)
    p.locator('main [data-act=ik][data-i="0"]').select_option('A'); p.wait_for_timeout(300)
    p.locator('main [data-act=dn][data-i="1"]').click(); p.wait_for_timeout(400)
    shot(p, 'coord-lineup-keys', lang, ['main [data-act=ik][data-i="0"]', 'main [data-act=dn][data-i="0"]'])
    set_id = p.evaluate("location.hash.split('/').pop()")
    p.click('main [data-act=ann]'); p.wait_for_timeout(2500)
    at = p.inner_text('dialog[open]') if p.locator('dialog[open]').count() else ''
    at += p.evaluate("[...document.querySelectorAll('dialog[open] textarea')].map(i=>i.value).join(' ')")
    ok(f'[{lang}] coord: Announce makes a message for the team', 'Amazing Grace' in at, at[:300])
    shot(p, 'coord-announce', lang)
    p.keyboard.press('Escape'); p.wait_for_timeout(400)
    p.click('main [data-act=share]'); p.wait_for_timeout(2500)
    dt = (p.inner_text('dialog[open]') if p.locator('dialog[open]').count() else '') + p.evaluate("[...document.querySelectorAll('dialog input')].map(i=>i.value).join(' ')")
    ok(f'[{lang}] coord: Send to group makes a lineup link', '/songs/live/#' in dt, dt[:200])
    shot(p, 'coord-send', lang)
    p.keyboard.press('Escape'); p.wait_for_timeout(400)
    # Part 6: change it later
    p.locator('main details summary:visible').filter(has_text='⋯').first.click(); p.wait_for_timeout(400)
    shot(p, 'coord-dup', lang, 'main [data-act=dup]')
    p.keyboard.press('Escape')
    # Part 7: keep it safe
    go(p, '#/songs', 900); p.click('details.menu summary'); p.wait_for_timeout(400)
    shot(p, 'coord-backup', lang, '[data-g=backup]', scroll=False)
    p.keyboard.press('Escape')
    ok(f'[{lang}] coord: no page errors', not errs, errs[:3])
    c.close()
    return {'team': tlink, 'group': glink}

import datetime
def next_wd(wd):  # 0 = Monday
    d = datetime.date.today(); d += datetime.timedelta(days=(wd - d.weekday()) % 7 or 7); return d.isoformat()
def join(br, lang, link, name=None):
    c, p, errs = phone(br, lang)
    p.goto(link.replace('https://agapay.dunong.org', B)); p.wait_for_timeout(4500)
    if name:
        go(p, '#/team', 1500)
        if p.locator('#myn').count(): p.fill('#myn', name); p.locator('#myn').press('Tab'); p.wait_for_timeout(700)
    return c, p, errs
def tap_play(p):  # show the options in Start worship
    p.mouse.click(195, 420); p.wait_for_timeout(700)
def new_lineup(p, lang, name, date, titles, grp=None):
    go(p, '#/sets', 1200); p.click('main [data-act=new]'); p.wait_for_timeout(1200)
    p.fill('#sn', name); p.fill('#sd', date); p.locator('#sd').dispatch_event('change'); p.wait_for_timeout(400)
    p.screenshot(path='/tmp/ex/dbg-newlineup.png')
    p.locator('main [data-act=add]:visible').first.click(timeout=8000); p.wait_for_timeout(900)
    dlg = p.locator('dialog[open]'); srch = dlg.locator('input[type=search], input[placeholder]').first
    for t in titles:
        srch.fill(t); p.wait_for_timeout(400)
        row = dlg.locator('label:visible').filter(has_text=t).first
        if row.count(): row.locator('input').check()
    return dlg, srch
def live_link(p):
    p.click('main [data-act=share]'); p.wait_for_timeout(2500)
    u = p.evaluate("(()=>{const i=[...document.querySelectorAll('dialog[open] input')].find(i=>/songs\\/live\\//.test(i.value));return i?i.value:''})()")
    return u

# ======================= 2. BIBLE STUDY LEADER =======================
def study(br, lang, links):
    c, p, errs = join(br, lang, links['team'], 'Bro. Mark')
    go(p, '#/songs', 1500)
    shot(p, 'study-open', lang, 'header select, .ws select, #wsSel', scroll=False)
    ok(f'[{lang}] study: joined the team with the worship team link', '68 songs' in p.inner_text('main') or '68 na song' in p.inner_text('main') or '68' in p.inner_text('main'))
    go(p, '#/sets', 1200)
    shot(p, 'study-lineups', lang, 'main [data-act=new]')
    dlg, srch = new_lineup(p, lang, 'Wednesday Bible Study', next_wd(2), ['What a Friend', 'Trust and Obey', 'Sa Iyong Biyaya'])
    srch.fill('Trust'); p.wait_for_timeout(400)
    shot(p, 'study-pick', lang, ['dialog[open] input[type=search], dialog[open] input[placeholder]', 'dialog[open] button:last-of-type'], scroll=False)
    srch.fill(''); dlg.locator('button').last.click(); p.wait_for_timeout(1200)
    n = p.locator('main [data-act=ik]').count(); ok(f'[{lang}] study: lineup has 3 songs', n == 3, n)
    p.locator('main [data-act=ik][data-i="0"]').select_option('A'); p.wait_for_timeout(300)
    p.locator('main [data-act=up][data-i="2"]').click(); p.wait_for_timeout(400)
    shot(p, 'study-keys', lang, ['main [data-act=ik][data-i="0"]'])
    u = live_link(p)
    ok(f'[{lang}] study: lineup link made', '/songs/live/#' in u, u)
    shot(p, 'study-send', lang, 'dialog[open] button', scroll=False)
    p.keyboard.press('Escape'); p.wait_for_timeout(400)
    p.evaluate("(()=>{const b=[...document.querySelectorAll('main button.btn[data-act=text]')].find(x=>x.offsetParent);b&&b.setAttribute('data-tx','1')})()")
    shot(p, 'study-text', lang, '[data-tx]')
    # a member opens the link
    m, mp, merr = phone(br, lang); mp.goto(u.replace('https://agapay.dunong.org', B)); mp.wait_for_timeout(3500)
    mt = mp.inner_text('body')
    ok(f'[{lang}] study: member sees the lyrics on the link', 'Wednesday Bible Study' in mt and ('What a Friend' in mt or 'Trust and Obey' in mt), mt[:300])
    shot(mp, 'study-member', lang)
    # Start worship, lead
    p.click('main [data-act=play]'); p.wait_for_timeout(1000)
    shot(p, 'study-start', lang, '[data-pm=sing]', scroll=False)
    p.click('[data-pm=sing]'); p.wait_for_timeout(1500)
    tap_play(p)
    lead = p.locator('[data-act=lead]:visible')
    ok(f'[{lang}] study: Lead group is in Start worship', lead.count() == 1)
    lead.first.click(); p.wait_for_timeout(1500); tap_play(p)
    if not p.locator('[data-act=lead]:visible').count(): tap_play(p)
    shot(p, 'study-lead', lang, '[data-act=lead]', scroll=False)
    # member follows
    mp.wait_for_timeout(2500)
    ok(f'[{lang}] study: member page shows the leader banner', mp.locator('#leadb:visible').count() == 1)
    if mp.locator('#leadb:visible').count() and mp.inner_text('#leadb').strip() in ('Follow the leader', 'Sundan ang leader') or 'Sundan' in mp.inner_text('#leadb'): mp.click('#leadb'); mp.wait_for_timeout(800)
    sec = p.locator('[data-sec="1"]:visible')
    if not sec.count(): tap_play(p)
    p.locator('[data-sec="1"]').first.click(); p.wait_for_timeout(4000)
    mt2 = mp.evaluate("(()=>{const e=document.querySelector('.sec.cur, .cur');return e?e.innerText.slice(0,80):''})()")
    ok(f'[{lang}] study: member phone follows the leader to verse 2', 'trials' in mt2 or 'tukso' in mt2, mt2)
    shot(mp, 'study-follow', lang, '.sec.cur', scroll=False)
    ok(f'[{lang}] study: no page errors', not errs and not merr, (errs + merr)[:3])
    m.close(); c.close()

# ======================= 3. MUSICIAN / SINGER =======================
def musician(br, lang, links):
    c, p, errs = phone(br, lang)
    p.goto(links['team'].replace('https://agapay.dunong.org', B)); p.wait_for_timeout(4500)
    shot(p, 'music-joined', lang)
    go(p, '#/team', 1500)
    note = p.inner_text('main')
    ok(f'[{lang}] music: told which link was used', tx(lang, 'worship team link', 'worship team link') in note, note[:300])
    p.fill('#myn', 'Ate Joy'); p.locator('#myn').press('Tab'); p.wait_for_timeout(600)
    shot(p, 'music-name', lang, '#myn', block='start', extra='window.scrollBy(0,-200)')
    go(p, '#/songs', 900); p.click('details.menu summary'); p.wait_for_timeout(400)
    shot(p, 'music-install', lang, '[data-g=install]', scroll=False)
    p.click('[data-g=install]'); p.wait_for_timeout(900)
    shot(p, 'music-install-steps', lang)
    p.keyboard.press('Escape'); p.wait_for_timeout(300)
    go(p, '#/sets', 1200)
    sid = p.evaluate("(()=>{const a=[...document.querySelectorAll('main a[href^=\"#/set/\"]')].find(a=>/Sunday Worship/.test(a.innerText));return a?a.getAttribute('href'):''})()")
    go(p, sid, 1500)
    shot(p, 'music-lineup', lang, 'main [data-act=play]')
    song = p.evaluate("(()=>{const a=[...document.querySelectorAll('main a[href^=\"#/play/\"], main a.t')].find(a=>/Amazing Grace/.test(a.innerText));return a?a.getAttribute('href'):''})()")
    go(p, '#/song/' + p.evaluate("(()=>{for(const s of Object.values(D.songs))if(s.title==='Amazing Grace'&&!s.deleted)return s.id})()"), 1500)
    p.click('main [data-act=moretools]'); p.wait_for_timeout(600)
    cap = p.locator('main select:visible').filter(has_text='0').first
    try: p.select_option('main select[data-act=capo], main #capo', '2')
    except Exception:
        sels = p.locator('main select:visible'); 
        for i in range(sels.count()):
            o = sels.nth(i).evaluate("s=>[...s.options].map(o=>o.value).join(',')")
            if o.startswith('0,1,2'): sels.nth(i).select_option('2'); break
    p.wait_for_timeout(500)
    dg = p.locator('main button:visible').filter(has_text=tx(lang, 'Diagrams', 'Diagrams'))
    if dg.count(): dg.first.click(); p.wait_for_timeout(500)
    gt = p.locator('main button:visible, main option').filter(has_text='Guitar')
    mt = p.inner_text('main')
    ok(f'[{lang}] music: capo 2 shows the chord shapes', 'Capo 2' in mt or 'capo 2' in mt.lower(), mt[:300])
    shot(p, 'music-capo', lang, 'main svg', scroll=True, block='center')
    # Start worship as a musician
    go(p, sid, 1200); p.click('main [data-act=play]'); p.wait_for_timeout(1000)
    shot(p, 'music-start', lang, '[data-pm=band]', scroll=False)
    p.click('[data-pm=band]'); p.wait_for_timeout(1500); tap_play(p)
    shot(p, 'music-tools', lang)
    fol = p.locator('[data-act=follow]:visible')
    ok(f'[{lang}] music: Follow the leader is in Start worship', fol.count() == 1)
    shot(p, 'music-follow', lang, '[data-act=follow]', scroll=False)
    ok(f'[{lang}] music: no page errors', not errs, errs[:3])
    c.close()

# ======================= 4. CELL GROUP LEADER =======================
def group(br, lang, links):
    c, p, errs = phone(br, lang)
    p.goto(links['group'].replace('https://agapay.dunong.org', B)); p.wait_for_timeout(4500)
    go(p, '#/team', 1500)
    p.fill('#myn', 'Sis. Liza'); p.locator('#myn').press('Tab'); p.wait_for_timeout(700)
    tt = p.inner_text('main')
    ok(f'[{lang}] group: told it is the small group link', 'Tondo' in tt, tt[:300])
    shot(p, 'group-note', lang, '#myn', block='start', extra='window.scrollBy(0,-200)')
    go(p, '#/sets', 1200)
    shot(p, 'group-lineups', lang, 'main [data-act=new]')
    dlg, srch = new_lineup(p, lang, tx(lang, 'Friday Cell Group', 'Friday Cell Group'), next_wd(4), ['Count Your Blessings', 'Leaning on the Everlasting', 'Ikaw ang Awit Ko'])
    srch.fill(''); dlg.locator('button').last.click(); p.wait_for_timeout(1200)
    n = p.locator('main [data-act=ik]').count(); ok(f'[{lang}] group: group lineup has 3 songs', n == 3, n)
    p.locator('main [data-act=ik][data-i="1"]').select_option('C'); p.wait_for_timeout(300)
    shot(p, 'group-lineup', lang, ['#sn', 'main [data-act=ik][data-i="1"]'], block='start', extra='window.scrollBy(0,-120)')
    sid = p.evaluate("location.hash")
    go(p, '#/song/' + p.evaluate("(()=>{for(const s of Object.values(D.songs))if(s.title==='Amazing Grace'&&!s.deleted)return s.id})()"), 1500)
    edit = p.locator('main a[href^="#/edit/"]:visible').count(); lt = p.inner_text('main')
    ok(f'[{lang}] group: songs are locked (no Edit)', edit == 0, (edit, lt[:200]))
    shot(p, 'group-locked', lang)
    go(p, sid, 1200)
    u = live_link(p); ok(f'[{lang}] group: lineup link made', '/songs/live/#' in u, u)
    shot(p, 'group-send', lang, 'dialog[open] button', scroll=False)
    p.keyboard.press('Escape'); p.wait_for_timeout(300)
    m, mp, merr = phone(br, lang); mp.goto(u.replace('https://agapay.dunong.org', B)); mp.wait_for_timeout(3500)
    big = mp.locator('button:visible').filter(has_text='A+')
    if big.count(): big.first.click(); big.first.click(); mp.wait_for_timeout(300)
    dk = mp.locator('button:visible').filter(has_text='🌙')
    if dk.count(): dk.first.click(); mp.wait_for_timeout(300)
    mp.evaluate("(()=>{const b=[...document.querySelectorAll('button')].find(x=>x.offsetParent&&x.innerText.trim()==='A+');b&&b.setAttribute('data-ap','1')})()")
    shot(mp, 'group-member', lang, '[data-ap]', scroll=False)
    p.click('main [data-act=play]'); p.wait_for_timeout(900); p.click('[data-pm=sing]'); p.wait_for_timeout(1400); tap_play(p)
    p.locator('[data-act=lead]:visible').first.click(); p.wait_for_timeout(1200); tap_play(p)
    if not p.locator('[data-act=lead]:visible').count(): tap_play(p)
    shot(p, 'group-lead', lang, '[data-act=lead]', scroll=False)
    ok(f'[{lang}] group: no page errors', not errs and not merr, (errs + merr)[:3])
    m.close(); c.close()

LINKS = {}
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for lang in LANGS:
        LINKS[lang] = coordinator(br, lang)
        run(f'study-{lang}', lambda: study(br, lang, LINKS[lang]))
        run(f'music-{lang}', lambda: musician(br, lang, LINKS[lang]))
        run(f'group-{lang}', lambda: group(br, lang, LINKS[lang]))
    br.close()
print('\nPASSED', sum(RES.values()), 'of', len(RES))
for k, v in RES.items():
    if not v: print('  failed:', k)
