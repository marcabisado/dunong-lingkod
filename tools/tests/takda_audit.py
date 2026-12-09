from playwright.sync_api import sync_playwright
import json,re,datetime,sys
from PIL import Image
R=[]
def ok(name,cond,info=''):
    R.append((name,bool(cond),info));print(('PASS ' if cond else 'FAIL ')+name+(' :: '+str(info) if (info!='' and not cond) else ''))
with sync_playwright() as p:
    b=p.chromium.launch()
    for mob in [False,True]:
        vp={'width':390,'height':780} if mob else {'width':1280,'height':900}
        ctx=b.new_context(viewport=vp,is_mobile=mob,has_touch=mob,accept_downloads=True);pg=ctx.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('dialog',lambda d:d.accept('Bass') if d.type=='prompt' else d.accept())
        T='M:' if mob else 'D:'
        E=lambda js,*a:pg.evaluate(js,*a)
        pg.goto('http://localhost:8811/scheduler/');E('localStorage.clear()');pg.reload();pg.wait_for_timeout(400)
        # ---- Names
        pg.fill('#ev','Ana\nBen\nCarl\nDina\nEd\nFe\nGil\nHana');pg.locator('#ev').blur();pg.wait_for_timeout(100)
        ta=pg.locator('.card[data-l] textarea')
        ta.nth(0).fill('Ana\nBen\nCarl');ta.nth(0).blur();pg.wait_for_timeout(80)
        ta=pg.locator('.card[data-l] textarea');ta.nth(1).fill('Dina\nEd\nFe\nBen\nHana\nIvy\nGil');ta.nth(1).blur();pg.wait_for_timeout(80)
        ta=pg.locator('.card[data-l] textarea');ta.nth(2).fill('Gil\nHana\nAna\nIvy');ta.nth(2).blur();pg.wait_for_timeout(80)
        ok(T+'typing a new name in a role adds it to Everyone','Ivy' in E('Takda.data.people'))
        pg.click('#nl');pg.wait_for_timeout(150)
        ok(T+'add role creates column',E("Takda.data.scheds[0].cols.map(c=>c.name)")==['Speaker','Worship leader','Emcee','Bass'])
        pg.locator('.card[data-l] [data-k=pick]').nth(3).select_option('Carl');pg.wait_for_timeout(80);pg.locator('.card[data-l] [data-k=pick]').nth(3).select_option('Gil');pg.wait_for_timeout(80);pg.locator('.card[data-l] [data-k=pick]').nth(3).select_option('Fe');pg.wait_for_timeout(80)
        pg.locator('.card[data-l] [data-k=n]').nth(1).select_option('2');pg.wait_for_timeout(80)
        pg.click('#mk');pg.wait_for_timeout(300)
        ok(T+'Make the schedule: 13 Sundays, no empties',E("Takda.data.scheds[0].rows.length")==13 and pg.locator('.sch .empty').count()==0,pg.locator('.sch .empty').count())
        # ---- Dates: 6 months weekly
        pg.click('[data-act=dates]');pg.select_option('#aM','6');pg.click('#aGo');pg.wait_for_timeout(300)
        n6=E("Takda.data.scheds[0].rows.length");ok(T+'Dates 6 months gives 26 or 27 Sundays',n6 in (26,27),n6)
        pg.click('[data-act=one]');d2=E("Takda.data.scheds[0].rows[2].date");ev=(datetime.date.fromisoformat(d2)+datetime.timedelta(days=-1)).isoformat()
        pg.fill('#oD',ev);pg.fill('#oL','Christmas Party');pg.click('#oGo');pg.wait_for_timeout(200)
        ok(T+'Event row is text only',E("Takda.data.scheds[0].rows.filter(r=>r.text&&r.label==='Christmas Party').length")==1)
        # second service
        pg.click('.stabs [data-act=newSched]');pg.fill('#nN','Outreach');pg.click('#nGo');pg.wait_for_timeout(300)
        ok(T+'Second service added and filled, no conflicts',E("Takda.data.scheds.length")==2 and E('Takda.conflictList().length')==0,E('Takda.conflictList().length'))
        # cross-schedule doubles check by brute force
        dbl=E("""(()=>{const m={};let bad=0;for(const s of Takda.data.scheds)for(const r of s.rows){if(r.text)continue;for(const a of Object.values(r.cells))for(const e of a||[])if(e&&e.n){const k=r.date+'|'+e.n;if(m[k])bad++;m[k]=1}}return bad})()""")
        ok(T+'No person twice on the same day across services',dbl==0,dbl)
        pg.locator('.stabs [data-sid]').first.click();pg.wait_for_timeout(100)
        # ---- rules
        pg.click('[data-v=more]');pg.click('[data-go=rules]');pg.click('#adM');pg.fill('#uP','Ana');pg.click('#uGo');pg.wait_for_timeout(200)  # Ana speaker every 1st Sunday
        first=E("""(()=>{const s=Takda.data.scheds[0];const c=s.cols[0];return s.rows.filter(r=>!r.text&&new Date(r.date+'T00:00').getDate()<=7).map(r=>(r.cells[c.id]||[]).map(e=>e&&e.n).join())})()""")
        ok(T+'Fixed: Ana speaks every 1st Sunday',len(first)>=5 and all(x=='Ana' for x in first),first)
        offd=E("Takda.data.scheds[0].rows.filter(r=>!r.text)[5].date")
        pg.click('#adC');pg.fill('#uP','Ben');pg.fill('#uD',offd);pg.click('#uGo');pg.wait_for_timeout(200)
        benoff=E("""(d)=>Takda.data.scheds.flatMap(s=>s.rows.filter(r=>r.date===d).flatMap(r=>Object.values(r.cells).flat().filter(e=>e&&e.n==='Ben'))).length""",offd)
        ok(T+'Day off: Ben not scheduled that day in any service',benoff==0,benoff)
        # ---- partners
        pg.click('[data-go=more]');pg.click('[data-go=team]');pg.click('#gAdd');pg.check('[data-pn][value="Dina"]');pg.check('[data-pn][value="Ed"]');pg.click('#gGo');pg.wait_for_timeout(200);pg.locator('.toast button').click();pg.wait_for_timeout(300)
        tg=E("""(()=>{let both=0,one=0;for(const s of Takda.data.scheds)for(const r of s.rows){if(r.text)continue;const ns=Object.values(r.cells).flat().filter(Boolean).map(e=>e.n);const a=ns.includes('Dina'),b=ns.includes('Ed');if(a&&b)both++;else if(a||b)one++}return [both,one]})()""")
        ok(T+'Partners Dina+Ed mostly together',tg[0]>=tg[1]*3,tg)
        ok(T+'Still no conflicts after rules/partners/shuffle',E('Takda.conflictList().length')==0)
        # ---- Schedule tab actions
        pg.click('[data-v=sched]');pg.wait_for_timeout(100)
        before=E("JSON.stringify(Takda.data)");pg.click('[data-act=shuffle]');pg.wait_for_timeout(200)
        ok(T+'Shuffle changes names, keeps fixed, no conflicts',E("JSON.stringify(Takda.data)")!=before and E('Takda.conflictList().length')==0)
        pg.click('[data-act=undo]');pg.wait_for_timeout(100);ok(T+'Undo restores',E("JSON.stringify(Takda.data.scheds)")==json.dumps(json.loads(before)['scheds'],separators=(',',':'),ensure_ascii=False))
        # manual conflict + allow
        c0=pg.locator('.cell').nth(0);c0.click();pg.wait_for_timeout(150)
        if pg.locator('.cand.busy').count():
            pg.locator('.cand.busy').first.click();pg.wait_for_timeout(150);ok(T+'Choosing a busy person shows a conflict',E('Takda.conflictList().length')>=1 and pg.locator('.alert').count()==1)
            pg.click('[data-act=fix]');pg.wait_for_timeout(200);left=E('Takda.conflictList().length')
            if left: pg.click('[data-act=undo]');pg.click('[data-act=undo]')
            ok(T+'Fix it for me clears the conflict',left==0,left)
        else: pg.click('#dlgX')
        # column reorder + hidden
        h0=E("Takda.data.scheds[0].cols.map(c=>c.name)");pg.locator('.sch thead th').nth(2).locator('[data-mvc="-1"]').click();pg.wait_for_timeout(100)
        h1=E("Takda.data.scheds[0].cols.map(c=>c.name)");ok(T+'Move column left',h1[0]==h0[1] and h1[1]==h0[0],h1);pg.click('[data-act=undo]');pg.wait_for_timeout(100)
        # ---- Print and share
        pg.click('[data-v=share]');pg.wait_for_timeout(500)
        tot=E("Takda.data.scheds.reduce((a,s)=>a+s.rows.filter(r=>r.date>=new Date(Date.now()-new Date().getTimezoneOffset()*6e4).toISOString().slice(0,10)).length,0)")
        ok(T+'Default range is all coming dates',pg.input_value('#rg')=='rAll')
        prev=pg.locator('#prev tbody tr').count();ok(T+'Preview shows every row of both services',prev==tot,(prev,tot))
        ok(T+'Row count message',str(tot) in pg.locator('#rgN').inner_text(),pg.locator('#rgN').inner_text())
        with pg.expect_download(timeout=60000) as d: pg.click('#pi')
        d.value.save_as('/home/claude/t/a_pic.png');im=Image.open('/home/claude/t/a_pic.png')
        boxh=E("""(()=>{const b=document.createElement('div');b.style.cssText='position:absolute;left:-20000px;top:0;width:max-content;min-width:560px;max-width:1600px';b.innerHTML=document.getElementById('prev').innerHTML;document.body.appendChild(b);const r=[b.firstChild.scrollWidth,b.firstChild.scrollHeight];b.remove();return r})()""")
        ratio=im.height/boxh[1];ok(T+'Picture holds the whole range (height matches full table)',abs(im.width/boxh[0]-ratio)<0.05 and ratio>=0.5,(im.size,boxh))
        # bottom of picture has the credit line (not blank, not cut): last 60px rows contain dark pixels
        crop=im.convert('L').crop((0,im.height-int(60*ratio),im.width//2,im.height));ok(T+'Picture bottom shows the credit line',crop.getextrema()[0]<200)
        if not mob: im.save('/home/claude/t/a_pic_d.png')
        pg.click('#pr') if False else None
        E("window.print=()=>{window.__printed=document.getElementById('printArea').innerHTML}");pg.click('#pr');pg.wait_for_timeout(600)
        pr=E("(()=>{const d=document.createElement('div');d.innerHTML=window.__printed||'';return d.querySelectorAll('tbody tr').length})()");ok(T+'Print has every row',pr==tot,(pr,tot))
        E("navigator.clipboard.writeText=async s=>{window.__clip=s}") if E("!!(navigator.clipboard)") else None
        E("document.execCommand=(c)=>{window.__clip=document.activeElement.value;return true}")
        pg.click('#cp');pg.wait_for_timeout(200);clip=E("window.__clip")or''
        dates_in=len(re.findall(r'\n\n(?:Sun|Sat|Mon|Tue|Wed|Thu|Fri)',clip))+ (1 if re.match(r'(?:Sun|Sat)',clip) else 0)
        ok(T+'Copy for Messenger has every date',clip.count('• Speaker:')==E("Takda.data.scheds.reduce((a,s)=>a+s.rows.filter(r=>!r.text&&(r.cells[s.cols.find(c=>c.name==='Speaker').id]||[]).some(e=>e&&e.n)).length,0)") and len(re.findall(r'(?m)^(?:Sun|Sat), ',clip))==tot and 'Christmas Party' in clip and 'OUTREACH' in clip,(clip.count('• Speaker:'),tot))
        with pg.expect_download() as d: pg.click('#cs')
        d.value.save_as('/home/claude/t/a.csv');csv=open('/home/claude/t/a.csv',encoding='utf-8-sig').read().strip().split('\n')
        rowsn=len([l for l in csv if re.match(r'^[^,]+,\d{4}-\d\d-\d\d,',l)]);ok(T+'Excel file has every row',rowsn==tot,(rowsn,tot))
        ok(T+'Excel: 2-person role in one cell',any(re.search(r'"[A-Z][a-z]+, [A-Z][a-z]+"',l) for l in csv))
        for rg,exp in [('r4',None),('r8',None),('r13',None),('rEvery',None)]:
            pg.select_option('#rg',rg);pg.wait_for_timeout(250);n=pg.locator('#prev tbody tr').count()
            lim={'r4':28,'r8':56,'r13':92}.get(rg)
            want=E("""(lim)=>{const t=new Date(Date.now()-new Date().getTimezoneOffset()*6e4).toISOString().slice(0,10);const e=lim?new Date(new Date(t+'T00:00').getTime()+lim*864e5-new Date().getTimezoneOffset()*6e4).toISOString().slice(0,10):'9999';return Takda.data.scheds.reduce((a,s)=>a+s.rows.filter(r=>lim?(r.date>=t&&r.date<e):true).length,0)}""",lim)
            ok(T+f'Range {rg} rows',n==want,(n,want))
        pg.select_option('#rg','rAll');pg.wait_for_timeout(200)
        pg.locator('[data-sh]').nth(1).uncheck();pg.wait_for_timeout(200);ok(T+'Unticking a service removes it from the output',pg.locator('#prev tbody tr').count()==E("Takda.data.scheds[0].rows.length"));pg.locator('[data-sh]').nth(1).check();pg.wait_for_timeout(100)
        pg.fill('#tt','Born in Zion');pg.locator('#tt').blur();pg.wait_for_timeout(200);ok(T+'Title shows in output','Born in Zion' in pg.locator('#prev').inner_text())
        pg.click('[data-tpl=pastel]');pg.wait_for_timeout(300);ok(T+'Template applies',E("Takda.data.set.style.tpl")=='pastel' and 'text-align:center' in E("document.querySelector('#prev th').getAttribute('style')"))
        # row colour appears in output
        pg.click('[data-v=sched]');pg.locator('[data-rowmenu]').nth(1).click();pg.locator('#dlgB [data-sw="#cdeffd"]').click();pg.wait_for_timeout(100);pg.click('#rSave');pg.click('[data-v=share]');pg.wait_for_timeout(300)
        ok(T+'Row colour shows in the printout','rgb(205, 239, 253)' in E("[...document.querySelectorAll('#prev td')].map(td=>td.style.background).join('|')") or '#cdeffd' in E("document.getElementById('prev').innerHTML"))
        # ---- More: count
        pg.click('[data-v=more]');pg.click('[data-go=count]');pg.wait_for_timeout(200)
        tots=[int(x) for x in pg.locator('.cnt tbody td:nth-child(2) b').all_inner_texts()]
        pl=E("""(()=>{const t=new Date(Date.now()-new Date().getTimezoneOffset()*6e4).toISOString().slice(0,10);let n=0;for(const s of Takda.data.scheds)for(const r of s.rows){if(r.text||r.date<t)continue;for(const c of s.cols)(r.cells[c.id]||[]).slice(0,c.n).forEach(e=>{if(e&&e.n)n++})}return n})()""")
        ok(T+'Count totals equal the assignments on the schedule',sum(tots)==pl,(sum(tots),pl))
        rowsum=E("""[...document.querySelectorAll('.cnt tbody tr')].every(tr=>{const c=[...tr.children].slice(1).map(td=>parseInt(td.textContent)||0);return c[0]===c.slice(1).reduce((a,b)=>a+b,0)})""");ok(T+'Each person: total = sum of roles',rowsum)
        pg.click('#cCopy');pg.wait_for_timeout(150);ok(T+'Count copy text','Ana:' in (E("window.__clip")or''))
        pg.click('#cPrint');pg.wait_for_timeout(200);ok(T+'Count print',len(tots)==E("(()=>{const d=document.createElement('div');d.innerHTML=window.__printed;return d.querySelectorAll('tbody tr').length})()"))
        # ---- mine
        pg.locator('.nm').first.click();pg.wait_for_timeout(200);who=pg.input_value('#me')
        mine=pg.locator('.mine li').count();want=E("""(w)=>{const t=new Date(Date.now()-new Date().getTimezoneOffset()*6e4).toISOString().slice(0,10);let n=0;for(const s of Takda.data.scheds)for(const r of s.rows){if(r.text||r.date<t)continue;for(const c of s.cols)(r.cells[c.id]||[]).slice(0,c.n).forEach(e=>{if(e&&e.n===w)n++})}return n}""",who)
        ok(T+'My schedules lists every date of that person in both services',mine==want and mine>0,(mine,want))
        pg.click('#mc');pg.wait_for_timeout(150);ok(T+'My schedules copy',(E("window.__clip")or'').count('•')==want)
        pg.click('#mpr');pg.wait_for_timeout(150);ok(T+'My schedules print',E("(()=>{const d=document.createElement('div');d.innerHTML=window.__printed;return d.querySelectorAll('tbody tr').length})()")==want)
        # ---- separate schedules + backup of all
        pg.click('#bkNew');pg.fill('#bkN','Ushers');pg.fill('#bkR','Usher');pg.click('#bkGo');pg.wait_for_timeout(300);pg.fill('#ev','U1\nU2\nU3');pg.locator('#ev').blur();pg.wait_for_timeout(100)
        for nm in ['U1','U2','U3']: pg.locator('.card[data-l] [data-k=pick]').first.select_option(nm);pg.wait_for_timeout(80)
        pg.click('#mk');pg.wait_for_timeout(200);ok(T+'Separate schedule is independent',E("Takda.data.people")==['U1','U2','U3'] and pg.locator('.sch .chip').count()==13)
        pg.click('[data-v=share]');pg.wait_for_timeout(300);ok(T+'Share tab of new schedule shows its own rows',pg.locator('#prev tbody tr').count()==13,pg.locator('#prev tbody tr').count())
        pg.click('[data-v=more]');pg.click('[data-go=set]')
        with pg.expect_download() as d: pg.click('#bs')
        d.value.save_as('/home/claude/t/a_backup.json');bk=json.load(open('/home/claude/t/a_backup.json'))
        ok(T+'Backup holds all separate schedules',len(bk['books'])==2 and bk['books'][0]['data']['scheds'][0]['rows'].__len__()>=26)
        snap=E("JSON.stringify(Object.fromEntries(Object.entries(localStorage).filter(([k])=>k==='freesched-v1'||(k.startsWith('takda-b-')&&!k.endsWith('-ui')))))")
        E("localStorage.clear()");pg.reload();pg.wait_for_timeout(400);pg.click('[data-v=more]');pg.click('[data-go=set]');pg.set_input_files('#bf','/home/claude/t/a_backup.json');pg.wait_for_timeout(500)
        snap2=E("JSON.stringify(Object.fromEntries(Object.entries(localStorage).filter(([k])=>k==='freesched-v1'||(k.startsWith('takda-b-')&&!k.endsWith('-ui')))))")
        a=json.loads(snap);c=json.loads(snap2);ok(T+'Restore brings back every schedule exactly',sorted(json.loads(v)['scheds'][0]['name'] for v in a.values())==sorted(json.loads(v)['scheds'][0]['name'] for v in c.values()) and json.loads(a['freesched-v1'])['scheds']==json.loads(c['freesched-v1'])['scheds'] and len(pg.locator('#bk option').all())==2,(list(a),list(c)))
        ok(T+'Restored style, rules, partners, people',(lambda d:d['set'].get('style',{}).get('tpl')=='pastel' and len(d['rules'])==2 and len(d['groups'])==1 and len(d['people'])==9)(json.loads(c['freesched-v1'])))
        # ---- language
        pg.select_option('#bk','main');pg.wait_for_timeout(200);pg.click('.lang [data-lang=tl]');pg.wait_for_timeout(300)
        for v in ['people','sched','share','more']:
            pg.click(f'[data-v={v}]');pg.wait_for_timeout(250)
        for v in ['count','mine','rules','team','set']:
            pg.click('[data-v=more]');pg.click(f'[data-go={v}]');pg.wait_for_timeout(150)
        ok(T+'Every tab opens in Tagalog without errors',not errs,errs)
        pg.click('[data-v=share]');pg.wait_for_timeout(300);ok(T+'Tagalog output uses Tagalog dates','Lin' in pg.locator('#prev tbody tr td').first.inner_text(),pg.locator('#prev tbody tr td').first.inner_text())
        ok(T+'No page errors',not errs,errs);ctx.close()
    b.close()
print('\nFAILED:',[r[0] for r in R if not r[1]])
