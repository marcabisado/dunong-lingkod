/* Lyrics & Chords team app (Dunong Agapay). Made by Dunong (https://dunong.org).
   Free to use and share. Keep the visible "Made by Dunong" credit and do not sell it. */
'use strict';
const C=window.Chords;
const API=(window.SONGS_API||'https://songs-api.dunong.org').replace(/\/$/,'');
const SITE='https://agapay.dunong.org';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=C.esc;
const uid=(n=10)=>{const a='abcdefghijkmnopqrstuvwxyz23456789';let s='';const b=crypto.getRandomValues(new Uint8Array(n));for(const x of b)s+=a[x%a.length];return s};
const now=()=>Date.now();
const debounce=(f,ms)=>{let t;return(...a)=>{clearTimeout(t);t=setTimeout(()=>f(...a),ms)}};

/* ---------------- language ---------------- */
const TX={
en:{songs:'Songs',sets:'Setlists',imp:'Import',team:'Team & sharing',search:'Search songs, artists, lyrics',newSong:'New song',allKeys:'All keys',allArtists:'All artists',allTags:'All tags',
 sortTitle:'Title A–Z',sortArtist:'Artist',sortKey:'Key',sortNew:'Recently edited',noSongs:'No songs yet. Add one, or import PDFs or ChordPro files.',noMatch:'No songs match.',
 count:n=>n+' song'+(n===1?'':'s'),back:'Back',edit:'Edit',transpose:'Transpose',capo:'Capo',size:'Text size',cols:'Columns',auto:'Auto',chords:'Chords',lyricsOnly:'Lyrics only',nums:'Numbers (1 4 5)',
 scroll:'Auto-scroll',full:'Full screen',addToSet:'Add to setlist',copyLyrics:'Copy lyrics',copyChart:'Copy chord chart',exportCho:'Download ChordPro',print:'Print or save as PDF',dup:'Duplicate',del:'Delete',
 chart:'Chart',pdf:'PDF',sounds:'sounds in',shapes:'chord shapes in',saveKey:'Make this the song key',
 title:'Title',artist:'Artist',key:'Key',tempo:'Tempo (BPM)',time:'Time',tags:'Tags',tagsP:'e.g. fast, communion, Tagalog',ccli:'CCLI song number',notes:'Notes',
 body:'Lyrics and chords',bodyH:'Put chords in square brackets right before the syllable: [G]Amazing [C]grace. Or paste chords on the line above the lyrics, and they will be moved into place. Put section names on their own line: Verse 1, Chorus, Bridge.',
 preview:'Preview',save:'Save',saveNext:'Save and next',cancel:'Cancel',section:'Section',insChord:'Chord',fixChords:'Place chords from the line above',transpAll:'Change the key of the chords',
 attach:'Attach a PDF',replacePdf:'Replace PDF',removePdf:'Remove PDF',newSet:'New setlist',noSets:'No setlists yet. Make one for this Sunday or your next cell group.',
 setName:'Setlist name',date:'Date',addSongs:'Add songs',play:'Play',share:'Share link',copyText:'Copy as text for Messenger',moveUp:'Move up',moveDown:'Move down',remove:'Remove',
 pick:'Choose songs',done:'Done',songOf:(i,n)=>'Song '+i+' of '+n,prev:'Previous',next:'Next',fit:'Fit to screen',
 impT:'Import songs',impP:'PDF chord charts, ChordPro files (.cho, .chopro, .pro) from SongBook Pro, OnSong or other apps, text files, or a backup from this app. The lyrics and chords are read for you and placed in the editor so you can check them.',
 choose:'Choose files',drop:'or drop files here',pasteT:'Paste a song',pasteP:'Copy a song from a website, Word or Messenger (chords above the lyrics are fine) and paste it here.',readPaste:'Read pasted song',
 perPage:'A PDF has many songs, one per page',reading:'Reading…',impOf:(i,n,f)=>'Imported song '+i+' of '+n+' · '+f,noText:'No text was found in this PDF (it may be a scan). It was saved as a PDF-only song you can still open and show.',
 teamT:'Team link',teamP:'A team link keeps one shared song library for your worship team. Everyone who opens the link on their phone, tablet or laptop sees the same songs and setlists, and every change shows up for the others. No sign-up, no password.',
 makeTeam:'Make a team link',teamName:'Team name',teamNameP:'e.g. Zion Worship Team',copyMine:'Copy the songs and setlists on this device into the team',
 join:'Join a team',joinP:'Paste the team link someone sent you.',joinBtn:'Join',yourTeam:'Your team link',teamWarn:'Anyone with this link can add, change and delete songs. Share it only with your singers and musicians.',
 copy:'Copy',copied:'Copied',shareBtn:'Share',qr:'QR code',bookT:'Song book link (read-only)',bookP:'All your songs, lyrics only by default, for the whole church. Nobody can change anything with it.',
 makeLink:'Make the link',setLinks:'Setlist links',noLinks:'No setlist links yet. Open a setlist and tap Share link.',revoke:'Stop this link',revokeQ:'Stop this link? People who have it will not see the songs anymore.',
 rekey:'Make a new team link',rekeyQ:'Make a new team link? The old link will stop working, so send the new one to your team.',leave:'Remove this team from this device',leaveQ:'Remove this team from this device? The songs stay with the team; open the team link again to get them back.',
 syncNow:'Sync now',synced:t=>'Synced '+t,syncing:'Syncing…',offline:'Offline. Changes are saved on this device and will sync later.',syncErr:'Could not reach the team server. Changes are saved on this device.',
 serverOff:'Team links are not turned on yet. Your songs are saved on this device. You can still share a setlist with a one-time link.',
 badLink:'This team link is not valid anymore. Ask your worship leader for the new link.',
 local:'My songs (this device)',ws:'Song library',
 liveT:'Share this setlist',liveP:'Send this link in your group chat. Members open it on their phones and scroll the lyrics during worship. No app, no sign-up.',
 liveLive:'This link stays the same. When you change the setlist or a song, everyone sees the change.',
 liveOnce:'This link holds the songs as they are now. If you change the setlist, send a new link.',makeOnce:'Make a one-time link',orTeam:'For a link that updates by itself, make a team link first.',
 openLive:'Open the link',settings:'Settings',backup:'Backup and restore',guide:'How to use',
 bkT:'Backup and restore',bkP:'Download all songs and setlists in one file. Keep it in Google Drive or send it to yourself in Messenger. Restore it on any device.',
 bkDl:'Download backup',bkPdf:'Include PDFs (bigger file)',bkRestore:'Restore from a backup file',bkCho:'Download all as ChordPro (.zip)',
 restoreQ:(n,m)=>'This backup has '+n+' songs and '+m+' setlists. Add them to this library? Songs with the same ID are replaced only if the backup copy is newer.',restored:n=>n+' items restored.',
 theme:'Theme',light:'Light',dark:'Dark',sys:'Same as device',font:'Font',chordColor:'Chord color',lang:'Language',
 delQ:t=>'Delete “'+t+'”?',delSetQ:t=>'Delete the setlist “'+t+'”?',saved:'Saved',noKey:'No key',untitled:'Untitled song',
 welcomeT:'Welcome to Lyrics & Chords',welcomeP:'Your songs are saved on this device. To share one library with your worship team, make a team link. To send a setlist to your cell group, open a setlist and tap Share link.',
 welcomeGot:'Got it',samples:'Sample songs (public domain hymns) were added so you can try it.',
 install:'Install as app',offlineOk:'Works without internet after the first visit.',pdfOnly:'PDF only',openPdf:'Open PDF',pdfLoading:'Opening PDF…',pdfMissing:'This PDF is not on this device yet. Connect to the internet to download it from the team.',
 tooBig:'This PDF is bigger than 6 MB, so it was kept on this device only.',made:'Made by Dunong',speed:'Speed',
 sec:{verse:'Verse',chorus:'Chorus',pre:'Pre-chorus',bridge:'Bridge',intro:'Intro',outro:'Outro',tag:'Tag',inst:'Instrumental'}},
tl:{songs:'Songs',sets:'Setlists',imp:'Mag-import',team:'Team at pag-share',search:'Hanapin ang song, artist, lyrics',newSong:'Bagong song',allKeys:'Lahat ng key',allArtists:'Lahat ng artist',allTags:'Lahat ng tag',
 sortTitle:'Title A–Z',sortArtist:'Artist',sortKey:'Key',sortNew:'Huling binago',noSongs:'Wala pang song. Magdagdag, o mag-import ng PDF o ChordPro files.',noMatch:'Walang tugmang song.',
 count:n=>n+' song'+(n===1?'':'s'),back:'Bumalik',edit:'I-edit',transpose:'Transpose',capo:'Capo',size:'Laki ng letra',cols:'Columns',auto:'Auto',chords:'Chords',lyricsOnly:'Lyrics lang',nums:'Numbers (1 4 5)',
 scroll:'Auto-scroll',full:'Full screen',addToSet:'Idagdag sa setlist',copyLyrics:'Kopyahin ang lyrics',copyChart:'Kopyahin ang chord chart',exportCho:'I-download bilang ChordPro',print:'I-print o i-save bilang PDF',dup:'Gumawa ng kopya',del:'Burahin',
 chart:'Chart',pdf:'PDF',sounds:'tunog sa',shapes:'chord shapes sa',saveKey:'Gawin itong key ng song',
 title:'Title',artist:'Artist',key:'Key',tempo:'Tempo (BPM)',time:'Time',tags:'Tags',tagsP:'hal. fast, communion, Tagalog',ccli:'CCLI song number',notes:'Notes',
 body:'Lyrics at chords',bodyH:'Ilagay ang chord sa loob ng [ ] bago ang pantig: [G]Amazing [C]grace. O i-paste ang chords sa linya sa itaas ng lyrics, at kusa silang ilalagay sa tamang puwesto. Isulat ang pangalan ng section sa sariling linya: Verse 1, Chorus, Bridge.',
 preview:'Preview',save:'I-save',saveNext:'I-save at susunod',cancel:'Kanselahin',section:'Section',insChord:'Chord',fixChords:'Ilipat ang chords mula sa linya sa itaas',transpAll:'Palitan ang key ng chords',
 attach:'Mag-attach ng PDF',replacePdf:'Palitan ang PDF',removePdf:'Alisin ang PDF',newSet:'Bagong setlist',noSets:'Wala pang setlist. Gumawa para sa Linggo o sa susunod na cell group.',
 setName:'Pangalan ng setlist',date:'Petsa',addSongs:'Magdagdag ng songs',play:'Simulan',share:'I-share ang link',copyText:'Kopyahin bilang text para sa Messenger',moveUp:'Itaas',moveDown:'Ibaba',remove:'Alisin',
 pick:'Pumili ng songs',done:'Tapos na',songOf:(i,n)=>'Song '+i+' sa '+n,prev:'Nakaraan',next:'Susunod',fit:'Ipagkasya sa screen',
 impT:'Mag-import ng songs',impP:'PDF chord charts, ChordPro files (.cho, .chopro, .pro) mula sa SongBook Pro, OnSong o ibang app, text files, o backup mula sa app na ito. Kusang babasahin ang lyrics at chords at ilalagay sa editor para ma-check mo.',
 choose:'Pumili ng files',drop:'o i-drop ang files dito',pasteT:'Mag-paste ng song',pasteP:'Kopyahin ang song mula sa website, Word o Messenger (puwede ang chords sa itaas ng lyrics) at i-paste dito.',readPaste:'Basahin ang na-paste na song',
 perPage:'Maraming song sa isang PDF, isa bawat page',reading:'Binabasa…',impOf:(i,n,f)=>'Na-import na song '+i+' sa '+n+' · '+f,noText:'Walang text sa PDF na ito (baka scan ito). Na-save ito bilang PDF-only song na puwede pa ring buksan at ipakita.',
 teamT:'Team link',teamP:'Sa team link, iisa ang song library ng buong worship team. Lahat ng magbubukas ng link sa phone, tablet o laptop ay makakakita ng parehong songs at setlists, at makikita ng iba ang bawat pagbabago. Walang sign-up, walang password.',
 makeTeam:'Gumawa ng team link',teamName:'Pangalan ng team',teamNameP:'hal. Zion Worship Team',copyMine:'Kopyahin sa team ang songs at setlists na nasa device na ito',
 join:'Sumali sa team',joinP:'I-paste ang team link na ipinadala sa iyo.',joinBtn:'Sumali',yourTeam:'Ang team link ninyo',teamWarn:'Sinumang may link na ito ay puwedeng magdagdag, magbago at magbura ng songs. Sa singers at musicians lang ito ibigay.',
 copy:'Kopyahin',copied:'Nakopya na',shareBtn:'I-share',qr:'QR code',bookT:'Song book link (basa lang)',bookP:'Lahat ng songs ninyo, lyrics lang sa simula, para sa buong church. Walang makakapagbago ng kahit ano gamit ito.',
 makeLink:'Gawin ang link',setLinks:'Setlist links',noLinks:'Wala pang setlist link. Magbukas ng setlist at i-tap ang I-share ang link.',revoke:'Itigil ang link',revokeQ:'Itigil ang link na ito? Hindi na makikita ng may hawak nito ang songs.',
 rekey:'Gumawa ng bagong team link',rekeyQ:'Gumawa ng bagong team link? Hindi na gagana ang luma, kaya ipadala ang bago sa team.',leave:'Alisin ang team sa device na ito',leaveQ:'Alisin ang team sa device na ito? Nasa team pa rin ang songs; buksan ulit ang team link para makuha ulit sila.',
 syncNow:'I-sync ngayon',synced:t=>'Na-sync '+t,syncing:'Nagsi-sync…',offline:'Walang internet. Naka-save sa device ang changes at magsi-sync mamaya.',syncErr:'Hindi maabot ang team server. Naka-save sa device ang changes.',
 serverOff:'Hindi pa bukas ang team links. Naka-save ang songs mo sa device na ito. Puwede ka pa ring mag-share ng setlist gamit ang one-time link.',
 badLink:'Hindi na valid ang team link na ito. Hingin sa worship leader ang bagong link.',
 local:'Songs ko (device na ito)',ws:'Song library',
 liveT:'I-share ang setlist',liveP:'Ipadala ang link na ito sa group chat. Bubuksan ito ng members sa phone at isi-scroll ang lyrics habang nagwo-worship. Walang app, walang sign-up.',
 liveLive:'Hindi nagbabago ang link na ito. Kapag binago mo ang setlist o isang song, makikita ito ng lahat.',
 liveOnce:'Nasa link na ito ang songs kung ano sila ngayon. Kapag binago mo ang setlist, magpadala ng bagong link.',makeOnce:'Gumawa ng one-time link',orTeam:'Para sa link na kusang nag-a-update, gumawa muna ng team link.',
 openLive:'Buksan ang link',settings:'Settings',backup:'Backup at restore',guide:'Paano gamitin',
 bkT:'Backup at restore',bkP:'I-download ang lahat ng songs at setlists sa iisang file. Itago sa Google Drive o ipadala sa sarili sa Messenger. I-restore ito sa kahit anong device.',
 bkDl:'I-download ang backup',bkPdf:'Isama ang PDFs (mas malaking file)',bkRestore:'Mag-restore mula sa backup file',bkCho:'I-download lahat bilang ChordPro (.zip)',
 restoreQ:(n,m)=>'May '+n+' songs at '+m+' setlists ang backup na ito. Idagdag sa library na ito? Papalitan lang ang song na may parehong ID kung mas bago ang nasa backup.',restored:n=>n+' na-restore.',
 theme:'Theme',light:'Maliwanag',dark:'Madilim',sys:'Kapareho ng device',font:'Font',chordColor:'Kulay ng chords',lang:'Wika',
 delQ:t=>'Burahin ang “'+t+'”?',delSetQ:t=>'Burahin ang setlist na “'+t+'”?',saved:'Na-save na',noKey:'Walang key',untitled:'Walang title',
 welcomeT:'Welcome sa Lyrics & Chords',welcomeP:'Naka-save ang songs mo sa device na ito. Para iisa ang library ng worship team, gumawa ng team link. Para ipadala ang setlist sa cell group, magbukas ng setlist at i-tap ang I-share ang link.',
 welcomeGot:'Sige',samples:'May sample songs (public domain hymns) para masubukan mo.',
 install:'I-install bilang app',offlineOk:'Gumagana kahit walang internet pagkatapos ng unang bukas.',pdfOnly:'PDF lang',openPdf:'Buksan ang PDF',pdfLoading:'Binubuksan ang PDF…',pdfMissing:'Wala pa sa device na ito ang PDF. Mag-internet para ma-download ito mula sa team.',
 tooBig:'Lampas 6 MB ang PDF na ito, kaya sa device na ito lang ito naka-save.',made:'Made by Dunong',speed:'Bilis',
 sec:{verse:'Verse',chorus:'Chorus',pre:'Pre-chorus',bridge:'Bridge',intro:'Intro',outro:'Outro',tag:'Tag',inst:'Instrumental'}}};
