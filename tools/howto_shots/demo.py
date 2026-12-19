import json, time, urllib.request
B='http://localhost:8800'; API='https://songs-api.dunong.org'
def api(path,key=None,body=None,method='POST'):
    r=urllib.request.Request(B+path,method=method,data=json.dumps(body).encode() if body is not None else None,headers={'Content-Type':'application/json',**({'Authorization':'Bearer '+key} if key else {})})
    return json.loads(urllib.request.urlopen(r).read())
def make_team(name='Grace Community Church'):
    hy=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../../songs/hymns.json')))['songs']
    pick=['Amazing Grace','How Great Thou Art','Great Is Thy Faithfulness','Blessed Assurance','It Is Well with My Soul','Holy, Holy, Holy','What a Friend We Have in Jesus','To God Be the Glory',"'Tis So Sweet to Trust in Jesus",'Be Thou My Vision']
    songs=[s for s in hy if any(s['title'].startswith(p) for p in pick)][:10]
    for i,s in enumerate(songs): s['id']='h%02d'%i
    t=api('/api/teams',body={'name':name}); now=int(time.time()*1000); today=time.strftime('%Y-%m-%d')
    deck={'id':'dk1','title':'Walking by Faith','spk':'Ptr. Santos','slides':[{'type':'h','text':'1. Faith listens'},{'type':'v','ref':'Hebrews 11:1','text':'Now faith is the substance of things hoped for, the evidence of things not seen.'},{'type':'h','text':'2. Faith obeys'}]}
    ids=[s['id'] for s in songs]
    sets=[{'id':'set1','name':'Sunday Worship','date':today,'items':[{'song':ids[0]},{'song':ids[1]},{'song':ids[2]},{'deck':'dk1','title':'Walking by Faith','n':3},{'song':ids[3]}]},
          {'id':'set2','name':'Friday Cell Group','date':time.strftime('%Y-%m-%d',time.localtime(time.time()+5*86400)),'items':[{'song':ids[4]},{'song':ids[5]}]}]
    ch=[{'kind':'song','id':s['id'],'data':s,'updated':now} for s in songs]+[{'kind':'deck','id':'dk1','data':deck,'updated':now}]+[{'kind':'set','id':x['id'],'data':x,'updated':now} for x in sets]
    api(f"/api/t/{t['id']}/sync",t['key'],{'since':0,'changes':ch})
    return t,songs
DSF=1
def ctx(br,lang='en',mobile=True,w=None,h=None):
    kw={'viewport':{'width':w or 390,'height':h or 844},'device_scale_factor':2,'is_mobile':True,'has_touch':True} if mobile else {'viewport':{'width':w or 1366,'height':h or 768},'device_scale_factor':DSF}
    c=br.new_context(**kw)
    c.add_init_script(f"try{{localStorage.setItem('agapay-lang','{lang}');localStorage.setItem('presenter-lang','{lang}')}}catch(e){{}}")
    def relay(r):
        try: r.fulfill(response=r.fetch(url=r.request.url.replace(API,B),timeout=40000))
        except Exception:
            try: r.abort()
            except Exception: pass
    c.route(API+'/**',relay); return c
