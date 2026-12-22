"""Small ABC reader for the freehymns/hymns files (converted from Noteworthy): voices, notes with onset times, lyric slots."""
import re
from fractions import Fraction as F

KEYS_SHARP='FCGDAEB'; KEYS_FLAT='BEADGCF'
MAJ={'C':0,'G':1,'D':2,'A':3,'E':4,'B':5,'F#':6,'C#':7,'F':-1,'Bb':-2,'Eb':-3,'Ab':-4,'Db':-5,'Gb':-6,'Cb':-7}
STEP={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}

def keysig(k):
    k=k.strip().split()[0] if k.strip() else 'C'
    m=re.match(r'([A-G][#b]?)(m|min|maj|mix|dor)?',k)
    if not m:return {},'C',False
    tonic,mode=m.group(1),m.group(2) or ''
    minor=mode in('m','min')
    rel={'C':'Eb','G':'Bb','D':'F','A':'C','E':'G','B':'D','F#':'A','C#':'E','F':'Ab','Bb':'Db','Eb':'Gb','Ab':'Cb','D':'F','G#':'B','D#':'F#'}
    n=MAJ.get(rel.get(tonic,tonic) if minor else tonic,0)
    acc={}
    if n>0:
        for c in KEYS_SHARP[:n]:acc[c]=1
    else:
        for c in KEYS_FLAT[:-n]:acc[c]=-1
    return acc,tonic,minor

TOK=re.compile(r'!\w*!|"[^"]*"|\[[A-Za-z]:[^\]]*\]|\[\d|\|\]|\|\||\|:|:\||\[\||\||::|\(\d|[()]|\\|(?P<chord>\[(?:[\^_=]*[A-Ga-g][,\']*-?)+\])(?P<cd>\d*/?\d*)-?|(?P<note>[\^_=]*[A-Ga-gzxyZ][,\']*)(?P<d>\d*/?\d*)(?P<tie>-?)|\s+|.')

def dur(s,L):
    if not s:return L
    if '/' in s:
        a,b=s.split('/');a=int(a) if a else 1;b=int(b) if b else 2;return L*F(a,b)
    return L*int(s)

def pitch(n,acc,bar):
    m=re.match(r'([\^_=]*)([A-Ga-g])([,\']*)',n);ac,l,o=m.groups()
    U=l.upper();oc=4 if l.isupper() else 5
    oc+=o.count("'")-o.count(',')
    if ac:
        a={'^':1,'^^':2,'_':-1,'__':-2,'=':0}[ac];bar[(U,oc)]=a
    else:a=bar.get((U,oc),acc.get(U,0))
    return 12*(oc+1)+STEP[U]+a

def parse(text):
    head={};voices={};cur=None;lyr=[];L=F(1,8);acc={};order=[]
    lines=text.split('\n')
    for ln in lines:
        if re.match(r'^[A-Za-z]:',ln) and not ln.startswith(('w:','W:')):
            k,v=ln[0],ln[2:].strip()
            if k=='L':a,b=v.split('/');L=F(int(a),int(b))
            elif k=='K':
                if cur is None:head['K']=v;acc=keysig(v)[0]
                else:voices[cur]['ev'].append(('K',v))
            elif k=='M':head.setdefault('M',v)
            elif k=='V':
                cur=v.split()[0]
                if cur not in voices:voices[cur]={'ev':[]};order.append(cur)
            continue
        if ln.startswith('w:') or ln.startswith('+:'):
            if cur==order[0]:lyr.append(ln[2:])
            continue
        if cur is None or not ln.strip() or ln.startswith('%'):continue
        voices[cur]['ev'].append(('M',ln))
    out={}
    for vid in order:
        t=F(0);notes=[];a=dict(acc);bar={};pend_tie=None;tup=None
        for kind,ln in voices[vid]['ev']:
            if kind=='K':a=keysig(ln)[0];continue
            for m in TOK.finditer(ln):
                s=m.group(0)
                if s.startswith('|') or s.endswith('|') or s=='::':
                    bar={}
                    if vid==order[0] and 'first_bar' not in head and t>0:head['first_bar']=t
                    continue
                if s.startswith('(') and len(s)==2 and s[1].isdigit():tup=[int(s[1]),int(s[1])];continue
                if m.group('chord'):
                    ps=[pitch(x,a,bar) for x in re.findall(r'[\^_=]*[A-Ga-g][,\']*',m.group('chord'))]
                    d=dur(m.group('cd'),L);tie=m.group(0).endswith('-') or '-]' in m.group('chord')
                elif m.group('note'):
                    n=m.group('note');d=dur(m.group('d'),L);tie=bool(m.group('tie'))
                    ps=[] if n[-1] in 'zxyZ' or re.sub(r'[\^_=,\']','',n) in 'zxyZ' else [pitch(n,a,bar)]
                else:continue
                if tup:d=d*F(2 if tup[0]==3 else tup[0]-1,tup[0]);tup[1]-=1
                if tup and tup[1]<=0:tup=None
                cont=pend_tie is not None and ps and set(ps)&set(pend_tie)
                notes.append({'t':t,'d':d,'p':ps,'tied_from':bool(cont),'rest':not ps})
                pend_tie=ps if tie else None
                t+=d
        out[vid]=notes
    # lyric slots on voice 1: tokens align to notes that are not rests and not tie continuations
    toks=' '.join(lyr).split()
    v1=[n for n in out[order[0]] if not n['rest'] and not n['tied_from']]
    slots={};i=0;last=None
    for tk in toks:
        if i>=len(v1):break
        if tk=='*':i+=1;continue
        if tk=='_' :i+=1;continue
        hold=tk.endswith('_');name=tk.rstrip('_').rstrip('-')
        slots[name]=v1[i]['t'];i+=1
        while hold and i<len(v1):  # melisma: following note(s) under one syllable; one '_' = one more note
            i+=1;hold=False
    return {'pickup':head.get('first_bar',F(0)),'head':head,'voices':out,'order':order,'slots':slots,'L':L,'K':head.get('K','C'),'M':head.get('M','4/4')}
