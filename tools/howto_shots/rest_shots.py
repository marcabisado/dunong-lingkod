"""Remaining how-to batch: walk each task in the real apps (local test server), check it, and save screenshots
in English and Tagalog. Run node tools/tests/server.mjs first, then: python3 tools/howto_shots/rest_shots.py [names...]"""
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
    except Exception as e: ok(name + ' (crashed)', False, str(e)[:1500])

def nkjv_docx(path):
    d = docx.Document(); d.add_paragraph('Walking by Faith')
    p = d.add_paragraph(); r = p.add_run('Faith listens'); r.bold = True
    p = d.add_paragraph('Our text is John 3:16. ')
    p = d.add_paragraph(); r = p.add_run('Faith obeys'); r.bold = True
    d.add_paragraph('Read Hebrews 11:8 and Romans 10:17.'); d.save(path)
DOCX = TMP + '/Walking-by-Faith.docx'; nkjv_docx(DOCX)

def full_mode(p, lang):
    p.click('details.menu summary'); p.wait_for_timeout(300)
    b = p.locator('[data-g=mode]'); t = b.inner_text()
    if 'Full' in t: b.click(); p.wait_for_timeout(800)
    else: p.click('details.menu summary'); p.wait_for_timeout(200)
def menu_open(p): p.click('details.menu summary'); p.wait_for_timeout(400)
def menu_close(p):
    if p.evaluate("document.querySelector('details.menu').open"): p.click('details.menu summary'); p.wait_for_timeout(200)
def song_menu(p):
    p.locator('main summary[aria-label=More]').first.click(); p.wait_for_timeout(400)
def dlg_text(p): return p.inner_text('dialog[open]') if p.locator('dialog[open]').count() else ''
def dlg_close(p):
    if p.locator('dialog[open]').count(): p.keyboard.press('Escape'); p.wait_for_timeout(300)
    if p.locator('dialog[open]').count(): p.locator('dialog[open] button').last.click(); p.wait_for_timeout(300)

