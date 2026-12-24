"""Facebook / link-preview images (1200x630) for Dunong Agapay tools, in the same style as /songs/og.png.

Run from the repo root:  python3 tools/og_images.py
Needs Playwright with Chromium. Serves the repo locally so the Outfit font loads from /sermon-slides/fonts/.
Writes <tool>/og.png for each tool in TOOLS.
"""
import functools, http.server, os, threading
from playwright.sync_api import sync_playwright

CSS = """
@import url('/sermon-slides/fonts/fonts.css');
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1200px;height:630px;overflow:hidden}
body{font-family:'Outfit',sans-serif;background:#fdfaf0;color:#2b2414;position:relative}
.bar{position:absolute;left:0;top:0;right:0;height:14px;background:#e3c786}
.left{position:absolute;left:64px;top:74px;width:560px}
.logo{display:flex;align-items:center;gap:22px}
.ic{width:92px;height:92px;border-radius:22px;background:#2b2414;display:grid;place-items:center;font-size:50px}
.nm{font-size:64px;font-weight:700;line-height:1}
.sub{font-size:32px;font-weight:600;color:#6b6250;margin-top:6px}
.lead{font-size:38px;font-weight:700;line-height:1.3;margin:40px 0 26px}
.chips{display:flex;flex-wrap:wrap;gap:12px;max-width:540px}
.chip{border:2px solid #e8dcc0;background:#fff;border-radius:999px;padding:8px 18px 8px 16px;font-size:23px;font-weight:600;display:flex;align-items:center;gap:10px}
.chip:before{content:"";width:12px;height:12px;border-radius:50%;background:#b5522a}
.foot{position:absolute;left:64px;bottom:34px;font-size:24px;color:#6b6250}
.right{position:absolute;right:64px;top:62px;bottom:62px;width:440px;display:flex;align-items:center;justify-content:center}
.card{background:#fff;border:12px solid #2b2414;border-radius:30px;box-shadow:12px 12px 0 #e8dcc0;overflow:hidden;width:100%}
.hd{background:#e3c786;padding:16px 22px;font-size:22px;font-weight:700}
.bd{padding:20px 22px}
.muted{color:#7a705c}
.btn{background:#2b2414;color:#fdfaf0;border-radius:999px;text-align:center;padding:12px;font-size:23px;font-weight:700;margin-top:16px}
"""

