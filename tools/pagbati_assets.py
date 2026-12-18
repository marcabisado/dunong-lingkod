#!/usr/bin/env python3
"""Build Pagbati's Creative mode libraries (icons, stickers, fonts) from open-license packages.

Usage: python3 -I tools/pagbati_assets.py DL_DIR
DL_DIR holds the unpacked npm packages:
  x-iconify-json-tabler-*/package   (@iconify-json/tabler, MIT, Tabler Icons by Pawel Kuna)
  x-tabler-icons/package            (@tabler/icons, for categories and tags)
  x-iconify-json-ph-*/package       (@iconify-json/ph, MIT, Phosphor Icons)
  x-ph-core/package                 (@phosphor-icons/core, for categories and tags)
  x-iconify-json-fluent-emoji-flat-*/package (MIT, Microsoft Fluent Emoji, flat style)
  fs/fontsource-<id>-*/package      (@fontsource/<id>, SIL Open Font License)
Writes pagbati/lib/ (catalog + one JSON file per category, loaded only when opened),
pagbati/fonts/ (latin woff2) and pagbati/lib/LICENSES.md.
"""
import glob, json, os, re, shutil, sys

DL = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'pagbati', 'lib')
FONTS = os.path.join(ROOT, 'pagbati', 'fonts')

def pkg(pat):
    g = sorted(glob.glob(os.path.join(DL, pat)))
    if not g: sys.exit('missing ' + pat)
    return g[0]

def load(p): return json.load(open(p, encoding='utf-8'))

# ---------- themed groups that cut across every pack (matched on name words) ----------
THEMES = [
  ('bday', 'Birthday & party', 'Kaarawan at party', 'cake cupcake birthday balloon balloons gift present confetti party partying popper candle candles ribbon wrapped pinata fireworks firework sparkler sparkles sparkle tada crown dancing mirror confetti-ball'),
  ('love', 'Love & hearts', 'Pag-ibig', 'heart hearts love kiss kissing rose couple cupid valentine heartbeat bouquet hug cherish'),
  ('xmas', 'Christmas', 'Pasko', 'christmas santa snowman snowflake snow reindeer deer bell bells ornament candy mitten mittens scarf sled gingerbread fir holly mistletoe lantern fireplace gift star shooting-star'),
  ('faith', 'Faith & church', 'Pananampalataya', 'cross church bible pray praying prayer folded dove angel halo chapel rosary worship sunrise candle book-open place-of-worship latin-cross'),
  ('wed', 'Wedding', 'Kasal', 'ring rings wedding bride veil tuxedo bouquet dress couple diamond gem dove church'),
  ('baby', 'Baby & family', 'Baby at pamilya', 'baby bottle teddy stroller carriage pacifier rattle pregnant feeding footprints crib family people-roof'),
  ('school', 'School & graduation', 'Paaralan at pagtatapos', 'school graduation mortarboard diploma certificate books notebook pencil backpack trophy medal award scroll microscope abacus teacher student'),
]
THEME_SKIP = re.compile(r'^(dotted-six|place-of-worship|star-struck|cocktail|wine|beer|clinking|tumbler|sake|bottle-with|champagne|om$|yin-yang|wheel-of-dharma|menorah|peace|prayer-beads|khanda|atom|mosque|synagogue|shinto|hindu|kaaba|cross-mark|bell-pepper|bellhop|jack-o|star-and-crescent|star-of-david|jewish|medical|chart|arrows|brand|ring-buoy|diamond-suit|diamond-with|large-|small-|love-hotel|shirt|anatomical|fish-cake|moon-cake|speech-balloon|thought-balloon|mirror$|reminder-ribbon|ribbon-health|pencil-ai|bell-school|school-bell|candle-holder|book-open-user)')
UI_WORDS = set('broken off crack minus x exclamation question search bolt cancel dashed code share check plus lock cog bluetooth wifi clock calendar dollar down up key pause pin z slash break discount bitcoin rate monitor filter settings link pointer navigation location map database device devices folder file mail message eye adjustments camera half dot dots edit'.split())

def words(name): return set(name.split('-'))