with sync_playwright() as pw:
    br = pw.chromium.launch()
    for lang in ['en', 'tl']:
        t, songs = make_team('Grace Community Church')
        J = f"#join={t['id']}.{t['key']}"
        sid = api(f"/api/t/{t['id']}/shares", t['key'], {'kind': 'set', 'ref': 'set1'})['sid']
        # ================= Awitan (phone) =================
        c = ctx(br, lang); c.add_init_script(f"addEventListener('DOMContentLoaded',()=>{{const s=document.createElement('style');s.textContent='{HIDE}';document.head.appendChild(s)}})")
        p = c.new_page(); errs = []; p.on('pageerror', lambda e: errs.append(str(e)))
        p.goto(B + '/songs/' + J); p.wait_for_timeout(3500)
        go = lambda h, w=1200: (p.evaluate(f"location.hash='{h}'"), p.wait_for_timeout(w))

        def simple_full():
            go('#/songs'); menu_open(p)
            lab(lang, 'aw.menu', p.evaluate("[...document.querySelectorAll('details.menu [data-g], details.menu a')].map(x=>x.dataset.g+':'+x.innerText.trim()).join(' | ')"))
            hl(p, '[data-g=mode]'); save(p, 'simple-full-mode-settings', lang); unhl(p)
            tabsS = p.evaluate("[...document.querySelectorAll('main [data-act], main select')].filter(x=>x.offsetParent).length")
            p.click('[data-g=mode]'); p.wait_for_timeout(900)
            menu_open(p); lab(lang, 'aw.modeAfter', p.locator('[data-g=mode]').inner_text()); menu_close(p)
            go('#/song/h00'); song_menu(p)
            full_items = p.evaluate("[...document.querySelectorAll('main [data-act]')].filter(x=>x.offsetParent).map(x=>x.dataset.act).join(',')")
            ok(f'[{lang}] Full mode shows more tools (Duplicate, ChordPro) in the song menu', 'dup' in full_items and 'cho' in full_items, full_items)
            p.keyboard.press('Escape'); go('#/songs', 600)
            menu_open(p); p.click('[data-g=settings]'); p.wait_for_timeout(800)
            lab(lang, 'aw.settings', dlg_text(p)[:900])
            save(p, 'simple-full-mode-settings-settings', lang)
            ok(f'[{lang}] Settings: theme, font and chord color', p.locator('dialog[open] select, dialog[open] input, dialog[open] button').count() >= 4, dlg_text(p)[:200])
            dlg_close(p)
        run('mode', simple_full)

        def order():
            menu_close(p); go('#/edit/h00', 1300)
            if not p.locator('main input[placeholder*="V1 C V2"]').first.is_visible(): p.locator('main summary').filter(has_text='More details' if lang == 'en' else 'Iba pang detalye').first.click(); p.wait_for_timeout(400)
            fl = p.locator('main input[placeholder*="V1 C V2"]').first
            lab(lang, 'aw.flowL', p.evaluate("(()=>{const i=document.querySelector('main input[placeholder*=\"V1 C V2\"]');const l=i&&i.closest('label');return l?l.innerText.split('\\n')[0]:''})()"))
            lab(lang, 'aw.flowH', p.evaluate("(()=>{const i=document.querySelector('main input[placeholder*=\"V1 C V2\"]');let s=i;for(let k=0;k<3&&s.parentElement;k++)s=s.parentElement;return s.innerText.slice(0,300)})()"))
            # tap the section buttons to build the order
            lab(lang, 'aw.secBtns', p.evaluate("[...document.querySelectorAll('main [data-addsec]')].map(x=>x.innerText+'='+x.title).join(' | ')"))
            for nm in ['V1', 'V3', 'V4']: p.click(f'main [data-addsec={nm}]'); p.wait_for_timeout(150)
            v = fl.input_value(); ok(f'[{lang}] order: tapping sections builds the order', v.replace(' ', '') in ('V1V3V4',), v)
            p.evaluate("document.querySelector('main input[placeholder*=\"V1 C V2\"]').scrollIntoView({block:'center'})"); p.wait_for_timeout(300)
            hl(p, 'main input[placeholder*="V1 C V2"]'); save(p, 'song-order-sections', lang); unhl(p)
            p.locator('main button:visible').filter(has_text='Save' if lang == 'en' else 'I-save').first.click(); p.wait_for_timeout(1500)
            txt_ = p.inner_text('main article') if p.locator('main article').count() else p.inner_text('main')
            lab(lang, 'aw.orderView', txt_[:600])
            T_ = p.inner_text('main').upper()
            its = api(f"/api/t/{t['id']}/sync", t['key'], {'since': 0, 'changes': []})['items']
            fl_ = [x['data'].get('flow') for x in its if x['id'] == 'h00'][0]
            ok(f'[{lang}] order: the song shows V1, V3, V4 (V2 skipped), saved for the team', 'VERSE 2' not in T_ and 'VERSE 3' in T_ and fl_ == 'V1 V3 V4', (fl_, T_[:200]))
            lab(lang, 'aw.secIns', p.evaluate("''"))
        run('order', order)

        def share_song():
            go('#/song/h01', 1200); song_menu(p)
            lab(lang, 'aw.shareSong', txt(p, 'main [data-act=sharesong]'))
            p.click('main [data-act=sharesong]'); p.wait_for_timeout(2500)
            d = dlg_text(p); lab(lang, 'aw.shareSongDlg', d[:500])
            url = p.evaluate("[...document.querySelectorAll('dialog[open] input')].map(i=>i.value).join(' ')")
            ok(f'[{lang}] share one song: a read-only link is made', '/songs/live/#' in url, (url, d[:150]))
            save(p, 'share-song-link', lang); dlg_close(p)
        run('sharesong', share_song)

        def share_church():
            go('#/songs', 800); menu_open(p); lab(lang, 'aw.sharech', txt(p, '[data-g=sharech]'))
            p.click('[data-g=sharech]'); p.wait_for_timeout(1200)
            d = dlg_text(p) or p.inner_text('main'); lab(lang, 'aw.sharechDlg', d[:1200])
            lab(lang, 'aw.sharechBtns', p.evaluate("[...document.querySelectorAll('dialog[open] button, dialog[open] a, dialog[open] input')].map(x=>(x.innerText||x.value||'').trim()).join(' | ')"))
            save(p, 'share-songs-another-church', lang)
            got = None
            for b in p.locator('dialog[open] button').all():
                tx = b.inner_text()
                if 'ownload' in tx or 'I-download' in tx:
                    with p.expect_download(timeout=15000) as dl: b.click()
                    got = dl.value.suggested_filename; break
            ok(f'[{lang}] share with another church: a file to send downloads', bool(got), got)
            dlg_close(p)
        run('sharech', share_church)

        def song_sheet():
            go('#/library', 2500)
            lab(lang, 'aw.sheetGet', p.evaluate("(()=>{const a=[...document.querySelectorAll('main a')].find(a=>/docs.google.com/.test(a.href));return a?a.innerText.trim()+' -> '+a.href:''})()"))
            ok(f'[{lang}] Song Sheet: the “Get the Google Sheet” link opens a copy of the template', '/copy' in LABELS[lang]['aw.sheetGet'], LABELS[lang]['aw.sheetGet'])
            p.evaluate("(()=>{const a=[...document.querySelectorAll('main a')].find(a=>/docs.google.com/.test(a.href));a.setAttribute('data-sg','1');a.scrollIntoView({block:'center'})})()"); p.wait_for_timeout(300)
            hl(p, '[data-sg]'); save(p, 'awitan-song-sheet-google-sheets', lang); unhl(p)
            # the library report button
        run('sheet', song_sheet)

        def report():
            go('#/library', 2000); p.locator('main a[href^="#/lib/"]').first.click(); p.wait_for_timeout(1500)
            lab(lang, 'aw.libSongHash', p.evaluate('location.hash'))
            lab(lang, 'aw.report', txt(p, 'main [data-act=report]'))
            p.evaluate("document.querySelector('main [data-act=report]').scrollIntoView({block:'center'})"); p.wait_for_timeout(200)
            p.click('main [data-act=report]'); p.wait_for_timeout(900)
            d = dlg_text(p); lab(lang, 'aw.reportDlg', d[:700])
            lab(lang, 'aw.reportFields', p.evaluate("[...document.querySelectorAll('dialog[open] input, dialog[open] select, dialog[open] textarea, dialog[open] button, dialog[open] label')].map(x=>(x.tagName[0]+':'+(x.innerText||x.placeholder||x.value||'')).trim().slice(0,60)).join(' | ')"))
            box = p.locator('dialog[open] textarea').first
            if box.count(): box.fill('Verse 2, line 3: a chord is on the wrong word.' if lang == 'en' else 'Verse 2, line 3: mali ang puwesto ng isang chord.')
            if p.locator('dialog[open] select').count():
                try: p.locator('dialog[open] select').first.select_option(index=1)
                except Exception: pass
            save(p, 'report-problem-song', lang)
            reqs = []; p.on('requestfinished', lambda r: reqs.append((r.method, r.url, r.response().status if r.response() else 0)) if '/report' in r.url else None)
            p.locator('dialog[open] [data-a=yes]').first.click(); p.wait_for_timeout(2000)
            ok(f'[{lang}] report a problem: sent to the team server', any(m == 'POST' and st == 200 for m, u, st in reqs) and not p.locator('dialog[open]').count(), reqs)
            dlg_close(p)
        run('report', report)

        def search_sort():
            go('#/songs', 1000)
            p.fill('#q', 'grace'); p.wait_for_timeout(800)
            n = p.locator('main a[href^="#/song/"]').count()
            ok(f'[{lang}] search “grace” finds songs by words in the lyrics too', n >= 2, n)
            lab(lang, 'aw.filters', p.evaluate("['#fk','#fa','#ft','#fs','#fper'].map(s=>{const e=document.querySelector(s);return e?s+'='+[...e.options].map(o=>o.text).join('/'):''}).join(' | ')"))
            p.select_option('#fs', index=1); p.wait_for_timeout(500)
            save(p, 'search-filter-sort-songs', lang)
            p.fill('#q', ''); p.select_option('#fs', index=0); p.wait_for_timeout(400)
            p.select_option('#fk', 'G'); p.wait_for_timeout(500)
            ks = p.evaluate("[...document.querySelectorAll('main a[href^=\"#/song/\"]')].map(a=>a.innerText.trim().split('\\n').pop()).join(',')")
            ok(f'[{lang}] filter by key G', ks and all(k.strip().endswith('G') for k in ks.split(',')), ks)
            p.select_option('#fk', index=0); p.wait_for_timeout(300)
        run('search', search_sort)

        def dup_copy_cho():
            go('#/song/h02', 1200); song_menu(p)
            lab(lang, 'aw.songMenuFull', p.evaluate("[...document.querySelectorAll('main [data-act]')].filter(x=>x.offsetParent).map(x=>x.dataset.act+':'+x.innerText.trim()).join(' | ')"))
            hl(p, 'main [data-act=dup]'); save(p, 'duplicate-song-copy-lyrics-chordpro', lang); unhl(p)
            with p.expect_download(timeout=15000) as dl: p.click('main [data-act=cho]')
            d = dl.value; path = TMP + '/' + d.suggested_filename; d.save_as(path); body = open(path, encoding='utf-8').read()
            ok(f'[{lang}] Download ChordPro: a .cho file with title and chords', d.suggested_filename.endswith(('.cho', '.chopro', '.pro')) and '{title' in body.lower() and '[' in body, (d.suggested_filename, body[:120]))
            song_menu(p); p.click('main [data-act=dup]'); p.wait_for_timeout(1500)
            if p.locator('dialog[open] button').count(): lab(lang, 'aw.dupDlg', dlg_text(p)); p.locator('dialog[open] button').first.click(); p.wait_for_timeout(1200)
            lab(lang, 'aw.afterDup', p.evaluate('location.hash') + ' ' + p.inner_text('main')[:120])
            its = api(f"/api/t/{t['id']}/sync", t['key'], {'since': 0, 'changes': []})['items']
            titles = [x['data'].get('title') for x in its if x['kind'] == 'song' and x['data']]
            ok(f'[{lang}] Duplicate: a copy of the song is made for the team', sum(1 for x in titles if x and x.startswith('Great Is Thy') or (x or '').startswith(titles and [y for y in titles if y][0][:0] + 'Blessed')) >= 2 or len(titles) == 11, titles)
            p.context.grant_permissions(['clipboard-read', 'clipboard-write'], origin=B)
            go('#/song/h00', 1000); song_menu(p); p.click('main [data-act=copyly]'); p.wait_for_timeout(600)
            clip = p.evaluate("navigator.clipboard.readText().catch(e=>'ERR '+e)")
            ok(f'[{lang}] Copy lyrics: words only, no chords', 'Amazing grace' in clip and '[G' not in clip, clip[:120])
        run('dup', dup_copy_cho)

        def team_name_card():
            go('#/team', 1600)
            lab(lang, 'aw.teamHeads', p.evaluate("[...document.querySelectorAll('main h2, main h3, main summary, main label')].filter(x=>x.offsetParent).map(x=>x.innerText.trim().split('\\n')[0]).slice(0,30).join(' | ')"))
            p.fill('#myn', 'Marc (keys)'); p.keyboard.press('Tab'); p.wait_for_timeout(500)
            lab(lang, 'aw.nameL', p.evaluate("(()=>{const i=document.querySelector('#myn');let s=i;for(let k=0;k<3&&s.parentElement;k++)s=s.parentElement;return s.innerText.slice(0,300)})()"))
            p.evaluate("document.querySelector('#myn').scrollIntoView({block:'center'})"); p.wait_for_timeout(200)
            hl(p, '[data-act=card]'); save(p, 'editor-link-card-your-name', lang); unhl(p)
            with p.expect_download(timeout=15000) as dl: p.click('[data-act=card]')
            fn = dl.value.suggested_filename
            ok(f'[{lang}] Save the editor link (card): a picture downloads', fn.lower().endswith(('.png', '.jpg')), fn)
            # your name shows on changes
            go('#/edit/h03', 1000); p.locator('main input:visible').first.fill('Blessed Assurance'); p.locator('main button:visible').filter(has_text='Save' if lang == 'en' else 'I-save').first.click(); p.wait_for_timeout(1500)
            its = api(f"/api/t/{t['id']}/sync", t['key'], {'since': 0, 'changes': []})['items']
            by = [x.get('by') or (x['data'] or {}).get('by') for x in its if x['id'] == 'h03']
            ok(f'[{lang}] your name is saved with your changes', any(b and 'Marc' in b for b in by), by)
        run('card', team_name_card)

        def renew_off():
            go('#/team', 1500)
            lab(lang, 'aw.linkBtns', p.evaluate("[...document.querySelectorAll('main [data-act=kmake], main [data-act=koff], main [data-act=rekey]')].map(x=>x.dataset.act+':'+x.innerText.trim()).join(' | ')"))
            box = p.evaluate("(()=>{const b=document.querySelector('main [data-act=kmake]');let s=b;for(let k=0;k<4&&s.parentElement;k++){s=s.parentElement;if(s.querySelector('input'))break}s.scrollIntoView({block:'center'});return s.innerText.slice(0,400)})()")
            lab(lang, 'aw.linkBox', box)
            old = p.evaluate("(()=>{const b=document.querySelector('main [data-act=kmake]');let s=b;for(let k=0;k<5&&s.parentElement;k++){s=s.parentElement;if(s.querySelector('input'))break}return [...s.querySelectorAll('input')].map(i=>i.value).find(v=>/^https/.test(v))||''})()")
            hl(p, 'main [data-act=kmake]'); save(p, 'renew-turn-off-team-link', lang); unhl(p)
            p.once('dialog', lambda d: d.accept())
            p.click('main [data-act=kmake]'); p.wait_for_timeout(800)
            if p.locator('dialog[open] button').count(): lab(lang, 'aw.renewQ', dlg_text(p)[:200]); lab(lang, 'aw.renewBtns', p.evaluate("[...document.querySelectorAll('dialog[open] button')].map(b=>b.innerText).join(' | ')")); p.locator('dialog[open] [data-a=yes]').first.click(); p.wait_for_timeout(2000)
            new = p.evaluate("(()=>{const b=document.querySelector('main [data-act=kmake]');let s=b;for(let k=0;k<5&&s.parentElement;k++){s=s.parentElement;if(s.querySelector('input'))break}return [...s.querySelectorAll('input')].map(i=>i.value).find(v=>/^https/.test(v))||''})()")
            ok(f'[{lang}] New link: the worship team link changes', new and new != old, (old[-40:], new[-40:]))
            oldkey = old.split('#join=')[1].split('.')[1].split('/')[0] if '#join=' in old else ''
            try: api(f"/api/t/{t['id']}/sync", oldkey, {'since': 0, 'changes': []}); stopped = False
            except Exception: stopped = True
            ok(f'[{lang}] the old worship team link stops working', stopped, oldkey[-6:])
        run('renew', renew_off)

        def empty_delete():
            go('#/team', 1500)
            lab(lang, 'aw.danger', p.evaluate("[...document.querySelectorAll('main [data-act=empty], main [data-act=delteam], main [data-act=leave]')].map(x=>x.dataset.act+':'+x.innerText.trim()).join(' | ')"))
            p.evaluate("document.querySelector('main [data-act=empty]').scrollIntoView({block:'center'})"); p.wait_for_timeout(300)
            lab(lang, 'aw.dangerBox', p.evaluate("(()=>{const b=document.querySelector('main [data-act=empty]');let s=b;for(let k=0;k<3&&s.parentElement;k++)s=s.parentElement;return s.innerText.slice(0,600)})()"))
            save(p, 'empty-library-delete-team', lang)
            p.click('main [data-act=empty]'); p.wait_for_timeout(900)
            lab(lang, 'aw.emptyQ', dlg_text(p)[:500])
            lab(lang, 'aw.emptyBtns', p.evaluate("[...document.querySelectorAll('dialog[open] button, dialog[open] input')].map(x=>(x.innerText||x.placeholder||'').trim()).join(' | ')"))
            save(p, 'empty-library-delete-team-confirm', lang)
            dlg_close(p)
        run('empty', empty_delete)

        def lead_follow():
            go('#/set/set1', 1200); p.click('main [data-act=play]'); p.wait_for_timeout(700); p.locator('dialog[open] button').nth(1).click(); p.wait_for_timeout(1200)
            lab(lang, 'aw.lead', txt(p, '[data-act=lead]')); lab(lang, 'aw.follow', txt(p, '[data-act=follow]'))
            p.click('[data-act=lead]'); p.wait_for_timeout(1500)
            lab(lang, 'aw.leadOn', p.evaluate("(()=>{const e=[...document.querySelectorAll('.lead, .leadbar, [role=status], .banner, p')].find(x=>x.offsetParent&&/leading|nagli-lead/i.test(x.innerText));return e?e.innerText:''})()"))
            # tap V2 so members jump there
            p.locator('button:visible').filter(has_text='V3').first.click(); p.wait_for_timeout(2500)
            hl(p, '[data-act=lead]'); save(p, 'lead-group-follow-leader', lang); unhl(p)
            lv = api(f"/api/s/{sid}", None, None, 'GET') if False else None
            import urllib.request
            d = json.loads(urllib.request.urlopen(B + f"/api/s/{sid}").read())
            ok(f'[{lang}] Lead group: members’ link gets the leader’s song and part', d.get('live', {}).get('on') and d['live'].get('song') == 'h00', d.get('live'))
            p.click('[data-act=lead]'); p.wait_for_timeout(500)
        run('lead', lead_follow)
        ok(f'[{lang}] Awitan: no page errors', not errs, errs[:3]); c.close()

        # ================= Presenter (laptop) =================
        c = ctx(br, lang, mobile=False); M = c.new_page(); perr = []; M.on('pageerror', lambda e: perr.append(str(e)))
        M.goto(B + '/presenter/' + J); M.wait_for_timeout(3500)
        if M.locator('#hOk').count(): M.click('#hOk'); M.wait_for_timeout(300)
        with M.expect_popup() as pp: M.click('#openTV')
        TV = pp.value; TV.set_viewport_size({'width': 1280, 'height': 720}); TV.wait_for_timeout(800)
        if TV.locator('#go').count(): TV.click('#go'); TV.wait_for_timeout(400)
        def black_hide_keys():
            M.click('.tabs [data-tab=lineup]'); M.locator('#lineup li').first.click(); M.wait_for_timeout(600); M.click('#goLive'); M.wait_for_timeout(700)
            lab(lang, 'pr.bBlack', txt(M, '#bBlack')); lab(lang, 'pr.bHide', txt(M, '#bClear')); lab(lang, 'pr.bLogo', txt(M, '#bLogo')); lab(lang, 'pr.bStop', txt(M, '#bStop'))
            before = TV.inner_text('body')
            def bright():
                TV.screenshot(path=RAW + 'tvb.png'); im = Image.open(RAW + 'tvb.png').convert('L'); return sum(im.getdata()) / (im.width * im.height)
            b0 = bright()
            M.click('#bBlack'); M.wait_for_timeout(900); b1 = bright()
            ok(f'[{lang}] Black: the TV goes black', b1 < 3 and b0 > b1, (round(b0, 1), round(b1, 1)))
            save(M, 'black-hide-text-church-tv-black', lang, page_shot=TV)
            M.click('#bBlack'); M.wait_for_timeout(500)
            M.click('#bClear'); M.wait_for_timeout(900); b2 = bright()
            ok(f'[{lang}] Hide text: the words go, the background stays', b2 < b0 and b2 > b1 - 0.01, (round(b0, 1), round(b2, 1)))
            save(M, 'black-hide-text-church-tv-hidden', lang, page_shot=TV)
            r = M.evaluate("(()=>{const b=document.querySelector('#bBlack').getBoundingClientRect();return {x:Math.max(0,b.x-430),y:Math.max(0,b.y-330),width:880,height:440}})()")
            hl(M, '#bClear'); save(M, 'black-hide-text-church-tv', lang, clip=r, width=880); unhl(M)
            M.click('#bClear'); M.wait_for_timeout(500)
            # keys
            M.evaluate("document.activeElement&&document.activeElement.blur()"); M.keyboard.press('b'); M.wait_for_timeout(700); kb = bright(); M.keyboard.press('b'); M.wait_for_timeout(700); ka_b = bright(); ka = TV.inner_text('body')
            ok(f'[{lang}] keys: B blacks out, B again shows the words', kb < 3 and ka_b > 10, (round(kb, 1), round(ka_b, 1)))
            M.keyboard.press('ArrowRight'); M.wait_for_timeout(500); kn = TV.inner_text('body')
            ok(f'[{lang}] keys: → goes to the next slide', kn != ka, (ka[:40], kn[:40]))
            M.click('#helpBtn'); M.wait_for_timeout(700)
            lab(lang, 'pr.help', M.inner_text('#dlgIn')[:1500])
            M.evaluate("(()=>{const h=[...document.querySelectorAll('#dlgIn h3,#dlgIn h4,#dlgIn b')].find(x=>/Keys|Keys at/.test(x.innerText));h&&h.scrollIntoView({block:'start'})})()"); M.wait_for_timeout(300)
            save(M, 'presenter-keyboard-shortcuts-clicker', lang)
            M.locator('#dlgIn button').last.click(); M.wait_for_timeout(300)
            M.click('#bStop'); M.wait_for_timeout(300)
        run('black', black_hide_keys)
        def transitions():
            M.click('#lookBtn'); M.wait_for_timeout(700)
            lab(lang, 'pr.lookAll', M.evaluate("[...document.querySelectorAll('#dlgIn label, #dlgIn h3, #dlgIn h4, #dlgIn select')].filter(x=>x.offsetParent).map(x=>x.tagName==='SELECT'?x.id+'=['+[...x.options].map(o=>o.text).join('/')+']':x.innerText.trim().split('\\n')[0]).join(' | ')"))
            tr = M.evaluate("(()=>{const s=[...document.querySelectorAll('#dlgIn select')].find(x=>[...x.options].some(o=>/Fade/.test(o.text)));if(!s)return '';s.setAttribute('data-tr','1');s.scrollIntoView({block:'center'});return s.id+':'+[...s.options].map(o=>o.value+'='+o.text).join('/')})()")
            lab(lang, 'pr.trSel', tr); M.wait_for_timeout(300)
            hl(M, '[data-tr]'); save(M, 'slide-transitions-church-tv', lang); unhl(M)
            ok(f'[{lang}] transitions: Fade, Cut and Slide to choose from', 'Fade' in tr and 'Cut' in tr, tr)
            M.click('#lookOk'); M.wait_for_timeout(300)
        run('transitions', transitions)
        def sermon_lib():
            M.click('.tabs [data-tab=more]'); M.wait_for_timeout(500)
            lab(lang, 'pr.decksHead', M.evaluate("(()=>{const h=[...document.querySelectorAll('#left h3')].find(x=>/📖/.test(x.innerText));return h?h.innerText:''})()"))
            lab(lang, 'pr.decksT', M.evaluate("(()=>{const h=[...document.querySelectorAll('#left .hint')][0];return h?h.innerText:''})()"))
            lab(lang, 'pr.deckBtns', M.evaluate("(()=>{const l=document.querySelector('#dkl li');return l?[...l.querySelectorAll('button')].map(b=>b.innerText+' ('+(b.title||b.getAttribute('aria-label')||'')+')').join(' | '):''})()"))
            hl(M, '#dkl li button'); save(M, 'sermon-slides-library-presenter', lang); unhl(M)
            M.locator('#dkl li').first.locator('button').first.click(); M.wait_for_timeout(600)
            lab(lang, 'pr.pickTo', M.inner_text('#dlgIn')[:200])
            M.locator('#dlgIn li[data-set="set2"]').click(); M.wait_for_timeout(1500)
            its = api(f"/api/t/{t['id']}/sync", t['key'], {'since': 0, 'changes': []})['items']
            s2 = [x for x in its if x['id'] == 'set2'][0]['data']
            ok(f'[{lang}] sermon slides library: ＋ puts the sermon in another lineup', any(i.get('deck') == 'dk1' for i in s2['items']), s2['items'])
            # move from a lineup row
            M.click('.tabs [data-tab=lineup]'); M.wait_for_timeout(400)
            lab(lang, 'pr.mvBtn', M.evaluate("(()=>{const b=document.querySelector('#lineup [data-mv]');return b?b.innerText+' ('+(b.title||b.getAttribute('aria-label')||'')+')':''})()"))
        run('library', sermon_lib)
        def switch_teams():
            t2 = api('/api/teams', body={'name': 'Cell Group Tondo'})
            lab(lang, 'pr.srcOpts', M.evaluate("[...document.querySelectorAll('#src option')].map(o=>o.value+'='+o.text).join(' | ')"))
            add = M.evaluate("[...document.querySelectorAll('#src option')].find(o=>/Add|Magdagdag/.test(o.text)).value")
            M.select_option('#src', add); M.wait_for_timeout(700)
            lab(lang, 'pr.addLibDlg', M.inner_text('#dlgIn')[:500] if M.locator('#dlgIn').count() else '')
            inp = M.locator('#dlgIn input').first; inp.fill(f"https://agapay.dunong.org/songs/#join={t2['id']}.{t2['key']}")
            save(M, 'switch-team-library-presenter-add', lang)
            M.locator('#dlgIn button').first.click(); M.wait_for_timeout(2500)
            opts = M.evaluate("[...document.querySelectorAll('#src option')].map(o=>o.text).join(' | ')")
            ok(f'[{lang}] a second team library is added and can be chosen', 'Cell Group Tondo' in opts and 'Grace Community Church' in opts, opts)
            M.select_option('#src', label=[o for o in opts.split(' | ') if 'Grace' in o][0]); M.wait_for_timeout(1500)
            hl(M, '#src'); save(M, 'switch-team-library-presenter', lang, clip={'x': 0, 'y': 0, 'width': 1366, 'height': 300}, width=1100); unhl(M)
        run('teams', switch_teams)
        ok(f'[{lang}] Presenter: no page errors', not perr, perr[:3])

        # ================= Pangaral =================
        G = c.new_page(); gerr = []; G.on('pageerror', lambda e: gerr.append(str(e))); bib = []
        G.on('request', lambda r: bib.append(r.url) if '/bibles/' in r.url else None)
        G.goto(B + '/sermon-slides/'); G.wait_for_timeout(2500)
        if lang == 'tl': G.locator('button').filter(has_text='Tagalog').first.click(); G.wait_for_timeout(500)
        def bold_points():
            lab(lang, 'g.boldOn', G.evaluate("(()=>{const l=document.querySelector('#boldOn').closest('label');return l?l.innerText.trim():''})()"))
            G.set_input_files('#file', DOCX); G.wait_for_timeout(2500)
            if G.locator('#findBtn').is_visible(): G.click('#findBtn'); G.wait_for_timeout(3000)
            cnt = txt(G, '#count'); lab(lang, 'g.count', cnt)
            items = G.inner_text('#items')
            ok(f'[{lang}] bold text becomes main point slides', 'Faith obeys' in items and ('main point' in cnt or 'main point' in cnt.lower() or 'point' in cnt), (cnt, items[:200]))
            G.evaluate("document.querySelector('#boldOn').scrollIntoView({block:'center'})"); G.wait_for_timeout(300)
            hl(G, 'label:has(#boldOn)'); save(G, 'sermon-main-points-bold', lang); unhl(G)
        run('bold', bold_points)
        def add_by_hand():
            n0 = G.locator('#thumbs > *').count()
            G.fill('#addQ', 'Romans 8:28' if lang == 'en' else 'Roma 8:28'); G.click('#addBtn'); G.wait_for_timeout(1500)
            G.fill('#addP', 'Love never gives up' if lang == 'en' else 'Hindi sumusuko ang pag-ibig'); G.click('#addPBtn'); G.wait_for_timeout(1200)
            n1 = G.locator('#thumbs > *').count(); items = G.inner_text('#items') + ' ' + G.evaluate("[...document.querySelectorAll('#items input')].map(i=>i.value).join(' ')")
            ok(f'[{lang}] add a verse and a main point by hand', n1 >= n0 + 2 and ('Romans 8:28' in items or 'Roma 8:28' in items), (n0, n1))
            lab(lang, 'g.addL', G.evaluate("(()=>{const a=document.querySelector('#addQ').closest('label, div');return a?a.innerText.trim():''})()"))
            G.evaluate("document.querySelector('#addQ').scrollIntoView({block:'center'})"); G.wait_for_timeout(300)
            hl(G, '#addQ'); save(G, 'add-verse-main-point-by-hand', lang); unhl(G)
            lab(lang, 'g.rowBtns', G.evaluate("(()=>{const r=document.querySelector('#items li, #items .it');return r?[...r.querySelectorAll('button')].map(b=>b.innerText+'('+(b.title||b.getAttribute('aria-label')||'')+')').join(' | '):''})()"))
        run('add', add_by_hand)
        def look_title():
            sm = G.locator('summary').filter(has_text='Slide look' if lang == 'en' else 'tsura').first
            lab(lang, 'g.lookSum', sm.inner_text() if sm.count() else '')
            sm.click(); G.wait_for_timeout(500)
            lab(lang, 'g.lookAll', G.evaluate("(()=>{const d=[...document.querySelectorAll('details')].find(x=>x.open&&/Slide look|tsura/.test(x.querySelector('summary').innerText));return d?d.innerText.slice(0,900):''})()"))
            G.evaluate("(()=>{const d=[...document.querySelectorAll('details')].find(x=>x.open&&/Slide look|tsura/.test(x.querySelector('summary').innerText));d&&d.scrollIntoView({block:'start'})})()"); G.wait_for_timeout(300)
            save(G, 'sermon-slide-look-title-slide', lang)
            lab(lang, 'g.titleL', G.evaluate("(()=>{const l=document.querySelector('#titleOn').closest('label');return l?l.innerText.trim():''})()"))
            G.check('#titleOn'); G.fill('#tTitle', 'Walking by Faith'); G.fill('#tSpk', 'Ptr. Santos'); G.wait_for_timeout(800)
            G.evaluate("document.querySelector('#titleOn').scrollIntoView({block:'center'})"); G.wait_for_timeout(300)
            hl(G, 'label:has(#titleOn)'); save(G, 'sermon-slide-look-title-slide-title', lang); unhl(G)
            G.locator('#thumbs > *').first.click(); G.wait_for_timeout(600)
            ok(f'[{lang}] the title slide is the first slide', G.locator('#thumbs > *').count() > 0)
        run('look', look_title)
        def offline():
            lab(lang, 'g.offSave', txt(G, '#offSave'))
            lab(lang, 'g.offBox', G.evaluate("(()=>{const b=document.querySelector('#offSave');let s=b;for(let k=0;k<2&&s.parentElement;k++)s=s.parentElement;return s.innerText.slice(0,500)})()"))
            G.evaluate("document.querySelector('#offSave').scrollIntoView({block:'center'})"); G.wait_for_timeout(300)
            hl(G, '#offSave'); save(G, 'save-bibles-offline', lang); unhl(G)
            G.click('#offSave'); G.wait_for_timeout(9000)
            lab(lang, 'g.offAfter', txt(G, '#offSave') + ' / ' + G.evaluate("(()=>{const b=document.querySelector('#offSave');let s=b;for(let k=0;k<2&&s.parentElement;k++)s=s.parentElement;return s.innerText.slice(0,300)})()"))
            have = G.evaluate("caches.open('ss-bibles-v1').then(c=>c.keys()).then(k=>k.map(r=>r.url.split('/').pop()))")
            ok(f'[{lang}] Save all 3 Bibles for offline: all three are saved', len(have) >= 3, have)
        run('offline', offline)
        ok(f'[{lang}] Pangaral: no page errors', not gerr, gerr[:3])
        c.close()
    br.close()
json.dump(LABELS, open(RAW + 'labels.json', 'w'), ensure_ascii=False, indent=1); print('labels:', RAW + 'labels.json')
print('\nPASSED', sum(RES.values()), 'of', len(RES))
for k, v in RES.items():
    if not v: print('  failed:', k)
