/* simple mode */
const TX={
 en:{d1:'Certificate',d2:'Names',d3:'Church',d4:'Download',s1:'Choose the certificate',s1p:'Tap the kind of certificate you need.',openQ:'Made certificates here before?',open:'Open a saved design (PDF)',openNote:'Only PDF files downloaded from this Certificate Maker can be opened. Pictures, screenshots and printed copies cannot.',
  s2:'Type the names',s2p:'One name per line. You can also paste a list.',s2pd:'One person per row. You can also paste a list.',sname:'Name',addrow:'+ Add another',
  s3:'Church and signers',org:'Name of your church',orgPh:'e.g. Grace Bible Church',logoBtn:'Add church logo (optional)',logoChg:'Change logo',logoRm:'Remove logo',place:'Where it was given',placePh:'e.g. Quezon City',date:'Date given',signers:'Who will sign',addsg:'+ Add a signer',sgName:'Name',sgTitle:'Title, e.g. Pastor',
  s4:'Check and download',s4p:'Check the certificate, then download them all as one PDF.',paper:'Paper size',pLetter:'Short bond (Letter, 11 × 8.5 in)',pLong:'Long bond (13 × 8.5 in)',pHalf:'Half short bond (8.5 × 5.5 in)',twoup:'Print 2 on one short bond sheet, then cut in half',
  dl:'Download PDF',print:'Print',keep:'Keep the PDF. Next time, open it with "Open a saved design" to make matching certificates.',again:'Make another batch',
  back:'Back',see:'See certificate',next:'Next',close:'Close',full:'More options: fonts, borders, Excel import (full editor)',fullNow:'Full editor',toSimple:'Back to Simple mode',
  needName:'Type at least one name first.',count:n=>n+(n===1?' name, one certificate':' names, one certificate each'),of:(i,n)=>i+' of '+n,again2:'Names cleared. Type the next batch.',namesPh:'Juan Dela Cruz\nMaria Santos\nJose Reyes',rowPh:'Full name',rm:'Remove'},
 tl:{d1:'Certificate',d2:'Pangalan',d3:'Simbahan',d4:'I-download',s1:'Piliin ang certificate',s1p:'I-tap ang klase ng certificate na kailangan mo.',openQ:'Nakagawa ka na ba dati dito?',open:'Buksan ang dating design (PDF)',openNote:'PDF file lang na na-download sa Certificate Maker na ito ang mabubuksan. Hindi mabubuksan ang picture, screenshot o printed na kopya.',
  s2:'I-type ang mga pangalan',s2p:'Isang pangalan bawat linya. Pwede ring i-paste ang listahan.',s2pd:'Isang tao bawat row. Pwede ring i-paste ang listahan.',sname:'Pangalan',addrow:'+ Magdagdag pa',
  s3:'Simbahan at pipirma',org:'Pangalan ng inyong simbahan',orgPh:'hal. Grace Bible Church',logoBtn:'Maglagay ng logo (optional)',logoChg:'Palitan ang logo',logoRm:'Alisin ang logo',place:'Saan ibinigay',placePh:'hal. Quezon City',date:'Petsa ng pagbigay',signers:'Sino ang pipirma',addsg:'+ Magdagdag ng pipirma',sgName:'Pangalan',sgTitle:'Titulo, hal. Pastor',
  s4:'Tingnan at i-download',s4p:'Silipin ang certificate, tapos i-download lahat bilang isang PDF.',paper:'Laki ng papel',pLetter:'Short bond (Letter, 11 × 8.5 in)',pLong:'Long bond (13 × 8.5 in)',pHalf:'Kalahating short bond (8.5 × 5.5 in)',twoup:'Dalawa sa isang short bond, tapos gupitin sa gitna',
  dl:'I-download ang PDF',print:'I-print',keep:'Itago ang PDF. Sa susunod, buksan ito sa "Buksan ang dating design" para pareho ang itsura ng mga bagong certificate.',again:'Gumawa ulit ng bagong batch',
  back:'Bumalik',see:'Tingnan',next:'Susunod',close:'Isara',full:'Iba pang options: font, border, Excel import (full editor)',fullNow:'Full editor',toSimple:'Bumalik sa Simple mode',
  needName:'Mag-type muna ng kahit isang pangalan.',count:n=>n+' pangalan, tig-iisang certificate',of:(i,n)=>i+' sa '+n,again2:'Na-clear na ang mga pangalan. I-type ang susunod na batch.',namesPh:'Juan Dela Cruz\nMaria Santos\nJose Reyes',rowPh:'Buong pangalan',rm:'Alisin'}};
