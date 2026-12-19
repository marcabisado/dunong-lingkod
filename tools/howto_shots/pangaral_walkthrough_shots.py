"""Screenshots for the Pangaral walkthroughs (tools/pangaral_walkthrough_guides.py).
Run node tools/tests/server.mjs first, then: python3 tools/howto_shots/pangaral_walkthrough_shots.py [en|tl]
The pastor uses Pangaral on a 1366×768 laptop (2× pixels); the coordinator uses Awitan on a phone; the media
volunteer sees the sermon in Awitan Presenter. Every step is checked and saved as guides/img/howto/pg-<step>-<en|tl>.webp
(laptop steps also get pg-<step>-full-<lang>.webp, the whole screen with the close-up marked)."""
import sys, os, time, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from demo import *
import demo; demo.DSF = 2
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
import docx
from docx.shared import Pt

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = ROOT + '/guides/img/howto/'; RAW = '/tmp/pg-raw/'; os.makedirs(RAW, exist_ok=True)
TMP = tempfile.mkdtemp(); RES = {}
LANGS = [a for a in sys.argv[1:] if a in ('en', 'tl')] or ['en', 'tl']
def ok(name, cond, info=''):
    RES[name] = bool(cond); print(('PASS ' if cond else 'FAIL ') + name + ('' if cond else '  ' + str(info)[:300]), flush=True)
HL = "outline:4px solid #e0442f!important;outline-offset:3px!important;box-shadow:0 0 0 9px rgba(224,68,47,.25)!important;border-radius:8px"
def mark(p, sel, nth=0):
    return p.evaluate("""([s,n,st])=>{const e=[...document.querySelectorAll(s)].filter(x=>x.offsetParent||x.getClientRects().length)[n];if(!e)return false;
      e.dataset.css0=e.style.cssText;e.setAttribute('data-hl','1');e.style.cssText+=';'+st;return true}""", [sel, nth, HL])
def unmark(p): p.evaluate("document.querySelectorAll('[data-hl]').forEach(e=>{e.removeAttribute('data-hl');e.style.cssText=e.dataset.css0||''})")
FIXURL = r"""()=>{document.querySelectorAll('input').forEach(i=>{if(i.value.includes('localhost:8800'))i.value=i.value.replace(/https?:\/\/localhost:8800/g,'https://agapay.dunong.org')});
  const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode())if(n.nodeValue.includes('localhost:8800'))n.nodeValue=n.nodeValue.replace(/https?:\/\/localhost:8800/g,'https://agapay.dunong.org').replace(/localhost:8800/g,'agapay.dunong.org')}"""
def shot(p, name, lang, hl=None, nth=0, width=1100, scroll=True, crop=None, block='center'):
    sels = hl if isinstance(hl, list) else ([hl] if hl else [])
    if sels and scroll:
        p.evaluate("""([s,n,b])=>{const e=[...document.querySelectorAll(s)].filter(x=>x.offsetParent||x.getClientRects().length)[n];if(e)e.scrollIntoView({block:b})}""", [sels[0], nth, block]); p.wait_for_timeout(300)
    p.evaluate(FIXURL)
    found = all(mark(p, s, nth if i == 0 else 0) for i, s in enumerate(sels)); p.wait_for_timeout(150)
    vw = p.viewport_size['width']
    if crop is None: crop = bool(sels) and vw >= 1300
    box = p.evaluate("""()=>{const r=[...document.querySelectorAll('[data-hl]')].map(e=>e.getBoundingClientRect()).filter(r=>r.width&&r.height);if(!r.length)return null;
      return [Math.min(...r.map(x=>x.left)),Math.min(...r.map(x=>x.top)),Math.max(...r.map(x=>x.right)),Math.max(...r.map(x=>x.bottom))]}""") if crop else None
    raw = RAW + f'pg-{name}-{lang}.png'; p.screenshot(path=raw); unmark(p)
    im = Image.open(raw).convert('RGB'); sc = im.width / vw
    def save(img, path, w):
        if img.width > w: img = img.resize((w, round(img.height * w / img.width)), Image.LANCZOS)
        img.save(path, 'WEBP', quality=82, method=6)
    if box:
        vh = p.viewport_size['height']; x0, y0, x1, y1 = box
        cw = max(x1 - x0 + 220, 640); ch = max(y1 - y0 + 160, cw * 0.56); cw = max(cw, ch / 0.75)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        L = min(max(0, cx - cw / 2), max(0, vw - cw)); T = min(max(0, cy - ch / 2), max(0, vh - ch)); R = min(vw, L + cw); Bt = min(vh, T + ch)
        save(im.crop((round(L * sc), round(T * sc), round(R * sc), round(Bt * sc))), OUT + f'pg-{name}-{lang}.webp', 1000)
        full = im.copy(); d = ImageDraw.Draw(full); d.rectangle((round(L * sc), round(T * sc), round(R * sc), round(Bt * sc)), outline='#e0442f', width=round(6 * sc))
        save(full, OUT + f'pg-{name}-full-{lang}.webp', 520)
    else:
        save(im, OUT + f'pg-{name}-{lang}.webp', width)
    if sels and not found: ok(f'[{lang}] {name}: highlight found', False, sels)