let LANG='en';try{LANG=localStorage.getItem('songs-lang')||'en';if(LANG!=='tl')LANG='en'}catch(e){}
const T=(k,...a)=>{const v=(TX[LANG][k]!==undefined?TX[LANG][k]:TX.en[k]);return typeof v==='function'?v(...a):v};

/* ---------------- settings ---------------- */
const PKEY='songs-prefs';
let P={size:20,cols:'auto',chords:true,nums:false,theme:'sys',font:'sans',chordColor:'#b5501b',welcome:true,speed:30,fit:false,sort:'title'};
try{Object.assign(P,JSON.parse(localStorage.getItem(PKEY)||'{}'))}catch(e){}
const saveP=()=>{try{localStorage.setItem(PKEY,JSON.stringify(P))}catch(e){}};
function applyTheme(){const r=document.documentElement;r.dataset.theme=P.theme==='sys'?'':P.theme;r.style.setProperty('--chord',P.chordColor);r.dataset.font=P.font}

/* ---------------- storage (IndexedDB) ---------------- */
const idb=(()=>{let dbp;const open=()=>dbp||(dbp=new Promise((ok,no)=>{const r=indexedDB.open('dunong-songs',1);r.onupgradeneeded=()=>{const d=r.result;d.createObjectStore('data');d.createObjectStore('blobs')};r.onsuccess=()=>ok(r.result);r.onerror=()=>no(r.error)}));
  const tx=(st,mode,f)=>open().then(d=>new Promise((ok,no)=>{const t=d.transaction(st,mode);const s=t.objectStore(st);const q=f(s);t.oncomplete=()=>ok(q&&q.result);t.onerror=()=>no(t.error)}));
  return{get:(st,k)=>tx(st,'readonly',s=>s.get(k)),put:(st,k,v)=>tx(st,'readwrite',s=>s.put(v,k)),del:(st,k)=>tx(st,'readwrite',s=>s.delete(k))}})();

let WSL=[];try{WSL=JSON.parse(localStorage.getItem('songs-wslist')||'[]')}catch(e){}
if(!WSL.find(w=>w.id==='local'))WSL.unshift({id:'local',name:''});
let CUR=localStorage.getItem('songs-wscur')||'local';if(!WSL.find(w=>w.id===CUR))CUR='local';
const saveWSL=()=>{try{localStorage.setItem('songs-wslist',JSON.stringify(WSL));localStorage.setItem('songs-wscur',CUR)}catch(e){}};
let D=null;/* current library: {songs, sets, files, cursor, dirty, synced} */
const wsMeta=()=>WSL.find(w=>w.id===CUR);
const wsName=w=>w.id==='local'?T('local'):(w.name||'Team');
async function loadWS(){
  if(D&&D._ws)await idb.put('data',D._ws,D).catch(()=>{});
  const id=CUR;
  const nd=await idb.get('data',id).catch(()=>null)||{songs:{},sets:{},files:{},cursor:0,dirty:{},synced:0};
  nd._ws=id;D=nd;
  for(const k of ['songs','sets','files','dirty'])D[k]=D[k]||{};
  if(CUR==='local'&&!localStorage.getItem('songs-seeded')){seed();localStorage.setItem('songs-seeded','1');persist()}
}
const persist=debounce(()=>{if(D)idb.put('data',D._ws,D).catch(e=>console.warn(e))},300);
function persistNow(){return D?idb.put('data',D._ws,D):Promise.resolve()}
function touch(kind,id){const coll=kind==='song'?D.songs:kind==='set'?D.sets:D.files;if(coll[id])coll[id].updated=now();D.dirty[kind+':'+id]=1;persist();scheduleSync()}
function removeItem(kind,id){const coll=kind==='song'?D.songs:kind==='set'?D.sets:D.files;if(coll[id]){coll[id]={id,deleted:true,updated:now()};}D.dirty[kind+':'+id]=1;persist();scheduleSync()}
const live=o=>Object.values(o).filter(x=>x&&!x.deleted);

/* ---------------- sample songs (public domain hymns) ---------------- */
function seed(){
  const S=[
  {title:'Amazing Grace',artist:'John Newton (1779)',key:'G',tempo:'72',time:'3/4',tags:'hymn, public domain',body:`Verse 1:
A[G]mazing grace, how [G7]sweet the [C]sound
That [G]saved a wretch like [D]me
I [G]once was lost, but [G7]now am [C]found
Was [G]blind, but [D]now I [G]see

Verse 2:
'Twas [G]grace that taught my [G7]heart to [C]fear
And [G]grace my fears re[D]lieved
How [G]precious did that [G7]grace ap[C]pear
The [G]hour I [D]first be[G]lieved

Verse 3:
Through [G]many dangers, [G7]toils and [C]snares
I [G]have already [D]come
'Tis [G]grace hath brought me [G7]safe thus [C]far
And [G]grace will [D]lead me [G]home

Verse 4:
When [G]we've been there ten [G7]thousand [C]years
Bright [G]shining as the [D]sun
We've [G]no less days to [G7]sing God's [C]praise
Than [G]when we'd [D]first be[G]gun
`},
  {title:'Holy, Holy, Holy',artist:'Reginald Heber (1826)',key:'D',tempo:'92',time:'4/4',tags:'hymn, public domain',body:`Verse 1:
[D]Holy, holy, [Bm]holy! [G]Lord God Al[D]mighty!
[D]Early in the [Bm]morning our [E7]song shall rise to [A]Thee
[D]Holy, holy, [Bm]holy! [G]Merciful and [D]mighty!
[G]God in three [D]Persons, [Em]bless[A]ed [A7]Trini[D]ty!

Verse 2:
[D]Holy, holy, [Bm]holy! [G]All the saints a[D]dore Thee
[D]Casting down their [Bm]golden crowns a[E7]round the glassy [A]sea
[D]Cherubim and [Bm]seraphim [G]falling down be[D]fore Thee
[G]Which wert, and [D]art, and [Em]ever[A]more [A7]shalt [D]be

Verse 3:
[D]Holy, holy, [Bm]holy! [G]Lord God Al[D]mighty!
[D]All Thy works shall [Bm]praise Thy name in [E7]earth and sky and [A]sea
[D]Holy, holy, [Bm]holy! [G]Merciful and [D]mighty!
[G]God in three [D]Persons, [Em]bless[A]ed [A7]Trini[D]ty!
`},
  {title:'Blessed Assurance',artist:'Fanny Crosby (1873)',key:'D',tempo:'100',time:'9/8',tags:'hymn, public domain',body:`Verse 1:
[D]Blessed as[G]surance, [D]Jesus is mine
O what a [E7]foretaste of [A]glory di[A7]vine
[D]Heir of sal[G]vation, [D]purchase of God
[G]Born of His [D]Spirit, [A7]washed in His [D]blood

Chorus:
[D]This is my story, [G]this is my [D]song
Praising my [E7]Savior [A]all the day [A7]long
[D]This is my story, [G]this is my [D]song
[G]Praising my [D]Savior [A7]all the day [D]long

Verse 2:
[D]Perfect sub[G]mission, [D]perfect delight
Visions of [E7]rapture now [A]burst on my [A7]sight
[D]Angels de[G]scending [D]bring from above
[G]Echoes of [D]mercy, [A7]whispers of [D]love

Verse 3:
[D]Perfect sub[G]mission, [D]all is at rest
I in my [E7]Savior am [A]happy and [A7]blest
[D]Watching and [G]waiting, [D]looking above
[G]Filled with His [D]goodness, [A7]lost in His [D]love
`}];
  S.forEach((s,i)=>{const id=uid();D.songs[id]={id,capo:0,ccli:'',notes:'',file:'',created:now()-i,updated:now()-i,...s};D.dirty['song:'+id]=1});
  const sid=uid();D.sets[sid]={id:sid,name:LANG==='tl'?'Sample setlist':'Sample setlist',date:nextSunday(),items:Object.keys(D.songs).map(k=>({song:k,key:'',note:''})),updated:now()};D.dirty['set:'+sid]=1;
}

