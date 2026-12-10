"""How-to batch for the Takda + Awitan schedule features and Awitan's chord tools: walk each task in the real apps
(local test server), check it, and save screenshots in English and Tagalog.
Run node tools/tests/server.mjs first (and a static server is not needed), then: python3 tools/howto_shots/sched_shots.py"""
import sys, os, json, time, tempfile, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from demo import *
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = ROOT + '/guides/img/howto/'; RAW = tempfile.mkdtemp() + '/'
RES = {}; LABELS = {}; ERRS = []
def ok(name, cond, info=''):
    RES[name] = bool(cond); print(('PASS ' if cond else 'FAIL ') + name + ('' if cond else '  ' + str(info)[:400]), flush=True)
def lab(lang, key, val): LABELS.setdefault(lang, {})[key] = (val or '').strip()
HL = "outline:4px solid #e0442f!important;outline-offset:3px!important;box-shadow:0 0 0 9px rgba(224,68,47,.22)!important;border-radius:10px"
def hl(p, sel):
    p.evaluate("([s,st])=>{document.querySelectorAll('[data-hl]').forEach(e=>{e.removeAttribute('data-hl');e.style.cssText=e.dataset.css0||''});const e=[...document.querySelectorAll(s)].filter(x=>x.offsetParent)[0];if(e){e.dataset.css0=e.style.cssText;e.setAttribute('data-hl','1');e.style.cssText+=';'+st}}", [sel, HL])
def unhl(p): p.evaluate("document.querySelectorAll('[data-hl]').forEach(e=>{e.removeAttribute('data-hl');e.style.cssText=e.dataset.css0||''})")
def save(p, slug, lang, clip=None, width=None):
    p.add_style_tag(content='#toast,.toast{display:none!important}'); p.wait_for_timeout(100)
    raw = RAW + f'{slug}-{lang}.png'; p.screenshot(path=raw, clip=clip)
    im = Image.open(raw).convert('RGB'); w = width or (560 if im.width <= 900 else 1100)
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(OUT + f'{slug}-{lang}.webp', 'WEBP', quality=80, method=6)
def top(p, sel): p.evaluate("s=>{const e=document.querySelector(s);e&&e.scrollIntoView({block:'start'});scrollBy(0,-70)}", sel); p.wait_for_timeout(300)
def inner(p, sel):
    try: return p.locator(sel).first.inner_text()
    except Exception: return ''
PREFS = "try{localStorage.setItem('songs-prefs',JSON.stringify({setupDone:true,mode:'%s',myName:'%s',nameAsked:1,welcome:false}));localStorage.setItem('songs-seeded','1')}catch(e){}"
def pg(c, tag):
    p = c.new_page(); p.on('pageerror', lambda e: ERRS.append(tag + ' ' + str(e))); p.on('dialog', lambda d: d.accept()); return p

