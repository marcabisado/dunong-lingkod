// Push reminders on the real worker (server.mjs on :8800, started with TEST_VAPID_PUBLIC / TEST_VAPID_PRIVATE):
// the message is decrypted here exactly as a phone would (RFC 8291) and the VAPID signature is checked (RFC 8292).
import crypto from 'node:crypto';
const B='http://localhost:8800',FAILS=[];
const ok=(n,c,i='')=>{console.log((c?'PASS ':'FAIL ')+n+(c?'':' :: '+JSON.stringify(i)));if(!c)FAILS.push(n)};
const api=async(p,body,key,method)=>{const r=await fetch(B+p,{method:method||(body?'POST':'GET'),headers:{'Content-Type':'application/json',...(key?{Authorization:'Bearer '+key}:{})},body:body?JSON.stringify(body):undefined});return {s:r.status,j:await r.json().catch(()=>null)}};
const hm=(k,d)=>crypto.createHmac('sha256',k).update(d).digest();
function phone(){const e=crypto.createECDH('prime256v1');e.generateKeys();const auth=crypto.randomBytes(16);return{e,auth,keys:{p256dh:e.getPublicKey().toString('base64url'),auth:auth.toString('base64url')}}}
function decrypt(ph,buf){const salt=buf.subarray(0,16),rs=buf.readUInt32BE(16),idlen=buf[20],as=buf.subarray(21,21+idlen),ct=buf.subarray(21+idlen);
  const ua=ph.e.getPublicKey(),ecdh=ph.e.computeSecret(as);
  const ikm=hm(hm(ph.auth,ecdh),Buffer.concat([Buffer.from('WebPush: info\0'),ua,as,Buffer.from([1])]));const prk=hm(salt,ikm);
  const cek=hm(prk,Buffer.concat([Buffer.from('Content-Encoding: aes128gcm\0'),Buffer.from([1])])).subarray(0,16),nonce=hm(prk,Buffer.concat([Buffer.from('Content-Encoding: nonce\0'),Buffer.from([1])])).subarray(0,12);
  const d=crypto.createDecipheriv('aes-128-gcm',cek,nonce);d.setAuthTag(ct.subarray(ct.length-16));const pt=Buffer.concat([d.update(ct.subarray(0,ct.length-16)),d.final()]);
  if(pt[pt.length-1]!==2||rs!==4096)throw new Error('bad padding');return JSON.parse(pt.subarray(0,pt.length-1).toString())}
function vapidOK(h,pub){const m=/vapid t=([^,]+), k=(.+)/.exec(h.authorization||'');if(!m||m[2]!==pub)return false;const [a,b,c]=m[1].split('.');
  const raw=Buffer.from(pub,'base64url');const key=crypto.createPublicKey({key:{kty:'EC',crv:'P-256',x:raw.subarray(1,33).toString('base64url'),y:raw.subarray(33).toString('base64url')},format:'jwk'});
  const claims=JSON.parse(Buffer.from(b,'base64url'));return claims.aud==='http://localhost:8800'&&claims.exp>Date.now()/1000&&crypto.verify('sha256',Buffer.from(a+'.'+b),{key,dsaEncoding:'ieee-p1363'},Buffer.from(c,'base64url'))}