/* ---------------- sync with the team server ---------------- */
let syncing=false,syncState='',syncTimer=null,lastErr='';
function scheduleSync(ms=3000){const w=wsMeta();if(!w||!w.team)return;clearTimeout(syncTimer);syncTimer=setTimeout(sync,ms)}
async function api(path,opt={}){
  const w=opt.ws||wsMeta();const h={'Content-Type':'application/json'};if(w&&w.team&&!opt.noAuth)h.Authorization='Bearer '+w.team.key;
  const r=await fetch(API+path,{method:opt.method||'GET',headers:opt.raw?{Authorization:h.Authorization}:h,body:opt.raw||(opt.body?JSON.stringify(opt.body):undefined)});
  if(r.status===401){const e=new Error('badkey');e.code=401;throw e}
  if(!r.ok){let m='HTTP '+r.status;try{m=(await r.json()).error||m}catch(e){}throw new Error(m)}
  return opt.bin?r.arrayBuffer():r.json();
}
async function sync(){
  const w=wsMeta();if(!w||!w.team||syncing||!D||D._ws!==CUR)return;
  if(!navigator.onLine){setSync('offline');return}
  syncing=true;setSync('syncing');const D0=D;
  try{
    let more=true,guard=0;const tried=new Set();
    while(more&&guard++<100){
      const keys=Object.keys(D.dirty).filter(k=>!tried.has(k)).slice(0,40);keys.forEach(k=>tried.add(k));const sent={};
      const changes=keys.map(k=>{const [kind,id]=k.split(':');const coll=kind==='song'?D.songs:kind==='set'?D.sets:D.files;const it=coll[id];if(!it)return null;sent[k]=it.updated;
        if(it.deleted)return{kind,id,deleted:true,updated:it.updated};const data={...it};delete data.up;return{kind,id,data,updated:it.updated}}).filter(Boolean);
      const r=await api('/api/t/'+w.team.id+'/sync',{method:'POST',body:{since:D.cursor||0,changes}});
      for(const k of keys){const [kind,id]=k.split(':');const coll=kind==='song'?D.songs:kind==='set'?D.sets:D.files;if(!coll[id]||coll[id].updated===sent[k])delete D.dirty[k]}
      if(D!==D0)return;
      let changed=false;
      for(const it of r.items){
        const coll=it.kind==='song'?D.songs:it.kind==='set'?D.sets:it.kind==='file'?D.files:null;if(!coll)continue;
        const loc=coll[it.id];
        if(loc&&loc.updated>it.updated)continue;
        if(loc&&loc.updated===it.updated&&!!loc.deleted===!!it.deleted)continue;
        if(it.deleted)coll[it.id]={id:it.id,deleted:true,updated:it.updated};
        else{const keep=loc&&loc.up;coll[it.id]={...it.data,updated:it.updated};if(it.kind==='file'){coll[it.id].up=true}if(keep)coll[it.id].up=true}
        delete D.dirty[it.kind+':'+it.id];changed=true;
      }
      D.cursor=r.cursor;if(r.name&&r.name!==w.name){w.name=r.name;saveWSL();renderHeader()}
      more=r.more||Object.keys(D.dirty).some(k=>!tried.has(k));
      if(changed)rerenderSoft();
    }
    if(D!==D0)return;
    await uploadFiles();
    D.synced=now();persist();setSync('ok');lastErr='';
  }catch(e){
    if(e.code===401){setSync('bad');}
    else{lastErr=e.message;setSync(navigator.onLine?'err':'offline')}
  }finally{syncing=false}
}
async function uploadFiles(){
  const w=wsMeta();
  for(const f of live(D.files)){
    if(f.up||f.local)continue;
    const blob=await idb.get('blobs',f.id);if(!blob)continue;
    if(blob.size>6e6){f.local=true;continue}
    const buf=await blob.arrayBuffer();const part=1.5e6;const n=Math.ceil(buf.byteLength/part)||1;
    for(let i=0;i<n;i++)await api('/api/t/'+w.team.id+'/f/'+f.id+'/'+i,{method:'PUT',raw:buf.slice(i*part,(i+1)*part)});
    f.parts=n;f.up=true;touch('file',f.id);
  }
}
async function getBlob(fid){
  let b=await idb.get('blobs',fid);if(b)return b;
  const w=wsMeta(),f=D.files[fid];if(!w.team||!f||!f.parts)return null;
  const parts=[];for(let i=0;i<f.parts;i++)parts.push(await api('/api/t/'+w.team.id+'/f/'+fid+'/'+i,{bin:true}));
  b=new Blob(parts,{type:f.type||'application/pdf'});await idb.put('blobs',fid,b);return b;
}
function setSync(s){syncState=s;const el=$('#sync');if(!el)return;const w=wsMeta();
  if(!w.team){el.hidden=true;return}el.hidden=false;
  const map={ok:['ok',T('synced',timeAgo(D.synced))],syncing:['busy',T('syncing')],offline:['off',T('offline')],err:['err',T('syncErr')],bad:['err',T('badLink')]};
  const [c,t]=map[s]||['busy',''];el.className='sync '+c;el.title=t;el.setAttribute('aria-label',t);$('.sync-t',el).textContent=s==='ok'?'':t.split('.')[0];}
function timeAgo(t){if(!t)return'';const s=(now()-t)/1000;if(s<60)return LANG==='tl'?'ngayon lang':'just now';const m=Math.round(s/60);if(m<60)return m+(LANG==='tl'?' min ang nakaraan':' min ago');return new Date(t).toLocaleString()}

/* ---------------- ui helpers ---------------- */
function toast(msg,ms=2600){const t=$('#toast');t.textContent=msg;t.hidden=false;clearTimeout(t._t);t._t=setTimeout(()=>t.hidden=true,ms)}
function modal(html,{wide=false,onOpen}={}){
  const d=$('#dlg');d.className=wide?'wide':'';$('#dlg-in').innerHTML=html;
  if(!d.open)d.showModal();onOpen&&onOpen(d);return d;
}
function closeModal(){const d=$('#dlg');if(d.open)d.close()}
function ask(msg){return new Promise(ok=>{modal(`<p class="q">${esc(msg)}</p><div class="row end"><button type="button" class="btn ghost" data-a="no">${T('cancel')}</button><button type="button" class="btn" data-a="yes">OK</button></div>`);
  const d=$('#dlg');const f=e=>{const a=e.target.closest('[data-a]');if(!a)return;d.removeEventListener('click',f);closeModal();ok(a.dataset.a==='yes')};d.addEventListener('click',f);d.addEventListener('close',()=>{d.removeEventListener('click',f);ok(false)},{once:true})})}
async function copyText(s){try{await navigator.clipboard.writeText(s);toast(T('copied'))}catch(e){const ta=document.createElement('textarea');ta.value=s;document.body.appendChild(ta);ta.select();document.execCommand('copy');ta.remove();toast(T('copied'))}}
async function shareLink(url,title){if(navigator.share){try{await navigator.share({title,url});return}catch(e){if(e.name==='AbortError')return}}copyText(url)}
function download(name,data,type){const b=data instanceof Blob?data:new Blob([data],{type:type||'application/octet-stream'});const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1500)}
const fileSafe=s=>(s||'song').replace(/[^\p{L}\p{N} ._-]+/gu,'').trim().slice(0,60)||'song';
function loadScript(src){return new Promise((ok,no)=>{if($(`script[src="${src}"]`))return ok();const s=document.createElement('script');s.src=src;s.onload=ok;s.onerror=no;document.head.appendChild(s)})}
const keyOpts=(sel,blank)=>(blank?`<option value="">${esc(blank)}</option>`:'')+[...C.KEYS,...C.MKEYS].map(k=>`<option${k===sel?' selected':''}>${k}</option>`).join('');
const songSort=(a,b)=>(a.title||'').localeCompare(b.title||'',undefined,{sensitivity:'base'});