with sync_playwright() as pw:
    br = pw.chromium.launch()
    for lang in ['en', 'tl']:
        t, songs = make_team('Grace Community Church')
        tkey = api(f"/api/t/{t['id']}/keys", t['key'], {'role': 'team'})['key']
        # ---------- pastor's laptop: Awitan (editor link) + Takda ----------
        cL = ctx(br, lang, mobile=False, w=1280, h=860); cL.add_init_script(PREFS % ('simple', 'Ptr. A'))
        A0 = pg(cL, 'AwL'); A0.goto(B + f"/songs/#join={t['id']}.{t['key']}"); A0.wait_for_timeout(2500)
        T = pg(cL, 'Takda'); T.goto(B + '/scheduler/'); T.wait_for_timeout(900); T.click('#smp2'); T.wait_for_timeout(400)
        T.fill('#bkName', 'Grace Worship Team'); T.locator('#bkName').blur(); T.wait_for_timeout(200)
        lab(lang, 'tk.badge0', inner(T, '#bkSt'))
        T.click('[data-v=more]'); T.wait_for_timeout(300)
        lab(lang, 'tk.moreAw', inner(T, '[data-go=awitan]'))
        T.click('[data-go=awitan]'); T.wait_for_timeout(500)
        lab(lang, 'tk.awPage0', inner(T, '#app')[:1500])
        T.select_option('#awT', t['id'])
        for _ in range(40):
            if '✅' in inner(T, '#awSt'): break
            T.wait_for_timeout(500)
        lab(lang, 'tk.awPage', inner(T, '#app')[:2500])
        ok(f'[{lang}] Takda: schedule saved in the Team', '✅' in inner(T, '#awSt'))
        T.evaluate("scrollTo(0,0)"); top(T, '#app h2.sec'); hl(T, '#awT'); save(T, 'takda-save-schedule-team', lang, clip={'x': 0, 'y': 0, 'width': 1280, 'height': 640}); unhl(T)
        T.click('[data-v=sched]'); T.wait_for_timeout(500); lab(lang, 'tk.badge', inner(T, '#bkSt'))
        ok(f'[{lang}] Takda: the badge under the name says saved in the Team', '☁' in inner(T, '#bkSt'), inner(T, '#bkSt'))
        T.evaluate("scrollTo(0,0)"); hl(T, '#bkSt'); save(T, 'takda-save-schedule-team-badge', lang, clip={'x': 0, 'y': 0, 'width': 1280, 'height': 430}); unhl(T)
        D0 = T.evaluate('Takda.data'); s0 = D0['scheds'][0]; rows = [r for r in s0['rows'] if not r.get('text')]
        r0 = rows[0]; me = [e['n'] for e in (r0['cells'].get(s0['cols'][0]['id']) or []) if e and e.get('n')][0]
        # Draft and Publish
        T.click('[data-v=more]'); T.click('[data-go=awitan]'); T.wait_for_timeout(400)
        T.check('[name=awPub][value=manual]'); T.wait_for_timeout(3000)
        lab(lang, 'tk.pubOpts', T.evaluate("[...document.querySelectorAll('[name=awPub]')].map(i=>i.closest('label').innerText.trim()).join(' | ')"))
        lab(lang, 'tk.grp', T.evaluate("(()=>{const i=document.getElementById('awGrp');return i?i.closest('label').innerText.trim():''})()"))
        lab(lang, 'tk.btns', T.evaluate("[...document.querySelectorAll('#app .acts button, #app .acts a')].map(b=>b.innerText.trim()).join(' | ')"))
        T.click('[data-v=sched]'); T.locator('.cell').nth(1).click(); T.wait_for_timeout(300)
        lab(lang, 'tk.cellDlg', inner(T, '#dlg')[:600])
        T.fill('#otherN', 'Bro. Mark'); T.click('#otherB'); T.wait_for_timeout(3500)
        ok(f'[{lang}] Draft: bar says the team does not see it yet', T.locator('.pubbar').count() == 1)
        lab(lang, 'tk.pubbar', inner(T, '.pubbar')); lab(lang, 'tk.badgeDraft', inner(T, '#bkSt'))
        T.evaluate("scrollTo(0,0)"); hl(T, '.pubbar'); save(T, 'takda-draft-publish', lang, clip={'x': 0, 'y': 0, 'width': 1280, 'height': 560}); unhl(T)
        T.click('.pubbar [data-pub]'); T.wait_for_function("!document.querySelector('.pubbar')", timeout=15000)
        ok(f'[{lang}] Publish: the draft bar goes away', True)
        T.click('[data-v=more]'); T.click('[data-go=awitan]'); T.wait_for_timeout(300); T.click('#awHist'); T.wait_for_selector('#hl [data-hv]', timeout=10000)
        lab(lang, 'tk.hist', inner(T, '#dlg')[:800]); ok(f'[{lang}] Earlier versions listed', T.locator('#hl [data-hv]').count() >= 1)
        save(T, 'takda-draft-publish-history', lang); T.keyboard.press('Escape'); T.wait_for_timeout(300)
        T.check('[name=awPub][value=auto]'); T.wait_for_timeout(2500)
        # Open from Team on a second editor device
        cE = ctx(br, lang, mobile=False, w=1280, h=860); cE.add_init_script(PREFS % ('simple', 'Ptr. A'))
        AE = pg(cE, 'AwE'); AE.goto(B + f"/songs/#join={t['id']}.{t['key']}"); AE.wait_for_timeout(2500)
        E = pg(cE, 'TakdaE'); E.goto(B + '/scheduler/'); E.wait_for_timeout(800)
        lab(lang, 'tk.bkCl', inner(E, '#bkCl'))
        E.click('#bkCl'); E.wait_for_selector('#cl [data-cl]', timeout=10000); lab(lang, 'tk.clDlg', inner(E, '#dlg')[:500])
        ok(f'[{lang}] Open from Team lists the schedule', 'Grace Worship Team' in inner(E, '#cl'))
        save(E, 'takda-save-schedule-team-open', lang)
        E.locator('#cl [data-cl]').first.click(); E.wait_for_timeout(1000)
        ok(f'[{lang}] Opened on the second device', E.locator('#bkName').input_value() == 'Grace Worship Team')
        # ---------- Awitan, editor phone: a lineup on a schedule date ----------
        cP = ctx(br, lang); cP.add_init_script(PREFS % ('simple', 'Ptr. A'))
        P = pg(cP, 'AwP'); P.goto(B + f"/songs/#join={t['id']}.{t['key']}"); P.wait_for_timeout(3000)
        P.evaluate("(d)=>{const id='sv1';D.sets[id]={id,name:'Sunday Service',date:d,items:[{song:'h00'},{song:'h01'},{song:'h02'}],updated:now()};touch('set',id);go('#/set/'+id)}", r0['date'])
        P.wait_for_selector('#crew', timeout=20000); P.wait_for_timeout(600)
        lab(lang, 'aw.crew', inner(P, '#crew')[:900])
        lab(lang, 'aw.crewBtns', P.evaluate("[...document.querySelectorAll('#crew button, #crew a')].map(b=>(b.dataset.act||'a')+':'+b.innerText.trim()).join(' | ')"))
        ok(f'[{lang}] Lineup shows who is serving', me in inner(P, '#crew'))
        ok(f'[{lang}] Editor sees Edit in Takda', P.locator('#crew a[href*="/scheduler/#team="]').count() == 1)
        P.evaluate("document.querySelectorAll('#crew details').forEach(d=>d.open=true);const c=document.getElementById('crew');if(c.tagName==='DETAILS')c.open=true"); P.wait_for_timeout(300)
        lab(lang, 'aw.crewOpen', inner(P, '#crew')[:900])
        top(P, '#crew'); hl(P, '#crew'); save(P, 'who-is-serving-lineup', lang); unhl(P)
        # Announce this lineup
        P.evaluate("window.__c='';navigator.clipboard.writeText=async s=>{window.__c=s}")
        lab(lang, 'aw.annBtn', inner(P, 'main [data-act=ann]'))
        P.locator('main [data-act=ann]').first.click(); P.wait_for_selector('dialog[open]', timeout=8000); P.wait_for_timeout(2500)
        lab(lang, 'aw.annDlg', inner(P, 'dialog[open]')[:1500])
        lab(lang, 'aw.annCtl', P.evaluate("[...document.querySelectorAll('dialog[open] label, dialog[open] button, dialog[open] a')].map(x=>x.innerText.trim()).join(' | ')"))
        msg = P.evaluate("(()=>{const t=document.querySelector('dialog[open] textarea');return t?t.value:''})()"); lab(lang, 'aw.annMsg', msg[:1200])
        ok(f'[{lang}] Announce: message has the songs, who is serving and a link', 'Amazing Grace' in msg and me in msg and '/songs/' in msg, msg[:300])
        save(P, 'announce-new-lineup', lang)
        P.keyboard.press('Escape'); P.wait_for_timeout(400)
        P.evaluate("window.__c='';navigator.clipboard.writeText=async s=>{window.__c=s}"); P.evaluate("document.querySelector('[data-act=crewtext]').click()"); P.wait_for_timeout(400)
        cp = P.evaluate('window.__c') or ''; lab(lang, 'aw.crewCopy', cp[:400]); ok(f'[{lang}] Copy who is serving gives text for the chat', me in cp, cp[:100])
        # ---------- worship team member phone: This is me, My schedule, Full schedule, calendar ----------
        cM = ctx(br, lang); cM.add_init_script(PREFS % ('simple', ''))
        M = pg(cM, 'AwM'); M.goto(B + f"/songs/#join={t['id']}.{tkey}"); M.wait_for_timeout(3000)
        M.goto(B + '/songs/#/sets'); M.wait_for_selector('#crewme', timeout=20000); M.wait_for_timeout(500)
        lab(lang, 'aw.mine0', inner(M, '.mine')[:400])
        lab(lang, 'aw.mineOpts', M.evaluate("[...document.querySelectorAll('#crewme option')].slice(0,3).map(o=>o.text).join(' | ')"))
        top(M, '.mine'); hl(M, '#crewme'); save(M, 'my-schedule-this-is-me', lang); unhl(M)
        M.select_option('#crewme', me); M.wait_for_timeout(800)
        lab(lang, 'aw.mineClosed', inner(M, 'details.mine summary'))
        if not M.evaluate("document.querySelector('details.mine').open"): M.click('details.mine summary'); M.wait_for_timeout(400)
        M.wait_for_selector('details.mine .minel li', timeout=8000)
        lab(lang, 'aw.mine', inner(M, 'details.mine')[:700])
        lab(lang, 'aw.mineBtns', M.evaluate("[...document.querySelectorAll('.mine button, .mine a')].map(b=>(b.dataset.act||b.getAttribute('href')||'')+':'+b.innerText.trim()).join(' | ')"))
        ok(f'[{lang}] My schedule lists my dates', me in inner(M, 'details.mine'))
        top(M, '.mine'); save(M, 'my-schedule-this-is-me-list', lang)
        M.goto(B + '/songs/#/set/sv1'); M.wait_for_selector('#crew mark.me', timeout=15000); M.wait_for_timeout(400)
        lab(lang, 'aw.crewMe', inner(M, '#crew summary'))
        ok(f'[{lang}] My name is highlighted in the lineup', M.locator('#crew mark.me').count() >= 1)
        ok(f'[{lang}] Members get no Edit in Takda', M.locator('#crew a[href*="/scheduler/#team="]').count() == 0)
        M.goto(B + '/songs/#/sets'); M.wait_for_selector('a[href="#/crew"]'); lab(lang, 'aw.fullBtn', inner(M, 'a[href="#/crew"]'))
        M.click('a[href="#/crew"]'); M.wait_for_selector('.fullday'); M.wait_for_timeout(500)
        lab(lang, 'aw.full', inner(M, '#v')[:900])
        lab(lang, 'aw.fullBtns', M.evaluate("[...document.querySelectorAll('[data-cv]')].map(b=>b.dataset.cv+':'+b.innerText.trim()).join(' | ')"))
        ok(f'[{lang}] Full schedule shows dates', M.locator('.fullday').count() >= 4)
        M.evaluate('scrollTo(0,0)'); save(M, 'full-schedule-awitan', lang)
        M.click('[data-cv=mine]'); M.wait_for_timeout(300); ok(f'[{lang}] Only mine filters', M.locator('.fullday').count() == M.locator('.fullday.minec').count() >= 1)
        M.click('[data-cv=mine]')
        M.goto(B + '/songs/#/sets'); M.wait_for_selector('details.mine'); M.wait_for_timeout(500)
        if not M.evaluate("document.querySelector('details.mine').open"): M.click('details.mine summary'); M.wait_for_timeout(400)
        M.wait_for_selector('[data-act=crewcal]'); lab(lang, 'aw.calBtn', inner(M, '[data-act=crewcal]'))
        M.click('[data-act=crewcal]'); M.wait_for_selector('#dlg a[href*="calendar.google.com"]', timeout=10000); M.wait_for_timeout(400)
        lab(lang, 'aw.calDlg', inner(M, '#dlg')[:900])
        lab(lang, 'aw.calBtns', M.evaluate("[...document.querySelectorAll('#dlg a, #dlg button')].map(b=>b.innerText.trim()+' -> '+(b.getAttribute('href')||'').slice(0,30)).join(' | ')"))
        wc = M.locator('#dlg a[href^="webcal:"]').get_attribute('href')
        ics = urllib.request.urlopen(wc.replace('webcal:', 'http:').replace('songs-api.dunong.org', 'localhost:8800')).read().decode()
        ok(f'[{lang}] Calendar link has my dates with a 3-day reminder', 'BEGIN:VEVENT' in ics and 'TRIGGER:-P3D' in ics)
        save(M, 'add-serving-dates-calendar', lang); M.keyboard.press('Escape')
        # ---------- chord tools (Full mode) ----------
        cC = ctx(br, lang); cC.add_init_script(PREFS % ('full', 'Ptr. A'))
        C = pg(cC, 'AwC'); C.goto(B + f"/songs/#join={t['id']}.{t['key']}"); C.wait_for_timeout(3000)
        C.goto(B + '/songs/#/song/h00'); C.wait_for_timeout(1200)
        lab(lang, 'aw.tools', C.evaluate("[...document.querySelectorAll('main [data-act], main select, main label')].filter(x=>x.offsetParent).map(x=>(x.dataset.act||x.tagName)+':'+(x.innerText||x.title||x.getAttribute('aria-label')||'').trim().slice(0,40)).join(' | ')"))
        C.select_option('main select[data-act=capo]', '2'); C.wait_for_timeout(600)
        lab(lang, 'aw.capoLine', C.evaluate("(()=>{const e=[...document.querySelectorAll('main *')].find(x=>x.children.length<3&&/chord shapes/.test(x.textContent||''));return e?(e.closest('p,div,span')||e).textContent:''})()"))
        C.click('main [data-act=diag]'); C.wait_for_timeout(600)
        lab(lang, 'aw.diag', C.evaluate("[...document.querySelectorAll('main [data-act=inst], main [data-inst], main select')].map(x=>x.innerText||x.value).join(' | ')"))
        ok(f'[{lang}] Chord diagrams show', C.locator('main svg').count() >= 2)
        C.evaluate('scrollTo(0,0)'); save(C, 'chord-diagrams-numbers-capo', lang)
        C.click('main [data-act=nums]'); C.wait_for_timeout(400); lab(lang, 'aw.nums', C.locator('main').inner_text()[:300])
        for c in (cL, cE, cP, cM, cC): c.close()
    br.close()
json.dump(LABELS, open(RAW + 'labels.json', 'w'), ensure_ascii=False, indent=1)
print('labels:', RAW + 'labels.json'); print('page errors:', ERRS[:5])
print('PASSED', sum(RES.values()), 'of', len(RES))
