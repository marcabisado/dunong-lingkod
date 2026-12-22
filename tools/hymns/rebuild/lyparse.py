"""Tiny reader for one LilyPond hymn file (relative mode, english note names): voices, lyrics -> same structure as abcparse."""
import re
from fractions import Fraction as F
STEP={'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11};IDX='cdefgab'

def voice(src,name):
    m=re.search(name+r'\s*=\s*\\relative\s+([a-g][,\']*)\s*\{(.*?)\n\}',src,re.S);ref,body=m.group(1),m.group(2)
    body=re.sub(r'%.*','',body)
    body=re.sub(r'\\set\s+melismaBusyProperties\s*=\s*#\'\(\)','@MEL@',body)
    body=re.sub(r'\\(global|autoBeamOff|bar\s+"[^"]*"|break|partial\s+\d+|set [^\n]*)','',body)
    # reference pitch: letter index + octave (c' = octave 4)
    def oc(marks):return marks.count("'")-marks.count(',')
    last=(IDX.index(ref[0]),4+oc(ref[1:])-1)
    t=F(0);d=F(1,4);notes=[];tie=False;slur=0;mel_on=True
    for tok in re.finditer(r'@MEL@|([a-g](?:ss|ff|s|f)?)([\',]*)(\d+\.?)?(~?)|(r)(\d+\.?)?|\(|\)|\[|\]|\|',body):
        s=tok.group(0)
        if s=='@MEL@':mel_on=False;continue
        if s=='(':
            slur=2;continue
        if s==')':slur=0;continue
        if s in '[]|':continue
        if tok.group(5):
            if tok.group(6):d=dur(tok.group(6))
            notes.append({'t':t,'d':d,'p':[],'rest':True,'tied_from':False});t+=d;continue
        nm,marks,du,ti=tok.group(1),tok.group(2),tok.group(3),tok.group(4)
        li=IDX.index(nm[0]);lo,lc=last
        # nearest octave to the last note (within a fourth)
        cands=[(abs((li+7*o)-(lo+7*lc)),o) for o in (lc-1,lc,lc+1)]
        o=min(cands)[1]+oc(marks)
        acc={'s':1,'ss':2,'f':-1,'ff':-2}.get(nm[1:],0)
        pitch=12*(o+1)+STEP[nm[0]]+acc
        if du:d=dur(du)
        inslur=slur==2
        notes.append({'t':t,'d':d,'p':[pitch],'rest':False,'tied_from':tie,'melisma':inslur and mel_on})
        if slur==1:slur=2
        tie=bool(ti);last=(li,o);t+=d
    return notes

def dur(s):
    dot=s.endswith('.');n=int(s.rstrip('.'));v=F(1,n);return v*F(3,2) if dot else v

def parse_ly(src):
    key=re.search(r'\\key\s+([a-g](?:s|f)?)\s+\\(major|minor)',src);tm=re.search(r'\\time\s+(\d+/\d+)',src).group(1)
    k=key.group(1);K=k[0].upper()+{'s':'#','f':'b','':''}[k[1:]]+('m' if key.group(2)=='minor' else '')
    V={n:voice(src,n) for n in ('melody','alto','tenor','bass')}
    mel=[n for n in V['melody'] if not n['rest'] and not n['tied_from']]
    verses=[]
    for m in re.finditer(r'verse\w+\s*=\s*\\lyricmode\s*\{(.*?)\n\}',src,re.S):
        body=re.sub(r'\\set stanza = "[^"]*"','',m.group(1))
        lines=[l.strip() for l in body.strip().split('\n') if l.strip()]
        verses.append(lines)
    return {'voices':V,'mel':mel,'M':tm,'K':K,'verses':verses}

def render_ly(path,analyse,chord_at):
    import re
    src=open(path,encoding='utf-8').read();q=parse_ly(src)
    pk=re.search(r'\\partial\s+(\d+)',src);p={'pickup':F(1,int(pk.group(1))) if pk else F(0),'voices':q['voices'],'M':q['M'],'K':q['K'].replace('m','') if not q['K'].endswith('m') else q['K']}
    an,bl=analyse(p)
    elig=[n for n in q['mel'] if not n.get('melisma')]
    body=[]
    for vi,lines in enumerate(q['verses']):
        pos=0;prev=None;out=[]
        for line in lines:
            toks=line.split();txt='';j=0
            words=[];cur=''
            i=0;seq=[]
            while i<len(toks):
                tk=toks[i]
                if tk=='_':pos+=1;i+=1;continue
                hy=i+1<len(toks) and toks[i+1]=='--'
                t=elig[pos]['t'] if pos<len(elig) else None;pos+=1
                seq.append((tk,not hy,t));i+=2 if hy else 1
            for k,(sl,we,t) in enumerate(seq):
                if t is not None:
                    c=chord_at(an,t)
                    if c and (c!=prev or k==0):txt+=f'[{c}]';prev=c
                txt+=sl+(' ' if we else '')
            out.append(txt.rstrip())
        if vi==0 and len(out)>4:
            body+=['Verse 1:']+out[:4]+['','Chorus:']+out[4:]+['']
        else:body+=[f'Verse {vi+1}:']+out+['']
    fin=next((c for t,c in reversed(an) if c),None)
    return {'key':re.sub(r'(7|dim)$','',fin) if fin else q['K'],'time':q['M'],'body':'\n'.join(body).strip()+'\n','warn':[]}
