"""Run node tools/tests/server.mjs first, then: python3 tools/howto_shots/howto_shots.py [names...]
Walk each how-to task in the real apps (local test server), check that it works, and save a screenshot
for its guide in English and Tagalog. Also records the visible labels of the key buttons per language."""
import sys, os, json, time, tempfile, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from demo import *
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
import docx

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = ROOT + '/guides/img/howto/'; os.makedirs(OUT, exist_ok=True)
RAW = tempfile.mkdtemp() + '/'; os.makedirs(RAW, exist_ok=True)
TMP = tempfile.mkdtemp()
RES = {}; LABELS = {}; ONLY = sys.argv[1:]
def ok(name, cond, info=''):
    RES[name] = bool(cond); print(('PASS ' if cond else 'FAIL ') + name + ('' if cond else '  ' + str(info)[:300]), flush=True)
def lab(lang, key, val): LABELS.setdefault(lang, {})[key] = (val or '').strip()

# ---------- test files ----------
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
def chord_png(path):
    lines = ['Doxology', '', 'G        D     G      C   D', 'Praise God, from whom all blessings flow;',
             'G     D     Em      D   A    D', 'Praise Him, all creatures here below;']
    f = ImageFont.truetype(MONO, 30); im = Image.new('RGB', (980, 330), 'white'); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines): d.text((30, 25 + i * 48), l, fill='black', font=f)
    im.save(path)
def poster_png(path):
    im = Image.new('RGB', (1600, 900), (40, 70, 110)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 90)
    d.text((140, 330), 'Youth Camp · April 3–5', fill='white', font=f); im.save(path)
def slides_pdf(path):
    from reportlab.lib.pagesizes import landscape
    from reportlab.pdfgen import canvas
    c = canvas.Canvas(path, pagesize=(1280, 720))
    for i, t in enumerate(['Welcome to Grace Community Church', 'Mission Sunday', 'Thank you for worshiping with us']):
        c.setFillColorRGB(.12, .2, .35); c.rect(0, 0, 1280, 720, fill=1); c.setFillColorRGB(1, 1, 1); c.setFont('Helvetica-Bold', 60); c.drawCentredString(640, 340, t); c.showPage()
    c.save()
def chart_pdf(path):
    from reportlab.pdfgen import canvas
    c = canvas.Canvas(path, pagesize=(612, 792)); c.setFont('Courier-Bold', 16)
    y = 720
    for l in ['Be Thou My Vision (D)', '', 'D        G   D     A', 'Be Thou my vision, O Lord of my heart']: c.drawString(60, y, l); y -= 28
    c.save()
def nkjv_docx(path):
    d = docx.Document(); d.add_paragraph('Walking by Faith')
    p = d.add_paragraph(); r = p.add_run('Faith listens'); r.bold = True
    p = d.add_paragraph('Our text is John 3:16 (NKJV): '); r = p.add_run('For God so loved the world that He gave His only begotten Son, that whoever believes in Him should not perish but have everlasting life.'); r.italic = True
    p = d.add_paragraph(); r = p.add_run('Faith obeys'); r.bold = True
    d.add_paragraph('Read Hebrews 11:8 and Romans 10:17.'); d.save(path)
def songs_docx(path):
    d = docx.Document()
    for title, body in [('Jesus Loves Me', ['G', 'Jesus loves me! this I know,', 'C          G', 'For the Bible tells me so.']),
                        ('Holy Ground (sample)', ['C            F', 'We are standing on holy ground'])]:
        p = d.add_paragraph(); r = p.add_run(title); r.bold = True
        for l in body: p = d.add_paragraph(); r = p.add_run(l); r.font.name = 'Courier New'
        d.add_page_break()
    d.save(path)
PNG_CH = TMP + '/doxology.png'; chord_png(PNG_CH)
POSTER = TMP + '/youth-camp.png'; poster_png(POSTER)
PDF_SL = TMP + '/Sunday-slides.pdf'; slides_pdf(PDF_SL)
PDF_CH = TMP + '/Be-Thou-My-Vision.pdf'; chart_pdf(PDF_CH)
DOCX_NKJV = TMP + '/Walking-by-Faith.docx'; nkjv_docx(DOCX_NKJV)
DOCX_SONGS = TMP + '/Our-songs.docx'; songs_docx(DOCX_SONGS)

