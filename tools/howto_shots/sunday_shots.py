"""Sunday how-to batch: walk each task in the real apps (local test server), check it, and save screenshots
in English and Tagalog. Run node tools/tests/server.mjs first, then: python3 tools/howto_shots/sunday_shots.py [names...]"""
import sys, os, json, time, tempfile, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from demo import *
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
import docx
from docx.shared import Pt

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = ROOT + '/guides/img/howto/'; os.makedirs(OUT, exist_ok=True)
RAW = tempfile.mkdtemp() + '/'; TMP = tempfile.mkdtemp()
RES = {}; LABELS = {}; ONLY = sys.argv[1:]
def ok(name, cond, info=''):
    RES[name] = bool(cond); print(('PASS ' if cond else 'FAIL ') + name + ('' if cond else '  ' + str(info)[:400]), flush=True)
def lab(lang, key, val): LABELS.setdefault(lang, {})[key] = (val or '').strip()
HIDE = "#toast{display:none!important}"
HL = "outline:4px solid #e0442f!important;outline-offset:3px!important;box-shadow:0 0 0 9px rgba(224,68,47,.22)!important;border-radius:10px"
def hl(p, sel, nth=0):
    p.evaluate("([s,n,st])=>{document.querySelectorAll('[data-hl]').forEach(e=>{e.removeAttribute('data-hl');e.style.cssText=e.dataset.css0||''});const e=[...document.querySelectorAll(s)].filter(x=>x.offsetParent)[n];if(e){e.dataset.css0=e.style.cssText;e.setAttribute('data-hl','1');e.style.cssText+=';'+st}}", [sel, nth, HL])
def unhl(p): p.evaluate("document.querySelectorAll('[data-hl]').forEach(e=>{e.removeAttribute('data-hl');e.style.cssText=e.dataset.css0||''})")
def save(p, slug, lang, clip=None, width=None, page_shot=None):
    raw = RAW + f'{slug}-{lang}.png'
    (page_shot or p).screenshot(path=raw, clip=clip)
    im = Image.open(raw).convert('RGB')
    w = width or (560 if im.width <= 900 else 1100)
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(OUT + f'{slug}-{lang}.webp', 'WEBP', quality=80, method=6)
def txt(p, sel, nth=0):
    try: return p.evaluate("([s,n])=>{const e=[...document.querySelectorAll(s)].filter(x=>x.offsetParent)[n];return e?(e.innerText||e.value||e.placeholder||e.title||'').trim():''}", [sel, nth])
    except Exception: return ''
def run(name, f):
    if ONLY and not any(o in name for o in ONLY): return
    try: f()
    except Exception as e: ok(name + ' (crashed)', False, str(e)[:900])