const pub=process.env.TEST_VAPID_PUBLIC;
// a Monday 9:00 AM Manila; the schedule date is that Thursday (3 days later)
const now=Date.UTC(2027,0,4,1,0),day='2027-01-07';
ok('Public key is served',(await api('/api/push/key')).j.key===pub);
const team=(await api('/api/teams',{name:'BZ Church'})).j;
const gkey=(await api('/api/t/'+team.id+'/keys',{role:'group',grp:'y1'},team.key)).j.key;
const sched=nogrp=>({kind:'sched',id:'bk1',updated:Date.now()+(nogrp?5:0),data:{id:'bk1',name:'Worship team',nogrp:nogrp?1:0,scheds:[{name:'Church',cols:['Worship leader','Keyboard'],rows:[{d:day,t:'9:00 AM',l:'',x:0,c:[['Sis. Joy Reyes'],['Bro. Ben']]},{d:'2027-01-14',t:'9:00 AM',l:'',x:0,c:[['Bro. Ben'],['Sis. Joy Reyes']]}]},{name:'Activity',cols:['Guitar'],rows:[{d:day,t:'3:00 PM',l:'',x:0,c:[['Sis. Joy Reyes']]}]}]}});
await api('/api/t/'+team.id+'/sync',{since:0,changes:[sched(false)]},team.key);
const P1=phone(),P2=phone(),P3=phone(),P4=phone();
const sub=(ph,id)=>({endpoint:B+'/__push/'+id,keys:ph.keys});
ok('Phone turns reminders on',(await api('/api/t/'+team.id+'/push',{sub:sub(P1,'joy'),name:'Sis. Joy Reyes',lang:'en'},team.key)).j.ok);
await api('/api/t/'+team.id+'/push',{sub:sub(P2,'nobody'),name:'Bro. Nobody',lang:'en'},team.key);
await api('/api/t/'+team.id+'/push',{sub:sub(P3,'gone'),name:'Bro. Ben',lang:'en'},team.key);
await api('/api/t/'+team.id+'/push',{sub:sub(P4,'grp'),name:'Bro. Ben',lang:'tl'},gkey);
ok('Bad subscription refused',(await api('/api/t/'+team.id+'/push',{sub:{endpoint:'ftp://x',keys:{}},name:'x'},team.key)).s===400);
// test message
await fetch(B+'/__pushes');
const t1=await api('/api/t/'+team.id+'/push/test',{endpoint:B+'/__push/joy'},team.key);
let ps=await (await fetch(B+'/__pushes')).json();
ok('Test reminder is sent',t1.j&&t1.j.ok&&ps.length===1,t1);
ok('Test reminder decrypts on the phone',ps[0]&&decrypt(P1,Buffer.from(ps[0].body,'base64')).title==='Reminders are on');
ok('Signed with the VAPID key',ps[0]&&vapidOK(ps[0].headers,pub),ps[0]&&ps[0].headers.authorization);
ok('Encrypted as aes128gcm with a TTL',ps[0]&&ps[0].headers['content-encoding']==='aes128gcm'&&+ps[0].headers.ttl>0);
// the morning run
await fetch(B+'/__cron?t='+now);ps=await (await fetch(B+'/__pushes')).json();
const joy=ps.find(x=>x.path==='/__push/joy'),grp=ps.find(x=>x.path==='/__push/grp');
const m=joy&&decrypt(P1,Buffer.from(joy.body,'base64'));
ok('Reminder 3 days before, to the person serving',!!m&&/Serving in 3 days/.test(m.title)&&/Thu/.test(m.title),m);
ok('Reminder says every role and service that day',!!m&&/Worship leader · Church · 9:00 AM/.test(m.body)&&/Guitar · Activity · 3:00 PM/.test(m.body),m&&m.body);
ok('No reminder for someone not serving',!ps.some(x=>x.path==='/__push/nobody'));
const g=grp&&decrypt(P4,Buffer.from(grp.body,'base64'));
ok('Small group phone gets it in Tagalog',!!g&&/Maglilingkod/.test(g.title)&&/Keyboard/.test(g.body),g);
await fetch(B+'/__cron?t='+(now+3600e3));ps=await (await fetch(B+'/__pushes')).json();
ok('Never sent twice for the same day',ps.length===0,ps.map(x=>x.path));
ok('A phone that turned notifications off is removed',(await api('/api/t/'+team.id+'/push/test',{endpoint:B+'/__push/gone'},team.key)).s===404);
// night run does not send
await fetch(B+'/__cron?t='+Date.UTC(2027,0,4,19,0)).catch(()=>{});ps=await (await fetch(B+'/__pushes')).json();
ok('The 3 AM run sends nothing',ps.length===0);
// hidden from small groups
await api('/api/t/'+team.id+'/sync',{since:0,changes:[sched(true)]},team.key);
await fetch(B+'/__cron?t='+(now+7*864e5));ps=await (await fetch(B+'/__pushes')).json();
ok('Hidden from small groups: no reminder to small group links',!ps.some(x=>x.path==='/__push/grp')&&ps.some(x=>x.path==='/__push/joy'),ps.map(x=>x.path));
// off
await api('/api/t/'+team.id+'/push',{endpoint:B+'/__push/joy'},team.key,'DELETE');
ok('Turning off removes the phone',(await api('/api/t/'+team.id+'/push/test',{endpoint:B+'/__push/joy'},team.key)).s===404);
console.log('\nFAILED:',FAILS);
