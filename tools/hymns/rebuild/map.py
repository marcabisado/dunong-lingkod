import os,re,glob,sys,json
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(HERE,'..'));sys.path.insert(0,os.path.join(HERE,'..','..','packs'))
import h1,h2,h3,h4,carols
FH=os.environ.get('FREEHYMNS','/tmp/fh')
norm=lambda s:re.sub(r'[^a-z]','',s.lower().replace('’','').replace("'",''))
T={}
for f in glob.glob(FH+'/en/*/*.txt'):
    t=open(f,encoding='utf-8').read();first=t.split('\n')[0].strip()
    tune=re.search(r'^Tune:\s*(.+)$',t,re.M);T[f]=(first,tune.group(1).strip() if tune else '',t)
MUS={norm(os.path.basename(f)[:-4]):f for f in glob.glob(FH+'/music/*/*.abc')}
ALIAS={'Doxology':('','OldHundredth'),'My Jesus, I Love Thee':('MyJesusILoveThee','Gordon'),'Glory to His Name':('GloryToHisName','GloryToHisName'),
 'Near the Cross':('JesusKeepMeNearTheCross','NearTheCross'),'The First Noel':('TheFirstNoel','TheFirstNowell'),'Silent Night':('','StilleNacht'),
 'A Mighty Fortress Is Our God':('','EinFesteBurg'),'All Hail the Power of Jesus\' Name':('','Coronation'),'It Came Upon the Midnight Clear':('','Carol'),
 'We Three Kings':('','KingsOfOrient'),'God Rest Ye Merry, Gentlemen':('','GodRestYouMerry'),'I Need Thee Every Hour':('','Need'),'The Solid Rock':('','SolidRock')}
def find(x):
    n=norm(x['title']);al=ALIAS.get(x['title'],('',''))
    hits=[f for f,(fi,tu,_) in T.items() if norm(fi)==n or norm(os.path.basename(f)[:-4])==n or (al[0] and norm(os.path.basename(f)[:-4])==norm(al[0]))]
    if not hits: hits=[f for f,(fi,tu,_) in T.items() if norm(fi).startswith(n[:14])]
    tf=hits[0] if hits else None
    cands=[]
    if tf: cands+= [T[tf][1], os.path.basename(tf)[:-4]]
    m=re.search(r'\(([A-Z][A-Za-z\' .!]+?)(,|\))',x['music']);
    if m: cands.append(m.group(1).title())
    cands+= [al[1], x['title']]
    mf=next((MUS[norm(c)] for c in cands if c and norm(c) in MUS),None)
    if not mf:
        for c in cands:
            if c:
                k=[v for kk,v in MUS.items() if kk.startswith(norm(c)) and len(norm(c))>4]
                if k: mf=k[0];break
    return tf,mf
if __name__=='__main__':
    ok=0;out={}
    for x in h1.H:
        tf,mf=find(x);out[x['title']]=(tf,mf);ok+=bool(tf and mf)
        if not(tf and mf):print('MISSING',x['title'],tf,mf)
    print(ok,len(h1.H));json.dump(out,open('/tmp/rch/map.json','w'),indent=1)
