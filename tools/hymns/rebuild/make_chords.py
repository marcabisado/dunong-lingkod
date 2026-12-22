"""Rebuilds the chords of the built-in hymns and carols from public domain four-part hymnal harmony.

Source: freehymns/hymns on GitHub (ABC transcriptions of public domain hymnal settings, from the Cyber Hymnal), plus
The First Nowell from magdalenesacredmusic/English-Hymns (LilyPond, public domain music). For every beat the chord is
read from all four voices (soprano, alto, tenor, bass); passing chords are dropped so the sheet stays playable.

Run:  git clone --depth 1 https://github.com/freehymns/hymns /tmp/fh
      python3 tools/hymns/rebuild/make_chords.py      (writes tools/hymns/hymnal_chords.json)
      python3 tools/hymns/build_hymns.py && python3 tools/packs/build_packs.py
"""
import json,os,re,sys
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import map as M
from build import render,analyse,chord_at
from lyparse import render_ly
import carols  # noqa  (adds the extra carols to the list)
M.ALIAS.update({'Doxology':('TheDoxology','Old100th'),'Glory to His Name':('DownAtTheCross','DownAtTheCross')})
out={};miss=[]
for x in M.h1.H:
    t=x['title']
    try:
        if t=='The First Noel':
            r=render_ly(os.path.join(HERE,'TheFirstNowell.ly'),analyse,chord_at);src='The First Nowell (traditional, arr. 1833), four-part setting'
        elif t=='My Jesus, I Love Thee':
            r=render(os.path.join(M.FH,'music/g/Gordon.abc'),os.path.join(HERE,'MyJesus.txt'));src=open(os.path.join(M.FH,'music/g/Gordon.abc'),encoding='utf-8').read()
        else:
            tf,mf=M.find(x)
            if not(tf and mf):miss.append(t);continue
            r=render(mf,tf);src=open(mf,encoding='utf-8').read()
        if '\n' in src:
            m=re.search(r'^Z:Sources:(.*)$',src,re.M);src=(m.group(1).strip() if m else 'The Cyber Hymnal').replace('(tm)','')
        out[t]={'key':r['key'],'time':r['time'],'body':r['body'],'source':src,'warn':r['warn']}
    except Exception as e:miss.append(f'{t} ({e})')
json.dump(out,open(os.path.join(HERE,'..','hymnal_chords.json'),'w'),ensure_ascii=False,indent=1)
print(len(out),'rebuilt;','missing:',miss)