def theme_hits(name, keys, anyword):
    w = name.split('-')
    if w[0] in ('filled', 'fill'): return False
    if set(w) & UI_WORDS: return False
    if anyword: return any(k in set(w) or (('-' in k) and k in name) for k in keys)
    return w[0] in keys or any(('-' in k) and name.startswith(k) for k in keys)

# ---------- SVG body -> drawable parts for one-colour icons ----------
NUM = r'-?[\d.]+(?:e-?\d+)?'
def attrs(s): return dict(re.findall(r'([\w:-]+)="([^"]*)"', s))

def el_to_d(tag, a):
    f = lambda k, d=0: float(a.get(k, d))
    if tag == 'path': return a.get('d')
    if tag == 'circle':
        cx, cy, r = f('cx'), f('cy'), f('r')
        return f'M{cx-r} {cy}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0'
    if tag == 'ellipse':
        cx, cy, rx, ry = f('cx'), f('cy'), f('rx'), f('ry')
        return f'M{cx-rx} {cy}a{rx} {ry} 0 1 0 {2*rx} 0a{rx} {ry} 0 1 0 {-2*rx} 0'
    if tag == 'rect':
        x, y, w, h, rx = f('x'), f('y'), f('width'), f('height'), float(a.get('rx', a.get('ry', 0)))
        if rx: return f'M{x+rx} {y}h{w-2*rx}a{rx} {rx} 0 0 1 {rx} {rx}v{h-2*rx}a{rx} {rx} 0 0 1 {-rx} {rx}h{-(w-2*rx)}a{rx} {rx} 0 0 1 {-rx} {-rx}v{-(h-2*rx)}a{rx} {rx} 0 0 1 {rx} {-rx}z'
        return f'M{x} {y}h{w}v{h}h{-w}z'
    if tag == 'line': return f"M{f('x1')} {f('y1')}L{f('x2')} {f('y2')}"
    if tag in ('polyline', 'polygon'):
        pts = re.findall(NUM, a.get('points', ''))
        d = 'M' + ' '.join(pts[:2]) + 'L' + ' '.join(pts[2:])
        return d + ('z' if tag == 'polygon' else '')
    return None

def mono_parts(body):
    """[[mode, d], ...] mode 0 = stroke, 1 = fill, 2 = fill evenodd. None if the icon needs more than this."""
    if re.search(r'<(use|defs|mask|clipPath|linearGradient|radialGradient|image|text)\b', body): return None
    stack = [{}]; out = []
    for m in re.finditer(r'<(/?)(\w+)([^>]*?)(/?)>', body):
        close, tag, rest, selfc = m.groups()
        if close:
            if tag == 'g' and len(stack) > 1: stack.pop()
            continue
        a = dict(stack[-1]); own = attrs(rest)
        for k in ('fill', 'stroke', 'stroke-width', 'fill-rule', 'opacity', 'fill-opacity'): 
            if k in own: a[k] = own[k]
        if tag == 'g':
            if not selfc: stack.append(a)
            continue
        if tag == 'svg': continue
        d = el_to_d(tag, own)
        if not d: return None
        if a.get('opacity') not in (None, '1') or a.get('fill-opacity') not in (None, '1'): continue  # duotone layer
        fill, stroke = a.get('fill', 'currentColor'), a.get('stroke', 'none')
        d = re.sub(r'\s+', ' ', d).strip()
        if stroke not in ('none', None) and fill in ('none',):
            sw = a.get('stroke-width', '2')
            out.append([0, d] if sw in ('2', '') else [0, d, float(sw)])
        elif fill != 'none':
            out.append([2 if a.get('fill-rule') == 'evenodd' else 1, d])
            if stroke not in ('none', None): out.append([0, d])
    return out or None

