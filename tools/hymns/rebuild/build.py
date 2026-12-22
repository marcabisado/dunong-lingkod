"""Rebuild hymn chords from public domain four-part hymnal harmony (freehymns/hymns ABC, from the Cyber Hymnal transcriptions).
For each beat, the chord is read from all four voices; it is written above the syllable sung on that beat."""
import re,json,sys,os
from fractions import Fraction as F
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from abcparse import parse,keysig

NAMES_S=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'];NAMES_F=['C','Db','D','Eb','E','F','Gb','G','Ab','A','Bb','B']
QUAL={'':(0,4,7),'m':(0,3,7),'7':(0,4,7,10),'dim':(0,3,6)}

def beat_len(M):
    a,b=[int(x) for x in M.split('/')] if '/' in M else (4,4)
    if b==8 and a%3==0:return F(3,8)
    if b==2:return F(1,2)  # half-note beat
    return F(1,b)

def analyse(p):
    allnotes=[n for v in p['voices'].values() for n in v if not n['rest']]
    end=max(n['t']+n['d'] for v in p['voices'].values() for n in v)
    bl=beat_len(p['M'])
    acc,tonic,minor=keysig(p['K']);flat=any(v<0 for v in acc.values()) or tonic in('F',) or (minor and tonic in('D','G','C','F'))
    names=NAMES_F if flat else NAMES_S
    tpc=(STEPS[tonic[0]]+(1 if '#' in tonic else -1 if 'b' in tonic else 0))%12
    out=[];t=F(0);BASS={}
    while t<end:
        w={};bass=None;bt=None
        for n in allnotes:
            ov=min(n['t']+n['d'],t+bl)-max(n['t'],t)
            if ov<=0:continue
            for q in n['p']:
                w[q%12]=w.get(q%12,0)+float(ov/bl)*(1.3 if n['t']<=t else 1.0)
                if n['t']<=t+bl/4:
                    if bass is None or q<bass:bass=q
        best=None
        if w:
            tot=sum(w.values())
            for r in range(12):
                for qn,iv in QUAL.items():
                    tones={(r+i)%12 for i in iv}
                    s=sum(v for k,v in w.items() if k in tones)-0.8*sum(v for k,v in w.items() if k not in tones)
                    if bass is not None and bass%12==r:s+=0.45*tot/3
                    if r not in w:s-=0.6
                    if qn=='7':
                        if w.get((r+10)%12,0)<0.25:continue
                        s-=0.05
                    if qn=='dim':s-=0.35
                    # prefer chords that belong to the key
                    deg=(r-tpc)%12
                    diat={0:'',2:'m',4:'m',5:'',7:'',9:'m',11:'dim'} if not minor else {0:'m',2:'dim',3:'',5:'m',7:'',8:'',10:'',7.5:''}
                    if diat.get(deg)==qn or (qn=='7' and deg in(7,0,2,9,4)):s+=0.15
                    if best is None or s>best[0]:best=(s,r,qn)
        ch=None
        if best:
            ch=names[best[1]]+best[2]
        out.append((t,ch));BASS[t]=bass;t+=bl
    # fill gaps (beats with only rests) with the chord before
    last=None;res=[]
    for t,c in out:
        if c is None:c=last
        res.append((t,c));last=c
    # passing chords: a chord on a weak beat between two beats of the same chord is a passing or neighbour chord, not a chord change
    a,b=[int(x) for x in p['M'].split('/')] if '/' in p['M'] else (4,4)
    bar=F(a,b);pk=p.get('pickup',F(0))
    if pk>=bar:pk=F(0)
    off=lambda t:(t-pk)%bar   # bars start after the pickup notes
    strong=lambda t:off(t)==0 or (a==4 and b==4 and off(t)==F(1,2)) or (a==12 and off(t)==F(3,4))
    root=lambda c:re.match(r'[A-G][#b]?',c).group(0) if c else None
    PC={'C':0,'C#':1,'Db':1,'D':2,'D#':3,'Eb':3,'E':4,'F':5,'F#':6,'Gb':6,'G':7,'G#':8,'Ab':8,'A':9,'A#':10,'Bb':10,'B':11}
    def cadence(c,n):  # c leads to n as dominant to tonic (V or V7 to I), the one kind of weak-beat chord kept
        return c and n and (PC[root(c)]-PC[root(n)])%12==7 and not c.endswith('m')
    for _ in range(2):
        for i in range(1,len(res)-1):
            if res[i][1]!=res[i-1][1] and res[i-1][1]==res[i+1][1] and not strong(res[i][0]):
                nxt=next((c for tt,c in res[i+1:] if c!=res[i][1]),None)
                deg=(PC[root(res[i][1])]-tpc)%12
                if deg in ((5,7,2) if not minor else (5,7,3,8,10)) and not res[i][1].endswith('dim'):continue   # IV, V, ii between two I chords: a real change
                if not (strong(res[i+1][0]) and cadence(res[i][1],res[i+1][1])):res[i]=(res[i][0],res[i-1][1])
    # cadential six-four (the tonic chord over its fifth in the bass, then the dominant): a chord sheet writes the dominant
    for i in range(len(res)-1):
        c,b=res[i][1],BASS.get(res[i][0])
        nx=next((cc for tt,cc in res[i+1:] if cc!=c),None)
        after=None
        if nx:
            k=next((k for k in range(i+1,len(res)) if res[k][1]==nx),None)
            after=next((cc for tt,cc in res[k:] if cc!=nx),None) if k is not None else None
        if c and nx and b is not None and b%12==(PC[root(c)]+7)%12 and PC[root(nx)]==b%12 and cadence(nx,c) and (after is None or after==c):
            j=i
            while j<len(res) and res[j][1]==c:res[j]=(res[j][0],nx);j+=1
    # for a chord sheet: a chord lasting a single weak beat is a passing chord unless it is a dominant resolving on the next strong beat
    tpc2=tpc
    for _ in range(3):
        for i in range(1,len(res)):
            c=res[i][1]
            if c and c.endswith('dim'):  # leading-tone chord: the dominant 7th of the key does the same job
                lt=(PC[root(c)]+1)%12
                if lt==tpc2:res[i]=(res[i][0],[n for n in (NAMES_F if flat else NAMES_S)][(tpc2+7)%12]+'7');continue
                res[i]=(res[i][0],res[i-1][1]);continue
            if not c or strong(res[i][0]):continue
            if c==res[i-1][1]:continue
            nx=res[i+1][1] if i+1<len(res) else None
            if nx==c:continue  # lasts two beats or more
            if nx and strong(res[i+1][0]) and cadence(c,nx):continue
            deg=(PC[root(c)]-tpc2)%12
            if deg in ((0,5,7,2) if not minor else (0,5,7,3,8,10)) and not c.endswith('dim'):continue   # I, IV, V, ii: real chord changes even on a weak beat
            res[i]=(res[i][0],res[i-1][1])
    # too many changes in a row (a new chord on every beat): keep the chords on strong beats and the cadences
    def runs():
        r=[];i=0
        while i<len(res):
            j=i
            while j+1<len(res) and res[j+1][1]==res[i][1]:j+=1
            r.append((i,j));i=j+1
        return r
    R=runs()
    for k in range(1,len(R)-1):
        i,j=R[k];pi,pj=R[k-1]
        if i==j and pi==pj and not strong(res[i][0]):
            nx=res[j+1][1] if j+1<len(res) else None
            if nx and strong(res[j+1][0]) and cadence(res[i][1],nx):continue
            res[i]=(res[i][0],res[i-1][1])
    # SIMPLE CHORDS (what church songbooks print): only the main chords of the key, at most one chord per half bar
    # (per bar in 3/4, 3/8, 9/8 and 2/4), keeping the dominant just before a cadence
    names=NAMES_F if flat else NAMES_S
    if not minor:main={0:'',5:'',7:'7',9:'m',2:'m'}          # I IV V7 vi ii
    else:main={0:'m',5:'m',7:'7',3:'',8:'',10:''}            # i iv V7 III VI VII
    TONES={'':(0,4,7),'m':(0,3,7),'7':(0,4,7,10),'dim':(0,3,6)}
    def pcs(c):
        r=PC[root(c)];q=c[len(root(c)):];q=q if q in TONES else ''
        return {(r+i)%12 for i in TONES[q]},r
    def simple(c):
        if not c:return c
        tones,r=pcs(c);deg=(r-tpc)%12
        if deg in main:
            q=main[deg]
            if deg==7:q='7' if c.endswith('7') else ''      # V stays V, V7 stays V7
            return names[r]+q
        best=None
        for d,q in main.items():
            rr=(tpc+d)%12;tt={(rr+i)%12 for i in TONES[q if q!='7' else '']}
            sc=len(tones&tt)+(0.5 if rr in tones else 0)+{0:.3,7:.2,5:.1}.get(d,0)
            if best is None or sc>best[0]:best=(sc,names[rr]+('' if q=='7' else q))
        return best[1]
    res=[(t,simple(c)) for t,c in res]
    win=bar/2 if a in(4,6,12) or (a==2 and b==2) else bar
    triple=a in(3,9)
    wstart=lambda t:t-((t-pk)%win)
    out2=[];i=0
    while i<len(res):
        ws=wstart(res[i][0]);j=i
        while j<len(res) and wstart(res[j][0])==ws:j+=1
        grp=res[i:j];cnt={}
        for _,c in grp:
            if c:cnt[c]=cnt.get(c,0)+1
        major=max(cnt,key=lambda c:(cnt[c],-[cc for _,cc in grp].index(c))) if cnt else None
        nxt=res[j][1] if j<len(res) else None
        last=grp[-1][1]
        dg=lambda c:(PC[root(c)]-tpc)%12 if c else None
        vi=lambda c,n:dg(c)==7 and dg(n)==0     # V(7) going home to I
        if last and nxt and last!=major and cadence(last,nxt) and nxt!=last and (not triple or vi(last,nxt)):
            k=len(grp)-1
            while k>0 and grp[k-1][1]==last:k-=1
            if k==0:out2+=grp
            else:
                first=grp[:k];fc={}
                for _,c in first:
                    if c:fc[c]=fc.get(c,0)+1
                fm=max(fc,key=lambda c:(fc[c],-[cc for _,cc in first].index(c))) if fc else major
                out2+=[(t,fm) for t,_ in first]+[(t,last) for t,_ in grp[k:]]
        elif triple and last and nxt and last!=major and len(grp)>=3 and grp[-2][1]!=last and vi(last,nxt):
            out2+=[(t,major) for t,_ in grp[:-1]]+[grp[-1]]   # 3/4: a IV or V on the last beat of the bar is kept
        else:out2+=[(t,major) for t,_ in grp]
        i=j
    res=out2
    # a chord and its 7th on neighbouring beats are one chord: named once, as the 7th if it has one
    i=0
    while i<len(res):
        j=i
        while j+1<len(res) and res[j+1][1] and res[i][1] and res[j+1][1].rstrip('7')==res[i][1].rstrip('7') and res[i][1].rstrip('7')+'7' in (res[i][1],res[j+1][1],res[i][1].rstrip('7')+'7'):j+=1
        run=[c for _,c in res[i:j+1]]
        if len(set(run))>1:
            nm=run[0].rstrip('7')+'7' if any(c.endswith('7') for c in run) else run[0]
            for k in range(i,j+1):res[k]=(res[k][0],nm)
        i=j+1
    return res,bl