def tx(lang, en, tl): return en if lang == 'en' else tl
def vis(p, sel): return p.locator(sel + ':visible').count() > 0

# ---------- the pastor's files ----------
def sermon_docx(path, lang):
    d = docx.Document(); d.add_heading('Walking by Faith', 1)
    def bold(t): r = d.add_paragraph().add_run(t); r.bold = True
    bold(tx(lang, 'Faith listens to God', 'Nakikinig ang pananampalataya sa Diyos'))
    d.add_paragraph(tx(lang, 'Paul writes in Romans 10:17 that faith comes by hearing. Abraham heard God and went (Hebrews 11:8).', 'Sinabi ni Pablo sa Roma 10:17 na ang pananampalataya ay nanggagaling sa pakikinig. Nakinig si Abraham at sumunod (Hebreo 11:8).'))
    bold(tx(lang, 'Faith obeys even when it is hard', 'Sumusunod ang pananampalataya kahit mahirap'))
    d.add_paragraph(tx(lang, 'Read Juan 14:15. Love shows itself in obedience. See also James 2:17.', 'Basahin ang Juan 14:15. Makikita ang pag-ibig sa pagsunod. Tingnan din ang Santiago 2:17.'))
    bold(tx(lang, 'Faith rests in God’s promises', 'Nagpapahinga ang pananampalataya sa mga pangako ng Diyos'))
    d.add_paragraph(tx(lang, 'Romans 8:28 reminds us that all things work together for good.', 'Ipinapaalala ng Roma 8:28 na ang lahat ng bagay ay gumagawang magkakasama sa ikabubuti.'))
    d.save(path)
def lecture_docx(path, lang):
    d = docx.Document(); d.add_heading(tx(lang, 'Lesson 3: The Life of Abraham', 'Aralin 3: Ang Buhay ni Abraham'), 1)
    d.add_heading(tx(lang, '1. God calls Abraham', '1. Tinawag ng Diyos si Abraham'), 2)
    d.add_paragraph(tx(lang, 'Read Genesis 12:1. God asked Abraham to leave his country.', 'Basahin ang Genesis 12:1. Hiniling ng Diyos kay Abraham na iwan ang kanyang bayan.'))
    r = d.add_paragraph().add_run(tx(lang, 'Obedience begins with listening', 'Nagsisimula ang pagsunod sa pakikinig')); r.bold = True
    d.add_heading(tx(lang, '2. God makes a promise', '2. Nangako ang Diyos'), 2)
    d.add_paragraph(tx(lang, 'In Genesis 15:5 God shows Abraham the stars.', 'Sa Genesis 15:5, ipinakita ng Diyos kay Abraham ang mga bituin.'))
    d.add_heading(tx(lang, '3. Abraham trusts God', '3. Nagtiwala si Abraham sa Diyos'), 2)
    d.add_paragraph(tx(lang, 'Genesis 15:6 says he believed the LORD.', 'Sinasabi ng Genesis 15:6 na sumampalataya siya sa PANGINOON.'))
    d.save(path)