def color_parts(body):
    """[[fill, d, evenodd(0/1), opacity?], ...] for flat stickers drawn without images. None if it needs more."""
    if re.search(r'<(use|defs|mask|clipPath|linearGradient|radialGradient|image|text|filter)\b|transform=|url\(', body): return None
    stack = [{}]; out = []
    for m in re.finditer(r'<(/?)(\w+)([^>]*?)(/?)>', body):
        close, tag, rest, selfc = m.groups()
        if close:
            if tag == 'g' and len(stack) > 1: stack.pop()
            continue
        a = dict(stack[-1]); own = attrs(rest)
        for k in ('fill', 'stroke', 'fill-rule', 'opacity', 'fill-opacity'):
            if k in own: a[k] = own[k]
        if tag == 'g':
            if not selfc: stack.append(a)
            continue
        if tag == 'svg': continue
        d = el_to_d(tag, own)
        if not d: return None
        if a.get('stroke', 'none') != 'none': return None
        fill = a.get('fill', '#000')
        if fill == 'none': continue
        if not re.match(r'^#[0-9a-fA-F]{3,6}$', fill): return None
        op = float(a.get('opacity', 1)) * float(a.get('fill-opacity', 1))
        part = [fill.lower(), re.sub(r'\s+', ' ', d).strip(), 1 if a.get('fill-rule') == 'evenodd' else 0]
        if op < 1: part.append(round(op, 3))
        out.append(part)
    return out or None

# ---------- packs ----------
def tabler():
    ic = load(pkg('x-iconify-json-tabler-*/package') + '/icons.json')
    meta = load(pkg('x-tabler-icons/package') + '/icons.json')
    CAT = {'Mood': 'mood', 'Gestures': 'mood', 'Nature': 'nature', 'Weather': 'nature', 'Animals': 'animals', 'Food': 'food',
           'Buildings': 'places', 'Map': 'places', 'Vehicles': 'vehicles', 'Sport': 'sport', 'Games': 'sport',
           'Photography': 'media', 'Media': 'media', 'Shapes': 'shapes', 'Badges': 'shapes', 'Symbols': 'shapes', 'Zodiac': 'shapes',
           'Arrows': 'arrows', 'Letters': 'letters', 'Numbers': 'letters', 'Health': 'health', 'Communication': 'comm',
           'E-commerce': 'shop', 'Currencies': 'shop', 'Design': 'design', 'Devices': 'devices', 'Computers': 'devices'}
    line, solid, tags = {}, {}, {}
    for name, v in ic['icons'].items():
        filled = name.endswith('-filled')
        base = name[:-7] if filled else name
        m = meta.get(base) or {}
        parts = mono_parts(v['body'])
        if not parts: continue
        cat = CAT.get(m.get('category'))
        t = ' '.join(str(x) for x in m.get('tags', []))
        item = (name, parts, t, cat)
        (solid if filled else line)[name] = item
    return line, solid

def phosphor():
    ic = load(pkg('x-iconify-json-ph-*/package') + '/icons.json')
    src = open(pkg('x-ph-core/package') + '/dist/index.mjs', encoding='utf-8').read()
    enum = dict(re.findall(r'i\.(\w+) = "([^"]+)"', src.split('const n = [')[0].split('a = /*')[0]))
    CAT = {'people': 'mood', 'nature': 'nature', 'weather': 'nature', 'maps & travel': 'places', 'games': 'sport', 'media': 'media',
           'commerce': 'shop', 'finances': 'shop', 'communications': 'comm', 'health & wellness': 'health', 'objects': 'objects',
           'design': 'design', 'arrows': 'arrows'}
    info = {}
    for blk in re.finditer(r'name: "([^"]+)",\s*pascal_name: "[^"]*",\s*categories: \[([^\]]*)\][^}]*?tags: \[([^\]]*)\]', src):
        nm, cats, tg = blk.groups()
        cs = [enum.get(c.strip().split('.')[-1]) for c in cats.split(',') if c.strip()]
        info[nm] = (cs, ' '.join(t.strip().strip('"') for t in tg.split(',') if t.strip() and '*' not in t))
    solid = {}
    for name, v in ic['icons'].items():
        if not name.endswith('-fill'): continue
        base = name[:-5]
        cs, t = info.get(base, ([], ''))
        if 'brands' in cs: continue
        parts = mono_parts(v['body'])
        if not parts: continue
        cat = next((CAT[c] for c in cs if c in CAT), None)
        solid['ph:' + name] = (name, parts, t, cat)
    return solid

