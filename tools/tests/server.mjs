// Local stand-in for Cloudflare: runs tools/songs-api/worker.js with a SQLite "D1", and serves the site.
import http from 'node:http';import fs from 'node:fs';import path from 'node:path';
import {DatabaseSync} from 'node:sqlite';
import {fileURLToPath} from 'node:url';import os from 'node:os';
const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..');const DBF=path.join(os.tmpdir(),'awitan-test-d1.sqlite');try{fs.unlinkSync(DBF)}catch(e){}
const worker=(await import(ROOT+'/tools/songs-api/worker.js')).default;
const sql=new DatabaseSync(DBF);
class Stmt{constructor(q){this.q=q;this.a=[]}bind(...a){const s=new Stmt(this.q);s.a=a.map(x=>x===undefined?null:x);return s}
  _p(){return sql.prepare(this.q)}
  async first(){const r=this._p().get(...this.a);return r??null}
  async all(){return {results:this._p().all(...this.a),meta:{}}}
  async run(){const r=this._p().run(...this.a);return {meta:{changes:r.changes,size_after:fs.statSync(DBF).size}}}
  async _b(){return /^\s*(select|with)/i.test(this.q)?this.all():this.run()}}
const DB={prepare:q=>new Stmt(q),batch:async st=>{const out=[];sql.exec('BEGIN');try{for(const s of st)out.push(await s._b());sql.exec('COMMIT')}catch(e){sql.exec('ROLLBACK');throw e}return out}};
let OFFLINE=false;const LOG=[];
const env={DB,CURATOR_TEAMS:'',VAPID_PUBLIC:process.env.TEST_VAPID_PUBLIC||'',VAPID_PRIVATE:process.env.TEST_VAPID_PRIVATE||'',PUSH_ALLOW_HTTP:'1'};
const PUSHES=[]; /* a stand-in push service: /__push/ID takes messages, /__push/gone answers 410 like a phone that turned reminders off */
const types={'.html':'text/html; charset=utf-8','.js':'text/javascript','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.png':'image/png','.woff2':'font/woff2','.webmanifest':'application/manifest+json','.ico':'image/x-icon','.gz':'application/gzip','.wasm':'application/wasm','.txt':'text/plain'};
http.createServer(async(req,res)=>{
  const u=new URL(req.url,'http://x');
  if(u.pathname==='/__offline'){OFFLINE=u.searchParams.get('v')==='1';res.end('ok');return}
  if(u.pathname==='/__cron'){try{await worker.scheduled({scheduledTime:+u.searchParams.get('t')||Date.now(),cron:'test'},env,{waitUntil(){}})}catch(e){}res.end('ok');return}
  if(u.pathname==='/__pushes'){res.setHeader('Content-Type','application/json');res.end(JSON.stringify(PUSHES.splice(0)));return}
  if(u.pathname.startsWith('/__push/')){const c=[];for await(const d of req)c.push(d);if(u.pathname==='/__push/gone'){res.writeHead(410);res.end();return}
    PUSHES.push({path:u.pathname,headers:req.headers,body:Buffer.concat(c).toString('base64')});res.writeHead(201);res.end();return}
  if(u.pathname==='/__log'){res.setHeader('Content-Type','application/json');res.end(JSON.stringify(LOG.splice(0)));return}
  if(u.pathname.startsWith('/api/')){
    if(OFFLINE){req.socket.destroy();return}
    const body=await new Promise(r=>{const c=[];req.on('data',d=>c.push(d));req.on('end',()=>r(Buffer.concat(c)))});
    const h=new Headers();for(const [k,v] of Object.entries(req.headers))if(typeof v==='string')h.set(k,v);
    const r=await worker.fetch(new Request('http://api'+req.url,{method:req.method,headers:h,body:['GET','HEAD'].includes(req.method)?undefined:body}),env);
    LOG.push({m:req.method,p:u.pathname,s:r.status,b:req.method==='POST'&&u.pathname.includes('/live')?body.toString():undefined});
    res.writeHead(r.status,Object.fromEntries(r.headers));res.end(Buffer.from(await r.arrayBuffer()));return}
  let p=path.join(ROOT,decodeURIComponent(u.pathname));if(p.endsWith('/'))p+='index.html';
  fs.readFile(p,(e,d)=>{if(e){res.writeHead(404);res.end('nf');return}res.writeHead(200,{'Content-Type':types[path.extname(p)]||'application/octet-stream','Cache-Control':'no-store'});res.end(d)});
}).listen(8800,()=>console.log('up'));