let LANG='en';try{LANG=localStorage.getItem('certmaker-lang')==='tl'?'tl':'en'}catch(e){}
const tx=k=>TX[LANG][k]??TX.en[k];
const lab=o=>o?(o[LANG]||o.en):'';
let step=1;
const DETAIL=PRESET.detail||null;
function applyLang(){
  document.querySelectorAll('#simple [data-t],.fullbar [data-t]').forEach(el=>{const v=tx(el.dataset.t);if(typeof v==='string')el.textContent=v});
  document.querySelectorAll('#simple [data-tp]').forEach(el=>{el.placeholder=tx(el.dataset.tp)});
  document.querySelectorAll('.sm-lang button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.lang===LANG));
  document.documentElement.lang=LANG==='tl'?'tl':'en';
  $('smNames').placeholder=tx('namesPh');
  $('smNamesHelp').textContent=tx(DETAIL?'s2pd':'s2p');
  $('smDetailHead').textContent=lab(DETAIL);
  smFields();smSigners();smRows();smCount();smUpdateBar();
  $('smLogoBtn').textContent=tx(logoData?'logoChg':'logoBtn');
}
document.querySelectorAll('.sm-lang button').forEach(b=>b.onclick=()=>{LANG=b.dataset.lang;try{localStorage.setItem('certmaker-lang',LANG)}catch(e){}applyLang()});

/* step 1: templates */
$('smTypes').innerHTML=(PRESET.types||[]).map(o=>'<li><a href="'+o.href+'#names"'+(o.slug===(PRESET.slug||'')?' aria-current="page"':'')+'>'+o.link+'</a></li>').join('');
$('smOpen').onchange=e=>{const f=e.target.files[0];e.target.value='';if(f)$('openFile').onchange({target:{files:[f],value:''}})};

/* step 2: names */
const smNamesArea=$('smNames');
smNamesArea.addEventListener('input',()=>{S.names=smNamesArea.value;idx=0;smCount();schedule()});
function rowsFromNames(){const l=S.names.split('\n').map(x=>x.trim()).filter(Boolean).map(l=>{const p=parts(l);return[p[0]||'',p.slice(1).join(' | ')]});return l.length?l:[['','']]}
function namesFromRows(){S.names=[...document.querySelectorAll('#smRowList .sm-row')].map(r=>{const n=r.querySelector('.rn').value.trim(),d=r.querySelector('.rd').value.trim();return n?(d?n+' | '+d:n):''}).filter(Boolean).join('\n');idx=0;smCount();schedule()}
function rowHTML(n,d){return '<div class="sm-row"><input class="sm-in rn" aria-label="'+esc(tx('sname'))+'" placeholder="'+esc(tx('rowPh'))+'" value="'+esc(n)+'"><input class="sm-in rd" aria-label="'+esc(lab(DETAIL))+'" placeholder="'+esc(lab(DETAIL.ph||DETAIL))+'" value="'+esc(d)+'"><button type="button" class="sm-x" aria-label="'+esc(tx('rm'))+'">×</button></div>'}
function smRows(){if(!DETAIL)return;$('smRowList').innerHTML=rowsFromNames().map(([n,d])=>rowHTML(n,d)).join('')}
$('smRowList').addEventListener('input',namesFromRows);
$('smRowList').addEventListener('click',e=>{const x=e.target.closest('.sm-x');if(!x)return;const r=x.closest('.sm-row');if($('smRowList').children.length>1)r.remove();else r.querySelectorAll('input').forEach(i=>i.value='');namesFromRows()});
$('smRowList').addEventListener('paste',e=>{const t=(e.clipboardData||{}).getData?e.clipboardData.getData('text/plain'):'';if(!t||!/[\n\t]/.test(t))return;e.preventDefault();
  const rows=t.split(/\r?\n/).map(l=>l.split('\t').map(c=>c.trim())).filter(r=>r.some(Boolean)).map(r=>[r[0]||'',r.slice(1).filter(Boolean).join(' ')]);
  const cur=e.target.closest('.sm-row');let at=cur;rows.forEach((r,i)=>{if(i===0&&cur&&!cur.querySelector('.rn').value){cur.querySelector('.rn').value=r[0];cur.querySelector('.rd').value=r[1]||cur.querySelector('.rd').value;return}
    const w=document.createElement('div');w.innerHTML=rowHTML(r[0],r[1]);const n=w.firstChild;at?at.after(n):$('smRowList').append(n);at=n});namesFromRows()});
$('smAddRow').onclick=()=>{const w=document.createElement('div');w.innerHTML=rowHTML('','');$('smRowList').append(w.firstChild);$('smRowList').lastChild.querySelector('.rn').focus()};
function smCount(){const n=names().length;$('smCount').textContent=n?tx('count')(n):''}

/* step 3: church, fields, signers */
$('smOrg').addEventListener('input',e=>{S.org=e.target.value;schedule()});
$('smPlace').addEventListener('input',e=>{S.place=e.target.value;schedule()});
$('smDate').addEventListener('input',e=>{S.date=e.target.value;schedule()});
$('smLogo').onchange=e=>{readLogo(e.target.files[0]);e.target.value=''};
$('smLogoRm').onclick=()=>setLogo(null);
function smFields(){
  const fs=PRESET.simple||[];
  $('smFields').innerHTML=fs.map(f=>{const o=opt(f.k+'Opts').filter(v=>!/\{\d\}/.test(v)||/\{\d\}/.test(S[f.k]||''));
    return '<label class="sm-l" for="sf-'+f.k+'">'+esc(lab(f))+'</label>'+
      (o.length?'<select class="sm-in sm-sel" data-sk="'+f.k+'" aria-label="'+esc(lab(f))+'"><option value="">'+esc(LANG==='tl'?'Pumili, o i-type sa ibaba…':'Choose, or type below…')+'</option>'+o.map(v=>'<option'+(v===S[f.k]?' selected':'')+'>'+esc(v.length>80?v.slice(0,78)+'…':v)+'</option>').join('')+'</select>':'')+
      (f.k==='ach'?'<textarea class="sm-in" id="sf-'+f.k+'" data-sk="'+f.k+'" rows="2" style="min-height:90px">'+esc(S[f.k]||'')+'</textarea>':'<input class="sm-in" id="sf-'+f.k+'" data-sk="'+f.k+'" value="'+esc(S[f.k]||'')+'">')}).join('');
}
$('smFields').addEventListener('input',e=>{const k=e.target.dataset.sk;if(!k||e.target.tagName==='SELECT')return;S[k]=e.target.value;schedule()});
$('smFields').addEventListener('change',e=>{const t=e.target,k=t.dataset.sk;if(!k||t.tagName!=='SELECT'||!t.value)return;const full=opt(k+'Opts').find(v=>v===t.value||(v.length>80&&v.slice(0,78)+'…'===t.value))||t.value;S[k]=full;$('sf-'+k).value=full;schedule()});
function smSigners(){$('smSigners').innerHTML=S.signers.map((g,i)=>'<div class="sm-sg"><input class="sm-in" data-si="'+i+'" data-sf="n" aria-label="'+esc(tx('sgName'))+' '+(i+1)+'" placeholder="'+esc(tx('sgName'))+'" value="'+esc(g.n)+'"><input class="sm-in" data-si="'+i+'" data-sf="t" aria-label="'+esc(tx('sgTitle'))+' '+(i+1)+'" placeholder="'+esc(tx('sgTitle'))+'" value="'+esc(g.t)+'"><button type="button" class="sm-x" data-rm="'+i+'" aria-label="'+esc(tx('rm'))+'"'+(S.signers.length<2?' hidden':'')+'>×</button></div>').join('');$('smAddSg').hidden=S.signers.length>=4}
$('smSigners').addEventListener('input',e=>{const d=e.target.dataset;if(d.si===undefined)return;S.signers[+d.si][d.sf]=e.target.value;schedule()});
$('smSigners').addEventListener('click',e=>{const r=e.target.closest('[data-rm]');if(!r)return;S.signers.splice(+r.dataset.rm,1);smSigners();schedule()});
$('smAddSg').onclick=()=>{if(S.signers.length<4){S.signers.push({n:'',t:''});smSigners();$('smSigners').lastChild.querySelector('input').focus()}};

/* step 4 */
$('smPaper').onchange=e=>{S.paper=e.target.value;schedule();smStep4()};
$('smTwo').onchange=e=>{S.twoUp=e.target.checked;schedule()};
$('smPrev').onclick=()=>{if(idx>0){idx--;refresh()}};
$('smNext').onclick=()=>{if(idx<names().length-1){idx++;refresh()}};
$('smDl').onclick=()=>$('pdfAll').click();
$('smPrint').onclick=()=>$('printAll').click();
$('smAgain').onclick=()=>{S.names='';idx=0;schedule();smGo(2);msg(tx('again2'))};
function smStep4(){$('smPaper').value=PAPER[S.paper]?S.paper:'letter';$('smTwo').checked=!!S.twoUp;$('smTwoRow').hidden=S.paper!=='half'}
function smPreview(){
  if(!document.documentElement.dataset.mode||document.documentElement.dataset.mode!=='simple')return;
  const l=names();
  if(step===4){draw($('smcv'),l[idx]||'');$('smWho').textContent=l.length?nameOf(l[idx])+'  ('+tx('of')(idx+1,l.length)+')':'';$('smPrev').disabled=idx<=0;$('smNext').disabled=idx>=l.length-1}
  if(!$('smOv').hidden)draw($('smov'),l[idx]||'');
}
$('smSee').onclick=()=>{$('smOv').hidden=false;draw($('smov'),names()[idx]||'');$('smOvClose').focus()};
$('smOvClose').onclick=()=>{$('smOv').hidden=true;$('smSee').focus()};
$('smOv').addEventListener('click',e=>{if(e.target===$('smOv'))$('smOvClose').click()});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!$('smOv').hidden)$('smOvClose').click()});

