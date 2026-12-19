#!/usr/bin/env python3
"""Turns a Bible in USFM (one file per book) or a BibleNLP verse-per-line file into the
JSON that Pangaral reads: [book][chapter][verse] = text, 66 books in the usual order.
A verse that the edition joins to the one before it (\\v 12-13) is stored as "\\u0001".

  bible_import.py usfm <folder> <out.json> [--titles]     (--titles keeps Psalm titles in verse 1)
  bible_import.py jb <folder of per-book JSON> <out.json>
  bible_import.py vref <corpus.txt> <vref.txt> <out.json>
"""
import sys,re,json,os,glob
BOOKS='GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV'.split()
SHAPE=json.load(open(os.path.join(os.path.dirname(__file__),'..','sermon-slides','bibles','kjv.json')))
SHAPE=[[len(c) for c in b] for b in SHAPE]
J='\u0001'
MOVED={}
def clean(t):
    t=re.sub(r'\\f .*?\\f\*','',t,flags=re.S);t=re.sub(r'\\x .*?\\x\*','',t,flags=re.S);t=re.sub(r'\\fe .*?\\fe\*','',t,flags=re.S)
    t=re.sub(r'\\ref ([^|\\]*)\|[^\\]*\\ref\*',r'\1',t)
    t=re.sub(r'\\\+?w ([^|\\]*)(\|[^\\]*)?\\\+?w\*',r'\1',t)
    t=re.sub(r'\\\+?[a-z0-9]+\*','',t);t=re.sub(r'\\\+?[a-z0-9]+ ?','',t)
    t=t.replace('//',' ').replace('\u00a0',' ').replace('~',' ');return re.sub(r'\s+',' ',t).strip()
SKIP=('id','rem','h','toc','mt','ms','mr','s','sr','r','sp','cl','cp','ie','imt','is','ip','ipr','iot','io','ili','im','qa','cd','iex','restore','sts','usfm','ide')
def usfm(folder,titles):
    out=[[['']*n for n in b] for b in SHAPE];extra=[]
    files={}
    for f in glob.glob(os.path.join(folder,'**','*'),recursive=True):
        if os.path.isfile(f):
            m=re.search(r'\\id (\w{3})',open(f,encoding='utf-8-sig').read(200))
            if m and m.group(1) in BOOKS:files[m.group(1)]=f
    assert len(files)==66,sorted(set(BOOKS)-set(files))
    for bi,code in enumerate(BOOKS):
        c=0;cur=None;buf=[];pend=''
        def flush():
            nonlocal cur,buf
            if cur is None:return
            v1,v2=cur;t=clean(' '.join(buf))
            if c<=len(out[bi]):
                ch=out[bi][c-1]
                if v1<=len(ch):
                    ch[v1-1]=(ch[v1-1]+' '+t).strip() if ch[v1-1] and ch[v1-1]!=J else t
                    for v in range(v1+1,v2+1):
                        if v<=len(ch):ch[v-1]=J
                        else:extra.append((code,c,v))
                else:
                    extra.append((code,c,v1))
                    if (code,c,v1) in MOVE:MOVED[(code,c,v1)]=t
                    elif ch and t:ch[-1]=(ch[-1]+' '+t).strip()
            cur=None;buf=[]
        for line in open(files[code],encoding='utf-8-sig').read().split('\n'):
            line=line.strip()
            if not line:continue
            m=re.match(r'\\(\w+)\*? ?(.*)',line) if line.startswith('\\') else None
            mk=m.group(1) if m else '';rest=m.group(2) if m else line
            if mk=='c':flush();c=int(re.match(r'\d+',rest).group());continue
            if mk=='d' and '\\v ' not in rest:
                if titles:pend=clean(rest)
                continue
            if mk=='d' and not titles:
                # a Psalm title written inside verse 1: keep only what follows on the next lines
                mm=re.match(r'\\v (\d+)',rest)
                if mm:flush();cur=(int(mm.group(1)),int(mm.group(1)));buf=[]
                continue
            if mk!='v' and re.sub(r'\d+$','',mk) in SKIP:continue
            if m and mk!='v':line=rest
            parts=re.split(r'\\v (\d+)(?:[-–,](\d+))?[a-z]? ?',line)
            if parts[0].strip() and cur is not None:buf.append(parts[0])
            for i in range(1,len(parts),3):
                flush();cur=(int(parts[i]),int(parts[i+1] or parts[i]));buf=[(pend+' ' if pend else '')+parts[i+2]];pend=''
        flush()
    return out,extra