/* ---------------- routing ---------------- */
let route=[];
function go(h){if(location.hash!==h)location.hash=h;else render()}
window.addEventListener('hashchange',()=>{stopScroll();closeModal();render()});
function parseHash(){
  const h=location.hash.slice(1);
  if(h.startsWith('join=')){joinFromHash(h.slice(5));return null}
  return h.replace(/^\//,'').replace(/\?.*$/,'').split('/').map(decodeURIComponent);
}
async function joinFromHash(code){
  history.replaceState(null,'',location.pathname+'#/songs');
  const [id,key]=code.split('.');if(!id||!key){render();return}
  let w=WSL.find(x=>x.team&&x.team.id===id);
  if(w){w.team.key=key}else{w={id:'t-'+id,name:'',team:{id,key}};WSL.push(w)}
  CUR=w.id;saveWSL();await loadWS();renderHeader();render();sync();
}
function render(){
  const r=parseHash();if(!r)return;route=r;
  const v=$('#v');const [a,b,c]=r;
  document.body.dataset.view=a||'songs';
  $$('.tabs a').forEach(t=>t.setAttribute('aria-current',t.dataset.tab===(['song','edit'].includes(a)?'songs':a==='set'||a==='play'?'sets':a||'songs')?'page':'false'));
  if(a==='song'&&D.songs[b]&&!D.songs[b].deleted)return viewSong(v,b);
  if(a==='edit')return viewEdit(v,b);
  if(a==='sets')return viewSets(v);
  if(a==='set'&&D.sets[b]&&!D.sets[b].deleted)return viewSet(v,b);
  if(a==='play'&&D.sets[b])return viewPlay(v,b,+c||0);
  if(a==='import')return viewImport(v);
  if(a==='team')return viewTeam(v);
  return viewSongs(v);
}
function rerenderSoft(){const a=route[0];if(['songs','sets','set','song','team',''].includes(a||'')&&!$('#v .editing'))render()}

/* ---------------- header ---------------- */
function renderHeader(){
  const sel=$('#ws');sel.innerHTML=WSL.map(w=>`<option value="${esc(w.id)}"${w.id===CUR?' selected':''}>${esc(wsName(w))}</option>`).join('');
  $$('[data-t]').forEach(e=>e.textContent=T(e.dataset.t));
  $$('[data-tp]').forEach(e=>e.placeholder=T(e.dataset.tp));
  $$('.lang button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.lang===LANG));
  document.documentElement.lang=LANG==='tl'?'fil':'en';
  setSync(syncState||'ok');
}

/* ---------------- songs list ---------------- */
let F={q:'',key:'',artist:'',tag:''};
function viewSongs(v){
  const songs=live(D.songs);
  const artists=[...new Set(songs.map(s=>s.artist).filter(Boolean))].sort();
  const tags=[...new Set(songs.flatMap(s=>(s.tags||'').split(',').map(t=>t.trim()).filter(Boolean)))].sort();
  const keys=[...new Set(songs.map(s=>s.key).filter(Boolean))].sort();
  v.innerHTML=`
  ${P.welcome?`<section class="welcome"><h2>${T('welcomeT')}</h2><p>${T('welcomeP')}</p>${CUR==='local'?`<p class="soft">${T('samples')}</p>`:''}<div class="row"><button class="btn sm" data-act="welcome">${T('welcomeGot')}</button><a class="btn sm ghost" href="/guides/lyrics-and-chords-app/">${T('guide')}</a></div></section>`:''}
  <div class="bar">
    <input id="q" type="search" placeholder="${esc(T('search'))}" value="${esc(F.q)}" aria-label="${esc(T('search'))}">
    <a class="btn" href="#/edit/new">+ ${T('newSong')}</a>
  </div>
  <div class="filters">
    <select id="fk" aria-label="${T('key')}"><option value="">${T('allKeys')}</option>${keys.map(k=>`<option${k===F.key?' selected':''}>${esc(k)}</option>`).join('')}</select>
    <select id="fa" aria-label="${T('artist')}"><option value="">${T('allArtists')}</option>${artists.map(k=>`<option${k===F.artist?' selected':''}>${esc(k)}</option>`).join('')}</select>
    ${tags.length?`<select id="ft" aria-label="${T('tags')}"><option value="">${T('allTags')}</option>${tags.map(k=>`<option${k===F.tag?' selected':''}>${esc(k)}</option>`).join('')}</select>`:''}
    <select id="fs" aria-label="Sort">${[['title','sortTitle'],['artist','sortArtist'],['key','sortKey'],['new','sortNew']].map(([k,l])=>`<option value="${k}"${P.sort===k?' selected':''}>${T(l)}</option>`).join('')}</select>
    <span class="soft" id="cnt"></span>
  </div>
  <ul class="list" id="sl"></ul>`;
  const draw=()=>{
    const q=F.q.toLowerCase().trim();
    let L=songs.filter(s=>(!F.key||s.key===F.key)&&(!F.artist||s.artist===F.artist)&&(!F.tag||(s.tags||'').split(',').map(t=>t.trim()).includes(F.tag)));
    if(q){const qs=q.split(/\s+/);L=L.filter(s=>{const hay=(s.title+' '+s.artist+' '+s.tags+' '+(s.body||'').replace(/\[[^\]]*\]/g,'')).toLowerCase();return qs.every(w=>hay.includes(w))});
      L.sort((a,b)=>(b.title.toLowerCase().includes(q)?1:0)-(a.title.toLowerCase().includes(q)?1:0)||songSort(a,b))}
    else if(P.sort==='artist')L.sort((a,b)=>(a.artist||'~').localeCompare(b.artist||'~')||songSort(a,b));
    else if(P.sort==='key')L.sort((a,b)=>(a.key||'~').localeCompare(b.key||'~')||songSort(a,b));
    else if(P.sort==='new')L.sort((a,b)=>b.updated-a.updated);
    else L.sort(songSort);
    $('#cnt').textContent=T('count',L.length);
    $('#sl').innerHTML=L.length?L.map(s=>`<li><a href="#/song/${s.id}"><span class="t">${esc(s.title||T('untitled'))}</span><span class="a">${esc(s.artist||'')}</span>${s.file?`<span class="pdfb" title="PDF">PDF</span>`:''}<span class="k">${esc(s.key||'')}</span></a></li>`).join('')
      :`<li class="empty">${songs.length?T('noMatch'):T('noSongs')}</li>`;
  };
  draw();
  $('#q').addEventListener('input',e=>{F.q=e.target.value;draw()});
  $('#fk').onchange=e=>{F.key=e.target.value;draw()};$('#fa').onchange=e=>{F.artist=e.target.value;draw()};
  if($('#ft'))$('#ft').onchange=e=>{F.tag=e.target.value;draw()};
  $('#fs').onchange=e=>{P.sort=e.target.value;saveP();draw()};
}

/* ---------------- song view ---------------- */
let VP={};try{VP=JSON.parse(localStorage.getItem('songs-vp')||'{}')}catch(e){}
const saveVP=()=>{try{localStorage.setItem('songs-vp',JSON.stringify(VP))}catch(e){}};
function viewOpts(s,st,capo){const k=s.key||'';const target=k?C.transposeKey(k,st):'';return{st,capo,flats:target?C.useFlats(C.transposeKey(target,-capo)):undefined,chords:P.chords,nums:P.nums,key:target}}
function sheetHTML(s,st,capo,opts={}){
  const o=viewOpts(s,st,capo);const k=o.key;
  const meta=[k?`<span><b>${T('key')}</b> ${esc(k)}${capo?` · ${T('capo')} ${capo} (${T('shapes')} ${esc(C.transposeKey(k,-capo))})`:''}</span>`:'',s.tempo?`<span>${esc(s.tempo)} BPM</span>`:'',s.time?`<span>${esc(s.time)}</span>`:''].filter(Boolean).join('');
  return `<header class="sh-h"><h1>${esc(s.title||T('untitled'))}</h1>${s.artist?`<p class="by">${esc(s.artist)}</p>`:''}${!opts.noMeta&&meta?`<p class="meta">${meta}</p>`:''}</header>
  <div class="sheet" style="--fs:${P.size}px">${C.render(s.body||'',o)}${s.notes&&!opts.noMeta?`<p class="notes">${esc(s.notes).replace(/\n/g,'<br>')}</p>`:''}</div>`;
}
function colsClass(){return P.cols==='auto'?'cauto':'c'+P.cols}
function toolsHTML(s,st,capo){
  const k=s.key?C.transposeKey(s.key,st):(st?(st>0?'+':'')+st:'0');
  return `<div class="tools" role="toolbar">
    <div class="grp" aria-label="${T('transpose')}"><button class="ib" data-act="tr" data-d="-1" aria-label="${T('transpose')} −1">♭</button><span class="kv" title="${T('key')}">${esc(k)}</span><button class="ib" data-act="tr" data-d="1" aria-label="${T('transpose')} +1">♯</button></div>
    <label class="grp sm">${T('capo')} <select data-act="capo">${[0,1,2,3,4,5,6,7].map(n=>`<option${n===capo?' selected':''}>${n}</option>`).join('')}</select></label>
    <div class="grp" aria-label="${T('size')}"><button class="ib" data-act="sz" data-d="-2" aria-label="A−">A−</button><button class="ib" data-act="sz" data-d="2" aria-label="A+">A+</button></div>
    <label class="grp sm">${T('cols')} <select data-act="cols">${['auto','1','2','3'].map(n=>`<option value="${n}"${P.cols===n?' selected':''}>${n==='auto'?T('auto'):n}</option>`).join('')}</select></label>
    <button class="tg" data-act="chords" aria-pressed="${P.chords}">${T('chords')}</button>
    <button class="tg" data-act="nums" aria-pressed="${P.nums}">1 4 5</button>
    <button class="tg" data-act="scroll" aria-pressed="false">▶ ${T('scroll')}</button>
    <button class="ib" data-act="full" aria-label="${T('full')}" title="${T('full')}">⛶</button>
  </div>`;
}
function viewSong(v,id){
  const s=D.songs[id];const vp=VP[id]||{};let st=vp.st||0,capo=vp.capo!=null?vp.capo:(+s.capo||0);
  let tab=!s.body&&s.file?'pdf':'chart';
  const draw=()=>{
    v.innerHTML=`<div class="songtop"><a class="btn ghost sm" href="#/songs">‹ ${T('back')}</a><div class="sp"></div>
      ${s.file?`<div class="seg"><button class="tg" data-act="tab" data-t2="chart" aria-pressed="${tab==='chart'}">${T('chart')}</button><button class="tg" data-act="tab" data-t2="pdf" aria-pressed="${tab==='pdf'}">${T('pdf')}</button></div>`:''}
      <a class="btn sm" href="#/edit/${id}">${T('edit')}</a>
      <details class="menu"><summary class="btn ghost sm" aria-label="More">⋯</summary><div class="mnu">
        <button data-act="addset">${T('addToSet')}</button>
        ${st?`<button data-act="savekey">${T('saveKey')}</button>`:''}
        <button data-act="copyly">${T('copyLyrics')}</button><button data-act="copych">${T('copyChart')}</button>
        <button data-act="cho">${T('exportCho')}</button><button data-act="print">${T('print')}</button>
        <button data-act="dup">${T('dup')}</button><button data-act="del" class="danger">${T('del')}</button></div></details></div>
      ${tab==='chart'?toolsHTML(s,st,capo)+`<article class="song ${colsClass()}" id="song">${sheetHTML(s,st,capo)}</article>`:`<div id="pdfv" class="pdfv"><p class="soft">${T('pdfLoading')}</p></div>`}`;
    if(tab==='pdf')showPdf($('#pdfv'),s.file);
  };
  draw();
  v.onclick=async e=>{
    const b=e.target.closest('[data-act]');if(!b)return;const a=b.dataset.act;
    if(a==='tr'){st=((st+ +b.dataset.d)%12+12)%12;if(st>6)st-=12;VP[id]={...VP[id],st};saveVP();draw()}
    else if(a==='sz'){P.size=Math.max(12,Math.min(44,P.size+ +b.dataset.d));saveP();draw()}
    else if(a==='chords'){P.chords=!P.chords;saveP();draw()}
    else if(a==='nums'){P.nums=!P.nums;saveP();draw()}
    else if(a==='tab'){tab=b.dataset.t2;draw()}
    else if(a==='scroll'){toggleScroll(b)}
    else if(a==='full'){fullScreen($('#song')||v)}
    else if(a==='addset'){closeMenus();pickSet(id)}
    else if(a==='savekey'){closeMenus();s.key=C.transposeKey(s.key,st);s.body=transposeBody(s.body,st,C.useFlats(s.key));st=0;VP[id]={...VP[id],st:0};saveVP();touch('song',id);toast(T('saved'));draw()}
    else if(a==='copyly'){closeMenus();copyText(s.title+'\n\n'+C.lyricsText(s.body))}
    else if(a==='copych'){closeMenus();copyText(s.title+(s.key?' ('+C.transposeKey(s.key,st)+')':'')+'\n\n'+C.chordSheetText(s.body,viewOpts(s,st,capo)))}
    else if(a==='cho'){closeMenus();download(fileSafe(s.title)+'.cho',toChoFile(s),'text/plain')}
    else if(a==='print'){closeMenus();window.print()}
    else if(a==='dup'){closeMenus();const n=uid();D.songs[n]={...s,id:n,title:s.title+' (2)',created:now()};touch('song',n);go('#/edit/'+n)}
    else if(a==='del'){closeMenus();if(await ask(T('delQ',s.title))){removeItem('song',id);go('#/songs')}}
  };
  v.onchange=e=>{const a=e.target.dataset.act;if(a==='capo'){capo=+e.target.value;VP[id]={...VP[id],capo};saveVP();draw()}if(a==='cols'){P.cols=e.target.value;saveP();draw()}};
}
function closeMenus(){$$('details.menu[open]').forEach(d=>d.open=false)}
document.addEventListener('click',e=>{if(!e.target.closest('details.menu'))closeMenus()});
function transposeBody(body,st,flats){return String(body||'').replace(/\[([^\]]+)\]/g,(m,c)=>C.isChord(c)?'['+C.transposeChord(c,st,flats)+']':m)}
function toChoFile(s){return [`{title: ${s.title||''}}`,s.artist&&`{artist: ${s.artist}}`,s.key&&`{key: ${s.key}}`,+s.capo&&`{capo: ${s.capo}}`,s.tempo&&`{tempo: ${s.tempo}}`,s.time&&`{time: ${s.time}}`,s.ccli&&`{ccli: ${s.ccli}}`,'',s.body||''].filter(x=>x!==0&&x!==''&&x!=null||x==='').join('\n')}

