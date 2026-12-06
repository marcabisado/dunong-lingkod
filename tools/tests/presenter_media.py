"""Media tab check: PDF slides, photos, videos, PowerPoint message, delete, transitions.
Run node tools/tests/server.mjs first, then: python3 tools/tests/presenter_media.py  (CHROME=/path/to/chrome optional)"""
import os, time, tempfile, subprocess
from playwright.sync_api import sync_playwright
B = 'http://localhost:8800'; RES = []; ERRS = []
D = os.path.join(tempfile.gettempdir(), 'awitan-media-test'); os.makedirs(D, exist_ok=True)
def check(n, ok, d=''): RES.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ('' if ok else '  -> ' + str(d)[:300]), flush=True)
def step(n, f):
    try: f()
    except Exception as e: check(n + ' (crashed)', False, repr(e)[:300])
def wait_for(f, t=10, iv=0.2):
    end = time.time() + t
    while time.time() < end:
        try:
            v = f()
            if v: return v
        except Exception: pass
        time.sleep(iv)
    return None

# test files
def make_files():
    from reportlab.pdfgen import canvas
    c = canvas.Canvas(D + '/sermon.pdf', pagesize=(960, 540))
    for t in ['The Good Shepherd', '1. He knows us', '2. He leads us', '3. He gave His life']:
        c.setFillColorRGB(.05, .1, .2); c.rect(0, 0, 960, 540, fill=1, stroke=0); c.setFillColorRGB(1, 1, 1); c.setFont('Helvetica-Bold', 54); c.drawCentredString(480, 270, t); c.showPage()
    c.save()
    from PIL import Image
    Image.new('RGB', (1200, 800), (30, 120, 60)).save(D + '/poster1.jpg'); Image.new('RGB', (800, 1200), (120, 30, 60)).save(D + '/poster2.jpg')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', 'testsrc=size=1280x720:rate=25', '-f', 'lavfi', '-i', 'sine=frequency=440', '-t', '6',
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', D + '/clip.mp4'], check=True)
    open(D + '/broken.mp4', 'w').write('not a video'); open(D + '/sermon.pptx', 'w').write('PK fake')
make_files()
CHROME = os.environ.get('CHROME')

