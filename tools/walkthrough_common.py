# Shared parts of the beginner walkthrough pages (used by tools/pangaral_walkthrough_guides.py):
# styles, figures (close-up + "where it is on the screen"), the green / orange / tip boxes and the page builder.
import os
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
def fig(pre, names, lang, alt, EN, cap2=None):
    L = 'en' if lang == 'en' else 'tl'
    names = names if isinstance(names, (list, tuple)) else [names]
    main = names[0]; full = f'{pre}-{main}-full-{L}.webp'
    if os.path.exists(ROOT + IMG + full):
        return (f'<div class="wfig"><figure>{_img(f"{pre}-{main}-{L}.webp", alt)}<figcaption>{alt}</figcaption></figure>'
                f'<figure>{_img(full, "")}<figcaption>{"Where it is on the screen" if EN else "Kung nasaan ito sa screen"}</figcaption></figure></div>')
    if len(names) == 2:
        c2 = cap2 or ('What the church TV shows' if EN else 'Ang makikita sa TV ng church')
        return (f'<div class="wfig two"><figure>{_img(f"{pre}-{names[0]}-{L}.webp", alt)}<figcaption>{alt}</figcaption></figure>'
                f'<figure>{_img(f"{pre}-{names[1]}-{L}.webp", c2)}<figcaption>{c2}</figcaption></figure></div>')
    w, _ = Image.open(ROOT + IMG + f'{pre}-{main}-{L}.webp').size
    return f'<div class="wfig {"phone" if w <= 560 else "one"}"><figure>{_img(f"{pre}-{main}-{L}.webp", alt)}<figcaption>{alt}</figcaption></figure></div>'

def see(t, EN): return f'<div class="wsee">✅ <b>{"What you should see" if EN else "Ang dapat mong makita"}:</b> {t}</div>'
def fix(t, EN): return f'<div class="wfix">⚠ <b>{"If it does not work" if EN else "Kung hindi gumana"}:</b> {t}</div>'
def tip(t): return f'<div class="wtip">💡 {t}</div>'
def who(items): return '<div class="wwho">' + ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in items) + '</div>'
def words(items): return '<dl class="words">' + ''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in items) + '</dl>'
def checklist(items): return '<ul>' + ''.join(f'<li>☐ {x}</li>' for x in items) + '</ul>'

def build(pre, app, hub, slug, lang, d, first_img):
    """pre: image prefix (pg); app: shown in the small line; hub: (slug, English name, Tagalog name)."""
    EN = lang == 'en'; m = d['meta']
    body = CSS + m['intro']; tocs = []; n = 0
    for i, (pid, ptitle, whom, steps) in enumerate(d['parts'], 1):
        tocs.append((pid, ptitle))
        body += f'<h2 class="wpart" id="{pid}"><small>{"Part" if EN else "Bahagi"} {i}</small>{ptitle}' + (f'<br><span class="who">👤 {whom}</span>' if whom else '') + '</h2>'
        for st in steps:
            pic, title, text = st[0], st[1], st[2]; alt = st[3] if len(st) > 3 else title; n += 1
            body += f'<section class="wstep"><h3><span class="n">{n}</span><span>{title}</span></h3>{text}{fig(pre, pic, lang, alt, EN, st[4] if len(st) > 4 else None) if pic else ""}</section>'
    if d.get('after'):
        tocs.append(('check', 'Checklist')); body += '<h2 id="check">Checklist</h2>' + d['after']
    hl = (f'/guides/en/{hub[0]}/', hub[1]) if EN else (f'/guides/{hub[0]}/', hub[2])
    body += f'<h2 id="related">{"Related guides" if EN else "Kaugnay na gabay"}</h2><ul>' + ''.join(f'<li><a href="{u}">{t}</a></li>' for u, t in [hl] + d.get('rel', [])) + '</ul>'
    if d.get('faq'): tocs.append(('faq', 'Questions' if EN else 'Mga tanong'))
    small = f'Walkthrough · {app} · Version ' + VERSION + f' · {n} ' + ('steps' if EN else 'hakbang')
    page(slug, m['title'], m['desc'], m['h1'], m['lead'], small, tocs, body, d.get('faq', []), lang=lang, ser=cta(EN),
         og=B + IMG + f'{pre}-{first_img}-{"en" if EN else "tl"}.webp')
    return n