STEPS={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}

def chord_at(an,t):
    c=None
    for bt,ch in an:
        if bt<=t:c=ch
        else:break
    return c

def read_text(path):
    raw=open(path,encoding='utf-8').read().split('\n---')[0]
    lines=raw.split('\n');title=lines[0].strip();secs=[];cur=None
    for ln in lines[1:]:
        s=ln.strip()
        if not s:continue
        s=s.replace('/:\\n:/',' ').replace('/:',' ').replace(':/',' ').strip()
        if not s:continue
        m=re.match(r'^(Verse \d+|Verse|Refrain|Chorus|_)\s*:\s*(\d*)\s*@?([A-Za-z]+)?(\d+)?\s*$',s)
        if m and m.group(3) and not m.group(4):m=None
        if m:cur={'label':m.group(1),'anchor':(m.group(3),int(m.group(4))) if m.group(3) else None,'lines':[]};secs.append(cur);continue
        if cur is None:cur={'label':'Verse 1','anchor':None,'lines':[]};secs.append(cur)
        cur['lines'].append(s)
    return title,secs

def sylls(line):
    """syllables of a sung line: words split on spaces and hyphens; "=" after a syllable holds it one more note; "*" skips a note"""
    out=[]
    for word in line.split():
        if word=='*':out.append(('',False,1));continue
        parts=word.split('-')
        for i,pt in enumerate(parts):
            if pt=='':continue
            out.append((pt.replace('=','').replace('_',''),i==len(parts)-1,1+pt.count('=')))
    return out