def fluent():
    d = pkg('x-iconify-json-fluent-emoji-flat-*/package')
    ic = load(d + '/icons.json'); meta = load(d + '/metadata.json')['categories']
    tone = re.compile(r'-(light|medium-light|medium|medium-dark|dark)(-|$)')
    PLANT = set('flower blossom rose tulip sunflower hibiscus herb leaf leaves plant cactus tree palm shamrock clover seedling mushroom bouquet lotus hyacinth wilted maple potted rock wood nest feather'.split())
    HANDS = set('hand hands thumbs fist fingers finger index palm palms clapping waving writing nail flexed biceps ok pinched pinching vulcan raised gesture handshake leg foot ear nose eye eyes mouth tongue brain bone tooth lungs lips footprints selfie'.split())
    CAT = {'Smileys & Emotion': 'faces', 'People & Body': 'people', 'Food & Drink': 'food', 'Travel & Places': 'places',
           'Activities': 'activities', 'Objects': 'objects', 'Symbols': 'symbols'}
    out = {}
    for c, names in meta.items():
        for n in names:
            if tone.search(n) or n not in ic['icons']: continue
            hd = n.split('-')
            if hd[0] in ('man', 'woman') and len(hd) > 1 and ('person-' + '-'.join(hd[1:])) in ic['icons']: continue
            if c == 'Flags': continue
            cat = CAT.get(c)
            if c == 'Animals & Nature': cat = 'plants' if words(n) & PLANT else 'animals'
            if c == 'People & Body':
                w = words(n)
                if w & HANDS: cat = 'hands'
                elif n.split('-')[0] in ('man', 'woman', 'person') and len(n.split('-')) > 1: cat = 'roles'
            parts = color_parts(re.sub(r'>\s+<', '><', ic['icons'][n]['body']))
            if parts: out[n] = (n, parts, '', cat)
    return out

LABELS = {
  'mood': ('Faces & people', 'Mukha at tao'), 'faces': ('Faces', 'Mukha'), 'people': ('People & family', 'Tao at pamilya'),
  'roles': ('People at work & play', 'Tao sa trabaho at laro'), 'hands': ('Hands & body', 'Kamay at katawan'),
  'nature': ('Nature & weather', 'Kalikasan at panahon'), 'plants': ('Plants & flowers', 'Halaman at bulaklak'),
  'animals': ('Animals', 'Hayop'), 'food': ('Food & drinks', 'Pagkain at inumin'), 'places': ('Places & travel', 'Lugar at biyahe'),
  'vehicles': ('Vehicles', 'Sasakyan'), 'sport': ('Sports & games', 'Sports at laro'), 'activities': ('Activities', 'Gawain at laro'),
  'media': ('Music, photo & media', 'Musika, photo at media'), 'shapes': ('Shapes & symbols', 'Hugis at simbolo'),
  'symbols': ('Symbols', 'Simbolo'), 'objects': ('Things', 'Mga bagay'), 'arrows': ('Arrows', 'Arrows'),
  'letters': ('Letters & numbers', 'Letra at numero'), 'health': ('Health', 'Kalusugan'), 'comm': ('Messages', 'Mensahe'),
  'shop': ('Shopping & money', 'Pamimili at pera'), 'design': ('Design tools', 'Design tools'), 'devices': ('Devices', 'Gadgets'),
}
LABELS.update({k: (en, tl) for k, en, tl, _ in THEMES})