/* navigation */
function smUpdateBar(){
  $('smBack').style.visibility=step>1?'visible':'hidden';
  $('smGo').textContent=step===4?tx('dl'):tx('next');
  $('smSee').hidden=step===4;
  $('simple').querySelector('.sm-bar').style.gridTemplateColumns=step===4?'1fr 2fr':'1fr 1.2fr 1.2fr';
}
function smGo(n){
  step=Math.max(1,Math.min(4,n));
  document.querySelectorAll('.sm-step').forEach(s=>s.classList.toggle('on',+s.dataset.step===step));
  document.querySelectorAll('.sm-dots li').forEach(li=>{const d=+li.dataset.d;li.toggleAttribute('aria-current',d===step);if(d===step)li.setAttribute('aria-current','step');li.classList.toggle('done',d<step)});
  if(step===2){smNamesArea.hidden=!!DETAIL;$('smRows').hidden=!DETAIL;if(DETAIL)smRows();else smNamesArea.value=S.names;smCount()}
  if(step===3){$('smOrg').value=S.org||'';$('smPlace').value=S.place||'';$('smDate').value=S.date||'';smFields();smSigners();smLogoUI()}
  if(step===4){smStep4()}
  smUpdateBar();smPreview();$('smMsg').textContent='';
  const h=document.querySelector('.sm-step.on h2');if(h){h.setAttribute('tabindex','-1');h.focus({preventScroll:true})}
  window.scrollTo({top:Math.max(0,$('simple').offsetTop-8),behavior:'instant'});
}
$('smBack').onclick=()=>smGo(step-1);
$('smGo').onclick=()=>{
  if(step===2&&!names().length){$('smMsg').textContent=tx('needName');return}
  if(step===4){$('pdfAll').click();return}
  smGo(step+1);
};
document.querySelectorAll('.sm-dots li').forEach(li=>{li.style.cursor='pointer';li.onclick=()=>{const d=+li.dataset.d;if(d>2&&!names().length){smGo(2);$('smMsg').textContent=tx('needName');return}smGo(d)}});
function smLogoUI(){$('smLogoImg').hidden=!logoData;if(logoData)$('smLogoImg').src=logoData;$('smLogoRm').hidden=!logoData;$('smLogoBtn').textContent=tx(logoData?'logoChg':'logoBtn')}

/* mode */
function setMode(m){document.documentElement.dataset.mode=m;try{localStorage.setItem('certmaker-mode',m)}catch(e){}
  if(m==='full'){fillForm();syncSel();refresh();window.scrollTo({top:0,behavior:'instant'})}else smGo(step)}
$('toFull').onclick=()=>setMode('full');
$('toSimple').onclick=()=>setMode('simple');