def render(path_abc,path_txt):
    p=parse(open(path_abc,encoding='utf-8').read())
    an,bl=analyse(p)
    slots=p['slots']
    letters=sorted({re.match(r'[A-Z]+',k).group(0) for k in slots if re.fullmatch(r'[A-Z]+\d+',k)},key=lambda s:(len(s),s))
    nslot={L:max(int(k[len(L):]) for k in slots if re.fullmatch(L+r'\d+',k)) for L in letters}
    title,secs=read_text(path_txt)
    def walk(sec,start):
        """map a section's lines onto the melody from a starting point; returns rendered lines, the letter after, warnings"""
        li,si=start;out=[];warn=[];prev=None
        for line in sec['lines']:
            if li>=len(letters):warn.append('no notes for: '+line);out.append(line.replace('-','').replace('=','').replace('*','').strip());continue
            sy=sylls(line);seq=[]
            for (sl,we,n) in sy:
                t=slots.get(f'{letters[li]}{si}') if li<len(letters) else None
                seq.append((sl,we,t))
                for _ in range(n):
                    si+=1
                    if li<len(letters) and si>nslot[letters[li]]:li+=1;si=1
            nxt=slots.get(f'{letters[li]}{si}') if li<len(letters) else None
            if any(t is None for *_,t in seq):
                donor=next((d for d in reversed(DONE) if len(d)==len(seq) and d[0][2] is not None),None)
                if donor and all(t is None for *_,t in seq):
                    seq=[(sl,we,dt) for (sl,we,_),(_,_,dt) in zip(seq,donor)];warn.append('chords borrowed from an earlier line with the same tune: '+line)
                else:warn.append('ran past the notes: '+line)
            else:DONE.append(seq)
            txt=''
            for j,(sl,we,t) in enumerate(seq):
                if t is None:txt+=sl+(' ' if we else '');continue
                c=chord_at(an,t)
                if c and j==0 and c==prev:
                    # pickup notes at the start of a line, with the chord changing within a beat: no chord over the pickup
                    soon=next((tt for *_,tt in seq[1:] if tt is not None and tt-t<=bl and chord_at(an,tt)!=c),None)
                    if soon is not None:c=None
                if c and (c!=prev or j==0):txt+=f'[{c}]';prev=c
                txt+=sl
                tn=next((tt for *_,tt in seq[j+1:] if tt is not None),nxt)
                if tn is not None:
                    held=[ch for bt,ch in an if t<bt<tn and ch]
                    # a change while this syllable is held: shown here only if the next syllable would not show it anyway
                    if held and held[-1]!=prev and chord_at(an,tn)!=held[-1]:txt+=f'[{held[-1]}]';prev=held[-1]
                txt+=' ' if we else ''
            out.append(re.sub(r'\s+$','',txt).replace('  ',' '))
            if si!=1:li+=1;si=1   # next line starts on the next melody line
        return out,(li,si),warn
    body=[];warn=[];verse_end=None;shared=None;chorus_done=False;DONE=[]
    for sec in secs:
        lab=sec['label'];anc=sec['anchor']
        if anc and anc[0].islower():continue            # words for the other voices (echoes)
        if anc and lab!='_' and not (lab in('Refrain','Chorus') and not chorus_done and sec['lines'] and anc[0]=='A' and anc[1]==1):continue  # repeated lines
        if lab.startswith('Verse') or (lab=='Verse'):
            out,end,w=walk(sec,(0,1));verse_end=verse_end or end;body.append((lab if lab!='Verse' else 'Verse 1')+':');body+=out;body.append('');warn+=[lab+': '+x for x in w]
        elif lab in('Refrain','Chorus'):
            if chorus_done:continue
            st=(letters.index(anc[0]),anc[1]) if anc else (verse_end or (0,1))
            out,end,w=walk(sec,st);body.append('Chorus:');body+=out;body.append('');chorus_done=True;warn+=['Chorus: '+x for x in w]
        elif lab=='_':
            if chorus_done:continue
            st=(letters.index(anc[0]),anc[1]) if anc else (verse_end or (0,1))
            out,end,w=walk(sec,st);body.append('Chorus:');body+=out;body.append('');chorus_done=True;warn+=['Chorus: '+x for x in w]
    # a chord at the very end of a line that the next line starts with anyway is left out
    for i in range(len(body)-1):
        m=re.search(r'\[([^\]]+)\]([.,;:!?’”"]*)$',body[i])
        if m:
            nx=next((x for x in body[i+1:] if x.strip()),'')
            if nx.startswith('['+m.group(1)+']') or nx.endswith(':'):body[i]=body[i][:m.start()]+m.group(2)
    acc,tonic,minor=keysig(p['K'])
    fin=next((c for t,c in reversed(an) if c),None)   # a hymn ends on its home chord: that names the key (E minor, not G)
    kk=tonic+('m' if minor else '');rel={'C':'Am','G':'Em','D':'Bm','A':'F#m','E':'C#m','F':'Dm','Bb':'Gm','Eb':'Cm','Ab':'Fm','Db':'Bbm'}
    fn=re.sub(r'(7|dim)$','',fin) if fin else kk
    key=fn if fn in (kk,rel.get(kk),{v:k for k,v in rel.items()}.get(kk)) else kk
    return {'title':title,'key':key,'time':p['M'],'body':'\n'.join(body).strip()+'\n','warn':warn}

if __name__=='__main__':
    r=render(sys.argv[1],sys.argv[2]);print(r['key'],r['time'],r['warn']);print(r['body'])
