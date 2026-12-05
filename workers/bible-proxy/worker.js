/* Dunong Bible proxy (Cloudflare Worker)
   Keeps the API.Bible key secret and serves NKJV, NASB and Magandang Balita passages to
   Sermon Verse Slides. Secret: API_BIBLE_KEY. Optional vars: ALLOWED_ORIGINS (comma list),
   BIBLES (JSON like {"nkjv":"<bibleId>"} to pick Bible IDs by hand). */
const WANT=[
  {key:'nkjv',abbr:'NKJV',name:'New King James Version',test:b=>/^NKJV/i.test(b.abbreviation||'')||/new king james/i.test(b.name||'')},
  {key:'nasb',abbr:'NASB',name:'New American Standard Bible',test:b=>/^NASB/i.test(b.abbreviation||'')||/new american standard/i.test(b.name||'')},
  {key:'mbb',abbr:'MBB',name:'Magandang Balita Biblia',test:b=>/magandang balita/i.test((b.name||'')+' '+(b.nameLocal||''))||(/^MBB/i.test(b.abbreviation||'')&&/^(tgl|fil)$/i.test((b.language||{}).id||''))}];
const API='https://rest.api.bible/v1';
const json=(o,status,h,age)=>new Response(JSON.stringify(o),{status:status||200,headers:{'content-type':'application/json; charset=utf-8','cache-control':age?'public, max-age='+age:'no-store',...h}});

async function allBibles(env,ctx){
  const ck=new Request('https://cache.local/bibles-v2');let r=await caches.default.match(ck);
  if(!r){const res=await fetch(API+'/bibles?include-full-details=true',{headers:{'api-key':env.API_BIBLE_KEY}});if(!res.ok)throw new Error('bibles '+res.status);
    r=new Response(await res.text(),{headers:{'content-type':'application/json','cache-control':'public, max-age=86400'}});ctx.waitUntil(caches.default.put(ck,r.clone()))}
  return ((await r.json()).data)||[];
}
async function versions(env,ctx){
  let fixed={};try{fixed=JSON.parse(env.BIBLES||'{}')}catch(e){}
  const list=await allBibles(env,ctx);const out=[];
  for(const w of WANT){
    let b=fixed[w.key]?list.find(x=>x.id===fixed[w.key])||{id:fixed[w.key]}:null;
    if(!b){const m=list.filter(w.test);b=m.find(x=>!/deutero|catholic/i.test((x.name||'')+(x.description||'')))||m[0]}
    /* the abbreviation and name must be the ones in API.Bible's metadata (Terms, section 7) */
    if(b)out.push({key:w.key,abbr:b.abbreviationLocal||b.abbreviation||w.abbr,name:b.nameLocal||b.name||w.name,id:b.id,copyright:b.copyright||''});
  }
  return out;
}
export default{
  async fetch(req,env,ctx){
    const url=new URL(req.url),origin=req.headers.get('Origin')||'';
    const allowed=(env.ALLOWED_ORIGINS||'https://agapay.dunong.org,https://slides.dunong.org').split(',').map(s=>s.trim()).filter(Boolean);
    /* Scripture only goes to Dunong pages; the setup pages (/versions, /available) also open directly in a browser */
    const setup=!origin&&(url.pathname==='/versions'||url.pathname==='/available'||url.pathname==='/');
    const okOrigin=allowed.includes(origin)||setup;
    const cors={'Access-Control-Allow-Origin':okOrigin&&origin?origin:allowed[0],'Access-Control-Allow-Methods':'GET, OPTIONS','Vary':'Origin'};
    if(req.method==='OPTIONS')return new Response(null,{headers:cors});
    if(req.method!=='GET')return json({error:'method'},405,cors);
    if(!okOrigin)return json({error:'This service is only for Dunong tools.'},403,cors);
    if(url.pathname==='/passage'&&!allowed.includes(origin))return json({error:'This service is only for Dunong tools.'},403,cors);
    if(!env.API_BIBLE_KEY)return json({error:'API_BIBLE_KEY is not set'},500,cors);
    try{
      if(url.pathname==='/versions')return json((await versions(env,ctx)).map(({key,abbr,name,copyright})=>({key,abbr,name,copyright})),200,cors,3600);
      /* setup help: which Bibles this key can use (names and IDs only) */
      if(url.pathname==='/available')return json((await allBibles(env,ctx)).map(b=>({id:b.id,abbreviation:b.abbreviation,name:b.name,language:(b.language||{}).id})),200,cors,600);
      if(url.pathname==='/passage'){
        const key=url.searchParams.get('v')||'',p=url.searchParams.get('p')||'';
        if(!/^[1-3A-Z]{3}\.\d{1,3}\.\d{1,3}-[1-3A-Z]{3}\.\d{1,3}\.\d{1,3}$/.test(p))return json({error:'bad passage'},400,cors);
        const v=(await versions(env,ctx)).find(x=>x.key===key);if(!v)return json({error:'version not available'},404,cors);
        const ck=new Request('https://cache.local/p/'+v.id+'/'+p);let r=await caches.default.match(ck);
        if(!r){
          const q='content-type=text&include-notes=false&include-titles=false&include-chapter-numbers=false&include-verse-numbers=true&include-verse-spans=false';
          const res=await fetch(`${API}/bibles/${v.id}/passages/${p}?${q}`,{headers:{'api-key':env.API_BIBLE_KEY}});
          if(!res.ok)return json({error:'upstream',status:res.status},502,cors);
          const j=await res.json();const d=j.data||{};
          /* API.Bible asks that cached text be refreshed at least every 30 days; we keep it 7 */
          r=new Response(JSON.stringify({text:d.content||'',reference:d.reference||'',copyright:d.copyright||'',fums:(j.meta||{}).fumsToken||''}),{headers:{'content-type':'application/json; charset=utf-8','cache-control':'public, max-age=604800'}});
          ctx.waitUntil(caches.default.put(ck,r.clone()));
        }
        const out=new Response(r.body,r);for(const k in cors)out.headers.set(k,cors[k]);return out;
      }
      return json({ok:true,service:'Dunong Bible proxy for Sermon Verse Slides'},200,cors);
    }catch(e){return json({error:String(e&&e.message||e)},502,cors)}
  }
};