TOOLS = {
"raffle": dict(icon="🎁", name="Raffle Draw", sub="Maker",
  lead="Free raffle draw for church Christmas parties",
  chips=["Up to 3 draws at once", "Your logo on the TV", "QR sign-up", "No sign-up"],
  right="""<div class="card" style="border-radius:22px"><div class="hd" style="display:flex;justify-content:space-between"><span>Christmas Party 2026</span><span>🎄</span></div>
  <div class="bd" style="text-align:center;padding:26px 22px">
   <div class="muted" style="font-size:22px;font-weight:600">Adults · Prize 3</div>
   <div style="font-size:26px;font-weight:600;margin-top:6px">Rice cooker</div>
   <div style="margin:22px 0;padding:22px;border-radius:18px;background:#fbf3dd;border:3px dashed #e3c786">
    <div style="font-size:22px;color:#b5522a;font-weight:700;letter-spacing:.08em">WINNER!</div>
    <div style="font-size:46px;font-weight:700;line-height:1.15">Sis. Grace</div></div>
   <div style="display:flex;gap:10px;justify-content:center;font-size:20px;font-weight:600">
    <span style="background:#f3ecdb;border-radius:10px;padding:6px 12px">Adults</span><span style="background:#f3ecdb;border-radius:10px;padding:6px 12px">Youth</span><span style="background:#f3ecdb;border-radius:10px;padding:6px 12px">Children</span></div>
   <div class="btn">🥁 Draw next winner</div></div></div>"""),
"shots": dict(icon="📸", name="Shot List", sub="Maker",
  lead="Libreng shot list para sa church media team",
  chips=["8 uri ng event", "May tip bawat shot", "Sa phone", "Walang sign-up"],
  right="""<div class="card"><div class="hd">⛪ Sunday Service</div><div class="bd">
   <div style="font-size:22px;font-weight:700">3 must-have ang kulang pa</div>
   <div style="height:16px;border-radius:9px;background:#ece2c9;margin:10px 0 16px"><div style="height:16px;width:72%;border-radius:9px;background:#2f7a3a"></div></div>
   """ + "".join(f"""<div style="display:flex;gap:14px;align-items:center;border:2px solid {'#2f7a3a' if d else '#e8dcc0'};background:{'#eaf5ea' if d else '#fff'};border-radius:14px;padding:12px;margin-top:10px;font-size:21px;font-weight:600;line-height:1.2"><span style="flex:none;width:36px;height:36px;border-radius:10px;display:grid;place-items:center;color:#fff;border:3px solid {'#2f7a3a' if d else '#8d8064'};background:{'#2f7a3a' if d else '#fff'}">{'✓' if d else ''}</span>{t}</div>""" for d,t in [(1,"Greeters sa pinto"),(1,"Worship team habang kumakanta"),(0,"Preacher na may bukas na Bible"),(0,"Group photo ng lahat")]) + "</div></div>"),
"id": dict(icon="🪪", name="ID Maker", sub="Name IDs to print",
  lead="Free name IDs for VBS, Sunday School and events",
  chips=["Your logo", "Grade or level", "Letter, Long or A4", "Cut lines"],
  right="""<div style="position:relative;width:100%;height:100%">
  <div style="position:absolute;inset:0;border:3px dashed #c9bc9c;border-radius:6px"></div>
  """ + "".join(f"""<div style="position:absolute;left:{x}px;top:{y}px;width:196px;height:236px;background:#fff;border:6px solid #e3c786;border-radius:14px;text-align:center;padding:16px 10px">
   <div style="width:46px;height:46px;border-radius:50%;background:#2b2414;margin:0 auto;display:grid;place-items:center;font-size:24px">⭐</div>
   <div style="font-size:15px;font-weight:700;margin-top:8px;color:#6b6250">GRACE BIBLE CHURCH</div>
   <div style="font-size:{fs}px;font-weight:700;margin-top:18px;line-height:1">{n}</div>
   <div style="font-size:18px;font-weight:600;color:#b5522a;margin-top:12px">{g}</div></div>""" for x,y,n,g,fs in [(14,14,"Juan","Grade 3",50),(226,14,"Maria","Grade 1",46),(14,264,"Jose","Grade 5",50),(226,264,"Ana","Teacher",50)]) + "</div>"),
"register": dict(icon="📝", name="Registration", sub="Form with QR code",
  lead="Free sign-up form for VBS and church events",
  chips=["Share a link or QR", "Goes to your Google Sheet", "No sign-up"],
  right="""<div class="card"><div class="hd">VBS 2026 Registration</div><div class="bd">
   """ + "".join(f"""<div style="font-size:19px;font-weight:600;color:#6b6250;margin-top:{m}px">{l}</div><div style="border:2px solid #e8dcc0;border-radius:10px;padding:8px 12px;font-size:22px;margin-top:4px">{v}</div>""" for m,l,v in [(0,"Child's name","Juan Dela Cruz"),(12,"Age","8"),(12,"Parent's phone","0917 123 4567")]) + """
   <div class="btn">Register</div>
   <div style="display:flex;align-items:center;gap:14px;margin-top:16px;font-size:20px;font-weight:600">
    <div style="width:58px;height:58px;background:repeating-conic-gradient(#2b2414 0 25%,#fff 0 50%) 0 0/14px 14px;border:4px solid #2b2414;border-radius:6px"></div>
    <span>Scan to sign up → saved in your Google Sheet</span></div></div></div>"""),
"sermon-slides": dict(icon="📖", name="Pangaral", sub="Sermon Verse Slides",
  lead="Upload a sermon, get a slide for every Bible verse",
  chips=["Word, PDF or text", "English & Tagalog", "Free", "No sign-up"],
  right="""<div style="width:100%"><div style="background:#1c1a2e;border:12px solid #2b2414;border-radius:20px;box-shadow:12px 12px 0 #e8dcc0;aspect-ratio:16/10;padding:34px 30px;color:#fdfaf0;display:flex;flex-direction:column;justify-content:center;font-family:'Lora',serif">
   <div style="font-size:27px;line-height:1.4">“For God so loved the world, that he gave his only begotten Son, that whosoever believeth in him should not perish, but have everlasting life.”</div>
   <div style="font-family:'Outfit',sans-serif;font-size:24px;font-weight:700;color:#e3c786;margin-top:18px">John 3:16</div></div>
   <div style="display:flex;gap:10px;margin-top:22px">""" + "".join(f"""<div style="flex:1;background:#1c1a2e;border-radius:8px;aspect-ratio:16/10;border:3px solid {c}"></div>""" for c in ["#e3c786","#2b2414","#2b2414","#2b2414"]) + "</div></div>"),
"templates": dict(icon="📊", name="Templates", sub="For church events",
  lead="Free Google Sheets templates for church events",
  chips=["Copy in one click", "VBS & parties", "Works with ID Maker"],
  right="""<div class="card"><div class="hd">VBS 2026 · Attendance</div><div class="bd" style="padding:0">
   <table style="width:100%;border-collapse:collapse;font-size:21px">""" + "".join(
     "<tr>" + "".join(f"""<td style="border-bottom:2px solid #f0e8d4;border-right:2px solid #f0e8d4;padding:10px 12px;{'font-weight:700;background:#fbf6e8' if h else ''}">{c}</td>""" for c in row) + "</tr>"
     for h,row in [(1,["Name","Grade","Day 1"]),(0,["Juan","3","✓"]),(0,["Maria","1","✓"]),(0,["Jose","5","✓"]),(0,["Ana","2",""]),(0,["Pedro","4","✓"])]) + """</table>
   <div style="padding:0 22px 20px"><div class="btn">Make a copy</div></div></div></div>"""),
"crasm": dict(icon="📜", name="CRASM", sub="Document Maker",
  lead="Church papers for a pastor's solemnizing officer application",
  chips=["Endorsement letter", "Board resolution", "Certificate of appointment", "No sign-up"],
  right="""<div class="card"><div class="hd">Endorsement to PSA</div><div class="bd" style="font-family:'Times New Roman',serif;font-size:20px;line-height:1.35">
   <div style="font-weight:700">THE PROVINCIAL STATISTICAL OFFICER</div><div>Philippine Statistics Authority</div>
   <div style="margin-top:14px">I respectfully endorse and designate <b>Ptr. Juan Dela Cruz</b> to apply for a CRASM&hellip;</div>
   <div style="margin-top:12px;color:#7a705c">1. Full name &middot; 2. Nationality &middot; 3. Address<br>4. Place of worship &middot; 5. Jurisdiction</div>
   <div class="btn" style="font-family:'Outfit',sans-serif">Print all 6 documents</div></div></div>"""),
}