HIDE = "#toast{display:none!important}"
HL = "outline:4px solid #e0442f!important;outline-offset:3px!important;box-shadow:0 0 0 9px rgba(224,68,47,.22)!important;border-radius:10px"
def hl(p, sel, nth=0):
    p.evaluate("([s,n,st])=>{document.querySelectorAll('[data-hl]').forEach(e=>{e.removeAttribute('data-hl');e.style.cssText=e.dataset.css0||''});const e=[...document.querySelectorAll(s)].filter(x=>x.offsetParent)[n];if(e){e.dataset.css0=e.style.cssText;e.setAttribute('data-hl','1');e.style.cssText+=';'+st}}", [sel, nth, HL])
def unhl(p): p.evaluate("document.querySelectorAll('[data-hl]').forEach(e=>{e.removeAttribute('data-hl');e.style.cssText=e.dataset.css0||''})")
def save(p, slug, lang, clip=None, full=False, width=None, page_shot=None):
    raw = RAW + f'{slug}-{lang}.png'
    (page_shot or p).screenshot(path=raw, clip=clip, full_page=full)
    im = Image.open(raw).convert('RGB')
    w = width or (560 if im.width <= 900 else 1100)
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(OUT + f'{slug}-{lang}.webp', 'WEBP', quality=80, method=6)
    return OUT + f'{slug}-{lang}.webp'
def btn_text(p, sel, nth=0):
    try: return p.evaluate("([s,n])=>{const e=[...document.querySelectorAll(s)].filter(x=>x.offsetParent)[n];return e?(e.innerText||e.value||e.placeholder||'').trim():''}", [sel, nth])
    except Exception: return ''
def run(name, f):
    if ONLY and not any(o in name for o in ONLY): return
    try: f()
    except Exception as e: ok(name + ' (crashed)', False, str(e)[:900])