def run(policy_flag):
    with sync_playwright() as pw:
        args = ['--autoplay-policy=no-user-gesture-required'] if policy_flag else []
        br = pw.chromium.launch(**({'executable_path': CHROME} if CHROME else {}), args=args)
        c = br.new_context(viewport={'width': 1440, 'height': 900})
        if not policy_flag:  # act like a browser that blocks sound until someone clicks in the window
            c.add_init_script("""(()=>{let g=false;addEventListener('pointerdown',()=>g=true,true);const op=HTMLMediaElement.prototype.play;
              HTMLMediaElement.prototype.play=function(){if(location.pathname.startsWith('/presenter/screen')&&!this.muted&&!g)return Promise.reject(new DOMException('blocked','NotAllowedError'));return op.call(this)}})()""")
        M = c.new_page(); M.on('pageerror', lambda e: ERRS.append('OP ' + str(e)))
        M.goto(B + '/presenter/'); M.wait_for_timeout(1200)
        if M.locator('#hOk').count(): M.click('#hOk')
        M.click('.tabs [data-tab=media]')
        S = {}
        def tv():
            with M.expect_popup() as p: M.click('#openTV')
            S['tv'] = p.value; S['tv'].on('pageerror', lambda e: ERRS.append('TV ' + str(e))); S['tv'].set_viewport_size({'width': 1280, 'height': 720}); S['tv'].wait_for_timeout(700)
            if policy_flag: S['tv'].click('#go')
            with M.expect_popup() as p: M.click('#openStage')
            S['st'] = p.value; S['st'].set_viewport_size({'width': 1000, 'height': 600}); S['st'].wait_for_timeout(500)
        step('open screens', tv)
        T = S['tv']
        if not policy_flag:
            # sound blocked until someone clicks the TV window
            M.set_input_files('#mIn', D + '/clip.mp4'); wait_for(lambda: M.locator('#mlist li').count() == 1, 15)
            M.locator('#mlist li [data-go]').first.click()
            ok = wait_for(lambda: 'without sound' in M.locator('#toast').inner_text() or 'Walang tunog' in M.locator('#toast').inner_text(), 6)
            check('No click yet: video plays muted and the operator is told', ok and T.evaluate("(()=>{const l=document.querySelectorAll('.aw-layer');const v=l[l.length-1]&&l[l.length-1].querySelector('video');return v?v.muted:null})()"), M.locator('#toast').inner_text())
            T.click('#go'); T.wait_for_timeout(500)
            check('One click on the TV window turns the sound on', T.evaluate("(()=>{const l=document.querySelectorAll('.aw-layer');const v=l[l.length-1]&&l[l.length-1].querySelector('video');return v?v.muted:null})()") is False)
            br.close(); return

        def pdf():
            M.set_input_files('#mIn', D + '/sermon.pdf')
            ok = wait_for(lambda: M.locator('#mlist li').count() == 1, 20)
            check('PDF added', ok)
            check('PDF item says 4 slides', '4 slides' in M.locator('#mlist li').first.inner_text(), M.locator('#mlist li').first.inner_text())
            check('PDF preview: 4 slide pictures', M.locator('#pv .sl img').count() == 4, M.locator('#pv .sl').count())
            M.locator('#pv .sl[data-i="0"]').click(); M.wait_for_timeout(800)
            src = T.locator('.aw-layer').last.locator('img').get_attribute('src') or ''
            check('PDF slide on TV', src.startswith('blob:'), src)
            w = T.evaluate("(()=>{const i=document.querySelectorAll('.aw-layer');const im=i[i.length-1].querySelector('img');return [im.naturalWidth,im.naturalHeight]})()")
            check('PDF page made at TV size (1920×1080)', w == [1920, 1080], w)
            stt = S['st'].locator('.aw-stage').inner_text()
            check('Stage shows the slide picture and next slide', S['st'].locator('.aw-st-img').count() == 1 and 'Slide 2/4' in stt, stt[-80:])
            M.keyboard.press('ArrowRight'); M.wait_for_timeout(500)
            check('Arrow moves to slide 2', M.locator('#lv .sl.cur').get_attribute('data-i') == '1')
        step('pdf', pdf)

        def transitions():
            M.click('#lookBtn'); M.wait_for_timeout(300)
            M.select_option('#dlgIn [data-k=trans]', 'slide'); M.select_option('#dlgIn [data-k=speed]', 'slow'); M.click('#lookOk')
            M.keyboard.press('ArrowRight'); M.wait_for_timeout(120)
            n = T.locator('.aw-layer').count(); tf = T.evaluate("getComputedStyle(document.querySelectorAll('.aw-layer')[0]).transform")
            check('Slide transition: old and new slide move together', n == 2 and tf != 'none', (n, tf))
            T.wait_for_timeout(1000); check('Slide transition ends with one slide', T.locator('.aw-layer').count() == 1)
            M.keyboard.press('ArrowLeft'); M.wait_for_timeout(120)
            tf2 = T.evaluate("(()=>{const l=document.querySelectorAll('.aw-layer');return getComputedStyle(l[l.length-1]).transform})()")
            check('Going back slides in from the left', tf2 != 'none' and '-' in tf2, tf2)
            T.wait_for_timeout(900)
            M.click('#lookBtn'); M.select_option('#dlgIn [data-k=trans]', 'cut'); M.click('#lookOk')
            M.keyboard.press('ArrowRight'); M.wait_for_timeout(60)
            check('Cut: changes at once', T.locator('.aw-layer').count() == 1)
            M.click('#lookBtn'); M.select_option('#dlgIn [data-k=trans]', 'fade'); M.select_option('#dlgIn [data-k=speed]', 'normal'); M.click('#lookOk')
            M.keyboard.press('ArrowRight'); M.wait_for_timeout(100)
            op = T.evaluate("(()=>{const l=document.querySelectorAll('.aw-layer');return l.length>1?getComputedStyle(l[0]).opacity:'one'})()")
            check('Fade: old slide fading out', op != 'one' and float(op) < 1, op)
        step('transitions', transitions)

        def photos():
            M.set_input_files('#mIn', [D + '/poster1.jpg', D + '/poster2.jpg'])
            ok = wait_for(lambda: M.locator('#mlist li').count() == 2, 10)
            check('Two photos make one item', ok and '2 photos' in M.locator('#mlist li').first.inner_text(), M.locator('#mlist').inner_text())
            check('Photo item has 2 slides', M.locator('#pv .sl').count() == 2)
            M.locator('#pv .sl[data-i="1"]').click(); M.wait_for_timeout(500)
            check('Portrait photo fits the TV (contain)', T.evaluate("getComputedStyle(document.querySelectorAll('.aw-layer')[document.querySelectorAll('.aw-layer').length-1].querySelector('img')).objectFit") == 'contain')
        step('photos', photos)

        def video():
            M.set_input_files('#mIn', D + '/clip.mp4')
            ok = wait_for(lambda: M.locator('#mlist li').count() == 3, 15)
            check('Video added with length', ok and '0:06' in M.locator('#mlist li').first.inner_text(), M.locator('#mlist li').first.inner_text())
            M.locator('#mlist li').first.locator('[data-go]').click(); M.wait_for_timeout(1500)
            vt = lambda: T.evaluate("(()=>{const l=document.querySelectorAll('.aw-layer');const v=l[l.length-1].querySelector('video');return v?{t:v.currentTime,p:v.paused,m:v.muted,vol:v.volume,loop:v.loop}:null})()")
            v = vt(); check('Video plays on the TV with sound', v and v['t'] > 0.3 and not v['p'] and not v['m'], v)
            check('Small copy on the laptop is muted', M.evaluate("(()=>{const l=document.querySelectorAll('#mirror .aw-layer');const v=l[l.length-1].querySelector('video');return v&&v.muted})()"))
            check('Video controls shown', M.locator('#vbar').is_visible())
            ok = wait_for(lambda: '/ 0:06' in M.locator('#vTime').inner_text(), 3)
            check('Controls show time from the TV', ok, M.locator('#vTime').inner_text())
            M.click('#vPlay'); M.wait_for_timeout(500); check('Pause', vt()['p'])
            M.locator('body').click(position={'x': 700, 'y': 650}); M.keyboard.press(' '); M.wait_for_timeout(500); check('Space plays', not vt()['p'])
            M.click('#vRestart'); M.wait_for_timeout(300); check('From the start', vt()['t'] < 1)
            M.evaluate("(()=>{const s=document.getElementById('vSeek');s.value=4;s.dispatchEvent(new Event('change'))})()"); M.wait_for_timeout(300)
            check('Seek', vt()['t'] >= 3.9, vt())
            M.click('#vLoop'); M.wait_for_timeout(300); check('Repeat on', vt()['loop'] and M.locator('#vLoop').get_attribute('aria-pressed') == 'true')
            M.evaluate("(()=>{const s=document.getElementById('vVol');s.value=40;s.dispatchEvent(new Event('input'))})()"); M.wait_for_timeout(300)
            check('Volume', abs(vt()['vol'] - 0.4) < 0.01, vt())
            el1 = T.evaluate("(()=>{window.__v=document.querySelectorAll('.aw-layer')[document.querySelectorAll('.aw-layer').length-1].querySelector('video');return true})()")
            t1 = vt()['t']; M.keyboard.press('b'); M.wait_for_timeout(1200)
            same = T.evaluate("(()=>{const l=document.querySelectorAll('.aw-layer');return l[l.length-1].querySelector('video')===window.__v})()")
            check('Black screen covers the video without restarting it', T.locator('.aw-black.on').count() == 1 and same and (vt()['t'] > t1 or vt()['loop']), (same, t1, vt()))
            M.keyboard.press('b'); M.wait_for_timeout(300)
            M.click('#lookBtn'); M.select_option('#dlgIn [data-k=font]', 'lora'); M.click('#lookOk'); M.wait_for_timeout(300)
            same = T.evaluate("(()=>{const l=document.querySelectorAll('.aw-layer');return l[l.length-1].querySelector('video')===window.__v})()")
            check('Changing the text look does not restart the video', same)
            M.locator('#mlist li', has_text='photos').locator('[data-go]').click(); M.wait_for_timeout(800)
            check('Switching to another item: the video is gone from the TV', T.evaluate("(()=>{const l=document.querySelectorAll('.aw-layer');return !l[l.length-1].querySelector('video')})()"))
        step('video', video)

        def errors():
            n = M.locator('#mlist li').count()
            M.set_input_files('#mIn', D + '/broken.mp4'); M.wait_for_timeout(2500)
            check('Broken video: explained, not added', M.locator('#mlist li').count() == n and 'MP4' in M.locator('#toast').inner_text(), M.locator('#toast').inner_text())
            M.set_input_files('#mIn', D + '/sermon.pptx'); M.wait_for_timeout(600)
            check('PowerPoint file: shows how to save as PDF', M.locator('#dlgIn h2').inner_text().startswith('Save the slides as a PDF') and 'Google Slides' in M.locator('#dlgIn').inner_text())
            M.set_input_files('#pptIn', D + '/sermon.pdf')
            ok = wait_for(lambda: M.locator('#mlist li').count() == n + 1, 20)
            check('Choose the PDF from that message adds it', ok)
        step('errors', errors)

        def delete_persist():
            n = M.locator('#mlist li').count()
            check('Storage line shown', 'Media on this laptop' in M.locator('#mstore').inner_text(), M.locator('#mstore').inner_text())
            M.locator('#mlist li').first.locator('[data-del]').click(); M.wait_for_timeout(200)
            M.click('#dYes'); M.wait_for_timeout(400)
            check('Delete removes the item', M.locator('#mlist li').count() == n - 1)
            M.reload(); M.wait_for_timeout(1500)
            check('Media kept after reload', M.locator('#mlist li').count() == n - 1, M.locator('#mlist li').count())
            M.locator('#mlist li').first.click(); M.wait_for_timeout(500)
            check('Pictures still load after reload', M.locator('#pv .sl img').first.evaluate('i=>i.complete&&i.naturalWidth>0'))
        step('delete/persist', delete_persist)
        br.close()

import sys
if 'blocked' not in sys.argv: run(True)
run(False)
print('ERRS', ERRS)
print('==== %d passed, %d failed ====' % (sum(RES), len(RES) - sum(RES)))