def own_docx(path, lang):
    d = docx.Document(); d.add_heading(tx(lang, 'The Lord Is My Shepherd', 'Ang Panginoon ang Aking Pastol'), 1)
    p = d.add_paragraph(tx(lang, 'We read Psalm 23:1 (ASV) ', 'Basahin natin ang Awit 23:1 (ASV) '))
    r = p.add_run('Jehovah is my shepherd; I shall not want.'); r.italic = True
    d.add_paragraph(tx(lang, 'And John 10:11 tells us who the Good Shepherd is.', 'At sinasabi ng Juan 10:11 kung sino ang Mabuting Pastol.'))
    d.save(path)

def make_team_nodeck(name):
    t, songs = make_team(name); now = int(time.time() * 1000) + 5
    ids = [s['id'] for s in songs]; today = time.strftime('%Y-%m-%d')
    sets = [{'id': 'set1', 'name': 'Sunday Worship', 'date': today, 'items': [{'song': ids[0]}, {'song': ids[1]}, {'song': ids[2]}, {'song': ids[3]}], 'updated': now}]
    api(f"/api/t/{t['id']}/sync", t['key'], {'since': 0, 'changes': [{'kind': 'set', 'id': 'set1', 'data': sets[0], 'updated': now},
        {'kind': 'deck', 'id': 'dk1', 'data': None, 'deleted': 1, 'updated': now}]})
    return t, songs

def pangaral(br, lang):
    c = ctx(br, lang, mobile=False, h=1150); G = c.new_page(); errs = []; G.on('pageerror', lambda e: errs.append(str(e)))
    G.goto(B + '/sermon-slides/'); G.wait_for_timeout(2500)
    if lang == 'tl': G.locator('button[data-lang=tl]').first.click(); G.wait_for_timeout(500)
    return c, G, errs

