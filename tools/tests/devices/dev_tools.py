import sys,os;sys.path.insert(0,'/tmp');from dev_common import *
with sync_playwright() as pw:
    br=pw.chromium.launch()
    for dn in DEV:
        c=ctx(br,dn,accept_downloads=True);errs=[]
        for u in ['/','/certificate/','/id/','/register/','/raffle/','/templates/','/bible-illustrations/','/privacy/','/songs/terms/','/sermon-slides/copyright/']:
            def t(u=u):
                G=c.new_page();G.on('pageerror',lambda e:errs.append(u+' '+str(e)[:150]))
                G.goto(B+u);G.evaluate("localStorage.setItem('agapay-lang','en')");G.reload();G.wait_for_timeout(1000)
                en=G.locator('body').inner_text()
                b=G.locator('[data-ag-lang=tl]:visible,[data-lang=tl]:visible,button:visible:text-is("TL"),button:visible:text-is("Tagalog"),a:visible:text-is("Tagalog")')
                if not b.count():ck(dn,f'{u} has a visible Tagalog switch',False,'none');G.close();return
                b.first.scroll_into_view_if_needed();b.first.click();G.wait_for_timeout(700)
                tl=G.locator('body').inner_text()
                ck(dn,f'{u} switches to Tagalog and remembers it',tl!=en and G.evaluate("localStorage.getItem('agapay-lang')")=='tl',G.evaluate("localStorage.getItem('agapay-lang')"))
                ck(dn,f'{u} Tagalog: no sideways scroll',G.evaluate('document.documentElement.scrollWidth<=innerWidth+2'),G.evaluate('document.documentElement.scrollWidth'))
                G.close()
            step(dn,u,t)
        def carry():
            G=c.new_page();G.goto(B+'/songs/');G.wait_for_timeout(1500)
            ck(dn,'Language choice carries into Awitan','Tagalog' not in G.locator('.wz').inner_text()[:0] and G.evaluate("document.documentElement.lang||''") in ('tl','fil','en','') and ('Maligayang' in G.locator('body').inner_text() or 'Piliin' in G.locator('body').inner_text() or 'Susunod' in G.locator('body').inner_text()),G.locator('body').inner_text()[:120]);G.close()
        step(dn,'carry',carry)
        def cert():
            G=c.new_page();G.on('pageerror',lambda e:errs.append('cert '+str(e)[:150]));G.goto(B+'/certificate/');G.evaluate("localStorage.setItem('agapay-lang','en')");G.reload();G.wait_for_timeout(1200)
            G.fill('#names','Ana Reyes\nBen Cruz');G.wait_for_timeout(600)
            with G.expect_download(timeout=40000) as dl:G.locator('#pdfAll').scroll_into_view_if_needed();G.locator('#pdfAll').click()
            ck(dn,'Certificate Maker: PDF for 2 names',os.path.getsize(dl.value.path())>5000);G.close()
        step(dn,'cert',cert)
        def idm():
            G=c.new_page();G.on('pageerror',lambda e:errs.append('id '+str(e)[:150]));G.goto(B+'/id/');G.wait_for_timeout(1200)
            G.fill('#names','Ana Reyes | Grade 3\nBen Cruz');G.wait_for_timeout(600)
            with G.expect_download(timeout=40000) as dl:G.locator('#pdfAll').scroll_into_view_if_needed();G.locator('#pdfAll').click()
            ck(dn,'ID Maker: PDF for 2 names',os.path.getsize(dl.value.path())>3000);G.close()
        step(dn,'id',idm)
        def raf():
            G=c.new_page();G.on('pageerror',lambda e:errs.append('raffle '+str(e)[:150]));G.goto(B+'/raffle/');G.wait_for_timeout(1200)
            ta=G.locator('textarea:visible').first;ta.fill('Ana\nBen\nCarla\nDan');G.wait_for_timeout(400)
            G.locator('#all').scroll_into_view_if_needed();G.locator('#all').click();G.wait_for_timeout(9000)
            t=G.locator('body').inner_text();ck(dn,'Raffle: draws a winner',any(n in t for n in ['Ana','Ben','Carla','Dan']) and not errs);G.screenshot(path=f'/tmp/dv/raffle_{dn}.png');G.close()
        step(dn,'raffle',raf)
        ck(dn,'Other tools: no script errors',not errs,errs);c.close()
    br.close()
print(sum(1 for r in RES if r[2]),'passed,',sum(1 for r in RES if not r[2]),'failed')