/* auto-scroll */
let scr=null;
function toggleScroll(btn){if(scr){stopScroll();return}
  let last=performance.now(),acc=0;const el=document.scrollingElement;
  btn.setAttribute('aria-pressed','true');
  const bar=document.createElement('div');bar.className='spdbar';bar.innerHTML=`<span>${T('speed')}</span><button class="ib" data-s="-5">−</button><b>${P.speed}</b><button class="ib" data-s="5">+</button><button class="ib" data-s="x">■</button>`;
  document.body.appendChild(bar);
  bar.onclick=e=>{const s=e.target.dataset.s;if(!s)return;if(s==='x'){stopScroll();return}P.speed=Math.max(5,Math.min(150,P.speed+ +s));saveP();$('b',bar).textContent=P.speed};
  const step=t=>{const dt=(t-last)/1000;last=t;acc+=P.speed*dt*.6;const n=Math.floor(acc);if(n){el.scrollTop+=n;acc-=n}
    if(el.scrollTop+innerHeight>=el.scrollHeight-2){stopScroll();return}scr.r=requestAnimationFrame(step)};
  scr={r:requestAnimationFrame(step),btn,bar};
}
function stopScroll(){if(!scr)return;cancelAnimationFrame(scr.r);scr.btn&&scr.btn.setAttribute('aria-pressed','false');scr.bar&&scr.bar.remove();scr=null}
function fullScreen(el){if(document.fullscreenElement){document.exitFullscreen();return}(el.requestFullscreen||el.webkitRequestFullscreen||(()=>{})).call(el)}

/* ---------------- PDF ---------------- */
async function pdfjs(){if(!window.pdfjsLib){await loadScript('/sermon-slides/lib/pdf.min.js');pdfjsLib.GlobalWorkerOptions.workerSrc='/sermon-slides/lib/pdf.worker.min.js'}return pdfjsLib}
async function showPdf(box,fid){
  try{const blob=await getBlob(fid);if(!blob){box.innerHTML=`<p class="soft">${T('pdfMissing')}</p>`;return}
    const lib=await pdfjs();const doc=await lib.getDocument({data:await blob.arrayBuffer()}).promise;
    box.innerHTML=`<div class="row"><a class="btn sm ghost" id="pdfo" target="_blank">${T('openPdf')}</a></div>`;
    $('#pdfo').href=URL.createObjectURL(blob);
    const w=Math.min(box.clientWidth||800,1100);
    for(let i=1;i<=doc.numPages;i++){const pg=await doc.getPage(i);const vp0=pg.getViewport({scale:1});const sc=w/vp0.width*(devicePixelRatio||1);const vp=pg.getViewport({scale:sc});
      const cv=document.createElement('canvas');cv.width=vp.width;cv.height=vp.height;cv.style.width='100%';box.appendChild(cv);await pg.render({canvasContext:cv.getContext('2d'),viewport:vp}).promise}
  }catch(e){box.innerHTML=`<p class="soft">${esc(e.message)}</p>`}
}
async function readPdf(file,perPage){
  const lib=await pdfjs();const doc=await lib.getDocument({data:await file.arrayBuffer()}).promise;const pages=[];
  for(let i=1;i<=doc.numPages;i++){const pg=await doc.getPage(i);const tc=await pg.getTextContent();pages.push(tc.items)}
  if(perPage)return pages.map((p,i)=>({...(C.pdfToSong([p])||{}),page:i+1}));
  return [C.pdfToSong(pages)||{}];
}

/* ---------------- editor ---------------- */
let IMPQ=[];/* import queue: drafts waiting to be checked */
function viewEdit(v,id){
  const isNew=id==='new'||id==='draft';
  const draft=id==='draft'?IMPQ[0]:null;
  const s=isNew?{id:uid(),title:'',artist:'',key:'',capo:0,tempo:'',time:'',tags:'',ccli:'',notes:'',body:'',file:'',...(draft||{})}:{...D.songs[id]};
  if(!isNew&&!D.songs[id]){go('#/songs');return}
  let pendingFile=draft&&draft._file||null,removePdf=false;
  v.innerHTML=`<form class="editing" id="ef" autocomplete="off">
    ${draft?`<p class="impnote">${esc(T('impOf',draft._i,draft._n,draft._name))}</p>`:''}
    <div class="songtop"><a class="btn ghost sm" href="${isNew?'#/songs':'#/song/'+id}" data-act="cancel">‹ ${T('cancel')}</a><div class="sp"></div>
      ${draft&&IMPQ.length>1?`<button class="btn sm" type="submit" data-next="1">${T('saveNext')}</button>`:''}<button class="btn sm" type="submit">${T('save')}</button></div>
    <div class="eg">
      <label class="f2">${T('title')}<input name="title" value="${esc(s.title)}" required></label>
      <label class="f2">${T('artist')}<input name="artist" value="${esc(s.artist)}" list="artists"></label>
      <label>${T('key')}<select name="key">${keyOpts(s.key,T('noKey'))}${s.key&&![...C.KEYS,...C.MKEYS].includes(s.key)?`<option selected>${esc(s.key)}</option>`:''}</select></label>
      <label>${T('capo')}<input name="capo" type="number" min="0" max="11" value="${+s.capo||0}"></label>
      <label>${T('tempo')}<input name="tempo" inputmode="numeric" value="${esc(s.tempo||'')}"></label>
      <label>${T('time')}<input name="time" value="${esc(s.time||'')}" placeholder="4/4"></label>
      <label class="f2">${T('tags')}<input name="tags" value="${esc(s.tags||'')}" placeholder="${esc(T('tagsP'))}"></label>
      <label>${T('ccli')}<input name="ccli" value="${esc(s.ccli||'')}"></label>
    </div>
    <datalist id="artists">${[...new Set(live(D.songs).map(x=>x.artist).filter(Boolean))].map(a=>`<option value="${esc(a)}">`).join('')}</datalist>
    <div class="ed">
      <div class="edl">
        <div class="lblrow"><b>${T('body')}</b></div>
        <div class="etools">
          <select id="secins" aria-label="${T('section')}"><option value="">+ ${T('section')}</option>${Object.values(T('sec')).map(x=>`<option>${x}</option>`).join('')}</select>
          <select id="chins" aria-label="${T('insChord')}"></select>
          <button type="button" class="btn sm ghost" data-act="fix">${T('fixChords')}</button>
          <span class="grp sm">${T('transpAll')} <button type="button" class="ib" data-act="tb" data-d="-1">−</button><button type="button" class="ib" data-act="tb" data-d="1">+</button></span>
        </div>
        <textarea name="body" id="body" spellcheck="false" rows="20">${esc(s.body||'')}</textarea>
        <p class="hint">${T('bodyH')}</p>
        <label>${T('notes')}<textarea name="notes" rows="3">${esc(s.notes||'')}</textarea></label>
        <div class="pdfrow" id="pdfrow"></div>
      </div>
      <div class="edr"><div class="lblrow"><b>${T('preview')}</b></div><article class="song c1" id="pv"></article></div>
    </div>
    ${isNew?'':`<p><button type="button" class="btn ghost sm danger" data-act="del">${T('del')}</button></p>`}
  </form>`;
  const f=$('#ef'),body=$('#body');
  const cur=()=>({...s,title:f.title.value,artist:f.artist.value,key:f.key.value,capo:+f.capo.value||0,tempo:f.tempo.value,time:f.time.value,body:body.value,notes:f.notes.value});
  const prev=()=>{const c=cur();$('#pv').innerHTML=sheetHTML(c,0,0,{noMeta:true})};
  const chordOpts=()=>{const k=f.key.value||C.guessKey(body.value)||'C';const minor=C.isMinorKey(k);const r=C.keyRoot(k);
    const deg=minor?[[0,'m'],[2,'dim'],[3,''],[5,'m'],[7,'m'],[7,''],[8,''],[10,'']]:[[0,''],[2,'m'],[4,'m'],[5,''],[7,''],[9,'m'],[11,'dim'],[0,'/E']];
    const fl=C.useFlats(k);const used=C.chordsIn(body.value);
    const list=[...new Set([...deg.map(([n,q])=>q==='/E'?C.transposeChord(r+'/'+C.transposeChord(r,4,fl),0,fl):C.transposeChord(r,n,fl)+q),...used])];
    $('#chins').innerHTML=`<option value="">+ ${T('insChord')}</option>`+list.map(c=>`<option>${esc(c)}</option>`).join('')};
  const pdfRow=()=>{const has=(s.file&&!removePdf)||pendingFile;const nm=pendingFile?pendingFile.name:(s.file&&D.files[s.file]?D.files[s.file].name:'');
    $('#pdfrow').innerHTML=`<label class="btn sm ghost">${has?T('replacePdf'):T('attach')}<input type="file" accept="application/pdf,.pdf" hidden id="pdfin"></label>${has?` <span class="soft">📄 ${esc(nm)}</span> <button type="button" class="btn sm ghost" data-act="rmpdf">${T('removePdf')}</button>`:''}`;
    $('#pdfin').onchange=e=>{const x=e.target.files[0];if(x){pendingFile=x;removePdf=false;pdfRow()}}};
  const ins=t=>{const a=body.selectionStart,b=body.selectionEnd;body.setRangeText(t,a,b,'end');body.focus();prev()};
  prev();chordOpts();pdfRow();
  body.addEventListener('input',debounce(()=>{prev();chordOpts()},250));
  f.addEventListener('input',e=>{if(e.target!==body)prev()});
  body.addEventListener('paste',e=>{const t=(e.clipboardData||window.clipboardData).getData('text');if(!t||!t.split('\n').some(C.isChordLine))return;e.preventDefault();ins(C.toChordPro(t));toast(T('fixChords')+' ✓')});
  $('#secins').onchange=e=>{if(!e.target.value)return;const a=body.selectionStart;const pre=body.value.slice(0,a);ins((pre&&!pre.endsWith('\n\n')?(pre.endsWith('\n')?'\n':'\n\n'):'')+e.target.value+':\n');e.target.value=''};
  $('#chins').onchange=e=>{if(!e.target.value)return;ins('['+e.target.value+']');e.target.value=''};
  f.addEventListener('click',async e=>{const b=e.target.closest('[data-act]');if(!b)return;const a=b.dataset.act;
    if(a==='fix'){body.value=C.toChordPro(body.value);prev();chordOpts()}
    if(a==='tb'){const d=+b.dataset.d;const nk=f.key.value?C.transposeKey(f.key.value,d):'';if(nk){if(![...f.key.options].some(o=>o.value===nk))f.key.add(new Option(nk,nk));f.key.value=nk}body.value=transposeBody(body.value,d,nk?C.useFlats(nk):d<0);prev();chordOpts()}
    if(a==='rmpdf'){pendingFile=null;removePdf=true;pdfRow()}
    if(a==='cancel'&&draft){e.preventDefault();IMPQ.shift();go(IMPQ.length?'#/edit/draft?'+now():'#/import')}
    if(a==='del'){if(await ask(T('delQ',s.title))){removeItem('song',id);go('#/songs')}}});
  f.addEventListener('submit',async e=>{e.preventDefault();const next=e.submitter&&e.submitter.dataset.next;
    const c=cur();c.tags=f.tags.value;c.ccli=f.ccli.value;if(!c.title.trim())c.title=T('untitled');
    delete c._file;delete c._i;delete c._n;delete c._name;
    if(removePdf&&s.file){removeItem('file',s.file);idb.del('blobs',s.file);c.file=''}
    if(pendingFile){const fid=uid(12);await idb.put('blobs',fid,pendingFile);D.files[fid]={id:fid,name:pendingFile.name,size:pendingFile.size,type:'application/pdf',updated:now()};
      if(pendingFile.size>6e6){D.files[fid].local=true;toast(T('tooBig'),4000)}touch('file',fid);if(s.file&&!removePdf)removeItem('file',s.file);c.file=fid}
    if(isNew)c.created=now();
    D.songs[c.id]=c;touch('song',c.id);await persistNow();toast(T('saved'));
    if(draft){IMPQ.shift();if(IMPQ.length){go('#/edit/draft?'+now());return}}
    go('#/song/'+c.id)});
}

