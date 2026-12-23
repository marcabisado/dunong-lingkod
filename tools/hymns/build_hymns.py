"""Builds songs/hymns.json (the built-in public domain hymns in Awitan) from h1-h4.py.
Run: python3 tools/hymns/build_hymns.py"""
import json,re,os,sys
here=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,here)
import h1,h2,h3,h4  # noqa: F401  (each adds to h1.H)
UPDATED=1797984188000  # bump when the hymns change, so "Update available" shows for people who added them
slug=lambda t:re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',t.lower())).strip('-')
CH=re.compile(r'^[A-G](#|b)?(m|maj7|m7|7|sus4|sus2|dim|aug|add9|6)?(/[A-G](#|b)?)?$')
HC=json.load(open(os.path.join(here,'hymnal_chords.json'),encoding='utf-8'))
sys.path.insert(0,os.path.join(os.path.dirname(here),'packs'));import chordpro_carols  # noqa: E402
CP=chordpro_carols.chords()  # carols: chords from openly licensed ChordPro collections (tools/packs/vendor)
out=[];seen=set()
for x in h1.H:
    assert x['title'] not in seen;seen.add(x['title'])
    lid=('pd-'+slug(x['title']))[:40]
    hc=HC.get(x['title'])  # chords read from the four-part harmony of a public domain hymnal (tools/hymns/rebuild)
    body,key,tm=(hc['body'],hc['key'],hc['time']) if hc else (x['body']+'\n',x['key'],x['time'])
    credit=f"Words: {x['words']}. Music: {x['music']}. Public domain."+(f" Chords from the four-part harmony in {hc['source']}." if hc else '')
    flow=''
    # no chords for the hymns until a trusted, openly licensed chord source is found: lyrics only
    body=re.sub(r'\[[^\]]*\]','',body);body=re.sub(r'[ \t]+\n','\n',re.sub(r'  +',' ',body))
    credit=f"Words: {x['words']}. Music: {x['music']}. Public domain."
    cp=CP.get(x['title'])
    if cp:
        body,key,tm,flow=cp['body'],cp['key'],cp['time'] or x['time'],cp['flow']
        credit=f"Words: {x['words']}. Music: {x['music']}. Public domain. "+cp['credit']
    out.append(dict(id=lid,title=x['title'],artist=x['words'],key=key,capo=0,tempo=x['tempo'],time=tm,tags=x['tags']+', public domain',
        lang='English',rights='pd',credit=credit,body=body,updated=UPDATED,builtin=1,**({'flow':flow} if flow else {})))
out.sort(key=lambda s:re.sub(r"^[^A-Za-z]+",'',s['title']).lower())
root=os.path.dirname(os.path.dirname(here))
json.dump(dict(app='dunong-lyrics-chords',kind='share',v=1,songs=out),open(os.path.join(root,'songs','hymns.json'),'w'),ensure_ascii=False,separators=(',',':'))
print(len(out),'hymns -> songs/hymns.json')
