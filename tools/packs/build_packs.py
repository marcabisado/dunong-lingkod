"""Builds the Awitan song packs (Free songs > Song packs) into songs/packs/.

How to add a pack:
  1. Put an Awitan song file (.json, e.g. exported from Awitan or made by Claude) in tools/packs/src/<pack-id>.json
     with a "pack" object at the top:  {"pack": {"title": "...", "title_tl": "...", "desc": "...", "desc_tl": "...", "lang": "English"}, "songs": [...]}
     Every song must be public domain or shared with permission: "rights" = "pd", "own" or "permission".
  2. Run:  python3 tools/packs/build_packs.py
  3. Commit and push. People see the new pack in Free songs, marked New.

Songs keep their date when their words and chords did not change, so "Update" only shows for songs that really changed.
"""
import json,os,re,hashlib,glob,time,sys
here=os.path.dirname(os.path.abspath(__file__));root=os.path.dirname(os.path.dirname(here))
out=os.path.join(root,'songs','packs');os.makedirs(out,exist_ok=True)
NOW=int(time.time()*1000)
slug=lambda t:re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',t.lower())).strip('-')
FIELDS=['title','artist','key','capo','tempo','time','tags','flow','lang','rights','credit','body']
old={}
try:
    for p in json.load(open(os.path.join(out,'index.json')))['packs']:
        try:old[p['id']]=(p,{s['id']:s for s in json.load(open(os.path.join(out,p['id']+'.json')))['songs']})
        except Exception:pass
except Exception:pass

def pack_songs(pid,songs,prefix):
    res=[];seen=set();po=old.get(pid,({},{}))[1]
    for x in songs:
        if x.get('deleted') or not str(x.get('title','')).strip():continue
        if x.get('rights') not in ('pd','own','permission'):sys.exit(f'{pid}: "{x.get("title")}" has rights "{x.get("rights")}". Only public domain, own or permission songs go in packs.')
        sid=x.get('id') if prefix is None else (prefix+slug(x['title'])+('-'+slug(x.get('artist',''))[:12] if x.get('artist') else ''))[:40]
        if sid in seen:continue
        seen.add(sid)
        s={k:x.get(k,'') for k in FIELDS};s['capo']=int(s['capo'] or 0);s['id']=sid
        h=hashlib.sha1(json.dumps(s,sort_keys=True).encode()).hexdigest()[:12]
        prev=po.get(sid);s['updated']=prev['updated'] if prev and prev.get('h')==h else (x.get('updated') if prefix is None and x.get('updated') else NOW);s['h']=h
        res.append(s)
    res.sort(key=lambda s:re.sub(r"^[^A-Za-z]+",'',s['title']).lower())
    return res

packs=[]
def add(pid,meta,songs,prefix):
    S=pack_songs(pid,songs,prefix)
    json.dump({'app':'dunong-lyrics-chords','kind':'share','v':1,'pack':pid,'songs':S},open(os.path.join(out,pid+'.json'),'w'),ensure_ascii=False,separators=(',',':'))
    po=old.get(pid,({},{}))[0]
    upd=max(s['updated'] for s in S)
    added=po.get('added') or NOW
    packs.append({'id':pid,**meta,'count':len(S),'updated':upd,'added':added})
    print(f'{pid}: {len(S)} songs')

# 1. Classic Hymns: the hymns built into Awitan (same ids, so people who have them see ✓)
H=json.load(open(os.path.join(root,'songs','hymns.json')))['songs']
add('classic-hymns',{'title':'Classic Hymns','title_tl':'Classic Hymns','desc':'Well-loved public domain hymns (lyrics; the Christmas hymns have chords): Amazing Grace, It Is Well, Blessed Assurance and more.','desc_tl':'Minamahal na public domain hymns (lyrics; may chords ang Christmas hymns): Amazing Grace, It Is Well, Blessed Assurance at iba pa.','lang':'English'},H,None)

# 2. Christmas Carols: the Christmas hymns built in, plus more carols
sys.path.insert(0,here);import carols  # noqa
X=[s for s in H if 'Christmas' in s.get('tags','')]
HC=json.load(open(os.path.join(root,'tools','hymns','hymnal_chords.json'),encoding='utf-8'))
import chordpro_carols;CP=chordpro_carols.chords()  # noqa: E401
for x in carols.NEW:
    lid=('pd-'+slug(x['title']))[:40]
    if any(s['id']==lid for s in X):continue
    hc=HC.get(x['title'])  # chords from a public domain four-part setting (tools/hymns/rebuild)
    cp=CP.get(x['title'])  # preferred: chords from openly licensed ChordPro collections (vendor/)
    if cp:
        X.append(dict(id=lid,title=x['title'],artist=x['words'],key=cp['key'],capo=0,tempo=x['tempo'],time=cp['time'] or x['time'],tags=x['tags']+', public domain',lang='English',rights='pd',
            credit=f"Words: {x['words']}. Music: {x['music']}. Public domain. "+cp['credit'],body=cp['body'],**({'flow':cp['flow']} if cp['flow'] else {})));continue
    X.append(dict(id=lid,title=x['title'],artist=x['words'],key=hc['key'] if hc else x['key'],capo=0,tempo=x['tempo'],time=hc['time'] if hc else x['time'],tags=x['tags']+', public domain',lang='English',rights='pd',
        credit=f"Words: {x['words']}. Music: {x['music']}. Public domain."+(f" Chords from the four-part harmony in {hc['source']}." if hc else ''),body=hc['body'] if hc else x['body']+'\n'))
add('christmas-carols',{'title':'Christmas Carols','title_tl':'Christmas Carols','desc':'Public domain carols for the Christmas season, with chords: Joy to the World, Silent Night, The First Noel and more.','desc_tl':'Public domain carols para sa Pasko, may chords: Joy to the World, Silent Night, The First Noel at iba pa.','lang':'English'},X,None)

# 3+. Any Awitan file dropped in tools/packs/src/
for f in sorted(glob.glob(os.path.join(here,'src','*.json'))):
    pid=slug(os.path.basename(f)[:-5]);j=json.load(open(f));m=j.get('pack') or {}
    L=j.get('songs');L=list(L.values()) if isinstance(L,dict) else (L or [])
    add(pid,{'title':m.get('title',pid),'title_tl':m.get('title_tl',m.get('title',pid)),'desc':m.get('desc',''),'desc_tl':m.get('desc_tl',m.get('desc','')),'lang':m.get('lang','')},L,'pk-'+pid[:10]+'-')

packs.sort(key=lambda p:-p['added'])
json.dump({'packs':packs},open(os.path.join(out,'index.json'),'w'),ensure_ascii=False,indent=1)
print(len(packs),'packs -> songs/packs/')