/* ---------------- setlists ---------------- */
function viewSets(v){
  const sets=live(D.sets).sort((a,b)=>(b.date||'').localeCompare(a.date||'')||b.updated-a.updated);
  v.innerHTML=`<div class="bar"><h2 class="vh">${T('sets')}</h2><button class="btn" data-act="new">+ ${T('newSet')}</button></div>
  <ul class="list sets">${sets.length?sets.map(s=>`<li><a href="#/set/${s.id}"><span class="t">${esc(s.name||T('setName'))}</span><span class="a">${s.date?esc(fmtDate(s.date)):''}</span><span class="k">${(s.items||[]).length}</span></a></li>`).join(''):`<li class="empty">${T('noSets')}</li>`}</ul>`;
  v.onclick=e=>{if(e.target.closest('[data-act=new]')){const id=uid();D.sets[id]={id,name:'',date:nextSunday(),items:[],updated:now()};touch('set',id);go('#/set/'+id)}};
}
function fmtDate(d){try{return new Date(d+'T00:00').toLocaleDateString(LANG==='tl'?'fil-PH':'en-PH',{weekday:'short',month:'short',day:'numeric',year:'numeric'})}catch(e){return d}}
function ymd(d){return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')}
function nextSunday(){const d=new Date();d.setDate(d.getDate()+((7-d.getDay())%7));return ymd(d)}
function setKey(item){const s=D.songs[item.song];return item.key||(s&&s.key)||''}
function viewSet(v,id){
  const S=D.sets[id];
  const draw=()=>{
    const items=(S.items||[]).filter(i=>D.songs[i.song]&&!D.songs[i.song].deleted);
    v.innerHTML=`<div class="songtop"><a class="btn ghost sm" href="#/sets">‹ ${T('sets')}</a><div class="sp"></div>
      <button class="btn sm" data-act="play"${items.length?'':' disabled'}>▶ ${T('play')}</button>
      <details class="menu"><summary class="btn ghost sm" aria-label="More">⋯</summary><div class="mnu">
        <button data-act="text">${T('copyText')}</button><button data-act="dup">${T('dup')}</button><button data-act="del" class="danger">${T('del')}</button></div></details></div>
    <div class="eg set-h"><label class="f2">${T('setName')}<input id="sn" value="${esc(S.name||'')}" placeholder="${LANG==='tl'?'hal. Sunday Service, Cell Group Biyernes':'e.g. Sunday Service, Friday Cell Group'}"></label><label>${T('date')}<input id="sd" type="date" value="${esc(S.date||'')}"></label></div>
    <div class="row sharerow"><button class="btn" data-act="share">🔗 ${T('share')}</button><button class="btn ghost" data-act="text">${T('copyText')}</button></div>
    <ol class="setl" id="setl">${items.map((it,i)=>{const s=D.songs[it.song];return `<li data-i="${i}" draggable="true"><span class="h" aria-hidden="true">⋮⋮</span><span class="n">${i+1}</span>
      <a class="t" href="#/play/${id}/${i}">${esc(s.title)}<small>${esc(s.artist||'')}</small></a>
      <select data-act="ik" data-i="${i}" aria-label="${T('key')}">${keyOpts(setKey(it),'—')}</select>
      <button class="ib" data-act="up" data-i="${i}" aria-label="${T('moveUp')}"${i?'':' disabled'}>↑</button><button class="ib" data-act="dn" data-i="${i}" aria-label="${T('moveDown')}"${i<items.length-1?'':' disabled'}>↓</button><button class="ib" data-act="rm" data-i="${i}" aria-label="${T('remove')}">✕</button></li>`}).join('')}</ol>
    <button class="btn ghost" data-act="add">+ ${T('addSongs')}</button>`;
    S.items=items;
    $('#sn').oninput=debounce(e=>{S.name=e.target.value;touch('set',id)},500);
    $('#sd').onchange=e=>{S.date=e.target.value;touch('set',id)};
    /* drag to reorder (desktop); arrows work everywhere */
    let from=null;
    $$('#setl li').forEach(li=>{li.ondragstart=()=>{from=+li.dataset.i;li.classList.add('drag')};li.ondragend=()=>li.classList.remove('drag');
      li.ondragover=e=>e.preventDefault();li.ondrop=e=>{e.preventDefault();const to=+li.dataset.i;if(from==null||from===to)return;const [m]=S.items.splice(from,1);S.items.splice(to,0,m);touch('set',id);draw()}});
  };
  draw();
  v.onclick=async e=>{const b=e.target.closest('[data-act]');if(!b)return;const a=b.dataset.act,i=+b.dataset.i;
    if(a==='up'&&i>0){[S.items[i-1],S.items[i]]=[S.items[i],S.items[i-1]];touch('set',id);draw()}
    if(a==='dn'&&i<S.items.length-1){[S.items[i+1],S.items[i]]=[S.items[i],S.items[i+1]];touch('set',id);draw()}
    if(a==='rm'){S.items.splice(i,1);touch('set',id);draw()}
    if(a==='add')pickSongs(id,draw);
    if(a==='play')go('#/play/'+id+'/0');
    if(a==='share')shareSet(id);
    if(a==='text'){closeMenus();copyText(setText(S))}
    if(a==='dup'){closeMenus();const n=uid();D.sets[n]={...JSON.parse(JSON.stringify(S)),id:n,name:(S.name||'')+' (2)'};touch('set',n);go('#/set/'+n)}
    if(a==='del'){closeMenus();if(await ask(T('delSetQ',S.name||T('setName')))){removeItem('set',id);go('#/sets')}}};
  v.onchange=e=>{if(e.target.dataset.act==='ik'){const i=+e.target.dataset.i;const s=D.songs[S.items[i].song];const val=e.target.value;S.items[i].key=val&&val!==(s.key||'')?val:'';touch('set',id)}};
}
function setText(S){
  const items=(S.items||[]).filter(i=>D.songs[i.song]&&!D.songs[i.song].deleted);
  return [(S.name||'Setlist')+(S.date?' · '+fmtDate(S.date):''),'',...items.map((it,i)=>{const s=D.songs[it.song];return (i+1)+'. '+s.title.toUpperCase()+'\n\n'+C.lyricsText(s.body)}).join('\n\n— — —\n\n').split('\n')].join('\n')+'\n\n'+(LANG==='tl'?'Ginawa gamit ang':'Made with')+' '+SITE+'/songs/';
}
function pickSongs(setId,after){
  const S=D.sets[setId];const chosen=new Set();
  const songs=live(D.songs).sort(songSort);
  modal(`<h2>${T('pick')}</h2><input type="search" id="pq" placeholder="${esc(T('search'))}"><ul class="pick" id="pl"></ul><div class="row end"><button class="btn" data-a="ok">${T('done')}</button></div>`,{wide:true});
  const draw=q=>{q=(q||'').toLowerCase();$('#pl').innerHTML=songs.filter(s=>!q||(s.title+' '+s.artist).toLowerCase().includes(q)).map(s=>`<li><label><input type="checkbox" value="${s.id}"${chosen.has(s.id)?' checked':''}> <span>${esc(s.title)}</span> <small>${esc(s.artist||'')}</small> <b>${esc(s.key||'')}</b></label></li>`).join('')};
  draw();$('#pq').oninput=e=>draw(e.target.value);setTimeout(()=>$('#pq').focus(),50);
  $('#pl').onchange=e=>{if(e.target.checked)chosen.add(e.target.value);else chosen.delete(e.target.value)};
  $('#dlg [data-a=ok]').onclick=()=>{for(const sid of chosen)S.items.push({song:sid,key:'',note:''});if(chosen.size)touch('set',setId);closeModal();after()};
}
function pickSet(songId){
  const sets=live(D.sets).sort((a,b)=>(b.date||'').localeCompare(a.date||''));
  modal(`<h2>${T('addToSet')}</h2><ul class="pick">${sets.map(s=>`<li><button class="lnk" data-s="${s.id}">${esc(s.name||T('setName'))} <small>${esc(s.date?fmtDate(s.date):'')}</small></button></li>`).join('')}<li><button class="lnk" data-s="new">+ ${T('newSet')}</button></li></ul>`);
  $('#dlg-in').onclick=e=>{const b=e.target.closest('[data-s]');if(!b)return;let id=b.dataset.s;
    if(id==='new'){id=uid();D.sets[id]={id,name:'',date:nextSunday(),items:[],updated:now()}}
    D.sets[id].items.push({song:songId,key:'',note:''});touch('set',id);closeModal();toast('✓ '+(D.sets[id].name||T('setName')))};
}

/* ---------------- play a setlist ---------------- */
function viewPlay(v,id,i){
  const S=D.sets[id];const items=(S.items||[]).filter(x=>D.songs[x.song]&&!D.songs[x.song].deleted);
  if(!items.length){go('#/set/'+id);return}
  i=Math.max(0,Math.min(items.length-1,i));
  const it=items[i],s=D.songs[it.song];const k=setKey(it);
  const st=s.key&&k?((C.semis(s.key,k)+6)%12)-6:0;const capo=(VP[s.id]||{}).capo!=null?VP[s.id].capo:(+s.capo||0);
  v.innerHTML=`<div class="play" id="play">
    <div class="ptop"><a class="btn ghost sm" href="#/set/${id}">✕</a><span class="pi">${T('songOf',i+1,items.length)}</span><div class="sp"></div>
      <button class="ib" data-act="sz" data-d="-2">A−</button><button class="ib" data-act="sz" data-d="2">A+</button>
      <select data-act="cols" aria-label="${T('cols')}">${['auto','1','2','3'].map(n=>`<option value="${n}"${P.cols===n?' selected':''}>${n==='auto'?T('auto'):n+' col'}</option>`).join('')}</select>
      <button class="tg" data-act="chords" aria-pressed="${P.chords}">${T('chords')}</button><button class="tg" data-act="fit" aria-pressed="${P.fit}">${T('fit')}</button>
      <button class="tg" data-act="scroll" aria-pressed="false">▶</button><button class="ib" data-act="full">⛶</button></div>
    <article class="song ${colsClass()}${P.fit?' fit':''}" id="song">${sheetHTML(s,st,capo)}${it.note?`<p class="notes">${esc(it.note)}</p>`:''}</article>
    <nav class="pnav">${i>0?`<a class="btn ghost" href="#/play/${id}/${i-1}">‹ ${esc(D.songs[items[i-1].song].title)}</a>`:'<span></span>'}${i<items.length-1?`<a class="btn" href="#/play/${id}/${i+1}">${esc(D.songs[items[i+1].song].title)} ›</a>`:''}</nav></div>`;
  if(P.fit)fitSong();
  v.onclick=e=>{const b=e.target.closest('[data-act]');if(!b)return;const a=b.dataset.act;
    if(a==='sz'){P.size=Math.max(12,Math.min(44,P.size+ +b.dataset.d));P.fit=false;saveP();render()}
    if(a==='chords'){P.chords=!P.chords;saveP();render()}
    if(a==='fit'){P.fit=!P.fit;saveP();render()}
    if(a==='scroll')toggleScroll(b);
    if(a==='full')fullScreen($('#play'))};
  v.onchange=e=>{if(e.target.dataset.act==='cols'){P.cols=e.target.value;saveP();render()}};
  /* swipe between songs */
  let sx=null,sy=0;const el=$('#song');
  el.addEventListener('touchstart',e=>{sx=e.touches[0].clientX;sy=e.touches[0].clientY},{passive:true});
  el.addEventListener('touchend',e=>{if(sx==null)return;const dx=e.changedTouches[0].clientX-sx,dy=e.changedTouches[0].clientY-sy;sx=null;
    if(Math.abs(dx)>80&&Math.abs(dx)>Math.abs(dy)*2){go('#/play/'+id+'/'+(dx<0?i+1:i-1))}},{passive:true});
}
function fitSong(){const el=$('#song');if(!el)return;const sh=$('.sheet',el);if(!sh)return;
  const avail=innerHeight-el.getBoundingClientRect().top-70;let lo=11,hi=48;
  for(let n=0;n<8;n++){const m=(lo+hi)/2;sh.style.setProperty('--fs',m+'px');(sh.scrollHeight<=avail&&sh.scrollWidth<=sh.clientWidth+2)?lo=m:hi=m}
  sh.style.setProperty('--fs',lo+'px')}
window.addEventListener('resize',debounce(()=>{if(route[0]==='play'&&P.fit)fitSong()},200));
document.addEventListener('keydown',e=>{
  if(route[0]!=='play'||e.target.closest('input,textarea,select'))return;
  const [,id,i]=route;const n=+i||0;const el=document.scrollingElement;
  if(e.key==='ArrowRight'){go('#/play/'+id+'/'+(n+1))}
  else if(e.key==='ArrowLeft'){go('#/play/'+id+'/'+Math.max(0,n-1))}
  else if(e.key==='PageDown'||e.key===' '||e.key==='ArrowDown'&&e.altKey){e.preventDefault();if(el.scrollTop+innerHeight>=el.scrollHeight-4)go('#/play/'+id+'/'+(n+1));else el.scrollBy({top:innerHeight*.8,behavior:'smooth'})}
  else if(e.key==='PageUp'){e.preventDefault();if(el.scrollTop<=2&&n>0)go('#/play/'+id+'/'+(n-1));else el.scrollBy({top:-innerHeight*.8,behavior:'smooth'})}
});

/* ---------------- sharing a setlist ---------------- */
async function b64url(str){const cs=new CompressionStream('deflate-raw');const w=cs.writable.getWriter();w.write(new TextEncoder().encode(str));w.close();
  const buf=new Uint8Array(await new Response(cs.readable).arrayBuffer());let s='';for(let i=0;i<buf.length;i+=8192)s+=String.fromCharCode(...buf.subarray(i,i+8192));
  return btoa(s).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'')}