def vref(corpus,refs):
    out=[[['']*n for n in b] for b in SHAPE];extra=[];last=None
    for t,r in zip(open(corpus,encoding='utf-8'),open(refs,encoding='utf-8')):
        m=re.match(r'(\w{3}) (\d+):(\d+)',r.strip())
        if not m or m.group(1) not in BOOKS:continue
        bi=BOOKS.index(m.group(1));c=int(m.group(2));v=int(m.group(3));t=re.sub(r'\s+',' ',t).strip()
        if c>len(out[bi]) or v>len(out[bi][c-1]):
            if t and t!='<range>':extra.append((m.group(1),c,v))
            continue
        out[bi][c-1][v-1]=J if t=='<range>' else t
    return out,extra
def jb(folder):
    """per-book JSON from the Json-Bibles collection (made from eBible.org's files)"""
    out=[[['']*n for n in b] for b in SHAPE];extra=[]
    fs=glob.glob(os.path.join(folder,'*.json'));assert len(fs)==66,len(fs)
    for f in fs:
        code=re.match(r'\d+-(\w{3})',os.path.basename(f)).group(1);bi=BOOKS.index(code)
        for v in json.load(open(f,encoding='utf-8'))['verses']:
            c=int(v['chapter']);m=re.match(r'(\d+)(?:[-–,](\d+))?',v['verse_number'])
            if not m:continue
            v1=int(m.group(1));v2=int(m.group(2) or v1);t=re.sub(r'<footnote.*?</footnote>|<cross.*?</cross[^>]*>','',v['text'],flags=re.S);t=re.sub(r'<[^>]+>','',t);t=re.sub(r'\s+',' ',t.replace('\u00a0',' ')).strip()
            if c>len(out[bi]) or v1>len(out[bi][c-1]):
                extra.append((code,c,v1))
                if (code,c,v1) in MOVE:MOVED[(code,c,v1)]=t
                elif c<=len(out[bi]) and t:out[bi][c-1][-1]=(out[bi][c-1][-1]+' '+t).strip()
                continue
            ch=out[bi][c-1];ch[v1-1]=(ch[v1-1]+' '+t).strip() if ch[v1-1] not in('',J) else t
            for x in range(v1+1,v2+1):
                if x<=len(ch):ch[x-1]=J
    return out,extra
MOVE={('ROM',14,24):('ROM',16,25),('ROM',14,25):('ROM',16,26),('ROM',14,26):('ROM',16,27)}
def settle(data,extra,moved):
    """Majority-text editions print the Romans doxology at 14:24-26: keep it findable at 16:25-27 too.
    An edition whose 2 Corinthians 13 ends at verse 13 answers 13:14 with its verse 13."""
    for (code,c,v),t in moved.items():
        b2,c2,v2=MOVE[(code,c,v)];bi=BOOKS.index(b2)
        if data[bi][c2-1][v2-1]=='':data[bi][c2-1][v2-1]=t
    b=BOOKS.index('2CO')
    if data[b][12][13]=='' and data[b][12][12]:data[b][12][13]=J
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='usfm':data,extra=usfm(a[1],'--titles' in a);dst=a[2]
    elif a[0]=='jb':data,extra=jb(a[1]);dst=a[2]
    else:data,extra=vref(a[1],a[2]);dst=a[3]
    settle(data,extra,MOVED)
    json.dump(data,open(dst,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    tot=sum(len(c) for b in data for c in b);emp=sum(1 for b in data for c in b for v in c if v=='');jn=sum(1 for b in data for c in b for v in c if v==J)
    print(dst,os.path.getsize(dst),'verses',tot,'empty',emp,'joined',jn,'outside the usual numbering',len(extra),extra[:8])
