"""Chords for the Christmas Carols pack from two openly licensed ChordPro collections (copies in vendor/):
  cardinote  github.com/cardinote/christmas-chords-lyrics  MIT License, (c) 2020 Cardinote Inc. (see vendor/cardinote/LICENSE)
  pathawks   github.com/pathawks/christmas-songs           CC0 public domain dedication
Cardinote first (simpler chords), pathawks when Cardinote lacks the carol. Lyrics and chords are taken as they are."""
import os,re
here=os.path.dirname(os.path.abspath(__file__));V=os.path.join(here,'vendor')
# pack title -> (source, file)
MAP={'Angels We Have Heard on High':('cardinote','Angels-We-Have-Heard-on-High.txt'),
 'Away in a Manger':('pathawks','Away In A Manger.cho'),
 'Go, Tell It on the Mountain':('cardinote','Go-Tell-It-on-the-Mountain.txt'),
 'God Rest Ye Merry, Gentlemen':('cardinote','God-Rest-Ye-Merry-Gentlemen.txt'),
 'Good Christian Men, Rejoice':('pathawks','Good Christian Friends Rejoice.cho'),
 'Hark! the Herald Angels Sing':('cardinote','Hark-The-Herald-Angels-Sing.txt'),
 'It Came Upon the Midnight Clear':('pathawks','It Came Upon The Midnight Clear.cho'),
 'Joy to the World':('cardinote','Joy-to-the-World.txt'),
 'O Come, All Ye Faithful':('cardinote','O-Come-All-Ye-Faithful.txt'),
 'O Little Town of Bethlehem':('pathawks','O Little Town Of Bethlehem.cho'),
 'Silent Night':('cardinote','Silent-Night.txt'),
 'The First Noel':('cardinote','First-Noel.txt'),
 'We Three Kings':('cardinote','We-Three-Kings.txt')}
CREDIT={'cardinote':'Chords: Cardinote Christmas Chords & Lyrics (github.com/cardinote/christmas-chords-lyrics), Copyright (c) 2020 Cardinote Inc., MIT License.',
 'pathawks':'Chords: Public Domain Christmas Songs (github.com/pathawks/christmas-songs), CC0.'}
def convert(path):
    """ChordPro -> Awitan body ("Verse 1:" / "Chorus:" sections) plus an order when the chorus is repeated."""
    sec=[];cur=None;flow=[];time=None;nv=0;codes={}
    def start(label):
        nonlocal cur,nv
        lab=(label or '').strip()
        if re.search(r'chorus|refrain',lab,re.I):name,code='Chorus','C'
        else:
            nv+=1;name,code=f'Verse {nv}',f'V{nv}'
        cur=[name,[]];sec.append(cur);flow.append(code);codes[lab.lower() or name.lower()]=code
    for raw in open(path,encoding='utf-8'):
        l=raw.rstrip()
        if l.startswith('#'):continue
        if l.startswith('{'):
            m=re.match(r'\{\s*([A-Za-z_]+)\s*:?\s*(.*?)\s*\}',l)
            if not m:continue
            d,a=m.group(1).lower(),m.group(2)
            if d=='time':time=a
            elif d in('start_of_verse','sov','start_of_chorus','soc'):start(a if d.startswith('start_of_v') or d=='sov' else (a or 'Chorus'))
            elif d in('end_of_verse','eov','end_of_chorus','eoc'):cur=None
            elif d=='repeat':
                c=codes.get(a.lower()) or ('C' if re.search(r'chorus|refrain',a,re.I) else None)
                if c:flow.append(c)
            continue
        if not l.strip():
            if cur is not None and cur[1] and not any(x.startswith('{start') for x in []):cur=None
            continue
        if cur is None:start('')
        cur[1].append(re.sub(r'^\[([^\]]+)\]\s+','[\\1]',l))
    body='\n\n'.join(n+':\n'+'\n'.join(ls) for n,ls in sec if ls)+'\n'
    fl=' '.join(flow) if len(flow)>len(sec) else ''
    ch=re.findall(r'\[([A-G][b#]?m?)(?:[^\]]*)\]',body);key=ch[0] if ch else ''
    return dict(body=body,flow=fl,key=key,time=time)
def chords():
    out={}
    for t,(src,f) in MAP.items():
        r=convert(os.path.join(V,src,f));r['credit']=CREDIT[src];out[t]=r
    return out
if __name__=='__main__':
    for t,r in chords().items():print('==',t,r['key'],r['time'],r['flow']);print(r['body'][:260])