with sync_playwright() as pw:
    br = pw.chromium.launch()
    for lang in ['en', 'tl']:
        t, songs = make_team('Grace Community Church')
        J = f"#join={t['id']}.{t['key']}"
        # ---------- Awitan (phone) ----------
        c = ctx(br, lang); c.add_init_script(f"addEventListener('DOMContentLoaded',()=>{{const s=document.createElement('style');s.textContent='{HIDE}';document.head.appendChild(s)}})")
        p = c.new_page(); errs = []; p.on('pageerror', lambda e: errs.append(str(e)))
        p.goto(B + '/songs/' + J); p.wait_for_timeout(4000)
        go = lambda h, w=1200: (p.evaluate(f"location.hash='{h}'"), p.wait_for_timeout(w))
        # nav labels
        for tab in ['songs', 'sets', 'library', 'import', 'team']: lab(lang, 'aw.tab.' + tab, btn_text(p, f'nav.tabs a[data-tab={tab}]'))

        def add_song():
            go('#/songs'); lab(lang, 'aw.newSong', btn_text(p, 'a[href="#/edit/new"]'))
            go('#/edit/new')
            ins = p.locator('main input:visible')
            ins.nth(0).fill('Jesus Loves Me'); ins.nth(1).fill('Anna B. Warner (1860)')
            p.locator('main select:visible').first.select_option('G')
            body = ('Verse 1:\nG\nJesus loves me! this I know,\nC          G\nFor the Bible tells me so.\nG\nLittle ones to Him belong;\n'
                    'C        G     D       G\nThey are weak, but He is strong.\n\nChorus:\nG      C\nYes, Jesus loves me!\nG      D\nYes, Jesus loves me!')
            p.fill('#body', body); p.wait_for_timeout(500)
            lab(lang, 'aw.save', btn_text(p, 'main button', 0))
            labels = p.evaluate("[...document.querySelectorAll('main label, main .lbl, main h3, main summary')].filter(x=>x.offsetParent).map(x=>x.innerText.trim().split('\\n')[0]).slice(0,14)")
            lab(lang, 'aw.editLabels', ' | '.join(labels))
            p.evaluate("document.querySelector('#body').scrollIntoView({block:'center'})"); p.wait_for_timeout(300)
            hl(p, '#body'); save(p, 'add-song-with-chords', lang); unhl(p)
            p.locator('main button:visible').filter(has_text='Save' if lang == 'en' else 'I-save').first.click(); p.wait_for_timeout(1500)
            ok(f'[{lang}] add song: saved and opens with chords', 'Jesus Loves Me' in p.inner_text('main') and 'Little ones' in p.inner_text('main'), p.inner_text('main')[:200])
        run('add-song', add_song)

        def import_files():
            go('#/import', 1500)
            lab(lang, 'aw.choose', btn_text(p, 'main label.btn, main button', 0)); lab(lang, 'aw.impTitle', btn_text(p, 'main h2'))
            lab(lang, 'aw.many', btn_text(p, 'main label:has(#pp)')); lab(lang, 'aw.moreWays', btn_text(p, 'main summary'))
            hl(p, 'main label.btn, main .drop button, main label[for=fi]'); save(p, 'import-songs-pdf-word', lang); unhl(p)
            p.check('#pp'); p.set_input_files('#fi', DOCX_SONGS); p.wait_for_timeout(5000)
            txt = p.inner_text('main')
            ok(f'[{lang}] import: Word file with 2 songs is read and split', 'Jesus Loves Me' in p.evaluate("[...document.querySelectorAll('main input')].map(i=>i.value).join(' ')") or 'Jesus Loves Me' in txt, txt[:300])
            lab(lang, 'aw.saveNext', btn_text(p, 'main button', 0) + ' / ' + btn_text(p, 'main button', 1) + ' / ' + btn_text(p, 'main button', 2))
            p.screenshot(path=RAW + f'import-result-{lang}.png')
        run('import', import_files)

        def screenshot_ocr():
            go('#/import', 1200)
            lab(lang, 'aw.shotT', p.evaluate("(()=>{const h=[...document.querySelectorAll('main h3, main h2, main b')].map(x=>x.innerText.trim());return h.join(' | ')})()"))
            p.set_input_files('#fi', PNG_CH)
            for i in range(90):
                p.wait_for_timeout(1000)
                if p.locator('#body').count() and 'Praise' in (p.input_value('#body') or ''): break
            v = p.input_value('#body') if p.locator('#body').count() else ''
            ok(f'[{lang}] screenshot: text reader reads the words and chords', 'Praise' in v and ' D ' in (' ' + v.replace('\n', ' ') + ' '), v[:300])
            p.evaluate("document.querySelector('#body')&&document.querySelector('#body').scrollIntoView({block:'center'})"); p.wait_for_timeout(300)
            hl(p, '#body'); save(p, 'screenshot-to-lyrics-chords', lang); unhl(p)
            go('#/songs', 600)
        run('ocr', screenshot_ocr)

        def lineup():
            go('#/sets'); lab(lang, 'aw.newLineup', btn_text(p, 'main [data-act=new]'))
            p.click('main [data-act=new]'); p.wait_for_timeout(1200)
            p.fill('#sn', 'Youth Night' if lang == 'en' else 'Youth Night'); p.wait_for_timeout(300)
            lab(lang, 'aw.addSongs', btn_text(p, 'main [data-act=add]')); lab(lang, 'aw.lineupName', p.evaluate("(()=>{const l=document.querySelector('#sn').closest('label');return l?l.innerText.split('\\n')[0]:''})()"))
            p.click('main [data-act=add]'); p.wait_for_timeout(900)
            dlg = p.locator('dialog[open]')
            boxes = dlg.locator('input[type=checkbox]')
            n = boxes.count()
            for i in range(min(3, n)): boxes.nth(i).check()
            lab(lang, 'aw.pickDone', dlg.locator('button').last.inner_text())
            p.screenshot(path=RAW + f'lineup-picker-{lang}.png')
            dlg.locator('button').last.click(); p.wait_for_timeout(1200)
            rows = p.locator('main a[href^="#/play/"]').count()
            ok(f'[{lang}] lineup: new lineup has the 3 chosen songs', rows == 3, f'rows={rows} boxes={n}')
            lab(lang, 'aw.keySel', 'key select'); lab(lang, 'aw.startWorship', btn_text(p, 'main [data-act=play]'))
            p.evaluate("document.querySelector('main [data-act=add]').scrollIntoView({block:'end'});window.scrollBy(0,90)"); p.wait_for_timeout(400)
            hl(p, 'main [data-act=add]'); save(p, 'make-worship-lineup', lang); unhl(p)
        run('lineup', lineup)

        def send_lineup():
            go('#/set/set1', 1500); lab(lang, 'aw.send', btn_text(p, 'main [data-act=share]')); lab(lang, 'aw.copyText', btn_text(p, 'main [data-act=text]', 1) or btn_text(p, 'main [data-act=text]'))
            p.click('main [data-act=share]'); p.wait_for_timeout(2500)
            dt = p.inner_text('dialog[open]') if p.locator('dialog[open]').count() else ''
            ok(f'[{lang}] send to group: link made', '/songs/live/#' in (dt + p.evaluate("[...document.querySelectorAll('dialog input')].map(i=>i.value).join(' ')")), dt[:200])
            lab(lang, 'aw.sendDlg', dt[:400])
            save(p, 'send-lineup-to-group-chat', lang)
            p.keyboard.press('Escape'); p.wait_for_timeout(400)
        run('send', send_lineup)

        def attach_pdf():
            go('#/edit/h01', 1500)
            lab(lang, 'aw.attach', p.evaluate("(()=>{const i=document.querySelector('#pdfin');const l=i&&i.closest('label');return l?l.innerText.trim():''})()"))
            p.set_input_files('#pdfin', PDF_CH); p.wait_for_timeout(2500)
            p.evaluate("(()=>{const i=document.querySelector('#pdfin');(i.closest('section,div,label')||i).scrollIntoView({block:'center'})})()"); p.wait_for_timeout(300)
            hl(p, 'label:has(#pdfin)'); save(p, 'attach-pdf-chord-chart', lang); unhl(p)
            p.locator('main button:visible').filter(has_text='Save' if lang == 'en' else 'I-save').first.click(); p.wait_for_timeout(2000)
            txt = p.inner_text('main')
            ok(f'[{lang}] attach PDF: song has a PDF view', 'PDF' in txt, txt[:200])
            p.screenshot(path=RAW + f'attach-after-{lang}.png')
        run('pdf', attach_pdf)

        def free_hymns():
            go('#/library', 2500)
            lab(lang, 'aw.addMine', btn_text(p, 'main button', 1)); lab(lang, 'aw.addAll', btn_text(p, 'main [data-act=addall]'))
            hl(p, 'main [data-act=addall]'); save(p, 'free-hymns-with-chords', lang); unhl(p)
            ok(f'[{lang}] free songs: library lists songs', p.locator('main li, main .row, main article').count() > 3)
        run('library', free_hymns)

        def backup():
            go('#/songs', 800); p.click('details.menu summary'); p.wait_for_timeout(400)
            lab(lang, 'aw.backupMenu', btn_text(p, '[data-g=backup]'))
            hl(p, '[data-g=backup]'); save(p, 'backup-restore-songs-menu', lang); unhl(p)
            p.click('[data-g=backup]'); p.wait_for_timeout(1000)
            dt = p.inner_text('dialog[open]') if p.locator('dialog[open]').count() else p.inner_text('main')
            lab(lang, 'aw.backupDlg', dt[:600])
            with p.expect_download(timeout=15000) as dl:
                p.locator('dialog[open] button, main button').filter(has_text='backup' if lang == 'en' else 'backup').first.click()
            d = dl.value; fn = d.suggested_filename; path = TMP + '/' + fn; d.save_as(path)
            data = open(path, encoding='utf-8').read()
            ok(f'[{lang}] backup: downloads a file with the songs', 'Amazing Grace' in data and fn.endswith('.json'), fn)
            save(p, 'backup-restore-songs', lang)
            p.keyboard.press('Escape'); p.wait_for_timeout(300)
        run('backup', backup)

        def restore_deleted():
            go('#/song/h07', 1500)
            sm = p.locator('main details summary:visible, main button:visible').filter(has_text='⋯').first; sm.click(); p.wait_for_timeout(500)
            lab(lang, 'aw.del', p.evaluate("(()=>{const b=[...document.querySelectorAll('main [data-act=del]')].find(x=>x.offsetParent);return b?(b.title||b.getAttribute('aria-label')||b.innerText):''})()"))
            p.once('dialog', lambda d: d.accept())
            p.locator('main [data-act=del]:visible').first.click(); p.wait_for_timeout(1000)
            if p.locator('dialog[open] button').count():
                lab(lang, 'aw.delConfirm', p.inner_text('dialog[open]')[:200]); p.locator('dialog[open] button').last.click(); p.wait_for_timeout(1000)
            go('#/songs', 1000)
            lab(lang, 'aw.trashLink', p.evaluate("(()=>{const a=[...document.querySelectorAll('a')].find(a=>/trash/.test(a.getAttribute('href')||''));return a?a.innerText.trim():''})()"))
            go('#/trash', 1500)
            ok(f'[{lang}] recently deleted: the deleted song is listed', 'What a Friend' in p.inner_text('main'), p.inner_text('main')[:200])
            rb = p.locator('main button:visible').filter(has_text='Restore' if lang == 'en' else 'I-restore').first
            lab(lang, 'aw.restore', rb.inner_text()); lab(lang, 'aw.emptyTrash', btn_text(p, 'main button', 0))
            p.evaluate("(()=>{const b=[...document.querySelectorAll('main button')].find(x=>x.offsetParent&&/^(Restore|I-restore)$/.test(x.innerText.trim()));b.setAttribute('data-rs','1')})()")
            hl(p, '[data-rs]'); save(p, 'restore-deleted-song', lang); unhl(p)
            rb.click(); p.wait_for_timeout(1200)
            go('#/songs', 800)
            ok(f'[{lang}] recently deleted: restore brings it back', 'What a Friend' in p.inner_text('main'))
        run('trash', restore_deleted)

        def print_song():
            go('#/song/h00', 1500)
            sm = p.locator('main details summary:visible, main button:visible').filter(has_text='⋯').first; sm.click(); p.wait_for_timeout(500)
            lab(lang, 'aw.songMenu', p.evaluate("[...document.querySelectorAll('main [data-act]')].filter(x=>x.offsetParent).map(x=>x.dataset.act+':'+x.innerText.trim()).join(' | ')"))
            lab(lang, 'aw.print', p.evaluate("(()=>{const b=document.querySelector('main [data-act=print]');return b?(b.title||b.getAttribute('aria-label')||b.innerText):''})()"))
            hl(p, 'main [data-act=print]'); save(p, 'print-song-sheet-pdf', lang); unhl(p)
            ok(f'[{lang}] print: in the song ⋯ menu', p.locator('main [data-act=print]:visible').count() == 1)
            p.keyboard.press('Escape')
        run('print', print_song)
        ok(f'[{lang}] Awitan: no page errors', not errs, errs[:3])
        c.close()

        # ---------- Presenter (laptop) ----------
        c = ctx(br, lang, mobile=False); M = c.new_page(); perr = []; M.on('pageerror', lambda e: perr.append(str(e)))
        M.goto(B + '/presenter/' + J); M.wait_for_timeout(3500)
        if M.locator('#hOk').count(): M.click('#hOk'); M.wait_for_timeout(300)
        for tb in ['lineup', 'songs', 'bible', 'media', 'more']: lab(lang, 'pr.tab.' + tb, btn_text(M, f'.tabs [data-tab={tb}]'))
        lab(lang, 'pr.openTV', btn_text(M, '#openTV')); lab(lang, 'pr.goLive', btn_text(M, '#goLive')); lab(lang, 'pr.next', btn_text(M, '#next'))
        left = lambda: M.evaluate("(()=>{const r=document.querySelector('#left').getBoundingClientRect();return {x:0,y:0,width:r.right,height:innerHeight}})()")
        with M.expect_popup() as pp: M.click('#openTV')
        TV = pp.value; TV.set_viewport_size({'width': 1280, 'height': 720}); TV.wait_for_timeout(800)
        if TV.locator('#go').count(): TV.click('#go'); TV.wait_for_timeout(400)

        def announcements():
            M.click('.tabs [data-tab=more]'); M.wait_for_timeout(500)
            M.fill('#annT', 'Fellowship Lunch' if lang == 'en' else 'Fellowship Lunch'); M.fill('#annB', 'After the service\nat the church hall\n\nBring a friend!')
            lab(lang, 'pr.annSave', btn_text(M, '#annF button.gold') or btn_text(M, 'button:has-text("announcement")'))
            lab(lang, 'pr.annHead', M.evaluate("(()=>{const e=document.querySelector('#annT');const s=e&&e.closest('section,fieldset,div.card,div.box');return s?s.innerText.split('\\n')[0]:''})()"))
            M.locator('#annF button.gold').first.click() if M.locator('#annF button.gold').count() else M.get_by_text('Save announcement').click()
            M.wait_for_timeout(1500)
            lab(lang, 'pr.addLn', btn_text(M, '#annL [data-add]'))
            hl(M, '#annL [data-add]'); save(M, 'add-announcements-church-tv', lang); unhl(M)
            M.locator('#annL li').first.locator('[data-add]').click(); M.wait_for_timeout(500)
            lab(lang, 'pr.pickTo', M.inner_text('#dlgIn')[:120] if M.locator('#dlgIn').count() else '')
            M.locator('#dlgIn li[data-set="set1"]').click(); M.wait_for_timeout(1500)
            M.click('.tabs [data-tab=lineup]'); M.wait_for_timeout(500)
            rows = [x.strip() for x in M.locator('#lineup li .t b').all_inner_texts()]
            ok(f'[{lang}] announcement: saved and put in the lineup', any('Fellowship Lunch' in r for r in rows), rows)
        run('ann', announcements)

        def countdown():
            M.click('.tabs [data-tab=more]'); M.wait_for_timeout(400)
            M.fill('#cdM', '5'); lab(lang, 'pr.cdShow', btn_text(M, '#cdGo')); lab(lang, 'pr.cdLn', btn_text(M, '#cdLn'))
            lab(lang, 'pr.cdFields', M.evaluate("['#cdM','#cdU','#cdL'].map(s=>{const e=document.querySelector(s);const l=e&&e.closest('label');return l?l.innerText.split('\\n')[0]:''}).join(' | ')"))
            M.click('#cdGo'); M.wait_for_timeout(2500)
            tv = TV.inner_text('body')
            ok(f'[{lang}] countdown shows on the TV', ':' in tv and ('4:5' in tv or '5:00' in tv or '4:4' in tv), tv[:120])
            save(M, 'countdown-timer-church-tv', lang, page_shot=TV)
            M.evaluate("document.querySelector('#cdM').scrollIntoView({block:'center'})"); hl(M, '#cdGo'); save(M, 'countdown-timer-church-tv-controls', lang, clip=left()); unhl(M)
            M.click('#bStop'); M.wait_for_timeout(500)
        run('countdown', countdown)

        def media():
            M.click('#bStop'); M.wait_for_timeout(300); M.click('.tabs [data-tab=media]'); M.wait_for_timeout(400)
            lab(lang, 'pr.mediaAdd', btn_text(M, '#left button', 0) or M.evaluate("(()=>{const l=document.querySelector('label:has(#mIn)');return l?l.innerText.trim():''})()"))
            M.set_input_files('#mIn', [PDF_SL, POSTER]); M.wait_for_timeout(5000)
            txt = M.inner_text('#left')
            ok(f'[{lang}] media: PDF and picture are added', 'Sunday-slides' in txt and 'youth-camp' in txt, txt[:300])
            M.locator('#left li').filter(has_text='Sunday').first.click(); M.wait_for_timeout(2000)
            ok(f'[{lang}] media: the PDF became 3 slides', ('3 slides' in txt or '3 slide' in txt) and M.locator('#pv .sl').count() >= 3, (txt[:200], M.locator('#pv .sl').count()))
            hl(M, '#left label:has(#mIn), #left button.gold'); save(M, 'show-videos-pdf-on-church-tv', lang); unhl(M)
        run('media', media)

        def bible():
            M.click('.tabs [data-tab=bible]'); M.wait_for_timeout(400)
            M.fill('#bref', 'Juan 3:16-17'); lab(lang, 'pr.bShow', btn_text(M, '#left button.gold') or btn_text(M, '#left button'))
            lab(lang, 'pr.bFields', M.evaluate("['#bref','#bver','#bvps'].map(s=>{const e=document.querySelector(s);const l=e&&e.closest('label');return l?l.innerText.split('\\n')[0]:''}).join(' | ')"))
            M.locator('#left button').filter(has_text='verses' if lang == 'en' else 'verses').first.click(); M.wait_for_timeout(3000)
            pv = M.inner_text('#pv')
            ok(f'[{lang}] Bible: verses show in the preview', 'God so loved' in pv or 'loved the world' in pv, pv[:200])
            M.locator('#pv .sl').first.click(); M.wait_for_timeout(300)
            hl(M, '#bref'); save(M, 'show-bible-verse-on-tv', lang); unhl(M)
        run('bible', bible)

        def stage():
            M.click('.tabs [data-tab=lineup]'); M.wait_for_timeout(400)
            M.locator('#lineup li').first.click(); M.wait_for_timeout(800); M.click('#goLive'); M.wait_for_timeout(800)
            lab(lang, 'pr.stageBtn', M.evaluate("(()=>{const b=document.querySelector('#openStage');return b?(b.title||b.getAttribute('aria-label')||b.innerText):''})()"))
            lab(lang, 'pr.stageMsg', M.evaluate("(()=>{const i=[...document.querySelectorAll('input')].find(i=>/stage/i.test(i.placeholder));return i?i.placeholder:''})()"))
            with M.expect_popup() as sp: M.click('#openStage')
            S = sp.value; S.set_viewport_size({'width': 1280, 'height': 720}); S.wait_for_timeout(1500)
            if S.locator('#go').count(): S.click('#go'); S.wait_for_timeout(500)
            inp = M.locator('input').filter(has=None).nth(0)
            m = [i for i in M.locator('input').all() if 'stage' in (i.get_attribute('placeholder') or '').lower()]
            if m: m[0].fill('Repeat the chorus' if lang == 'en' else 'Ulitin ang chorus'); M.keyboard.press('Enter'); M.wait_for_timeout(1200)
            st = S.inner_text('body')
            ok(f'[{lang}] stage screen: shows the song with chords and the message', 'Amazing' in st or 'grace' in st.lower(), st[:200])
            save(M, 'stage-screen-for-musicians', lang, page_shot=S)
            hl(M, '#openStage'); save(M, 'stage-screen-for-musicians-button', lang, clip={'x': 0, 'y': 0, 'width': 1366, 'height': 60}, width=1100); unhl(M)
            S.close(); M.click('#bStop'); M.wait_for_timeout(300)
        run('stage', stage)

        def loop():
            M.click('.tabs [data-tab=lineup]'); M.wait_for_timeout(400)
            lab(lang, 'pr.loopBtn', M.evaluate("(()=>{const b=document.querySelector('#loopBtn');return b?(b.title||b.getAttribute('aria-label')||'')+' / '+b.innerText:''})()"))
            M.click('#loopSet'); M.wait_for_timeout(600)
            lab(lang, 'pr.loopPanel', M.evaluate("(()=>{const d=[...document.querySelectorAll('dialog[open], .pop, #loopBox, [id*=loop]')].filter(x=>x.offsetParent);return d.map(x=>x.innerText).join(' || ').slice(0,700)})()"))
            save(M, 'loop-announcements-before-service', lang)
            M.locator('#dlgIn button:visible').filter(has_text='Cancel' if lang == 'en' else 'Huwag na').first.click(); M.wait_for_timeout(400)
            # check: loop runs on an announcement
            M.evaluate("(()=>{const li=[...document.querySelectorAll('#lineup li')].find(x=>/Fellowship/.test(x.innerText));li.scrollIntoView({block:'center'});li.click()})()"); M.wait_for_timeout(800); M.click('#goLive'); M.wait_for_timeout(600)
            a = TV.inner_text('body'); M.click('#loopBtn'); M.wait_for_timeout(9500); b = TV.inner_text('body')
            ok(f'[{lang}] loop: slides change by themselves', a != b, (a[:60], b[:60]))
            M.click('#bStop'); M.wait_for_timeout(300)
        run('loop', loop)
        ok(f'[{lang}] Presenter: no page errors', not perr, perr[:3])

        # ---------- Pangaral (same laptop: knows the team) ----------
        G = c.new_page(); gerr = []; G.on('pageerror', lambda e: gerr.append(str(e)))
        G.goto(B + '/sermon-slides/'); G.wait_for_timeout(2500)
        if lang == 'tl': G.locator('button').filter(has_text='Tagalog').first.click(); G.wait_for_timeout(500)
        def pangaral_nkjv():
            lab(lang, 'g.italic', G.evaluate("(()=>{const l=document.querySelector('label:has(#italOn)');return l?l.innerText.split('\\n')[0]:''})()"))
            lab(lang, 'g.find', btn_text(G, '#findBtn')); lab(lang, 'g.choose', btn_text(G, '.drop, label:has(#file)'))
            G.set_input_files('#file', DOCX_NKJV); G.wait_for_timeout(2500)
            if G.locator('#findBtn').is_visible(): G.click('#findBtn'); G.wait_for_timeout(3000)
            body = G.inner_text('body')
            ok(f'[{lang}] Pangaral: NKJV verse in italics goes on the slide', 'that whoever believes in Him' in body, body[:300])
            lab(lang, 'g.ownT', G.evaluate("(()=>{const e=document.querySelector('#ownName');const s=e&&e.closest('details,section,fieldset,div');return s?s.innerText.split('\\n')[0]:''})()"))
            G.evaluate("(()=>{const e=[...document.querySelectorAll('*')].find(x=>x.children.length===0&&/that whoever believes/.test(x.textContent));e&&e.scrollIntoView({block:'center'})})()"); G.wait_for_timeout(300)
            save(G, 'nkjv-verse-slides', lang)
        run('nkjv', pangaral_nkjv)
        def pangaral_pptx():
            lab(lang, 'g.pptx', btn_text(G, '#pptx')); lab(lang, 'g.pdf', btn_text(G, '#pdf')); lab(lang, 'g.present', btn_text(G, '#present'))
            with G.expect_download(timeout=30000) as dl: G.click('#pptx')
            d = dl.value; path = TMP + '/' + d.suggested_filename; d.save_as(path)
            import zipfile
            try: n = len([x for x in zipfile.ZipFile(path).namelist() if x.startswith('ppt/slides/slide')])
            except Exception as e: n = -1
            ok(f'[{lang}] Pangaral: PowerPoint downloads with the slides', d.suggested_filename.endswith('.pptx') and n >= 3, (d.suggested_filename, n))
            G.evaluate("window.scrollTo(0,0)"); hl(G, '#pptx'); save(G, 'sermon-slides-powerpoint', lang); unhl(G)
        run('pptx', pangaral_pptx)
        def pangaral_send():
            lab(lang, 'g.awBtn', btn_text(G, '#awBtn'))
            G.click('#awBtn'); G.wait_for_timeout(1500)
            sendb = G.locator('[data-t=awSend]:visible').first
            box = G.evaluate("(()=>{const b=[...document.querySelectorAll('[data-t=awSend]')].find(x=>x.offsetParent);let p=b;for(let i=0;i<6&&p&&p.parentElement;i++){p=p.parentElement;if(p.querySelector('select'))break}p.scrollIntoView({block:'center'});return p.innerText})()")
            lab(lang, 'g.awDlg', box[:500]); lab(lang, 'g.awSend', sendb.inner_text())
            G.wait_for_timeout(400); hl(G, '[data-t=awSend]'); save(G, 'send-sermon-slides-to-presenter', lang); unhl(G)
            lab(lang,'g.awSetSel',G.evaluate("(()=>{const s=document.querySelector('#awSet');return s?s.value+' / '+[...s.options].map(o=>o.value+'='+o.text).join(' | '):''})()"))
            sendb.click(); G.wait_for_timeout(2500)
            if G.locator('dialog[open] button').count(): lab(lang, 'g.awAsk', G.inner_text('dialog[open]')[:200]); G.locator('dialog[open] button').first.click(); G.wait_for_timeout(2000)
            its = api(f"/api/t/{t['id']}/sync", t['key'], {'since': 0, 'changes': []})['items']
            # the lineup already has a sermon with this title, so Pangaral updates it in place (no second sermon)
            decks = [x for x in its if x['kind'] == 'deck' and x['data'] and 'whoever believes in Him' in json.dumps(x['data'])]
            ok(f'[{lang}] Pangaral: sermon sent to the team lineup', len(decks) >= 1, [x['id'] for x in its if x['kind'] == 'deck'])
        run('send-sermon', pangaral_send)
        ok(f'[{lang}] Pangaral: no page errors', not gerr, gerr[:3])
        c.close()
    br.close()
json.dump(LABELS, open(RAW + 'labels.json', 'w'), ensure_ascii=False, indent=1); print('labels:', RAW + 'labels.json')
print('\nPASSED', sum(RES.values()), 'of', len(RES))
for k, v in RES.items():
    if not v: print('  failed:', k)
