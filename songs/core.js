/* Awitan: Lyrics & Chords core (Dunong Agapay). Made by Dunong (https://dunong.org).
   Shared by the team app (/songs/) and the simple view (/songs/live/).
   ChordPro parsing, chords-over-lyrics conversion, transposing, Nashville numbers,
   rendering, and reading songs out of PDF text. No dependencies. */
(function(G){
'use strict';
const SHARP=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'];
const FLAT=['C','Db','D','Eb','E','F','Gb','G','Ab','A','Bb','B'];
const NOTE={C:0,'B#':0,'C#':1,Db:1,D:2,'D#':3,Eb:3,E:4,Fb:4,'E#':5,F:5,'F#':6,Gb:6,G:7,'G#':8,Ab:8,A:9,'A#':10,Bb:10,B:11,Cb:11};
/* keys offered in menus */
const KEYS=['C','Db','D','Eb','E','F','F#','G','Ab','A','Bb','B'];
const MKEYS=KEYS.map(k=>k+'m');
const FLATKEYS=new Set(['F','Bb','Eb','Ab','Db','Gb','Cb','Dm','Gm','Cm','Fm','Bbm','Ebm','Abm']);

function normAcc(s){return s.replace(/♯/g,'#').replace(/♭/g,'b')}
const CHORD_RE=/^([A-G][#b♯♭]?)((?:maj|min|mi|m|M|dim|aug|sus|add|no|°|ø|\+|-|Δ|[0-9]|\(|\)|#|b|\/[0-9]|alt)*)(?:\/([A-G][#b♯♭]?))?$/;
function parseChord(c){
  const m=CHORD_RE.exec(normAcc(c.trim()));
  if(!m||!(m[1] in NOTE))return null;
  if(m[3]&&!(m[3] in NOTE))return null;
  /* the quality part must not be a plain word like "Bad" or "Am I" */
  if(/[a-z]{4,}/.test(m[2].replace(/maj|min|dim|aug|sus|add|alt/g,'')))return null;
  return {root:m[1],q:m[2]||'',bass:m[3]||''};
}
function isChord(t){return !!parseChord(t)}
function semis(a,b){/* steps from key a up to key b */const x=NOTE[keyRoot(a)],y=NOTE[keyRoot(b)];if(x==null||y==null)return 0;return ((y-x)%12+12)%12}
function keyRoot(k){const m=/^([A-G][#b]?)/.exec(normAcc(k||''));return m?m[1]:''}
function isMinorKey(k){return /^[A-G][#b]?m(?!aj)/.test(normAcc(k||''))}
function useFlats(key){key=normAcc(key||'');return FLATKEYS.has(key)||/b/.test(keyRoot(key))}
function nameNote(n,flats){return (flats?FLAT:SHARP)[((n%12)+12)%12]}
function transposeKey(k,st){if(!k)return k;const r=keyRoot(k);if(!(r in NOTE))return k;const minor=isMinorKey(k);
  const n=(NOTE[r]+st+120)%12;
  /* pick the spelling most players expect */
  const maj=['C','Db','D','Eb','E','F','F#','G','Ab','A','Bb','B'],min=['C','C#','D','Eb','E','F','F#','G','G#','A','Bb','B'];
  return (minor?min[n]+'m':maj[n])+k.slice(r.length+(minor?1:0)).replace(/^m/,'')}
function transposeChord(c,st,flats){
  if(!st&&flats==null)return c;
  const p=parseChord(c);if(!p)return c;
  const r=nameNote(NOTE[p.root]+st,flats),b=p.bass?'/'+nameNote(NOTE[p.bass]+st,flats):'';
  return r+p.q+b;
}
const DEG=['1','b2','2','b3','3','4','b5','5','b6','6','b7','7'];
function nashville(c,key){
  const p=parseChord(c),kr=keyRoot(key);if(!p||!(kr in NOTE))return c;
  let base=NOTE[kr];if(isMinorKey(key))base=(base+3)%12;/* number from the relative major */
  const d=n=>DEG[((NOTE[n]-base)%12+12)%12];
  let q=p.q.replace(/^(min|mi)/,'m');
  return d(p.root)+q+(p.bass?'/'+d(p.bass):'');
}

/* ---------- section labels ---------- */
const SEC_WORDS='verse|chorus|pre-?chorus|bridge|intro|outro|tag|ending|end|interlude|instrumental|refrain|coda|vamp|turnaround|break|hook|solo|koro|koda|berso|tulay|panimula|pangwakas|pre|post-?chorus|channel|link|riff|spontaneous|reprise';
const SEC_RE=new RegExp('^\\s*[\\[(]?\\s*(?:('+SEC_WORDS+')(?:\\s*(?:\\d+|[ivx]+|[a-d]))?(?:\\s*(?:x\\s*\\d+|\\d+\\s*x))?|v\\d+|c\\d+|b\\d+)\\s*[\\])]?\\s*:?\\s*(?:\\(?\\s*(?:x\\s*\\d+|\\d+\\s*x|repeat.*)\\s*\\)?)?\\s*$','i');
function isSection(line){const t=line.trim();if(!t||t.length>32)return false;return SEC_RE.test(t)}
function cleanSection(line){return line.trim().replace(/^[\[(]\s*|\s*[\])]$/g,'').replace(/\s*:\s*$/,'').trim()}

/* ---------- chords-over-lyrics → ChordPro ---------- */
const IGNORE_TOK=/^(\||\|\||\/|-|–|%|\.+|:|x\d+|\(x\d+\)|\d+x|\(\d+x\)|\(|\)|N\.?C\.?|riff|\*+)$/i;
function chordLineTokens(line){
  /* "Am-G/B-C" and "D/F#–" are chords joined by dashes: split them, the dashes are not chords */
  const toks=[];const re=/[^\s\-–—]+/g;let m;
  while((m=re.exec(line)))toks.push({t:m[0],i:m.index});
  return toks;
}
function isChordLine(line){
  if(!line.trim())return false;
  const toks=chordLineTokens(line);let ch=0,other=0;
  for(const {t} of toks){
    const x=t.replace(/^[(\[]+|[)\],]+$/g,'');
    if(IGNORE_TOK.test(t)||IGNORE_TOK.test(x))continue;
    if(isChord(x))ch++;else other++;
  }
  return ch>0&&ch/(ch+other)>=0.75;
}
function hasInlineChords(text){return /\[[A-G][^\]\s]{0,9}\]/.test(text)}
function mergeChordLine(chordLine,lyric){
  const toks=chordLineTokens(chordLine).map(o=>({t:o.t.replace(/^\(|\)$/g,'').replace(/^\[|\]$/g,''),i:o.i}));
  let out='',pos=0;
  const L=lyric.replace(/\s+$/,'');
  for(const {t,i} of toks){
    const at=Math.max(i,pos);
    if(at>L.length){out+=L.slice(pos)+' '.repeat(Math.max(0,at-Math.max(L.length,pos)));pos=Math.max(L.length,at)}
    else{out+=L.slice(pos,at);pos=at}
    out+=IGNORE_TOK.test(t)&&!isChord(t)?'':'['+t+']';
  }
  out+=L.slice(pos);
  return out.replace(/\s+$/,'');
}
function chordOnlyLine(line){return chordLineTokens(line).map(o=>{const x=o.t.replace(/^\[|\]$/g,'');return isChord(x.replace(/^\(|\)$/g,''))?'['+x.replace(/^\(|\)$/g,'')+']':x}).join(' ')}
/* plain text in either style → ChordPro body */
function toChordPro(text){
  text=String(text||'').replace(/\r\n?/g,'\n').replace(/\t/g,'    ').replace(/ /g,' ');
  if(hasInlineChords(text)&&!text.split('\n').some(isChordLine))return text.replace(/\s+$/,'')+'\n';
  const L=text.split('\n'),out=[];
  for(let i=0;i<L.length;i++){
    const l=L[i];
    if(/^\s*\{.*\}\s*$/.test(l)){out.push(l.trim());continue}
    if(isSection(l)){out.push(cleanSection(l)+':');continue}
    if(isChordLine(l)){
      const n=L[i+1];
      if(n!=null&&n.trim()&&!isChordLine(n)&&!isSection(n)&&!/^\s*\{/.test(n)){out.push(mergeChordLine(l,n));i++}
      else out.push(chordOnlyLine(l));
      continue;
    }
    out.push(l.replace(/\s+$/,''));
  }
  return out.join('\n').replace(/\n{3,}/g,'\n\n').replace(/^\n+|\s+$/g,'')+'\n';
}


/* ChordPro → chords on the line above the words (for editing in a monospace box).
   Directive lines ({…}), section names and plain lines stay as they are. toChordPro() turns it back. */
function toChordsAbove(body){
  const out=[];
  for(const raw of String(body||'').replace(/\r\n?/g,'\n').split('\n')){
    if(!/\[[^\]]*\]/.test(raw)||/^\s*\{.*\}\s*$/.test(raw)||/^\s*#/.test(raw)){out.push(raw);continue}
    let cl='',ly='';const re=/\[([^\]]*)\]/g;let last=0,m;
    while((m=re.exec(raw))){ly+=raw.slice(last,m.index);last=re.lastIndex;
      let at=ly.length;if(cl.length>at){/* chords too close: keep one space between them */ at=cl.length}
      cl=cl.padEnd(at,' ')+m[1]+' ';}
    ly+=raw.slice(last);
    cl=cl.replace(/\s+$/,'');
    if(!ly.trim()){/* a line of chords only */ out.push(cl);continue}
    /* a chord past the end of the words would land on the next line: pad the words */
    out.push(cl);out.push(ly.replace(/\s+$/,''));
  }
  return out.join('\n');
}
/* ---------- ChordPro parse ---------- */
const DIR_ALIAS={t:'title',st:'subtitle',su:'subtitle',a:'artist',c:'comment',ci:'comment',cb:'comment',soc:'start_of_chorus',eoc:'end_of_chorus',sov:'start_of_verse',eov:'end_of_verse',sob:'start_of_bridge',eob:'end_of_bridge',sot:'start_of_tab',eot:'end_of_tab',comment_italic:'comment',comment_box:'comment',highlight:'comment',composer:'artist',lyricist:'artist'};
function parse(body){
  const meta={},lines=[];let block=null,tab=false;
  const src=String(body||'').replace(/\r\n?/g,'\n').split('\n');
  for(const raw of src){
    const d=/^\s*\{\s*([a-zA-Z_]+)\s*(?::\s*(.*?))?\s*\}\s*$/.exec(raw);
    if(d){
      let k=d[1].toLowerCase();k=DIR_ALIAS[k]||k;const v=(d[2]||'').trim();
      if(['title','subtitle','artist','key','capo','tempo','time','copyright','ccli','album','year'].includes(k)){if(!(k in meta))meta[k]=v;continue}
      if(k==='comment'){lines.push({type:'comment',text:v});continue}
      if(k==='chorus'||k==='repeat'){lines.push({type:'repeat',label:v||'Chorus'});continue}
      let m;
      if((m=/^start_of_(\w+)$/.exec(k))){
        if(m[1]==='tab'){tab=true;if(v)lines.push({type:'section',label:v});continue}
        block=m[1];lines.push({type:'section',label:v||({chorus:'Chorus',verse:'Verse',bridge:'Bridge'}[block]||block),kind:block});continue}
      if(/^end_of_/.test(k)){if(k==='end_of_tab')tab=false;block=null;lines.push({type:'blockend'});continue}
      continue;/* unknown directive: skip */
    }
    if(tab){lines.push({type:'tab',text:raw});continue}
    if(/^\s*#/.test(raw))continue;/* ChordPro comment line */
    if(!raw.trim()){lines.push({type:'empty'});continue}
    if(isSection(raw)){const label=cleanSection(raw);lines.push({type:'section',label,kind:/chorus|koro|refrain/i.test(label)?'chorus':''});continue}
    const segs=[];const re=/\[([^\]]*)\]/g;let last=0,m,chord=null;
    while((m=re.exec(raw))){
      const txt=raw.slice(last,m.index);
      if(txt||chord!==null)segs.push({c:chord,t:txt});
      chord=m[1];last=re.lastIndex;
    }
    segs.push({c:chord,t:raw.slice(last)});
    const clean=segs.filter(s=>s.c!==null||s.t);
    const hasC=clean.some(s=>s.c),hasT=clean.some(s=>s.t.trim());
    lines.push({type:hasC?(hasT?'lyric':'chords'):'text',segs:clean});
  }
  return {meta,lines};
}
/* chords used, in order of first appearance */
function chordsIn(body){const s=[],seen=new Set();String(body||'').replace(/\[([^\]]+)\]/g,(_,c)=>{if(isChord(c)&&!seen.has(c)){seen.add(c);s.push(c)}});return s}
function guessKey(body){
  const cs=[];String(body||'').replace(/\[([^\]]+)\]/g,(_,c)=>{const p=parseChord(c);if(p)cs.push(p)});
  if(!cs.length)return '';
  /* score each major key by how many chords fit it; first and last chords count extra */
  const MAJ=[0,2,4,5,7,9,11];let best='',bs=-1;
  for(let k=0;k<12;k++){let s=0;cs.forEach((p,i)=>{const d=((NOTE[p.root]-k)%12+12)%12;if(MAJ.includes(d))s+=1;if(d===0&&(i===0||i===cs.length-1))s+=2});
    if(s>bs){bs=s;best=k}}
  const f=cs[0];const fmin=/^m(?!aj)/.test(f.q);const rel=(best+9)%12;
  if(fmin&&NOTE[f.root]===rel)return ['C','C#','D','Eb','E','F','F#','G','G#','A','Bb','B'][rel]+'m';
  return KEYS[best];
}


/* ---------- arrangements: the order of sections ---------- */
const SEC_ABBR=[[/^pre-?\s*chorus|^pre$/,'pc'],[/^post-?\s*chorus/,'poc'],[/^(verse|berso)/,'v'],[/^(chorus|koro|refrain)/,'c'],[/^(bridge|tulay)/,'b'],[/^(intro|panimula)/,'i'],[/^(outro|ending|end|pangwakas|coda|koda)/,'o'],[/^tag/,'t'],[/^(instrumental|inst|solo|interlude|break|riff|turnaround|vamp)/,'in'],[/^hook/,'h'],[/^channel/,'ch']];
function secKey(label){
  let t=String(label||'').toLowerCase().replace(/[\[\]():.]/g,' ').replace(/\b(x\s*\d+|\d+\s*x|repeat.*)$/,'').trim();
  const m=/^([a-z\- ]*?[a-z])\s*(\d+|[ivx]+)?$/.exec(t);if(!m)return t.replace(/\s+/g,'');
  let w=m[1].trim(),n=m[2]||'';
  if(/^[ivx]+$/.test(n))n=String({i:1,ii:2,iii:3,iv:4,v:5,vi:6,vii:7,viii:8,ix:9,x:10}[n]||n);
  for(const [re,ab] of SEC_ABBR)if(re.test(w))return ab+n;
  /* already short like v1, c, b2, pc */
  const s=/^(pc|poc|in|ch|[vcbiot h])$/.exec(w.replace(/\s/g,''));if(s)return s[1].trim()+n;
  return w.replace(/\s+/g,'')+n;
}
/* split a body into blocks: [{label,key,text}] (text keeps its own label line) */
function sections(body){
  const L=String(body||'').replace(/\r\n?/g,'\n').split('\n');const out=[];let cur={label:'',key:'',lines:[]};
  const push=()=>{if(cur.lines.some(l=>l.trim())||cur.label)out.push({label:cur.label,key:cur.key,text:cur.lines.join('\n').replace(/\n+$/,''),empty:!cur.lines.slice(cur.label?1:0).some(l=>l.trim())})};
  let inBlock=false;
  for(const l of L){
    const d=/^\s*\{\s*(start_of_\w+|so[cvb])\s*(?::\s*(.*?))?\s*\}\s*$/i.exec(l);
    if(d){push();const kind=/c$|chorus/i.test(d[1])?'Chorus':/b$|bridge/i.test(d[1])?'Bridge':'Verse';const lab=d[2]||kind;cur={label:lab,key:secKey(lab),lines:[l]};inBlock=true;continue}
    if(/^\s*\{\s*(end_of_\w+|eo[cvb])\s*\}\s*$/i.test(l)){cur.lines.push(l);inBlock=false;continue}
    if(!inBlock&&isSection(l)){push();const lab=cleanSection(l);cur={label:lab,key:secKey(lab),lines:[l]};continue}
    cur.lines.push(l);
  }
  push();return out;
}
/* list of distinct sections for buttons: [{key, label}] */
function sectionList(body){const seen=new Set(),r=[];for(const s of sections(body)){if(!s.key||s.empty||seen.has(s.key))continue;seen.add(s.key);r.push({key:s.key,label:s.label})}return r}
function abbr(key){return String(key||'').toUpperCase()}
/* opts.compact: repeated sections show their name only */
function arrange(body,flow,opts){
  opts=opts||{};const secs=sections(body);
  const byKey={};for(const s of secs)if(s.key&&!s.empty&&!byKey[s.key])byKey[s.key]=s;
  const find=k=>{if(byKey[k])return byKey[k];
    if(!/\d$/.test(k)){const c=Object.keys(byKey).filter(x=>x.replace(/\d+$/,'')===k);if(c.length)return byKey[c[0]]}
    else{const b=k.replace(/\d+$/,'');if(byKey[b]&&!Object.keys(byKey).some(x=>x!==b&&x.replace(/\d+$/,'')===b))return byKey[b]}
    return null};
  const out=[],shown=new Set();
  const emit=(s,strip)=>{if(opts.compact&&shown.has(s.key))out.push('{repeat: '+s.label+'}');else out.push(strip?s.text.replace(/^\s*\{\s*chorus\s*(?::[^}]*)?\}\s*$/gim,'').replace(/\n+$/,''):s.text);shown.add(s.key)};
  const toks=String(flow||'').trim()?String(flow).replace(/[,>→|;]+/g,' ').split(/\s+/).filter(Boolean):null;
  if(toks){
    for(const t0 of toks){
      let t=t0,n=1;const m=/^(.*?)(?:[x×*](\d+)|\((\d+)\))$/i.exec(t0);if(m&&m[1]){t=m[1];n=+(m[2]||m[3])}
      const s=find(secKey(t));if(!s)continue;for(let i=0;i<Math.min(n,8);i++)emit(s,true);
    }
    if(out.length)return out.join('\n\n')+'\n';
  }
  /* no order: fill in sections that are only named again, and {chorus} */
  let lastChorus=null;
  for(const s of secs){
    if(s.empty&&s.key){const f=find(s.key);if(f&&f!==s){emit(f);continue}}
    let t=s.text;
    t=t.replace(/^\s*\{\s*chorus\s*(?::\s*(.*?))?\s*\}\s*$/gim,(m0,lab)=>lastChorus&&!opts.compact?'\n'+lastChorus.text+'\n':'{repeat: '+(lab||(lastChorus&&lastChorus.label)||'Chorus')+'}');
    if(/^c/.test(s.key))lastChorus=s;
    if(s.key)shown.add(s.key);out.push(t);
  }
  return out.join('\n\n').replace(/\n{3,}/g,'\n\n')+'\n';
}
/* ---------- render ---------- */
function esc(s){return String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
/* opts: {st, flats, chords(bool), nums(bool), key (sounding key, for numbers), capo} */
function chordText(c,o){
  if(!isChord(c))return c;
  const flats=o.flats;
  let t=transposeChord(c,(o.st||0)-(o.capo||0),flats);
  if(o.nums&&o.key)t=nashville(transposeChord(c,o.st||0,flats),transposeKey(o.key,0));
  return t;
}
function render(body,o){
  o=o||{};const {lines}=parse(body);const showC=o.chords!==false;
  let h='',open=false,sec='';
  const close=()=>{if(open){h+='</div>';open=false}};
  const start=(label,kind)=>{close();h+='<div class="sec'+(kind==='chorus'?' chorus':'')+'">'+(label?'<div class="lbl">'+esc(label)+'</div>':'');open=true};
  for(let i=0;i<lines.length;i++){
    const l=lines[i];
    if(l.type==='section'){start(l.label,l.kind||(/chorus|koro|refrain/i.test(l.label)?'chorus':''));continue}
    if(l.type==='blockend'){close();continue}
    if(l.type==='repeat'){close();h+='<div class="sec rep'+(/chorus|koro|refrain/i.test(l.label)?' chorus':'')+'"><div class="lbl">'+esc(l.label)+' <span aria-hidden="true">↺</span></div></div>';continue}
    if(l.type==='empty'&&!open)continue;
    if(!open)start('','');
    if(l.type==='empty'){
      /* a blank line ends a block; the next lines start a new one */
      if(lines[i+1]&&lines[i+1].type!=='empty'&&lines[i+1].type!=='section'&&lines[i+1].type!=='blockend'){close();}
      continue}
    if(l.type==='comment'){h+='<div class="cmt">'+esc(l.text)+'</div>';continue}
    if(l.type==='tab'){if(showC)h+='<pre class="tab">'+esc(l.text)+'</pre>';continue}
    if(l.type==='chords'){if(!showC)continue;h+='<div class="ln co">'+l.segs.map(s=>(s.c?'<b class="ch">'+esc(chordText(s.c,o))+'</b>':'')+(s.t.trim()?'<span class="ly">'+esc(s.t)+'</span>':'')).join(' ')+'</div>';continue}
    if(l.type==='text'||!showC){h+='<div class="ln">'+esc(l.segs.map(s=>s.t).join('').replace(/\s+/g,' ').trim())+'</div>';continue}
    /* pieces of the line: words, spaces and chord+syllable boxes. Pieces with no space between them are one word,
       kept together so a line never breaks inside a word (the chord moves to the next line with its word) */
    const P=[];
    const addText=t=>{for(const part of t.split(/(\s+)/))if(part)P.push(/^\s+$/.test(part)?{sp:part}:{w:esc(part)})};
    for(const s of l.segs){
      if(s.c==null){addText(s.t);continue}
      const m=/^(\S*)(\s*)([\s\S]*)$/.exec(s.t);
      const first=m[1]||'',gap=m[2],rest=m[3];
      P.push({w:'<span class="cw"><b class="ch">'+esc(chordText(s.c,o))+'</b><span class="ly">'+(first?esc(first):'&nbsp;')+'</span></span>',cw:1,empty:!first});
      if(gap||rest)addText(gap+rest);
    }
    let x='<div class="ln wc">',word=[];
    const flush=()=>{if(!word.length)return;x+=word.length>1?'<span class="wd">'+word.map(q=>q.w).join('')+'</span>':word[0].w;word=[]};
    for(const q of P){if(q.sp!=null){flush();x+=esc(q.sp);continue}
      if(q.cw&&q.empty){flush();x+=q.w;continue}/* a chord over a space stands on its own */
      word.push(q)}
    flush();
    h+=x+'</div>';
  }
  close();
  return h;
}
/* plain lyrics, for Messenger text and searching */
function lyricsText(body){
  const {lines}=parse(body);const out=[];
  for(const l of lines){
    if(l.type==='section'){if(out.length&&out[out.length-1]!=='')out.push('');out.push(l.label.toUpperCase());continue}
    if(l.type==='empty'){if(out.length&&out[out.length-1]!=='')out.push('');continue}
    if(l.type==='comment'){out.push('('+l.text+')');continue}
    if(l.type==='repeat'){if(out.length&&out[out.length-1]!=='')out.push('');out.push('('+l.label.toUpperCase()+')');continue}
    if(l.type==='lyric'||l.type==='text')out.push(l.segs.map(s=>s.t).join('').replace(/\s+/g,' ').trim());
  }
  return out.join('\n').replace(/\n{3,}/g,'\n\n').trim();
}
/* chords-over-lyrics text (monospace), for copying to musicians */
function chordSheetText(body,o){
  o=o||{};const {lines}=parse(body);const out=[];
  for(const l of lines){
    if(l.type==='section'){if(out.length&&out[out.length-1]!=='')out.push('');out.push(l.label+':');continue}
    if(l.type==='empty'){out.push('');continue}
    if(l.type==='comment'){out.push('('+l.text+')');continue}
    if(l.type==='repeat'){out.push('('+l.label+')');continue}
    if(l.type==='tab'){out.push(l.text);continue}
    if(l.type==='chords'){out.push(l.segs.map(s=>s.c?chordText(s.c,o):s.t.trim()).filter(Boolean).join('  '));continue}
    if(l.type==='text'){out.push(l.segs.map(s=>s.t).join(''));continue}
    let cl='',ly='';
    for(const s of l.segs){
      if(s.c!=null){const c=chordText(s.c,o);if(cl.length>ly.length)ly+=' '.repeat(cl.length-ly.length);if(cl.length<ly.length)cl+=' '.repeat(ly.length-cl.length);cl+=c+' ';}
      ly+=s.t;
    }
    out.push(cl.replace(/\s+$/,''));out.push(ly.replace(/\s+$/,''));
  }
  return out.join('\n').replace(/\n{3,}/g,'\n\n').trim();
}

/* ---------- PDF text → song ---------- */
/* where each character of a text piece starts, using real letter widths when a canvas is available */
let MCTX=null;
function charStarts(str,w,font){
  const n=str.length,out=new Array(n);
  try{
    if(!MCTX&&typeof document!=='undefined'){MCTX=document.createElement('canvas').getContext('2d')}
    if(MCTX){const bold=/bold|black|heavy/i.test(font||'');const serif=/times|serif|georgia|roman/i.test(font||'')&&!/sans/i.test(font||'');const mono=/courier|mono|consol/i.test(font||'');
      MCTX.font=(bold?'bold ':'')+'100px '+(mono?'Courier New, monospace':serif?'Times New Roman, serif':'Arial, Helvetica, sans-serif');
      const ws=[];let tot=0;for(let k=0;k<n;k++){const cw=MCTX.measureText(str[k]).width;ws.push(cw);tot+=cw}
      const sc=tot>0?w/tot:0;let x=0;for(let k=0;k<n;k++){out[k]=x;x+=ws[k]*sc}return out}
  }catch(e){}
  const cw=w/Math.max(1,n);for(let k=0;k<n;k++)out[k]=cw*k;return out;
}
/* items: pdf.js text items of one or more pages, each {str, transform, width, height, fontName}, page (number) */
function pdfRows(pages){
  /* 1. lines from positioned text */
  const all=[];
  pages.forEach((items,pi)=>{
    const rows=[];
    for(const it of items){
      if(!it.str||!it.str.length)continue;
      const x=it.transform[4],y=it.transform[5],size=Math.hypot(it.transform[2],it.transform[3])||it.height||10;
      let row=rows.find(r=>Math.abs(r.y-y)<=Math.max(2,size*0.35));
      if(!row){row={y,size,items:[]};rows.push(row)}
      row.items.push({x,w:it.width,s:it.str,size,font:it.fontName||''});
      row.size=Math.max(row.size,size);
    }
    rows.sort((a,b)=>b.y-a.y);
    rows.forEach(r=>r.items.sort((a,b)=>a.x-b.x));
    /* two-column pages: find a gutter that many lyric rows jump across, then read the left column first */
    const right=Math.max(...rows.flatMap(r=>r.items.map(i=>i.x+i.w)),1);
    const hist={};let lyr=0;
    for(const r of rows){
      if(isChordLine(r.items.map(i=>i.s).join(' ')))continue;lyr++;
      for(let k=1;k<r.items.length;k++){const a=r.items[k-1],b=r.items[k];if(b.x-(a.x+a.w)>Math.max(24,r.size*2.2)&&b.x>right*0.3){const key=Math.round(b.x/12);hist[key]=(hist[key]||0)+1}}
    }
    let gx=null,best=0;for(const [k,n] of Object.entries(hist)){const m=n+(hist[+k-1]||0)+(hist[+k+1]||0);if(m>best){best=m;gx=k*12}}
    let ok=gx!=null&&best>=3&&best>=lyr*0.2;
    if(!ok){/* second try: a column that starts at the same x on many rows, with nothing printed across it */
      const vend=i=>i.x+i.w*(i.s.replace(/\s+$/,'').length/Math.max(1,i.s.length));
      const st={};
      for(const r of rows){let prevEnd=-1e9;for(const i of r.items){if(!i.s.trim())continue;const x0=i.x+i.w*((i.s.length-i.s.replace(/^\s+/,'').length)/Math.max(1,i.s.length));
        /* the item's own x is where the column starts, even when its text begins with spaces */
        const xs=i.x;if(xs>right*0.3&&xs<right*0.75&&prevEnd<xs-2){const k=Math.round(xs/4);st[k]=(st[k]||0)+1}prevEnd=Math.max(prevEnd,vend(i));void x0}}
      let bk=null,bn=0;for(const [k,n] of Object.entries(st)){const m=n+(st[+k-1]||0)+(st[+k+1]||0);if(m>bn){bn=m;bk=+k}}
      if(bk!=null&&bn>=5&&bn>=rows.length*0.25){
        const cx=bk*4;const crosses=rows.filter(r=>r.items.some(i=>i.s.trim()&&i.x<cx-6&&vend(i)>cx+2)).length;
        if(crosses<=rows.length*0.05){gx=cx+8;ok=true}}
    }
    if(ok){
      const L=[],R=[];
      for(const r of rows){const li=r.items.filter(i=>i.x<gx-14),ri=r.items.filter(i=>i.x>=gx-14);
        if(li.length)L.push({...r,items:li});if(ri.length)R.push({...r,items:ri})}
      [...L,...R].forEach(r=>{r.page=pi;all.push(r)});
    }else rows.forEach(r=>{r.page=pi;all.push(r)});
  });
  if(!all.length)return null;
  /* 2. turn each row into text plus a function that maps x → character index */
  const sizes=all.map(r=>r.size).sort((a,b)=>a-b);const bodySize=sizes[Math.floor(sizes.length/2)];
  for(const r of all){
    let s='',map=[];/* map: [x, charIndex] */
    let endX=null;
    for(const it of r.items){
      const cw=it.w/Math.max(1,it.s.length);
      if(endX!=null){const gap=it.x-endX;const sp=Math.max(gap>cw*0.3?1:0,Math.round(gap/Math.max(cw,1)));if(sp)s+=' '.repeat(Math.min(sp,60))}
      else if(!s&&it.x>0){/* leading space is ignored */}
      const pos=charStarts(it.s,it.w,it.font);for(let k=0;k<it.s.length;k++){map.push([it.x+pos[k],s.length]);s+=it.s[k]}
      endX=it.x+it.w;
    }
    r.text=s.replace(/\s+$/,'');r.map=map;r.x0=r.items[0].x;
  }
  return {all,bodySize};
}
function rowsSong(all,bodySize,opt){
  opt=opt||{};if(!all.length)return null;
  const chordRow=r=>isChordLine(r.text);
  const idxAt=(r,x)=>{/* the character that starts nearest to the chord; past the end of the line, the end */
    if(!r.map.length)return 0;const last=r.map[r.map.length-1];if(x>last[0]+(r.items[r.items.length-1].w/Math.max(1,r.items[r.items.length-1].s.length))*1.2)return r.text.length;
    let best=0,bd=1e9;for(const [mx,ci] of r.map){const d=Math.abs(mx-x);if(d<bd-0.01){bd=d;best=ci}}return best};
  /* 3. title, artist, key, footer */
  const p1=all.filter(r=>r.page===all[0].page);
  let title='',artist='',key='',tempo='',time='',notes=[],used=new Set();
  let big=p1.slice(0,6).filter(r=>!chordRow(r)&&r.text.trim()).sort((a,b)=>b.size-a.size)[0];
  if(opt.title){title=opt.title;(opt.headRows||[]).forEach(r=>used.add(r));big=opt.headRows&&opt.headRows[opt.headRows.length-1]}
  else if(big&&big.size>=bodySize*1.12){title=big.text.trim();used.add(big)}
  else{const f=p1.find(r=>r.text.trim()&&!chordRow(r)&&!isSection(r.text));if(f&&f.text.trim().length<60){title=f.text.trim();used.add(f)}}
  for(const r of all){
    const t=r.text.trim();let m;
    if(used.has(r))continue;
    if((m=/\bkey\s*(?:of)?\s*[:\-–]?\s*([A-G][#b♯♭]?m?)\b/i.exec(t))&&t.length<80){key=normAcc(m[1]);
      const tm=/\b(?:tempo|bpm)\s*[:\-–]?\s*(\d{2,3})|(\d{2,3})\s*bpm/i.exec(t);if(tm)tempo=tm[1]||tm[2];
      const ti=/\btime\s*[:\-–]?\s*(\d+\/\d+)|\b(\d\/4|6\/8|12\/8)\b/i.exec(t);if(ti)time=ti[1]||ti[2];
      used.add(r);continue}
    if((m=/^\s*(?:tempo|bpm)\s*[:\-–]?\s*(\d{2,3})/i.exec(t))){tempo=m[1];used.add(r);continue}
    if(/ccli|©|copyright|\(c\)\s*\d{4}|all rights reserved|admin\.? by|used by permission|songselect|terms of use|www\.|\.com\b/i.test(t)){notes.push(t);used.add(r);continue}
    if(/^(page\s*)?\d+\s*(\/|of)\s*\d+$|^\d+$/i.test(t)){used.add(r);continue}
  }
  if(title){
    const ti=opt.title?all.indexOf(big):all.indexOf([...used].find(r=>r.text.trim()===title)||big);
    const nx=all[ti+1];
    if(nx&&!used.has(nx)&&!chordRow(nx)&&!isSection(nx.text)&&nx.text.trim().length<70&&(nx.size<(all[ti]||{}).size||/^(by|words|music|written|lyrics|artist)\b/i.test(nx.text.trim()))){
      artist=nx.text.trim().replace(/^(by|words and music by|words & music by|written by|artist)\s*[:\-–]?\s*/i,'');used.add(nx)}
  }
  /* 4. body: merge chord rows into the lyric row under them by x position */
  const body=[];let prev=null;
  const rows=all.filter(r=>!used.has(r));
  for(let i=0;i<rows.length;i++){
    const r=rows[i];
    if(prev&&(r.page!==prev.page||prev.y-r.y>prev.size*2.1||r.y>prev.y+2)&&!(body.length&&/:$/.test(body[body.length-1])&&isSection(body[body.length-1])))body.push('');
    if(chordRow(r)){
      const n=rows[i+1];
      if(n&&n.page===r.page&&r.y-n.y>0&&r.y-n.y<r.size*2.2&&n.text.trim()&&!chordRow(n)&&!isSection(n.text)){
        const toks=[];for(const it of r.items){/* an item can hold several chords with spaces */
          let x=it.x;const cw=it.w/Math.max(1,it.s.length);const re=/[^\s\-–—]+/g;let m;while((m=re.exec(it.s)))toks.push({t:m[0],x:x+cw*m.index})}
        let line=n.text,shift=0;const ins=[];
        for(const tk of toks){const c=tk.t.replace(/^[(\[]|[)\]]$/g,'');if(!isChord(c))continue;ins.push({at:idxAt(n,tk.x),c})}
        ins.sort((a,b)=>a.at-b.at);
        for(const k of ins){let at=k.at+shift;if(at>line.length){line+=' '.repeat(at-line.length)}const tag='['+k.c+']';line=line.slice(0,at)+tag+line.slice(at);shift+=tag.length}
        body.push(line.replace(/\s+$/,''));prev=n;i++;continue;
      }
      body.push(chordOnlyLine(r.text));prev=r;continue;
    }
    if(isSection(r.text)){if(body.length&&body[body.length-1]!=='')body.push('');body.push(cleanSection(r.text)+':');prev=r;continue}
    body.push(r.text.replace(/^\s+/,''));prev=r;
  }
  let text=body.join('\n').replace(/\n{3,}/g,'\n\n').trim();
  /* lyric lines with inline [chords] already (PDF printed from ChordPro) need no change */
  if(!key)key=guessKey(text);
  return {title,artist,key,tempo,time,notes:notes.join('\n'),body:text?text+'\n':'',num:opt.num||''};
}
function pdfToSong(pages){const R=pdfRows(pages);return R?rowsSong(R.all,R.bodySize):null}
/* ---------- several songs in one file: find numbered song titles ---------- */
/* "125. Amazing Grace", "#12 Here I Am", "No. 7 – Holy", "Song 3: Title", or a number alone with the title on the next line */
const NUMHEAD=/^\s*(?:#|no\.?\s*|song\s*|awit\s*|blg\.?\s*|hymn\s*)?(\d{1,4})\s*[.):\-–—]?\s+(\S.{0,80})$/i;
const NUMONLY=/^\s*(?:#|no\.?\s*|song\s*|awit\s*|blg\.?\s*|hymn\s*)?(\d{1,4})\s*[.):]?\s*$/i;
function titleLike(t){t=t.trim().replace(/[,;]+$/,'');const w=t.split(/\s+/);return w.length<=10&&/^[\p{Lu}\d"'“(]/u.test(t)&&!isChordLine(t)&&!isSection(t)}
/* lines: [{text, size, prevChord, nextKind}] → heading indexes */
function findHeads(L,bodySize,force){
  const cand=[];
  for(let i=0;i<L.length;i++){
    /* "2 32." and "3  8  1  ." (letter-spaced numbers in some PDFs) → "232." / "381."; "28.a Title" → song 28a */
    let t=L[i].text.replace(/^(\s*)(\d(?:\s{1,3}\d){1,3})(?=\s*[.):])/,(_,a,d)=>a+d.replace(/\s+/g,''));
    let suf='';t=t.replace(/^(\s*(?:#|no\.?\s*)?\d{1,4})\s*\.\s*([a-z])[.)]?\s+/i,(_,a,b)=>{suf=b.toLowerCase();return a+'. '});
    let m=NUMHEAD.exec(t),title='',rows=[i];
    if(m&&titleLike(m[2]))title=m[2].trim().replace(/[,;]+$/,'');
    else if((m=NUMONLY.exec(t))&&L[i+1]&&titleLike(L[i+1].text)){title=L[i+1].text.trim().replace(/[,;]+$/,'');rows=[i,i+1]}
    else continue;
    /* chords right above: probably a sung line ("1. Amazing grace…"), not a title */
    const sung=i>0&&isChordLine(L[i-1].text)&&!L[i-1].gap;
    title=title.replace(/^([A-Z])\s{2,}(?=[A-Z])/,'$1');/* "Y   OURS" → "YOURS" */
    cand.push({i,rows,num:+m[1],suf,title,sung,size:Math.max(...rows.map(r=>L[r].size||0))});
  }
  if(!cand.length)return [];
  const bigs=cand.filter(c=>!c.sung&&bodySize&&c.size>=bodySize*1.12);
  if(bigs.length>=2||(force&&bigs.length>=1))return bigs;
  /* songbook numbering: the longest run of titles whose numbers keep going up (1, 2, 3 … 619).
     Small gaps and a repeated number are allowed (books skip or repeat a number); verse numbers that
     start again at 1, or a lyric that begins with a number, fall out of the run. */
  const run=cand=>{const n=cand.length;if(!n)return [];const len=new Array(n).fill(1),prev=new Array(n).fill(-1);
  for(let k=0;k<n;k++){const ck=cand[k];
    for(let j=k-1;j>=0&&j>=k-60;j--){const d=ck.num-cand[j].num;
      if(d>=0&&d<=4&&len[j]+1-(cand[j].sung?0.5:0)>len[k]){len[k]=len[j]+1-(cand[j].sung?0.5:0);prev[k]=j}}}
  let best=0;for(let k=1;k<n;k++)if(len[k]>len[best])best=k;
  const chain=[];for(let k=best;k>=0;k=prev[k])chain.unshift(cand[k]);return chain};
  /* a long run is strong evidence on its own; a short one only when the user said the file has many songs,
     and then without lines that have chords right above them */
  const chain=run(cand);
  if(chain.length>=8)return chain;
  if(force){const c2=run(cand.filter(c=>!c.sung));if(c2.length>=2)return c2}
  return [];
}
function pdfToSongs(pages,opt){
  opt=opt||{};const R=pdfRows(pages);if(!R)return [];
  const {all,bodySize}=R;
  const L=all.map((r,i)=>({text:r.text,size:r.size,gap:i>0&&(all[i-1].page!==r.page||all[i-1].y-r.y>all[i-1].size*2.1)}));
  const heads=findHeads(L,bodySize,opt.force);
  if(heads.length){
    const out=[];
    const pre=all.slice(0,heads[0].i).filter(r=>r.text.trim());
    if(pre.length>3){const s0=rowsSong(pre,bodySize);if(s0&&s0.body.trim())out.push(s0)}
    heads.forEach((h,k)=>{const end=k+1<heads.length?heads[k+1].i:all.length;const seg=all.slice(h.i,end);
      const s1=rowsSong(seg,bodySize,{title:h.title,headRows:h.rows.map(r=>all[r]),num:String(h.num)+(h.suf||"")});if(s1)out.push(s1)});
    return out;
  }
  if(opt.perPage){const pg=[...new Set(all.map(r=>r.page))];return pg.map(p=>{const s2=rowsSong(all.filter(r=>r.page===p),bodySize);return s2&&{...s2,page:p+1}}).filter(Boolean)}
  const one=rowsSong(all,bodySize);return one?[one]:[];
}
/* plain text (Word, pasted, text files) with numbered song titles */
function splitTextSongs(text,force){
  const lines=String(text||'').replace(/\r\n?/g,'\n').split('\n');
  const L=lines.map((t,i)=>({text:t,size:0,gap:i>0&&!lines[i-1].trim()}));
  const heads=findHeads(L,0,force);
  if(!heads.length)return null;
  const out=[];const pre=lines.slice(0,heads[0].i).join('\n').trim();
  if(pre.split('\n').length>3)out.push({text:pre,num:''});
  heads.forEach((h,k)=>{const end=k+1<heads.length?heads[k+1].i:lines.length;
    out.push({title:h.title,num:String(h.num)+(h.suf||""),text:lines.slice(h.rows[h.rows.length-1]+1,end).join('\n').replace(/^\n+|\s+$/g,'')})});
  return out;
}

/* ---------- sermon slides (from Pangaral) as text to read on a phone ----------
   One .sec per slide, so "follow the leader" can highlight the slide on the TV by its number. */
function deckVerseText(s,key){return (s.vs||[]).map(u=>{const t=(u[key]||'').trim();if(!t)return '';const n=!u.nonum&&!u.all&&!(u.part>0)?u.v:'';return (n?'<sup class="dvn">'+esc(String(n))+'</sup>':'')+esc(t)}).filter(Boolean).join(' ')}
function deckHTML(d){
  const sl=(d&&d.slides)||[];let lastRef='',lastHead='';
  return sl.map(s=>{
    let h='';
    if(s.head&&s.head!==lastHead&&s.type!=='h'){h+='<div class="dhd">'+esc(s.head)+'</div>'}
    if(s.type==='h'||s.type==='p'||s.type==='t')lastRef='';
    if(s.head)lastHead=s.head;
    if(s.type==='t')h+='<div class="dtt">'+esc(s.title||'')+'</div>'+(s.spk||s.date?'<div class="dsub">'+esc([s.spk,s.date].filter(Boolean).join(' · '))+'</div>':'');
    else if(s.type==='h'){lastHead=s.text||'';h+='<div class="dhd big">'+esc(s.text||'')+'</div>'}
    else if(s.type==='p')h+='<div class="dpt">'+esc(s.text||'')+'</div>';
    else if(s.type==='v'){const ref=(s.ref||'').replace(/\s*\((continued|karugtong)\)$/i,'');
      if(ref!==lastRef)h+='<div class="dref">'+esc(ref)+(s.label?' <small>'+esc(s.label)+'</small>':'')+'</div>';lastRef=ref;
      h+='<p class="dvs">'+deckVerseText(s,'t')+'</p>';const b=deckVerseText(s,'t2');if(b)h+='<p class="dvs d2">'+b+'</p>'}
    else if(s.type==='c')h+='<p class="dcr">'+(s.lines||[]).map(esc).join('<br>')+'</p>';
    return '<div class="sec dk">'+h+'</div>'}).join('');
}
function deckPlain(d){
  const sl=(d&&d.slides)||[];let lastRef='';const out=[];
  const vt=(s,k)=>(s.vs||[]).map(u=>{const t=(u[k]||'').trim();if(!t)return '';const n=!u.nonum&&!u.all&&!(u.part>0)?u.v:'';return (n?n+' ':'')+t}).filter(Boolean).join(' ');
  sl.forEach(s=>{
    if(s.type==='h'){out.push('',(s.text||'').toUpperCase());lastRef=''}
    else if(s.type==='p'){out.push('','• '+(s.text||''));lastRef=''}
    else if(s.type==='v'){const ref=(s.ref||'').replace(/\s*\((continued|karugtong)\)$/i,'');if(ref!==lastRef)out.push('',ref+(s.label?' ('+s.label+')':''));lastRef=ref;out.push(vt(s,'t'));const b=vt(s,'t2');if(b)out.push(b)}
    else if(s.type==='c')out.push('',(s.lines||[]).join(' '));
  });
  return out.join('\n').replace(/^\n+/,'');
}

G.Chords={deckHTML,deckPlain,KEYS,MKEYS,SHARP,FLAT,parseChord,isChord,isChordLine,transposeChord,transposeKey,semis,useFlats,keyRoot,isMinorKey,nashville,
  toChordPro,toChordsAbove,parse,render,pdfToSongs,splitTextSongs,pdfRows,lyricsText,arrange,sections,sectionList,secKey,abbr,chordSheetText,chordsIn,guessKey,pdfToSong,isSection,esc};
})(typeof window!=='undefined'?window:globalThis);