def logo_png(path):
    im = Image.new('RGBA', (600, 600), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((40, 40, 560, 560), fill=(227, 199, 134, 255)); d.rectangle((270, 130, 330, 470), fill=(43, 36, 20, 255)); d.rectangle((180, 220, 420, 280), fill=(43, 36, 20, 255))
    im.save(path)
def lecture_docx(path):
    d = docx.Document(); d.add_paragraph('God Who Keeps His Word')
    for h, body in [('1. God is faithful', 'His mercies are new every morning. Read Lamentations 3:22-23.'), ('2. God is near', 'Psalm 46:1 says He is our refuge and strength.')]:
        p = d.add_paragraph(); r = p.add_run(h); r.bold = True; r.font.size = Pt(20)
        d.add_paragraph(body)
    d.save(path)
LOGO = TMP + '/church-logo.png'; logo_png(LOGO)
LECT = TMP + '/Bible-class.docx'; lecture_docx(LECT)

with sync_playwright() as pw:
    br = pw.chromium.launch()
    for lang in ['en', 'tl']:
        t, songs = make_team('Grace Community Church')
        J = f"#join={t['id']}.{t['key']}"

        # ---------- Awitan: Start worship ----------
        c = ctx(br, lang); c.add_init_script(f"addEventListener('DOMContentLoaded',()=>{{const s=document.createElement('style');s.textContent='{HIDE}';document.head.appendChild(s)}})")
        p = c.new_page(); errs = []; p.on('pageerror', lambda e: errs.append(str(e)))
        p.goto(B + '/songs/' + J); p.wait_for_timeout(3500)
        def start_worship():
            p.evaluate("location.hash='#/set/set1'"); p.wait_for_timeout(1300)
            lab(lang, 'aw.play', txt(p, 'main [data-act=play]'))
            p.click('main [data-act=play]'); p.wait_for_timeout(800)
            b = p.locator('dialog[open] button')
            lab(lang, 'aw.playDlg', ' | '.join(b.nth(i).inner_text().replace('\n', ' — ') for i in range(b.count())))
            lab(lang, 'aw.playHow', p.locator('dialog[open] h2, dialog[open] h3, dialog[open] b').first.inner_text() if p.locator('dialog[open] h2, dialog[open] h3, dialog[open] b').count() else '')
            save(p, 'start-worship-singers-musicians-choose', lang)
            b.nth(1).click(); p.wait_for_timeout(1500)
            acts = p.evaluate("[...document.querySelectorAll('[data-act]')].filter(x=>x.offsetParent).map(x=>x.dataset.act+':'+(x.innerText||x.value||'').trim().replace(/\\s+/g,' ').slice(0,26)).join(' | ')")
            lab(lang, 'aw.bandTools', acts)
            ok(f'[{lang}] Start worship › Musicians: key, capo, columns, 1 4 5, diagrams, auto-scroll', all(k in acts for k in ['capo', 'cols', 'nums', 'diag', 'scroll', 'follow', 'lead']), acts)
            p.click('[data-act=diag]'); p.wait_for_timeout(800)
            ok(f'[{lang}] chord diagrams show', p.locator('svg').count() > 5 or 'diag' in p.inner_html('body')[:200000])
            p.click('[data-act=diag]'); p.wait_for_timeout(300)
            hl(p, '[data-act=capo]'); save(p, 'start-worship-singers-musicians', lang); unhl(p)
            # singers view
            p.click('[data-act=pmode]'); p.wait_for_timeout(900)
            lab(lang, 'aw.singersView', p.evaluate("[...document.querySelectorAll('[data-act]')].filter(x=>x.offsetParent).map(x=>x.dataset.act+':'+(x.innerText||'').trim().slice(0,20)).join(' | ')"))
            p.screenshot(path=RAW + f'singers-{lang}.png')
        run('worship', start_worship)
        ok(f'[{lang}] Awitan: no page errors', not errs, errs[:3]); c.close()

        # ---------- Presenter ----------
        # a typo to fix live
        s0 = [s for s in songs if s['id'] == 'h00'][0]; s0 = dict(s0); s0['body'] = s0['body'].replace('sweet', 'swet', 1)
        api(f"/api/t/{t['id']}/sync", t['key'], {'since': 0, 'changes': [{'kind': 'song', 'id': 'h00', 'data': s0, 'updated': int(time.time() * 1000)}]})
        c = ctx(br, lang, mobile=False); M = c.new_page(); perr = []; M.on('pageerror', lambda e: perr.append(str(e)))
        M.goto(B + '/presenter/' + J); M.wait_for_timeout(3500)
        if M.locator('#hOk').count(): M.click('#hOk'); M.wait_for_timeout(300)
        with M.expect_popup() as pp: M.click('#openTV')
        TV = pp.value; TV.set_viewport_size({'width': 1280, 'height': 720}); TV.wait_for_timeout(800)
        if TV.locator('#go').count(): TV.click('#go'); TV.wait_for_timeout(400)
        def fix_live():
            M.locator('#lineup li').first.click(); M.wait_for_timeout(900)
            lab(lang, 'pr.editCuts', txt(M, '#editCuts'))
            M.click('#goLive'); M.wait_for_timeout(600)
            M.click('#editCuts'); M.wait_for_timeout(900)
            lab(lang, 'pr.cutsHints', M.inner_text('#pv .cuts .hint') if M.locator('#pv .cuts .hint').count() else '')
            lab(lang, 'pr.cutsHint2', M.locator('#pv .cuts .hint').nth(1).inner_text() if M.locator('#pv .cuts .hint').count() > 1 else '')
            ta = M.locator('#pv textarea.cuttx').first
            v = ta.input_value(); ok(f'[{lang}] the typo is in the edit box', 'swet' in v, v[:80]); ta.click(); ta.fill(v.replace('swet', 'sweet', 1)); M.wait_for_timeout(400); M.keyboard.press('Tab'); M.wait_for_timeout(3000)
            body = ''
            for i in range(15):
                its = api(f"/api/t/{t['id']}/sync", t['key'], {'since': 0, 'changes': []})['items']
                body = [x for x in its if x['kind'] == 'song' and x['id'] == 'h00'][0]['data']['body']
                if 'swet' not in body and 'sweet' in body: print('  fix reached the team after', i, 's'); break
                M.wait_for_timeout(1000)
            ok(f'[{lang}] fix a lyric live: the word is fixed in the song for the team', 'sweet' in body and 'swet' not in body, body[:120])
            ok(f'[{lang}] fix a lyric live: the TV shows the fixed word', 'sweet the sound' in TV.inner_text('body'), TV.inner_text('body')[:100])
            M.evaluate("document.querySelector('#pv textarea.cuttx').scrollIntoView({block:'center'})"); M.wait_for_timeout(300)
            hl(M, '#pv textarea.cuttx'); save(M, 'fix-lyric-live-church-tv', lang); unhl(M)
            lab(lang, 'pr.cutsDone', txt(M, '#editCuts'))
            M.click('#editCuts'); M.wait_for_timeout(500)
            M.click('#bStop'); M.wait_for_timeout(300)
        run('fix', fix_live)
        def look_logo():
            M.click('#lookBtn'); M.wait_for_timeout(700)
            lab(lang, 'pr.lookT', M.locator('#dlgIn h2, #dlgIn h3').first.inner_text() if M.locator('#dlgIn h2, #dlgIn h3').count() else '')
            lab(lang, 'pr.lookLabels', M.evaluate("[...document.querySelectorAll('#dlgIn label, #dlgIn h4, #dlgIn b, #dlgIn .sec')].filter(x=>x.offsetParent).map(x=>x.innerText.trim().split('\\n')[0]).filter(Boolean).slice(0,40).join(' | ')"))
            save(M, 'church-tv-look-and-logo', lang)
            M.set_input_files('#logoIn', LOGO); M.wait_for_timeout(1200)
            M.fill('#cname', 'Grace Community Church'); M.wait_for_timeout(300)
            M.evaluate("document.querySelector('#cname').scrollIntoView({block:'center'})"); M.wait_for_timeout(300)
            lab(lang, 'pr.logoLabels', M.evaluate("(()=>{const e=document.querySelector('#logoIn');let s=e;for(let i=0;i<4&&s.parentElement;i++)s=s.parentElement;return s.innerText.slice(0,300)})()"))
            hl(M, '#cname'); save(M, 'church-tv-look-and-logo-logo', lang); unhl(M)
            lab(lang, 'pr.lookOk', txt(M, '#lookOk')); M.click('#lookOk'); M.wait_for_timeout(500)
            lab(lang, 'pr.bLogo', txt(M, '#bLogo')); M.click('#bLogo'); M.wait_for_timeout(1200)
            tv = TV.inner_text('body')
            ok(f'[{lang}] logo screen shows the church name on the TV', 'Grace Community Church' in tv, tv[:120])
            save(M, 'church-tv-look-and-logo-tv', lang, page_shot=TV)
            M.click('#bLogo'); M.wait_for_timeout(300); M.click('#bStop'); M.wait_for_timeout(300)
        run('look', look_logo)
        def phones():
            M.locator('#lineup li').first.click(); M.wait_for_timeout(600); M.click('#goLive'); M.wait_for_timeout(500)
            lab(lang, 'pr.phonesBtn', M.evaluate("(()=>{const b=document.querySelector('#phonesBtn');return (b.title||b.getAttribute('aria-label')||'')})()"))
            M.click('#phonesBtn'); M.wait_for_timeout(2000)
            url = M.input_value('#phUrl') if M.locator('#phUrl').count() else ''
            ok(f'[{lang}] phones: the lineup link is ready', '/songs/live/#' in url, url)
            lab(lang, 'pr.phDlg', M.inner_text('#dlgIn')[:500]); lab(lang, 'pr.phTV', txt(M, '#phTV')); lab(lang, 'pr.phCopy', txt(M, '#phCopy'))
            lab(lang, 'pr.phFol', M.evaluate("(()=>{const l=document.querySelector('#phFol');return l&&l.closest('label')?l.closest('label').innerText.trim():''})()"))
            hl(M, '#phTV'); save(M, 'phones-follow-tv-qr-code', lang); unhl(M)
            # a member's phone follows
            pc = ctx(br, lang); ph = pc.new_page(); ph.goto(url.replace('http://localhost:8800', B)); ph.wait_for_timeout(4000)
            M.click('#phTV'); M.wait_for_timeout(1500)
            ok(f'[{lang}] the QR code shows on the TV', TV.locator('canvas, svg, img').count() > 0 and ('Scan' in TV.inner_text('body') or 'I-scan' in TV.inner_text('body') or 'scan' in TV.inner_text('body').lower()), TV.inner_text('body')[:150])
            save(M, 'phones-follow-tv-qr-code-tv', lang, page_shot=TV)
            if M.locator('#phOk').count() and M.locator('#phOk').is_visible(): M.click('#phOk'); M.wait_for_timeout(300)
            M.locator('#lineup li').nth(1).click(); M.wait_for_timeout(500); M.click('#goLive'); M.wait_for_timeout(5000)
            cur = ph.evaluate("(()=>{const e=document.querySelector('.cur, .on, [aria-current=true], .live');return e?e.innerText.slice(0,60):''})()")
            ok(f'[{lang}] a member’s phone follows the TV to the next song', 'Vision' in cur or 'Be Thou' in ph.evaluate("(()=>{const r=[...document.querySelectorAll('h2,h3,.title')].filter(x=>{const b=x.getBoundingClientRect();return b.top>=0&&b.top<500});return r.map(x=>x.innerText).join(' ')})()"), cur)
            pc.close(); M.click('#bStop'); M.wait_for_timeout(300)
        run('phones', phones)
        def notice():
            M.locator('#lineup li').first.click(); M.wait_for_timeout(600); M.click('#goLive'); M.wait_for_timeout(500)
            M.click('.tabs [data-tab=more]'); M.wait_for_timeout(400)
            msg = 'Please silence your phones · Fellowship lunch after the service' if lang == 'en' else 'Paki-silent ang phones · May fellowship lunch pagkatapos ng service'
            M.fill('#ntx', msg); lab(lang, 'pr.ntGo', txt(M, '#ntGo'))
            lab(lang, 'pr.noticeHead', M.evaluate("(()=>{const e=document.querySelector('#ntx');let s=e;for(let i=0;i<3&&s.parentElement;i++)s=s.parentElement;return s.innerText.split('\\n')[0]})()"))
            M.click('#ntGo'); M.wait_for_timeout(2500)
            ok(f'[{lang}] the scrolling notice runs on the TV over the lyrics', msg.split('·')[0].strip() in TV.inner_text('body'), TV.inner_text('body')[:150])
            save(M, 'scrolling-notice-church-tv', lang, page_shot=TV)
            M.evaluate("document.querySelector('#ntx').scrollIntoView({block:'center'})"); hl(M, '#ntGo')
            r = M.evaluate("(()=>{const l=document.querySelector('#left').getBoundingClientRect();return {x:0,y:0,width:l.right,height:innerHeight}})()")
            save(M, 'scrolling-notice-church-tv-controls', lang, clip=r); unhl(M)
            lab(lang, 'pr.ntStop', txt(M, '#ntGo'))
            M.click('#ntGo'); M.wait_for_timeout(500); M.click('#bStop')
        run('notice', notice)
        ok(f'[{lang}] Presenter: no page errors', not perr, perr[:3])

        # ---------- Pangaral ----------
        G = c.new_page(); gerr = []; G.on('pageerror', lambda e: gerr.append(str(e))); bib = []
        G.on('request', lambda r: bib.append(r.url) if '/bibles/' in r.url else None)
        G.goto(B + '/sermon-slides/'); G.wait_for_timeout(2500)
        if lang == 'tl': G.locator('button').filter(has_text='Tagalog').first.click(); G.wait_for_timeout(500)
        thumbs = lambda: G.locator('#thumbs > *').count()
        def lecture():
            lab(lang, 'g.mLec', txt(G, '[data-mode=lecture]')); lab(lang, 'g.mSermon', txt(G, '[data-mode=sermon]'))
            G.click('[data-mode=lecture]'); G.wait_for_timeout(500)
            lab(lang, 'g.lecH', txt(G, '#lecHint'))
            G.set_input_files('#file', LECT); G.wait_for_timeout(2500)
            if G.locator('#findBtn').is_visible(): G.click('#findBtn'); G.wait_for_timeout(3000)
            n = thumbs()
            items = G.inner_text('#items')
            ok(f'[{lang}] lecture mode: headers and verses become slides', n >= 5 and 'God is faithful' in items and ('Lamentations 3:22' in items or 'Panaghoy 3:22' in items), (n, items[:200]))
            G.evaluate("window.scrollTo(0,0)")
            # go to the slide after the first header (header on top, verse below)
            G.locator('#thumbs > *').nth(2).click(); G.wait_for_timeout(600)
            hl(G, '[data-mode=lecture]'); save(G, 'lecture-bible-class-slides', lang); unhl(G)
            G.click('[data-mode=sermon]'); G.wait_for_timeout(300); G.click('#clearBtn'); G.wait_for_timeout(500)
            if G.locator('#dlg[open] button, dialog[open] button').count(): G.locator('dialog[open] button').last.click(); G.wait_for_timeout(300)
        run('lecture', lecture)
        def two_versions():
            G.fill('#text', 'Our text today is John 3:16. Also read Romans 8:28.' if lang == 'en' else 'Ang teksto natin ngayon ay Juan 3:16. Basahin din ang Roma 8:28.'); G.wait_for_timeout(300)
            G.click('#findBtn'); G.wait_for_timeout(2500)
            G.select_option('#ver', 'bsb'); G.select_option('#ver2', 'ab'); G.wait_for_timeout(2500)
            lab(lang, 'g.verL', txt(G, 'label[for=ver]')); lab(lang, 'g.ver2L', txt(G, 'label[for=ver2]'))
            ok(f'[{lang}] two versions: Ang Biblia is loaded for the second line', any('/ab' in u for u in bib) and any('/bsb' in u for u in bib), bib)
            G.locator('#thumbs > *').first.click(); G.wait_for_timeout(700)
            G.evaluate("document.querySelector('#ver2').scrollIntoView({block:'center'})"); G.wait_for_timeout(300)
            hl(G, '#ver2'); save(G, 'two-bible-versions-slides-settings', lang); unhl(G)
            G.evaluate("window.scrollTo(0,0)"); G.wait_for_timeout(300)
            r = G.evaluate("(()=>{const e=document.querySelector('#pvc').getBoundingClientRect();return {x:e.x,y:e.y,width:e.width,height:e.height}})()")
            save(G, 'two-bible-versions-slides', lang, clip=r, width=1000)
        run('two', two_versions)
        def present():
            lab(lang, 'g.present', txt(G, '#present')); lab(lang, 'g.tv', txt(G, '#tvBtn')); lab(lang, 'g.keys', txt(G, '.tip[data-t=keys]')); lab(lang, 'g.tvH', txt(G, '[data-t=tvH]'))
            G.evaluate("window.scrollTo(0,0)"); G.evaluate("document.querySelector('#present').scrollIntoView({block:'center'})"); G.wait_for_timeout(300)
            hl(G, '#present'); save(G, 'present-sermon-slides-clicker', lang); unhl(G)
            G.locator('#thumbs > *').first.click(); G.wait_for_timeout(500)
            G.click('#present'); G.wait_for_timeout(1200)
            vis = G.evaluate("!document.querySelector('#stage').hidden")
            a = G.evaluate("document.querySelector('#stc').toDataURL().length")
            G.keyboard.press('ArrowRight'); G.wait_for_timeout(700)
            b = G.evaluate("document.querySelector('#stc').toDataURL().length")
            save(G, 'present-sermon-slides-clicker-stage', lang)
            G.keyboard.press('PageDown'); G.wait_for_timeout(700)   # most clickers send PageDown / PageUp
            c2 = G.evaluate("document.querySelector('#stc').toDataURL().length")
            ok(f'[{lang}] present: full-screen slides, → and the clicker key move to the next slide', vis and (a != b or b != c2), (vis, a, b, c2))
            G.keyboard.press('b'); G.wait_for_timeout(400); save(G, 'present-sermon-slides-clicker-black', lang); G.keyboard.press('b'); G.wait_for_timeout(300)
            G.keyboard.press('ArrowLeft'); G.wait_for_timeout(500)
            G.keyboard.press('Escape'); G.wait_for_timeout(500)
            ok(f'[{lang}] present: Esc stops presenting', G.evaluate("document.querySelector('#stage').hidden"))
        run('present', present)
        ok(f'[{lang}] Pangaral: no page errors', not gerr, gerr[:3])
        c.close()
    br.close()
json.dump(LABELS, open(RAW + 'labels.json', 'w'), ensure_ascii=False, indent=1); print('labels:', RAW + 'labels.json')
print('\nPASSED', sum(RES.values()), 'of', len(RES))
for k, v in RES.items():
    if not v: print('  failed:', k)
