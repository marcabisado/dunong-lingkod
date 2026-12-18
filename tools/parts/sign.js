/* signatures */
const SGT={en:{lab:'Signature (optional)',up:'Upload photo',draw:'Sign on screen',rm:'Remove',tip:'Sign on white paper, take a photo, and crop it close to the signature.',pad:'Sign with your finger or mouse',clear:'Clear',cancel:'Cancel',use:'Use this signature',bad:'That picture could not be used. Try a clear photo of the signature on white paper.',empty:'Sign first, then tap "Use this signature".'},
 tl:{lab:'Pirma (optional)',up:'I-upload ang litrato',draw:'Pumirma sa screen',rm:'Alisin',tip:'Pumirma sa puting papel, kunan ng litrato, at i-crop nang malapit sa pirma.',pad:'Pumirma gamit ang daliri o mouse',clear:'Burahin',cancel:'Kanselahin',use:'Gamitin ang pirmang ito',bad:'Hindi magamit ang litrato. Subukan ang malinaw na litrato ng pirma sa puting papel.',empty:'Pumirma muna, tapos i-tap ang "Gamitin ang pirmang ito".'}};
const sgt=k=>SGT[(typeof LANG!=='undefined'&&LANG==='tl')?'tl':'en'][k];
const SIGRX=/^data:image\/png;base64,[A-Za-z0-9+/=]+$/;
const sigCache={};
function sigImg(u){if(!u||!SIGRX.test(u))return null;let im=sigCache[u];if(!im){im=new Image();im.onload=()=>schedule();im.src=u;sigCache[u]=im}return im.complete&&im.naturalWidth?im:null}
function sigsReady(){return Promise.all(S.signers.filter(g=>g.sig&&SIGRX.test(g.sig)).map(g=>{const im=sigCache[g.sig]||(sigImg(g.sig),sigCache[g.sig]);return im.decode?im.decode().catch(()=>0):0}))}
// Crop to the ink and make the paper transparent.
function inkToPng(src,cut){
  const sc=Math.min(1,900/Math.max(src.width,src.height)),w=Math.max(1,Math.round(src.width*sc)),h=Math.max(1,Math.round(src.height*sc));
  const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');x.drawImage(src,0,0,w,h);
  const d=x.getImageData(0,0,w,h),a=d.data;let x0=w,y0=h,x1=-1,y1=-1;
  for(let i=0;i<a.length;i+=4){
    let al=a[i+3]/255;
    if(cut){const lum=.3*a[i]+.59*a[i+1]+.11*a[i+2];al*=Math.max(0,Math.min(1,(205-lum)/95));a[i]=Math.round(a[i]*.55);a[i+1]=Math.round(a[i+1]*.55);a[i+2]=Math.round(a[i+2]*.6)}
    a[i+3]=Math.round(al*255);
    if(a[i+3]>40){const p=i/4,px=p%w,py=(p-px)/w;if(px<x0)x0=px;if(px>x1)x1=px;if(py<y0)y0=py;if(py>y1)y1=py}
  }
  if(x1<0)return null;
  x.putImageData(d,0,0);const pad=6;x0=Math.max(0,x0-pad);y0=Math.max(0,y0-pad);x1=Math.min(w-1,x1+pad);y1=Math.min(h-1,y1+pad);
  const o=document.createElement('canvas');o.width=x1-x0+1;o.height=y1-y0+1;o.getContext('2d').drawImage(c,x0,y0,o.width,o.height,0,0,o.width,o.height);
  return o.toDataURL('image/png');
}
function setSig(i,u){if(!S.signers[i])return;S.signers[i].sig=u||'';if(u)sigImg(u);renderSigners();smSigners();schedule()}
function readSig(file,i){
  if(!file||!/^image\//.test(file.type))return msg(sgt('bad'));
  const r=new FileReader();r.onload=()=>{const im=new Image();im.onload=()=>{const u=inkToPng(im,true);if(!u)return msg(sgt('bad'));setSig(i,u)};im.onerror=()=>msg(sgt('bad'));im.src=r.result};r.readAsDataURL(file);
}
function sigControls(i,g,cls){
  const has=g.sig&&SIGRX.test(g.sig);
  return '<div class="'+cls+'"><span class="sigl">'+esc(sgt('lab'))+'</span>'+(has?'<img class="sigthumb" alt="" src="'+g.sig+'">':'')+
    '<label class="sigbtn" for="sigf-'+cls+'-'+i+'">'+esc(sgt('up'))+'</label><input type="file" accept="image/*" id="sigf-'+cls+'-'+i+'" data-sigup="'+i+'" hidden>'+
    '<button type="button" class="sigbtn" data-sigdraw="'+i+'">'+esc(sgt('draw'))+'</button>'+
    (has?'<button type="button" class="sigbtn" data-sigrm="'+i+'">'+esc(sgt('rm'))+'</button>':'')+'</div>';
}
document.addEventListener('change',e=>{const t=e.target;if(t.dataset&&t.dataset.sigup!==undefined){readSig(t.files[0],+t.dataset.sigup);t.value=''}});
document.addEventListener('click',e=>{const d=e.target.closest('[data-sigdraw],[data-sigrm]');if(!d)return;
  if(d.dataset.sigrm!==undefined)setSig(+d.dataset.sigrm,'');else openPad(+d.dataset.sigdraw)});
// Sign-on-screen pad
let padFor=-1,padInk=false,padLast=null;
const padCv=$('sigCv'),padCx=padCv.getContext('2d');
function padReset(){padCx.clearRect(0,0,padCv.width,padCv.height);padInk=false}
function openPad(i){padFor=i;padReset();$('sigPadT').textContent=sgt('pad');$('spClear').textContent=sgt('clear');$('spCancel').textContent=sgt('cancel');$('spUse').textContent=sgt('use');$('sigPad').hidden=false;$('spUse').focus()}
function closePad(){$('sigPad').hidden=true;padFor=-1}
function padPt(e){const r=padCv.getBoundingClientRect();return[(e.clientX-r.left)*padCv.width/r.width,(e.clientY-r.top)*padCv.height/r.height]}
padCv.addEventListener('pointerdown',e=>{e.preventDefault();padCv.setPointerCapture(e.pointerId);padLast=padPt(e);padCx.fillStyle='#1b1b2f';padCx.beginPath();padCx.arc(padLast[0],padLast[1],3,0,7);padCx.fill();padInk=true});
padCv.addEventListener('pointermove',e=>{if(!padLast)return;e.preventDefault();const p=padPt(e);padCx.strokeStyle='#1b1b2f';padCx.lineWidth=6;padCx.lineCap='round';padCx.lineJoin='round';padCx.beginPath();padCx.moveTo(padLast[0],padLast[1]);padCx.lineTo(p[0],p[1]);padCx.stroke();padLast=p});
['pointerup','pointercancel','pointerleave'].forEach(t=>padCv.addEventListener(t,()=>{padLast=null}));
$('spClear').onclick=padReset;$('spCancel').onclick=closePad;
$('spUse').onclick=()=>{if(!padInk)return msg(sgt('empty'));const u=inkToPng(padCv,false);const i=padFor;closePad();if(u)setSig(i,u)};
$('sigPad').addEventListener('keydown',e=>{if(e.key==='Escape')closePad()});

/* certificate numbers and register */
const NCODE={'':'CERT','baptismal-certificate':'BAP','child-dedication-certificate':'DED','bible-class-graduation-certificate':'BCL','vbs-certificate':'VBS','sunday-school-certificate':'SS','certificate-of-appreciation':'APR','church-membership-certificate':'MEM','seminar-certificate':'SEM','certificate-of-recognition':'REC','perfect-attendance-certificate':'ATT','church-wedding-certificate':'WED'};
const NT={en:{label:'Certificate No.',on:'Put a certificate number on each certificate',pre:'Number starts with',start:'First number',ex:(a,b)=>'Numbers: '+a+(b?' to '+b:''),reg:'Download register (Excel)',regTip:'The register lists every certificate: number, name, date, place and signers. Keep it with your church records.',next:n=>'Saved. Keep it with your records. Continue numbering from '+n+' next time?',cont:'Yes, continue',none:'Add at least one name first.'},
 tl:{label:'Certificate No.',on:'Lagyan ng numero ang bawat certificate',pre:'Simula ng numero',start:'Unang numero',ex:(a,b)=>'Mga numero: '+a+(b?' hanggang '+b:''),reg:'I-download ang listahan (Excel)',regTip:'Nakalista dito ang bawat certificate: numero, pangalan, petsa, lugar at mga pumirma. Itago ito kasama ng records ng simbahan.',next:n=>'Na-save. Itago kasama ng records. Ituloy ang numero mula '+n+' sa susunod?',cont:'Oo, ituloy',none:'Mag-type muna ng kahit isang pangalan.'}};
const ntx=k=>NT[(typeof LANG!=='undefined'&&LANG==='tl')?'tl':'en'][k];
function numDefaults(){const stop=/^(of|the|and|ng|sa|at|mga)$/i;const ini=(S.org||'').split(/[\s-]+/).filter(w=>w&&!stop.test(w)).map(w=>w[0].toUpperCase()).join('').replace(/[^A-Z0-9]/g,'').slice(0,6)||'CERT';
  return ini+'-'+(S.date||today()).slice(0,4)+'-'+(NCODE[PRESET.slug||'']||'CERT')+'-'}
function numFix(){const n=S.num&&typeof S.num==='object'?S.num:{};S.num={on:!!n.on,prefix:String(n.prefix||'').slice(0,40),start:Math.max(1,Math.min(999999,parseInt(n.start,10)||1)),digits:3}}
function numFor(i){return S.num.prefix+String(S.num.start+i).padStart(S.num.digits,'0')}
function numEx(){const n=names().length;return ntx('ex')(numFor(0),n>1?numFor(n-1):'')}
function numUI(){numFix();
  [['numOn','numPrefix','numStart','numEx','numRow'],['smNumOn','smNumPrefix','smNumStart','smNumEx','smNumRow']].forEach(([on,pre,st,ex,row])=>{
    if(!$(on))return;$(on).checked=S.num.on;$(row).hidden=!S.num.on;
    if(document.activeElement!==$(pre))$(pre).value=S.num.prefix;if(document.activeElement!==$(st))$(st).value=S.num.start;$(ex).textContent=numEx()});
  document.querySelectorAll('[data-nt]').forEach(el=>{const v=ntx(el.dataset.nt);if(typeof v==='string')el.textContent=v});
}
['numOn','smNumOn'].forEach(id=>$(id)&&$(id).addEventListener('change',e=>{e.stopPropagation();S.num.on=e.target.checked;if(S.num.on&&!S.num.prefix)S.num.prefix=numDefaults();numUI();schedule()}));
['numPrefix','smNumPrefix'].forEach(id=>$(id)&&$(id).addEventListener('input',e=>{e.stopPropagation();S.num.prefix=e.target.value.slice(0,40);numUI();schedule()}));
['numStart','smNumStart'].forEach(id=>$(id)&&$(id).addEventListener('input',e=>{e.stopPropagation();S.num.start=Math.max(1,parseInt(e.target.value,10)||1);numUI();schedule()}));
function csvCell(v){v=String(v??'');return /[",\n\r]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v}
function registerFile(){
  const l=names();if(!l.length)return msg(ntx('none'));
  const head=['No.','Certificate number','Name','Details','Certificate','For','Date given','Place','Organization','Signed by'];
  const rows=l.map((line,i)=>{const pp=parts(line);return[i+1,S.num.on?numFor(i):'',pp[0],pp.slice(1).join(' | '),fill(S.title,pp).trim(),fill(S.ach,pp).trim(),S.date,S.place,S.org,S.signers.map(g=>[g.n,g.t].filter(Boolean).join(', ')).filter(Boolean).join('; ')]});
  const csv='\ufeff'+[head,...rows].map(r=>r.map(csvCell).join(',')).join('\r\n');
  const nm=('Certificate register - '+(S.title||'Certificates')+' '+today()).replace(/[^\p{L}\p{N} ._-]/gu,'').trim();
  Promise.resolve(saveFile(nm+'.csv',new Blob([csv],{type:'text/csv'}))).then(()=>{
    if(!S.num.on)return;const nx=S.num.start+l.length;msg(ntx('next')(numFor(l.length)));
    [$('msg'),document.getElementById('smMsg')].forEach(m=>{if(!m)return;const b=document.createElement('button');b.type='button';b.textContent=ntx('cont');b.className='x';b.style.marginLeft='8px';b.onclick=()=>{S.num.start=nx;numUI();schedule();msg(numEx())};m.append(b)});
  });
}
['regDl','smRegDl'].forEach(id=>$(id)&&($(id).onclick=registerFile));