function setPayload(S){const items=(S.items||[]).filter(i=>D.songs[i.song]&&!D.songs[i.song].deleted);
  return {n:S.name||'',d:S.date||'',s:items.map(it=>{const s=D.songs[it.song];return [s.title,s.artist||'',s.key||'',s.body||'',it.key||'']})}}
async function shareSet(id){
  const S=D.sets[id],w=wsMeta();
  const show=(url,isLive)=>{
    modal(`<h2>${T('liveT')}</h2><p>${T('liveP')}</p><div class="linkbox"><input readonly value="${esc(url)}" id="lk"><button class="btn" data-a="copy">${T('copy')}</button></div>
      <div class="row"><button class="btn ghost" data-a="share">${T('shareBtn')}</button><a class="btn ghost" href="${esc(url)}" target="_blank" rel="noopener">${T('openLive')}</a><button class="btn ghost" data-a="qr">${T('qr')}</button></div>
      <p class="soft">${isLive?T('liveLive'):T('liveOnce')+(w.team?'':' '+T('orTeam'))}</p>${!isLive&&!w.team?`<p><a href="#/team" data-a="x">${T('makeTeam')} ›</a></p>`:''}<div id="qrbox"></div>`);
    $('#dlg-in').onclick=e=>{const a=e.target.closest('[data-a]');if(!a)return;
      if(a.dataset.a==='copy')copyText(url);if(a.dataset.a==='share')shareLink(url,S.name||'Setlist');if(a.dataset.a==='qr')drawQR($('#qrbox'),url);if(a.dataset.a==='x')closeModal()};
  };
  if(w.team){
    try{const r=await api('/api/t/'+w.team.id+'/shares',{method:'POST',body:{kind:'set',ref:id}});await sync();show(SITE+'/songs/live/#'+r.sid,true);return}
    catch(e){if(e.code===401){toast(T('badLink'),5000);return}toast(T('syncErr'),4000)}
  }
  const url=SITE+'/songs/live/#d='+await b64url(JSON.stringify(setPayload(S)));
  show(url,false);
}
async function drawQR(box,url){
  try{await loadScript('/register/qrcode.js');const q=qrcode(0,url.length>600?'L':'M');q.addData(url);q.make();box.innerHTML=q.createSvgTag({cellSize:4,margin:2,scalable:true});box.firstElementChild.style.maxWidth='280px'}
  catch(e){box.textContent=e.message}
}