def write_pack(pid, items, vb, kind):
    """items: {key: (name, data, tags, cat)}; writes one file per category, themes first."""
    os.makedirs(os.path.join(OUT, pid), exist_ok=True)
    groups = {}
    for k, en, tl, keys in THEMES:
        ks = keys.split()
        hits = [it for it in items.values() if theme_hits(re.sub(r'-(fill|filled)$', '', it[0]), ks, kind == 'col') and not THEME_SKIP.search(it[0].replace(' ', '-'))]
        if hits: groups[k] = hits
    for it in items.values():
        if it[3]: groups.setdefault(it[3], []).append(it)
    cats, search = [], []
    order = [t[0] for t in THEMES] + [c for c in LABELS if c not in dict((t[0], 1) for t in THEMES)]
    for c in order:
        if c not in groups: continue
        its = sorted(groups[c], key=lambda it: it[0])
        if c in dict((t[0], 1) for t in THEMES): its = its[:240]
        data = {'vb': vb, 'k': kind, 'i': [[it[0], it[1]] + ([it[4]] if len(it) > 4 and it[4] != vb else []) for it in its]}
        with open(os.path.join(OUT, pid, c + '.json'), 'w', encoding='utf-8') as f:
            json.dump(data, f, separators=(',', ':'), ensure_ascii=False)
        cats.append([c, len(its)])
        if c not in dict((t[0], 1) for t in THEMES):
            for it in its: search.append([c, it[0], it[2]])
    with open(os.path.join(OUT, pid, '_search.json'), 'w', encoding='utf-8') as f:
        json.dump(search, f, separators=(',', ':'), ensure_ascii=False)
    return cats

def fonts():
    rows = [l.strip().split('|') for l in open(os.path.join(ROOT, 'tools', 'pagbati_fonts.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')]
    os.makedirs(FONTS, exist_ok=True)
    out, lic = [], []
    for cat, fam in rows:
        if cat.endswith('*'):
            out.append([fam, cat[:-1], 'g']); continue
        fid = fam.lower().replace(' ', '-')
        g = [p for p in glob.glob(os.path.join(DL, 'fs', 'fontsource-' + fid + '-*', 'package')) if load(p + '/package.json')['name'] == '@fontsource/' + fid]
        if not g: sys.exit('font missing ' + fam)
        m = load(g[0] + '/metadata.json')
        assert m['license']['type'] in ('OFL-1.1', 'Apache-2.0', 'UFL-1.0'), fam
        ws = [w for w in (400, 700) if w in m['weights']] or [m['weights'][0]]
        for w in ws:
            src = os.path.join(g[0], 'files', f'{fid}-latin-{w}-normal.woff2')
            shutil.copyfile(src, os.path.join(FONTS, f'{fid}-{w}.woff2'))
        out.append([fam, cat, ws])
        lic.append(f"- {fam}: {m['license']['type']}. {m['license'].get('attribution','').strip()}")
    return out, lic

def main():
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    line, tsolid = tabler()
    psolid = phosphor()
    st = fluent()
    # Phosphor fill is drawn on a 256 box, Tabler filled on 24: each Tabler item carries its own box size.
    solid = {k: v for k, v in psolid.items()}
    for k, v in tsolid.items(): solid['tb:' + k] = (v[0], v[1], v[2], v[3], 24)
    packs = [
      ['st', 'Stickers', 'Stickers', 32, write_pack('st', st, 32, 'col')],
      ['ln', 'Line icons', 'Line icons', 24, write_pack('ln', line, 24, 'mono')],
      ['so', 'Solid icons', 'Solid icons', 256, write_pack('so', solid, 256, 'mono')],
    ]
    fl, flic = fonts()
    cat = {'packs': packs, 'labels': LABELS, 'fonts': fl}
    with open(os.path.join(OUT, 'catalog.js'), 'w', encoding='utf-8') as f:
        f.write('/* Built by tools/pagbati_assets.py. Sources and licenses: pagbati/lib/LICENSES.md */\nwindow.PBLIB=' + json.dumps(cat, separators=(',', ':'), ensure_ascii=False) + ';\n')
    n = {p[0]: sum(c[1] for c in p[4] if c[0] not in dict((t[0], 1) for t in THEMES)) for p in packs}
    with open(os.path.join(OUT, 'LICENSES.md'), 'w', encoding='utf-8') as f:
        f.write(open(os.path.join(ROOT, 'tools', 'pagbati_licenses_head.md'), encoding='utf-8').read().replace('{counts}', json.dumps(n)))
        f.write('\n## Fonts (pagbati/fonts/, latin letters only)\n\nFrom Google Fonts, packaged by Fontsource. Each is under the SIL Open Font License 1.1 (https://openfontlicense.org) unless noted.\n\n' + '\n'.join(flic) + '\n')
    print('counts', n, 'fonts', len(fl))

main()