def page(key, t):
    chips = "".join(f'<span class="chip">{c}</span>' for c in t["chips"])
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="bar"></div>
<div class="left"><div class="logo"><div class="ic">{t['icon']}</div><div><div class="nm">{t['name']}</div><div class="sub">{t['sub']}</div></div></div>
<div class="lead">{t['lead']}</div><div class="chips">{chips}</div></div>
<div class="foot">agapay.dunong.org/{key} · Made by Dunong</div>
<div class="right">{t['right']}</div></body></html>"""

if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs(os.path.join(root, "tools", "og_tmp"), exist_ok=True)
    only = os.environ.get("ONLY"); TOOLS_RUN = {k:v for k,v in TOOLS.items() if not only or k==only}
    for k, t in TOOLS_RUN.items():
        open(os.path.join(root, "tools", "og_tmp", k + ".html"), "w", encoding="utf-8").write(page(k, t))
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=root)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h); port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
        for k in TOOLS_RUN:
            pg.goto(f"http://127.0.0.1:{port}/tools/og_tmp/{k}.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
            pg.screenshot(path=os.path.join(root, k, "og.png")); print("wrote", k + "/og.png")
        b.close()
    srv.shutdown()
    import shutil; shutil.rmtree(os.path.join(root, "tools", "og_tmp"))