/* ---------------- import ---------------- */
function viewImport(v){
  v.innerHTML=`<h2 class="vh">${T('impT')}</h2><p class="lead">${T('impP')}</p>
  <div class="drop" id="drop"><label class="btn">${T('choose')}<input type="file" id="fi" multiple hidden accept=".pdf,.cho,.chopro,.chordpro,.crd,.pro,.txt,.onsong,.json,application/pdf,text/plain"></label><span class="soft">${T('drop')}</span>
    <label class="chk"><input type="checkbox" id="pp"> ${T('perPage')}</label><p id="ist" class="soft" aria-live="polite"></p></div>
  <h3>${T('pasteT')}</h3><p class="soft">${T('pasteP')}</p><textarea id="pa" rows="10" spellcheck="false"></textarea><p><button class="btn" data-act="paste">${T('readPaste')}</button></p>
  <h3>${T('bkT')}</h3><p><button class="btn ghost" data-act="bk">${T('backup')}</button></p>`;
  $('#fi').onchange=e=>importFiles([...e.target.files]);
  const dz=$('#drop');dz.ondragover=e=>{e.preventDefault();dz.classList.add('on')};dz.ondragleave=()=>dz.classList.remove('on');
  dz.ondrop=e=>{e.preventDefault();dz.classList.remove('on');importFiles([...e.dataTransfer.files])};
  v.onclick=e=>{const b=e.target.closest('[data-act]');if(!b)return;
    if(b.dataset.act==='paste'){const t=$('#pa').value;if(!t.trim())return;IMPQ=[draftFromText(t,'')].map((d,i,a)=>({...d,_i:1,_n:1,_name:LANG==='tl'?'na-paste':'pasted'}));go('#/edit/draft')}
    if(b.dataset.act==='bk')backupDialog()};
}
function draftFromText(text,name){
  text=String(text).replace(/^﻿/,'');
  const {meta}=C.parse(text);
  let body=text.replace(/^\s*\{\s*(title|t|subtitle|st|artist|a|key|capo|tempo|time|ccli|copyright|composer|lyricist|album|year)\s*:.*\}\s*$/gim,'');
  body=C.toChordPro(body).replace(/^\n+/,'');
  let title=meta.title||'',artist=meta.artist||meta.subtitle||'';
  if(!title){const lines=body.split('\n');const i=lines.findIndex(l=>l.trim());if(i>=0&&!/\[/.test(lines[i])&&!C.isSection(lines[i])&&lines[i].trim().length<60){title=lines[i].trim();lines.splice(i,1);body=lines.join('\n').replace(/^\n+/,'')}}
  if(!title)title=(name||'').replace(/\.[^.]+$/,'');
  return {title,artist,key:meta.key?meta.key.replace(/\s/g,''):C.guessKey(body),capo:+meta.capo||0,tempo:meta.tempo||'',time:meta.time||'',ccli:meta.ccli||'',notes:meta.copyright||'',body};
}
async function importFiles(files){
  const st=$('#ist');const drafts=[];const per=$('#pp')&&$('#pp').checked;
  for(const f of files){
    st.textContent=T('reading')+' '+f.name;
    try{
      if(/\.json$/i.test(f.name)){await restoreFile(f);continue}
      if(/\.pdf$/i.test(f.name)||f.type==='application/pdf'){
        const res=await readPdf(f,per);
        res.forEach((r,k)=>{if(!r.body){toast(T('noText'),5000)}drafts.push({...r,title:r.title||f.name.replace(/\.pdf$/i,'')+(res.length>1?' '+(k+1):''),_file:per?null:f,_name:f.name+(r.page?' p.'+r.page:'')})});
      }else{drafts.push({...draftFromText(await f.text(),f.name),_name:f.name})}
    }catch(e){toast(f.name+': '+e.message,5000)}
  }
  st.textContent='';
  if(!drafts.length)return;
  IMPQ=drafts.map((d,i)=>({...d,_i:i+1,_n:drafts.length}));
  go('#/edit/draft');
}

/* ---------------- backup ---------------- */
function backupDialog(){
  modal(`<h2>${T('bkT')}</h2><p>${T('bkP')}</p><label class="chk"><input type="checkbox" id="bkp"> ${T('bkPdf')}</label>
    <div class="row"><button class="btn" data-a="dl">${T('bkDl')}</button><label class="btn ghost">${T('bkRestore')}<input type="file" accept=".json,application/json" hidden id="bkf"></label></div>
    <p><button class="btn ghost sm" data-a="zip">${T('bkCho')}</button></p>`);
  $('#bkf').onchange=e=>{const f=e.target.files[0];if(f){closeModal();restoreFile(f)}};
  $('#dlg-in').onclick=async e=>{const a=e.target.closest('[data-a]');if(!a)return;
    if(a.dataset.a==='dl'){const inc=$('#bkp').checked;const out={app:'dunong-lyrics-chords',v:1,exported:new Date().toISOString(),library:wsName(wsMeta()),songs:live(D.songs),sets:live(D.sets),files:[]};
      if(inc)for(const f of live(D.files)){const b=await getBlob(f.id).catch(()=>null);if(b)out.files.push({...f,up:undefined,data:await blobB64(b)})}
      download('Lyrics-and-Chords-backup-'+new Date().toISOString().slice(0,10)+'.json',JSON.stringify(out),'application/json')}
    if(a.dataset.a==='zip'){await loadScript('/sermon-slides/lib/jszip.min.js');const z=new JSZip();const used={};
      for(const s of live(D.songs)){let n=fileSafe(s.title);if(used[n])n+=' '+(++used[n]);else used[n]=1;z.file(n+'.cho',toChoFile(s))}
      download('Lyrics-and-Chords-ChordPro.zip',await z.generateAsync({type:'blob'}))}};
}
function blobB64(b){return new Promise(ok=>{const r=new FileReader();r.onload=()=>ok(String(r.result).split(',')[1]);r.readAsDataURL(b)})}
async function restoreFile(f){
  let j;try{j=JSON.parse(await f.text())}catch(e){toast('Not a backup file');return}
  if(j.app!=='dunong-lyrics-chords'){toast('Not a backup file');return}
  if(!await ask(T('restoreQ',(j.songs||[]).length,(j.sets||[]).length)))return;
  let n=0;
  for(const s of j.songs||[]){const l=D.songs[s.id];if(!l||(s.updated||0)>(l.updated||0)){D.songs[s.id]={...s};D.dirty['song:'+s.id]=1;n++}}
  for(const s of j.sets||[]){const l=D.sets[s.id];if(!l||(s.updated||0)>(l.updated||0)){D.sets[s.id]={...s};D.dirty['set:'+s.id]=1;n++}}
  for(const f of j.files||[]){if(!f.data)continue;const bin=Uint8Array.from(atob(f.data),c=>c.charCodeAt(0));await idb.put('blobs',f.id,new Blob([bin],{type:f.type||'application/pdf'}));const m={...f};delete m.data;m.up=false;D.files[f.id]=m;D.dirty['file:'+f.id]=1}
  for(const s of j.songs||[])if(s.file&&!D.files[s.file])D.songs[s.id].file='';
  await persistNow();scheduleSync(500);toast(T('restored',n));go('#/songs');render();
}

/* ---------------- team ---------------- */
function teamLink(w){return SITE+'/songs/#join='+w.team.id+'.'+w.team.key}
async function viewTeam(v){
  const w=wsMeta();
  if(!w.team){
    v.innerHTML=`<h2 class="vh">${T('teamT')}</h2><p class="lead">${T('teamP')}</p>
    <form class="card" id="mk"><h3>${T('makeTeam')}</h3><label>${T('teamName')}<input name="n" required placeholder="${esc(T('teamNameP'))}" maxlength="80"></label>
      <label class="chk"><input type="checkbox" name="c" checked> ${T('copyMine')}</label><p><button class="btn">${T('makeTeam')}</button></p><p class="soft" id="mkst" aria-live="polite"></p></form>
    <form class="card" id="jn"><h3>${T('join')}</h3><p class="soft">${T('joinP')}</p><input name="l" placeholder="${SITE}/songs/#join=…"><p><button class="btn ghost">${T('joinBtn')}</button></p></form>
    <section class="card"><h3>${T('bkT')}</h3><p class="soft">${T('bkP')}</p><button class="btn ghost" data-act="bk">${T('backup')}</button></section>`;
    $('#mk').onsubmit=async e=>{e.preventDefault();const f=e.target;$('#mkst').textContent='…';
      try{const r=await api('/api/teams',{method:'POST',body:{name:f.n.value},noAuth:true});
        const nw={id:'t-'+r.id,name:r.name,team:{id:r.id,key:r.key}};
        await persistNow();let copy=null;if(f.c.checked)copy=JSON.parse(JSON.stringify(D));
        WSL.push(nw);CUR=nw.id;saveWSL();
        D={songs:{},sets:{},files:{},cursor:0,dirty:{},synced:0,_ws:nw.id};
        if(copy){for(const k of ['songs','sets','files'])for(const [id,x] of Object.entries(copy[k])){if(x.deleted)continue;D[k][id]={...x,updated:now()};if(k==='files')D[k][id].up=false;D.dirty[(k==='songs'?'song':k==='sets'?'set':'file')+':'+id]=1}}
        await persistNow();renderHeader();await sync();render();
      }catch(err){$('#mkst').textContent=/fetch|network|Failed/i.test(err.message)?T('serverOff'):err.message}};
    $('#jn').onsubmit=e=>{e.preventDefault();const m=/join=([A-Za-z0-9]+\.[A-Za-z0-9]+)/.exec(e.target.l.value);if(m)joinFromHash(m[1]);else toast(T('badLink'))};
    v.onclick=e=>{if(e.target.closest('[data-act=bk]'))backupDialog()};
    return;
  }
  const link=teamLink(w);
  v.innerHTML=`<h2 class="vh">${esc(w.name||'Team')}</h2>
  <section class="card"><h3>${T('yourTeam')}</h3><div class="linkbox"><input readonly value="${esc(link)}"><button class="btn" data-act="copy">${T('copy')}</button></div>
    <p class="warn">${T('teamWarn')}</p><div class="row"><button class="btn ghost" data-act="share">${T('shareBtn')}</button><button class="btn ghost" data-act="qr">${T('qr')}</button><button class="btn ghost" data-act="sync">${T('syncNow')}</button></div><div id="qrbox"></div>
    <p class="soft" id="syt"></p>
    <label>${T('teamName')}<input id="tn" value="${esc(w.name||'')}" maxlength="80"></label></section>
  <section class="card"><h3>${T('bookT')}</h3><p class="soft">${T('bookP')}</p><div id="book"></div></section>
  <section class="card"><h3>${T('setLinks')}</h3><ul class="pick" id="shl"><li class="soft">…</li></ul></section>
  <section class="card"><h3>${T('bkT')}</h3><button class="btn ghost" data-act="bk">${T('backup')}</button></section>
  <section class="card"><button class="btn ghost danger" data-act="rekey">${T('rekey')}</button> <button class="btn ghost danger" data-act="leave">${T('leave')}</button></section>`;
  $('#syt').textContent=D.synced?T('synced',timeAgo(D.synced)):'';
  $('#tn').onchange=e=>{w.name=e.target.value;saveWSL();renderHeader();teamRename(e.target.value)};
  const loadShares=async()=>{try{const r=await api('/api/t/'+w.team.id+'/shares');
      const book=r.shares.find(s=>s.kind==='book');
      $('#book').innerHTML=book?`<div class="linkbox"><input readonly value="${SITE}/songs/live/#${book.sid}"><button class="btn" data-act="copyurl" data-u="${SITE}/songs/live/#${book.sid}">${T('copy')}</button></div><button class="btn ghost sm" data-act="revoke" data-s="${book.sid}">${T('revoke')}</button>`:`<button class="btn ghost" data-act="mkbook">${T('makeLink')}</button>`;
      const sets=r.shares.filter(s=>s.kind==='set');
      $('#shl').innerHTML=sets.length?sets.map(s=>{const st=D.sets[s.ref];return `<li><span>${esc(st&&!st.deleted?(st.name||T('setName')):'—')}</span> <button class="btn sm ghost" data-act="copyurl" data-u="${SITE}/songs/live/#${s.sid}">${T('copy')}</button> <button class="btn sm ghost" data-act="revoke" data-s="${s.sid}">${T('revoke')}</button></li>`}).join(''):`<li class="soft">${T('noLinks')}</li>`;
    }catch(e){$('#shl').innerHTML=`<li class="soft">${esc(e.code===401?T('badLink'):T('syncErr'))}</li>`;$('#book').textContent=''}};
  loadShares();
  v.onclick=async e=>{const b=e.target.closest('[data-act]');if(!b)return;const a=b.dataset.act;
    if(a==='copy')copyText(link);if(a==='share')shareLink(link,w.name);if(a==='qr')drawQR($('#qrbox'),link);
    if(a==='sync'){await sync();$('#syt').textContent=syncState==='ok'?T('synced',timeAgo(D.synced)):(lastErr||T('syncErr'))}
    if(a==='copyurl')copyText(b.dataset.u);
    if(a==='mkbook'){try{await api('/api/t/'+w.team.id+'/shares',{method:'POST',body:{kind:'book'}});loadShares()}catch(err){toast(T('syncErr'))}}
    if(a==='revoke'){if(await ask(T('revokeQ'))){await api('/api/t/'+w.team.id+'/shares/'+b.dataset.s,{method:'DELETE'}).catch(()=>toast(T('syncErr')));loadShares()}}
    if(a==='bk')backupDialog();
    if(a==='rekey'){if(await ask(T('rekeyQ'))){try{const r=await api('/api/t/'+w.team.id+'/rekey',{method:'POST'});w.team.key=r.key;saveWSL();render();toast('✓')}catch(err){toast(err.code===401?T('badLink'):T('syncErr'))}}}
    if(a==='leave'){if(await ask(T('leaveQ'))){await idb.del('data',w.id);WSL=WSL.filter(x=>x.id!==w.id);CUR='local';saveWSL();await loadWS();renderHeader();go('#/songs')}}};
}
async function teamRename(name){const w=wsMeta();try{await api('/api/t/'+w.team.id+'/sync',{method:'POST',body:{since:D.cursor||0,changes:[{kind:'team',id:'name',data:{name},updated:now()}]}})}catch(e){}}

/* ---------------- settings ---------------- */
function settingsDialog(){
  modal(`<h2>${T('settings')}</h2>
    <label>${T('lang')}<select id="sl1"><option value="en"${LANG==='en'?' selected':''}>English</option><option value="tl"${LANG==='tl'?' selected':''}>Tagalog</option></select></label>
    <label>${T('theme')}<select id="sth">${[['sys','sys'],['light','light'],['dark','dark']].map(([v,l])=>`<option value="${v}"${P.theme===v?' selected':''}>${T(l)}</option>`).join('')}</select></label>
    <label>${T('font')}<select id="sfo">${[['sans','Sans'],['serif','Serif'],['mono','Monospace']].map(([v,l])=>`<option value="${v}"${P.font===v?' selected':''}>${l}</option>`).join('')}</select></label>
    <label>${T('chordColor')}<input type="color" id="scc" value="${esc(P.chordColor)}"></label>
    <div class="row end"><button class="btn" data-a="ok">${T('done')}</button></div>`);
  $('#sl1').onchange=e=>setLang(e.target.value);
  $('#sth').onchange=e=>{P.theme=e.target.value;saveP();applyTheme()};
  $('#sfo').onchange=e=>{P.font=e.target.value;saveP();applyTheme()};
  $('#scc').oninput=e=>{P.chordColor=e.target.value;saveP();applyTheme()};
  $('#dlg [data-a=ok]').onclick=closeModal;
}
function setLang(l){LANG=l==='tl'?'tl':'en';try{localStorage.setItem('songs-lang',LANG)}catch(e){}renderHeader();render()}

/* ---------------- start ---------------- */
document.addEventListener('click',e=>{
  const b=e.target.closest('[data-g]');if(!b)return;const g=b.dataset.g;
  if(g==='settings'){closeMenus();settingsDialog()}if(g==='backup'){closeMenus();backupDialog()}
  if(g==='lang')setLang(b.dataset.lang);
  if(g==='welcome'){}
});
document.addEventListener('click',e=>{if(e.target.closest('[data-act=welcome]')){P.welcome=false;saveP();render()}});
$('#ws').onchange=async e=>{await persistNow();CUR=e.target.value;saveWSL();syncState='';await loadWS();renderHeader();go('#/songs');render();sync()};
$('#dlg').addEventListener('click',e=>{if(e.target===$('#dlg'))closeModal()});
window.addEventListener('online',()=>scheduleSync(500));
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')scheduleSync(300);else persistNow()});
setInterval(()=>{if(document.visibilityState==='visible')sync()},60000);
(async function start(){
  applyTheme();
  await loadWS();renderHeader();
  if(!location.hash)history.replaceState(null,'',location.pathname+'#/songs');
  render();sync();
  if('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register('/songs/sw.js',{scope:'/songs/'}).catch(()=>{});
})();