def walk(br, lang):
    S1 = TMP + f'/Walking-by-Faith-{lang}.docx'; sermon_docx(S1, lang)
    S2 = TMP + f'/Lesson-3-{lang}.docx'; lecture_docx(S2, lang)
    S3 = TMP + f'/Psalm-23-{lang}.docx'; own_docx(S3, lang)
    # ===================== 1. FIRST SERMON SLIDES =====================
    c, G, errs = pangaral(br, lang)
    shot(G, 'first-open', lang, ['[data-mode=sermon]', '#drop'], scroll=False)
    G.set_input_files('#file', S1); G.wait_for_timeout(3500)
    cnt = G.inner_text('#count') if vis(G, '#count') else ''
    ok(f'[{lang}] first: the Word file is read and verses are found', '5' in cnt, cnt)
    shot(G, 'first-found', lang, ['#drop', '#count'])
    shot(G, 'first-bold', lang, 'label:has(#boldOn)')
    G.click('#count'); G.wait_for_timeout(600)
    refs = G.evaluate("[...document.querySelectorAll('#items li input:not([type=checkbox])')].map(i=>i.value).filter(Boolean)")
    ok(f'[{lang}] first: the list shows every reference, Tagalog book names too', 'John 14:15' in refs and 'Romans 8:28' in refs, refs)
    shot(G, 'first-list', lang, '#items li:nth-child(3)', block='start')
    # untick James 2:17 (not to show it)
    G.evaluate("(()=>{const li=[...document.querySelectorAll('#items li')].find(l=>[...l.querySelectorAll('input')].some(i=>i.value==='James 2:17'));li.scrollIntoView({block:'center'});li.setAttribute('data-ja','1')})()"); G.wait_for_timeout(300)
    G.locator('[data-ja] input[type=checkbox]').first.uncheck(); G.wait_for_timeout(600)
    shot(G, 'first-untick', lang, '[data-ja] input[type=checkbox]', scroll=False)
    n0 = G.evaluate("document.querySelectorAll('#thumbs > *').length")
    G.fill('#addQ', tx(lang, 'Hebrews 11:1', 'Hebreo 11:1')); G.wait_for_timeout(200)
    shot(G, 'first-add', lang, ['#addQ', '#addBtn'])
    G.click('#addBtn'); G.wait_for_timeout(1500)
    n1 = G.evaluate("document.querySelectorAll('#thumbs > *').length")
    ok(f'[{lang}] first: added verse makes one more slide', n1 == n0 + 1, (n0, n1))
    G.evaluate("(()=>{const r=[...document.querySelectorAll('#vm input[type=radio], input[name=vm]')];const e=r[1]||r[0];if(e){e.closest('label').scrollIntoView({block:'center'})}})()"); G.wait_for_timeout(300)
    shot(G, 'first-lang', lang, '#vm, #vmL, fieldset:has(input[name=vm])', scroll=False)
    G.fill('#tSpk', 'Ptr. Ramon Cruz'); G.locator('#tSpk').dispatch_event('input'); G.wait_for_timeout(300)
    shot(G, 'first-title', lang, ['#tTitle', '#tSpk'])
    G.evaluate("(()=>{const s=[...document.querySelectorAll('summary')].find(x=>/Slide look|Itsura ng slides/.test(x.innerText));s.parentElement.open=true;s.scrollIntoView({block:'start'})})()"); G.wait_for_timeout(500)
    th = G.locator('#themes button:visible')
    if th.count() > 2: th.nth(2).click(); G.wait_for_timeout(600)
    shot(G, 'first-look', lang, '#themes', scroll=False)
    G.evaluate("window.scrollTo(0,0)"); G.wait_for_timeout(300)
    G.click('#next'); G.wait_for_timeout(500); G.click('#next'); G.wait_for_timeout(600)
    shot(G, 'first-preview', lang, ['#prev', '#next', '#thumbs'], scroll=False)
    with G.expect_download(timeout=40000) as dl: G.click('#pptx')
    pth = TMP + '/' + dl.value.suggested_filename; dl.value.save_as(pth)
    import zipfile
    try: ns = len([x for x in zipfile.ZipFile(pth).namelist() if x.startswith('ppt/slides/slide')])
    except Exception: ns = -1
    ok(f'[{lang}] first: PowerPoint downloads with all the slides', pth.endswith('.pptx') and ns >= 8, (pth, ns))
    with G.expect_download(timeout=40000) as dl2: G.click('#pdf')
    ok(f'[{lang}] first: PDF downloads', dl2.value.suggested_filename.endswith('.pdf'), dl2.value.suggested_filename)
    G.wait_for_timeout(500)
    shot(G, 'first-download', lang, ['#pptx', '#pdf'], scroll=False)
    # ===================== 3. PRESENT IT YOURSELF =====================
    G.evaluate("window.scrollTo(0,0)"); G.wait_for_timeout(200)
    shot(G, 'tv-btn', lang, ['#tvBtn', '#present'])
    with G.expect_popup() as pp: G.click('#tvBtn')
    tv = pp.value; tv.set_viewport_size({'width': 1280, 'height': 720}); tv.wait_for_timeout(1500)
    shot(tv, 'tv-window', lang, width=960, crop=False)
    G.click('#next'); G.wait_for_timeout(900)
    shot(tv, 'tv-next', lang, width=960, crop=False)
    tv.close()
    G.click('#present'); G.wait_for_timeout(1200)
    shot(G, 'tv-present', lang, width=1100, crop=False)
    G.keyboard.press('Escape'); G.wait_for_timeout(600)
    ok(f'[{lang}] tv: no page errors so far', not errs, errs[:3])
    # ===================== 2. SEND TO THE SUNDAY LINEUP =====================
    t, songs = make_team_nodeck('Grace Community Church')
    A_c = ctx(br, lang); A_c.add_init_script("try{if(!localStorage.getItem('songs-prefs'))localStorage.setItem('songs-prefs',JSON.stringify({setupDone:1,mode:'simple',myName:'Kuya Jun',nameAsked:1}))}catch(e){}")
    A_c.add_init_script("addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='#toast{display:none!important}';document.head.appendChild(s)})")
    A = A_c.new_page(); A.goto(B + f"/songs/#join={t['id']}.{t['key']}"); A.wait_for_timeout(4000)
    A.evaluate("location.hash='#/team'"); A.wait_for_timeout(2500)
    tl_link = A.get_attribute('main [data-act=kshare][data-role=team]', 'data-u') if A.locator('main [data-act=kshare][data-role=team]').count() else ''
    if not tl_link:
        mk = A.locator('main button:visible').filter(has_text=tx(lang, 'Make the link', 'Gawin ang link'))
        if mk.count(): mk.first.click(); A.wait_for_timeout(2500)
        tl_link = A.get_attribute('main [data-act=kshare][data-role=team]', 'data-u')
    ok(f'[{lang}] send: Awitan has the worship team link', tl_link and '#join=' in tl_link, tl_link)
    cp = 'main [data-act=kcopy][data-role=team], main [data-act=copyurl][data-u*="songs/#join"]'
    A.evaluate("(()=>{const b=[...document.querySelectorAll('main [data-act=kshare][data-role=team]')][0];const box=b.closest('div,section');box.scrollIntoView({block:'center'})})()"); A.wait_for_timeout(300)
    sel = 'main [data-act=kshare][data-role=team]'
    A.evaluate(f"(()=>{{const b=document.querySelector('{sel}');const r=b.parentElement;const c=[...r.parentElement.querySelectorAll('button')].find(x=>/^(Copy|Kopyahin)$/.test(x.innerText.trim()));if(c)c.setAttribute('data-cp','1')}})()")
    shot(A, 'send-awlink', lang, '[data-cp]' if A.locator('[data-cp]').count() else sel, width=560, scroll=False)
    G.click('#awBtn'); G.wait_for_timeout(1500)
    ok(f'[{lang}] send: without a team, Pangaral asks for the team link', vis(G, '#awJl'))
    G.fill('#awJl', tl_link.replace('https://agapay.dunong.org', B)); G.wait_for_timeout(200)
    shot(G, 'send-paste', lang, ['#awJl', '#awJb'])
    G.click('#awJb'); G.wait_for_timeout(3000)
    ok(f'[{lang}] send: joined, the team and lineups show', vis(G, '#awSet') and 'Sunday Worship' in G.inner_text('#awSet'), G.inner_text('#awp')[:300])
    G.select_option('#awSet', 'set1'); G.wait_for_timeout(500)
    shot(G, 'send-pick', lang, ['#awTeam', '#awSet', '#awSend'])
    G.click('#awSend'); G.wait_for_timeout(3000)
    msg = G.inner_text('#awMsg')
    ok(f'[{lang}] send: sent to the lineup', msg.strip() != '' and ('Sent' in msg or 'Naipadala' in msg or 'naipadala' in msg.lower()), msg)
    shot(G, 'send-done', lang, '#awMsg')
    # in Awitan (the coordinator's phone)
    A.evaluate("location.hash='#/set/set1'"); A.reload(); A.wait_for_timeout(4500)
    at = A.inner_text('main')
    ok(f'[{lang}] send: the sermon is in the lineup in Awitan', 'Walking by Faith' in at, at[:300])
    A.evaluate("(()=>{const l=[...document.querySelectorAll('main li, main a')].find(x=>/Walking by Faith/.test(x.innerText)&&x.tagName==='LI');if(l){l.setAttribute('data-dk','1');l.scrollIntoView({block:'center'})}})()"); A.wait_for_timeout(300)
    shot(A, 'send-awitan', lang, '[data-dk]', width=560, scroll=False)
    # in Awitan Presenter (the media volunteer's laptop)
    m = ctx(br, lang, mobile=False); M = m.new_page(); M.goto(B + f"/presenter/#join={t['id']}.{t['key']}"); M.wait_for_timeout(3500)
    if M.locator('#hOk').count(): M.click('#hOk'); M.wait_for_timeout(500)
    li = M.evaluate("(()=>{const l=[...document.querySelectorAll('#lineup li')].find(x=>/Walking by Faith/.test(x.innerText));if(!l)return -1;l.click();return +l.dataset.i})()"); M.wait_for_timeout(900)
    ok(f'[{lang}] send: the sermon is in the lineup in the Presenter', li >= 0 and M.locator('#pv .sl').count() >= 5, (li, M.locator('#pv .sl').count()))
    shot(M, 'send-presenter', lang, [f'#lineup li[data-i="{li}"]', '#pv'], scroll=False)
    m.close(); A_c.close()
    # ===================== 4. BIBLE CLASS (TEACHER) =====================
    G.click('#resetBtn') if vis(G, '#resetBtn') else None; G.wait_for_timeout(800)
    if G.locator('dialog[open] button').count(): G.locator('dialog[open] button').last.click(); G.wait_for_timeout(800)
    G.evaluate("window.scrollTo(0,0)")
    G.click('[data-mode=lecture]'); G.wait_for_timeout(600)
    shot(G, 'class-mode', lang, '[data-mode=lecture]', scroll=False)
    G.set_input_files('#file', S2); G.wait_for_timeout(3500)
    nth = G.evaluate("document.querySelectorAll('#thumbs > *').length")
    ok(f'[{lang}] class: headers, points and verses become slides', nth >= 7, nth)
    G.evaluate("window.scrollTo(0,0)"); G.wait_for_timeout(200)
    for _ in range(3): G.click('#next'); G.wait_for_timeout(350)
    shot(G, 'class-slides', lang, ['#thumbs', '#pvc, canvas'], scroll=False)
    shot(G, 'class-find', lang, 'label:has(#findV), #findVBox', block='center')
    # ===================== 5. YOUR OWN BIBLE VERSION =====================
    G.click('#resetBtn'); G.wait_for_timeout(800)
    if G.locator('dialog[open] button').count(): G.locator('dialog[open] button').last.click(); G.wait_for_timeout(800)
    G.evaluate("window.scrollTo(0,0)"); G.click('[data-mode=sermon]'); G.wait_for_timeout(300)
    G.set_input_files('#file', S3); G.wait_for_timeout(3500)
    body = G.evaluate("[...document.querySelectorAll('#items li p')].map(p=>p.innerText).join(' | ')")
    if not body: G.click('#count'); G.wait_for_timeout(500); body = G.evaluate("[...document.querySelectorAll('#items li p')].map(p=>p.innerText).join(' | ')")
    ok(f'[{lang}] own: the italic words are used for Psalm 23:1', 'Jehovah is my shepherd' in G.inner_text('body'), body[:200])
    if not vis(G, '#items li'): G.click('#count'); G.wait_for_timeout(500)
    shot(G, 'own-italic', lang, '#items li:nth-child(1)', block='start')
    G.evaluate("(()=>{const li=[...document.querySelectorAll('#items li')].find(l=>[...l.querySelectorAll('input')].some(i=>/John 10:11|Juan 10:11/.test(i.value)));const d=li&&li.querySelector('details');if(d){d.open=true;d.scrollIntoView({block:'center'});li.setAttribute('data-jn','1')}})()"); G.wait_for_timeout(400)
    shot(G, 'own-text', lang, '[data-jn] details', scroll=False)
    G.evaluate("(()=>{const s=[...document.querySelectorAll('summary')].find(x=>/own Bible version|Sarili mong Bible/.test(x.innerText));if(s){s.parentElement.open=true;s.scrollIntoView({block:'center'})}})()"); G.wait_for_timeout(400)
    G.fill('#ownName', 'ASV'); G.locator('#ownName').dispatch_event('input')
    G.fill('#ownCredit', tx(lang, 'American Standard Version (1901), public domain.', 'American Standard Version (1901), public domain.')); G.locator('#ownCredit').dispatch_event('input'); G.wait_for_timeout(600)
    shot(G, 'own-version', lang, ['#ownName', '#ownCredit'])
    G.evaluate("window.scrollTo(0,0)"); G.wait_for_timeout(200)
    last = G.evaluate("document.querySelectorAll('#thumbs > *').length") - 1
    G.locator('#thumbs > *').nth(last).click(); G.wait_for_timeout(700)
    shot(G, 'own-scripture', lang, ['#thumbs > *:last-child', '#pvc, canvas'], scroll=False)
    ok(f'[{lang}] no page errors', not errs, errs[:3])
    c.close()

with sync_playwright() as pw:
    br = pw.chromium.launch()
    for lang in LANGS:
        try: walk(br, lang)
        except Exception as e:
            import traceback; traceback.print_exc(); ok(f'[{lang}] walk (crashed)', False, str(e)[:900])
    br.close()
print('\nPASSED', sum(RES.values()), 'of', len(RES))
for k, v in RES.items():
    if not v: print('  failed:', k)
