/* Pagbati: greeting card maker. Simple mode (pick a look) and Creative mode (add and arrange freely).
   Made by Dunong · https://dunong.org · Free to use, copy, host and embed. Keep the visible "Made by Dunong" credit and do not sell it. */
(function(){
'use strict';
const $=id=>document.getElementById(id);
const {OCC,FUN,SHORT,STICK,BXS,BX_LABS,BX_TITLES,bxProf}=window.PB;
const MORE=window.PB.MORE||{},VX=window.PB.VX||{},GROUPS=window.PB.GROUPS||[];
const R=window.PBR;
const SIZES={sq:[1080,1080],st:[1080,1920],wd:[1920,1080]};
const KEY='pagbati-v2',OLDKEY='pagbati-v1',OLDIMG='pagbati-img';
const inFrame=(()=>{try{return window.self!==window.top}catch(e){return true}})();
const BXMAP={classic:['elegant',1],licensed:['mag',0],top:['neon',2],family:['pop',0],church:['clean',1],retake:['bold',2],self:['story',1]};
const uid=()=>'n'+Date.now().toString(36)+Math.random().toString(36).slice(2,6);
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const clone=o=>JSON.parse(JSON.stringify(o));

/* ---------- state ---------- */
const defaults=()=>({v:2,mode:'simple',occ:'bday',size:'sq',tpl:null,pal:0,name:'',sub:'',label:'',greet:'',gtone:'formal',gi:0,vi:0,gmode:'tl',ps:'',verse:'',ref:'',vmode:'tl',
  from:'',org:'',credit:true,stick:'auto',stickTxt:'',list:'',which:'month',many:false,ov:{},cdoc:{},meta:{},pre:'',suf:'',bxStyle:'',bxLab:''});
const sample=()=>Object.assign(defaults(),{name:'Ana Reyes',from:'Ang inyong church family',org:'Born in Zion Community Church'});
let S=null;
try{S=JSON.parse(localStorage.getItem(KEY))}catch(e){}
if(!S){let o=null;try{o=JSON.parse(localStorage.getItem(OLDKEY))}catch(e){}
  S=sample();if(o){['occ','size','name','sub','greet','verse','ref','vmode','gmode','gtone','gi','ps','from','org','credit','list','which','stick','stickTxt','pre','suf','bxStyle','bxLab'].forEach(k=>{if(o[k]!=null)S[k]=o[k]});S.many=o.mode==='many'}}
S=Object.assign(defaults(),S);
if(!SIZES[S.size])S.size='sq';
const QP=new URLSearchParams(location.search);const EMBED=QP.get('embed')==='1';
if(EMBED)document.documentElement.classList.add('embed');
if(QP.get('occ')&&OCC.some(o=>o.id===QP.get('occ'))){S.occ=QP.get('occ');S.greet='';S.verse='';S.ref='';S.label='';S.many=false;S.credit=true;S.org=(QP.get('from')||'').slice(0,80);S.from='';S.mode='simple';S.tpl=null;S.pal=0;
  ['name','sub'].forEach(k=>{S[k]=(QP.get(k)||'').slice(0,80)});
  if(S.occ==='board'){const t2=bxProf(QP.get('prof'));S.pre=t2[0];S.suf=t2[1];S.bxLab='';S.bxStyle=QP.get('style')&&BXS.some(b=>b.id===QP.get('style'))?QP.get('style'):'classic';const m=BXMAP[S.bxStyle];if(m){S.tpl=m[0];S.pal=m[1]}}}
const BX=QP.get('bx')==='1';S.bxOn=BX;
let LANG;try{LANG=localStorage.getItem('pagbati-lang')||localStorage.getItem('agapay-lang')}catch(e){}
if(QP.get('lang')==='en'||QP.get('lang')==='tl')LANG=QP.get('lang');
if(LANG!=='en'&&LANG!=='tl')LANG='tl';
if(!QP.get('occ')&&!S.greet&&S.gmode!=='en'&&LANG==='en')S.gmode='en';

let saveT;const save=()=>{clearTimeout(saveT);saveT=setTimeout(()=>{try{const c=Object.assign({},S);delete c.bxOn;localStorage.setItem(KEY,JSON.stringify(c))}catch(e){}},250)};
const msg=s=>{$('msg').textContent=s||''};

/* ---------- interface text ---------- */
const TX={en:{
 h1:'Pagbati: Free Greeting Card Maker',intro:'Birthday, anniversary, board exam, graduation, welcome and sympathy cards for your church members, with a photo, a Bible verse and your logo. Download and post on Facebook, Messenger or the church TV.',ns1:'No sign-up',ns2:'No account',ns3:'Photos stay on your device',
 mSimple:'Simple',mCreative:'Creative',szSq:'Square · FB post',szSt:'Story · 9:16',szWd:'TV · 16:9',dl:'Download this card',share:'Share',dlAll:'All 3 sizes (ZIP)',print:'Print',printing:'Opening print…',
 bxT:'Board exam card',bxStyleL:'Style',bxLabL:'Heading',bxTitleL:'Title with the name',bxRand:'🎲 Another style',bxAuto:'Automatic',bxNone:'Name only',
 s1:'Occasion',sTpl:'Pick a look',catBest:'⭐ Best for this',catAll:'All',catL:'Look categories',surprise:'🎲 Surprise me',palL:'Colors',stickL:'Stickers',stickAuto:'Automatic',stickNone:'None',stickOwn:'My own',resetLay:'Reset this layout',toCreative:'✨ Edit freely in Creative',
 sAdd:'Add to the card',aText:'Text',aPhoto:'Photo',aIcon:'Icons',aShape:'Shapes',aBg:'Background',aFx:'Effects',layersL:'Layers (top first)',crReset:'Start over from the template',
 s3:'Photos',phH:'Photos stay on your device. Tap a photo on the card to move it, then use Bigger, Smaller or As big as fits to resize it with its frame. Double-tap it to choose which part shows.',slotMain:'Main photo',slot2:'2nd photo',slot3:'3rd photo',slotLogo:'Add logo',slotMore:'Photo',addPhoto:'+ Add photo',rmPhoto:'Remove photo',
 s2:'Words',tabOne:'One card',tabMany:'Many cards from a list',nameL:'Name (or names)',nameP:'e.g. Ana Reyes · Juan and Maria Santos',subL:'Small line under the name (optional)',subP:'e.g. December 17 · 25 years · RN · Grade 6',
 labelL:'Heading',toneL:'Message',toneFormal:'Heartfelt',toneFun:'Fun',toneShort:'Short',another:'🔄 Another one',pickOpen:n=>'📚 See all '+n+' messages',pickClose:'Hide the messages',pickName:'(name)',pickDone:'Message changed. You can still edit it below.',verseNext:'🔄 Another verse',occOther:'More',
 hintTxt:'Tip: Tap any part of the card (photo, name, message) to move it. Drag a corner dot to resize.',hintX:'Close tip',greetTl:'Taglish',greetEn:'English',
 psL:'A personal line, just for them (optional)',psP:'P.S. Thank you for cooking every Sunday!',verseL:'Bible verse',verseTl:'Ang Biblia 1905',verseEn:'KJV',verseNo:'No verse',refP:'Verse reference',
 listL:'List: one person per line',listH:'Write “Name | date”, for example “Ana Reyes | Mar 14” or “Juan and Maria Santos | 2010-06-21”. For anniversaries, write the wedding year to show the number of years. You can also paste the whole table from the Members list in Google Sheets.',
 imp:'Import from Google Sheets or Excel',tplLink:'Free Members list template',whichL:'Make cards for',wAll:'Everyone on the list',wMonth:'This month',wNext:'The next 7 days',wNextM:'Next month',zipAll:'Download all (ZIP)',upcoming:'Upcoming',
 s5:'From whom',fromL:'Signature',fromP:'e.g. Ptr. Marc · Ate Joy and the Worship Team · Your church family',orgL:'Church or organization',orgP:'e.g. Grace Bible Church',logoL:'Logo (optional)',
 credit:'Show a small “Made with Pagbati · dunong.org” line',blank:'Start blank',sample:'Load sample',keep:'Your entries, logo and photos stay on this device, so they are still here next time.',
 tipS:'Tap anything on the card to move it. Drag the corner dots to resize, the top dot to turn. Double-tap a photo to choose which part shows.',
 tipC:'Add text, photos, icons and shapes, then drag them anywhere. Corners resize, the top dot turns, and pinch works on phones.',
 cChange:'🖼️ Change photo',cAdd:'🖼️ Add photo',cAdjust:'✋ Move photo inside',cDone:'✓ Done',cFace:'🙂 Center the face',cRot:'↻ Turn',cMirror:'⇋ Mirror',cErase:'✂️ Erase background',cRestore:'↩ Bring background back',
 cEdit:'Edit words',cHide:'Hide',cReset:'Reset',cDup:'Duplicate',cFront:'Bring to front',cDel:'Delete',cZoom:'Zoom',cSmaller:'➖ Smaller',cBigger:'➕ Bigger',cMax:'⤢ As big as fits',
 wPhoto:'Photo',wText:'Text',wIcon:'Sticker',wShape:'Shape',wLogo:'Logo',
 hPan:'Drag to choose which part of the photo shows. Pinch or use Zoom to go closer.',hEmpty:'Tap the empty frame to add a photo.',
 pText:'Text',pLinked:f=>'This text follows the '+f+' box below. Type here or there.',pUnlink:'Type my own words instead',pFont:'Letters',pSize:'Size',pColor:'Color',pAlign:'Align',pStyle:'Style',pOutline:'Outline',pGlow:'Glow',pHigh:'Highlight',
 pOpacity:'See-through',pRotate:'Turn',pOrder:'Order',pShape:'Frame',pBorder:'Border',pFilter:'Filter',pShadow:'Shadow',pFill:'Color',pSpacing:'Spacing',pLock:'🔒 Lock',pUnlock:'🔓 Unlock',
 none:'None',box:'Box',line:'Per line',front:'Front',back:'Back',fwd:'Up',bwd:'Down',on:'On',off:'Off',newText:'Your words here',
 f_none:'None',f_bw:'Black and white',f_warm:'Warm',f_cool:'Cool',f_fade:'Faded',f_vivid:'Vivid',f_vintage:'Vintage',
 sh_rect:'Square',sh_round:'Rounded',sh_circle:'Circle',sh_arch:'Arch',sh_heart:'Heart',sh_blob:'Blob',sh_star:'Star',sh_hex:'Hexagon',sh_polaroid:'Polaroid',sh_snap:'Snapshot',
 icFaith:'Faith',icParty:'Party',icLove:'Love',icDoodle:'Doodles',emParty:'🎉 Emoji',emLove:'💖',emFaith:'🙏',emCute:'🧸',emVibes:'😎',
 bgPattern:'Pattern',bgColors:'Colors',bgPhoto:'🖼️ Use a photo as background',bgPhotoRm:'Remove background photo',bgBlur:'Blur',bgDim:'Darken',
 fxGrain:'Film grain',fxVig:'Dark corners',fxLeak:'Light leak',
 field_name:'Name',field_sub:'small line',field_label:'Heading',field_greet:'Message',field_ps:'personal line',field_verse:'Bible verse',field_ref:'verse reference',field_from:'Signature',field_org:'Church',
 saved:'Downloaded.',shared:'Shared.',noShare:'Sharing is not available in this browser. The card was downloaded instead.',zipping:n=>'Making '+n+' cards…',zipped:n=>n+' cards in the ZIP.',
 none2:'No one matches. Check the list or choose “Everyone on the list”.',of:(a,b)=>a+' of '+b,count:(n,m)=>n+(n===1?' card':' cards')+' from '+m+(m===1?' name':' names'),
 phLoading:'Loading the photo…',phOk:'Photo added. Drag it on the card to move it.',phBad:'Could not read that photo. Try a JPG or PNG, or take a screenshot of it.',
 cutLoad:'Getting the cutout tool ready… {p}%',cutRun:'Cutting the person out of the photo…',cutDone:'Done! The person is cut out. Tap “🖌️ Fix by hand” to clean up the edges.',cutNone:'I could not find a person in this photo. You can erase the background by hand.',cHand:'🖌️ Fix by hand',cutHint:'✂️ Tap to cut out the person',sh_cut:'Cutout (no frame)',pOutline:'Outline',pPop:'Pop out of the frame',pBack:'Color behind',hbErase:'Erase',hbKeep:'Bring back',hbSize:'Brush',hbUndo:'↶ Undo',hbDone:'✓ Done',hbCancel:'Cancel',hbTip:'Paint over the parts to remove. Use “Bring back” for parts you erased by mistake.',
 bgLoading:'Erasing the background… (the first time takes a few seconds)',bgDone:'Background erased.',bgFail:'Could not erase the background here (no connection, or the browser is too old).',
 faceLoading:'Looking for the face… (the first time takes a few seconds)',faceDone:'Centered on the face.',faceNone:'No face found. Drag the photo inside the frame instead.',
 imported:(n,src)=>n+' names imported from '+src+'.',impNone:'No Name column was found. Add a header row with “Name”, or type the list by hand.',imgBig:'The photo is big, so it may not be kept for next time. Everything still works.',
 noDate:'no date',today:'Today!',days:n=>n===1?'tomorrow':'in '+n+' days',years:n=>n+(n===1?' year':' years'),th:n=>{const s=['th','st','nd','rd'],v=n%100;return n+(s[(v-20)%10]||s[v]||s[0])},
 undone:'Undone.',iab:'This tool is inside another page. Open it in full for a bigger card.',iabBtn:'Open in full'},
tl:{
 h1:'Pagbati: Libreng Greeting Card Maker',intro:'Birthday, anniversary, board exam, graduation, welcome at sympathy cards para sa church members, may photo, Bible verse at logo ninyo. I-download at i-post sa Facebook, Messenger o sa TV ng church.',ns1:'Walang sign-up',ns2:'Walang account',ns3:'Nasa device mo lang ang photos',
 mSimple:'Simple',mCreative:'Creative',szSq:'Square · FB post',szSt:'Story · 9:16',szWd:'TV · 16:9',dl:'I-download ang card',share:'I-share',dlAll:'Lahat ng 3 sizes (ZIP)',print:'I-print',printing:'Binubuksan ang print…',
 bxT:'Card para sa pumasa sa board exam',bxStyleL:'Estilo',bxLabL:'Heading',bxTitleL:'Titulo kasama ng pangalan',bxRand:'🎲 Ibang style',bxAuto:'Automatic',bxNone:'Pangalan lang',
 s1:'Okasyon',sTpl:'Pumili ng itsura',catBest:'⭐ Bagay dito',catAll:'Lahat',catL:'Mga uri ng itsura',surprise:'🎲 Surprise me',palL:'Colors',stickL:'Stickers',stickAuto:'Automatic',stickNone:'Wala',stickOwn:'Sarili kong pili',resetLay:'Ibalik ang layout',toCreative:'✨ Malayang i-edit sa Creative',
 sAdd:'Magdagdag sa card',aText:'Text',aPhoto:'Photo',aIcon:'Icons',aShape:'Shapes',aBg:'Background',aFx:'Effects',layersL:'Layers (pinakaitaas muna)',crReset:'Magsimula ulit mula sa template',
 s3:'Photos',phH:'Nananatili sa device mo ang photos. I-tap ang photo sa card para ilipat, tapos gamitin ang Palakihin, Paliitin o Pinakamalaki para baguhin ang laki nito kasama ang frame. I-double-tap para piliin kung aling bahagi ang lalabas.',slotMain:'Pangunahing photo',slot2:'Ika-2 photo',slot3:'Ika-3 photo',slotLogo:'Maglagay ng logo',slotMore:'Photo',addPhoto:'+ Maglagay ng photo',rmPhoto:'Alisin ang photo',
 s2:'Mga salita',tabOne:'Isang card',tabMany:'Maraming cards mula sa listahan',nameL:'Pangalan (o mga pangalan)',nameP:'hal. Ana Reyes · Juan at Maria Santos',subL:'Maliit na linya sa ilalim ng pangalan (optional)',subP:'hal. December 17 · 25 taon · RN · Grade 6',
 labelL:'Heading',toneL:'Mensahe',toneFormal:'Taos-puso',toneFun:'Masaya',toneShort:'Maikli',another:'🔄 Iba pa',pickOpen:n=>'📚 Tingnan ang '+n+' mensahe',pickClose:'Itago ang mga mensahe',pickName:'(pangalan)',pickDone:'Napalitan ang mensahe. Puwede mo pa rin itong i-edit sa ibaba.',verseNext:'🔄 Ibang verse',occOther:'Iba pa',
 hintTxt:'Tip: I-tap ang kahit anong bahagi ng card (photo, pangalan, mensahe) para ilipat. Hilahin ang tuldok sa kanto para i-resize.',hintX:'Isara ang tip',greetTl:'Taglish',greetEn:'English',
 psL:'Isang personal na linya para sa kanila (optional)',psP:'P.S. Salamat sa pagluluto mo tuwing Linggo!',verseL:'Bible verse',verseTl:'Ang Biblia 1905',verseEn:'KJV',verseNo:'Walang verse',refP:'Reference ng verse',
 listL:'Listahan: isang tao bawat linya',listH:'Isulat ang “Pangalan | petsa”, halimbawa “Ana Reyes | Mar 14” o “Juan at Maria Santos | 2010-06-21”. Para sa anniversary, isama ang taon ng kasal para lumabas ang bilang ng taon. Puwede ring i-paste ang buong table mula sa Members list sa Google Sheets.',
 imp:'Mag-import mula sa Google Sheets o Excel',tplLink:'Libreng Members list template',whichL:'Gumawa ng cards para sa',wAll:'Lahat ng nasa listahan',wMonth:'Ngayong buwan',wNext:'Susunod na 7 araw',wNextM:'Susunod na buwan',zipAll:'I-download lahat (ZIP)',upcoming:'Paparating',
 s5:'Mula kanino',fromL:'Pirma',fromP:'hal. Ptr. Marc · Ate Joy at ang Worship Team · Ang inyong church family',orgL:'Church o organisasyon',orgP:'hal. Grace Bible Church',logoL:'Logo (optional)',
 credit:'Ipakita ang maliit na “Made with Pagbati · dunong.org”',blank:'Magsimula sa blangko',sample:'Ipakita ang halimbawa',keep:'Nananatili sa device na ito ang entries, logo at photos mo, kaya nandito pa rin sa susunod.',
 tipS:'I-tap ang kahit ano sa card para ilipat. I-drag ang tuldok sa sulok para palakihin, ang tuldok sa itaas para iikot. I-double-tap ang photo para piliin kung aling bahagi ang lalabas.',
 tipC:'Magdagdag ng text, photos, icons at shapes, saka i-drag kahit saan. Sulok para palakihin, tuldok sa itaas para iikot, at puwedeng i-pinch sa phone.',
 cChange:'🖼️ Palitan ang photo',cAdd:'🖼️ Maglagay ng photo',cAdjust:'✋ Ilipat ang photo sa loob',cDone:'✓ Tapos na',cFace:'🙂 Igitna ang mukha',cRot:'↻ Iikot',cMirror:'⇋ I-mirror',cErase:'✂️ Burahin ang background',cRestore:'↩ Ibalik ang background',
 cEdit:'I-edit ang salita',cHide:'Itago',cReset:'Ibalik',cDup:'Doblehin',cFront:'Ilagay sa harap',cDel:'Burahin',cZoom:'Zoom',cSmaller:'➖ Paliitin',cBigger:'➕ Palakihin',cMax:'⤢ Pinakamalaki',
 wPhoto:'Photo',wText:'Text',wIcon:'Sticker',wShape:'Shape',wLogo:'Logo',
 hPan:'I-drag para piliin kung aling bahagi ng photo ang lalabas. I-pinch o gamitin ang Zoom para lumapit.',hEmpty:'I-tap ang bakanteng frame para maglagay ng photo.',
 pText:'Text',pLinked:f=>'Sumusunod ang text na ito sa '+f+' sa ibaba. Mag-type dito o doon.',pUnlink:'Sarili kong salita ang ilalagay',pFont:'Letra',pSize:'Laki',pColor:'Kulay',pAlign:'Ayos',pStyle:'Estilo',pOutline:'Outline',pGlow:'Glow',pHigh:'Highlight',
 pOpacity:'Linaw',pRotate:'Ikot',pOrder:'Pagkakasunod',pShape:'Frame',pBorder:'Border',pFilter:'Filter',pShadow:'Anino',pFill:'Kulay',pSpacing:'Pagitan',pLock:'🔒 I-lock',pUnlock:'🔓 I-unlock',
 none:'Wala',box:'Kahon',line:'Bawat linya',front:'Harap',back:'Likod',fwd:'Taas',bwd:'Baba',on:'On',off:'Off',newText:'Ang salita mo rito',
 f_none:'Wala',f_bw:'Black and white',f_warm:'Mainit',f_cool:'Malamig',f_fade:'Faded',f_vivid:'Matingkad',f_vintage:'Vintage',
 sh_rect:'Parisukat',sh_round:'Rounded',sh_circle:'Bilog',sh_arch:'Arko',sh_heart:'Puso',sh_blob:'Blob',sh_star:'Bituin',sh_hex:'Hexagon',sh_polaroid:'Polaroid',sh_snap:'Snapshot',
 icFaith:'Pananampalataya',icParty:'Party',icLove:'Pag-ibig',icDoodle:'Doodles',emParty:'🎉 Emoji',emLove:'💖',emFaith:'🙏',emCute:'🧸',emVibes:'😎',
 bgPattern:'Pattern',bgColors:'Colors',bgPhoto:'🖼️ Gawing background ang photo',bgPhotoRm:'Alisin ang background photo',bgBlur:'Blur',bgDim:'Padilimin',
 fxGrain:'Film grain',fxVig:'Madilim na sulok',fxLeak:'Light leak',
 field_name:'Pangalan',field_sub:'maliit na linya',field_label:'Heading',field_greet:'Mensahe',field_ps:'personal na linya',field_verse:'Bible verse',field_ref:'reference ng verse',field_from:'Pirma',field_org:'Church',
 saved:'Na-download.',shared:'Na-share.',noShare:'Hindi available ang Share sa browser na ito, kaya na-download na lang ang card.',zipping:n=>'Ginagawa ang '+n+' cards…',zipped:n=>n+' cards sa ZIP.',
 none2:'Walang tumugma. Tingnan ang listahan o piliin ang “Lahat ng nasa listahan”.',of:(a,b)=>a+' sa '+b,count:(n,m)=>n+' card mula sa '+m+' pangalan',
 phLoading:'Nilo-load ang photo…',phOk:'May photo na. I-drag sa card para ilipat.',phBad:'Hindi mabasa ang photo. Subukan ang JPG o PNG, o i-screenshot ito.',
 cutLoad:'Inihahanda ang pang-cutout… {p}%',cutRun:'Ginugupit ang tao mula sa photo…',cutDone:'Ayan! Na-cutout na ang tao. I-tap ang “🖌️ Ayusin nang mano-mano” para linisin ang gilid.',cutNone:'Walang makitang tao sa photo. Puwede mong burahin ang background nang mano-mano.',cHand:'🖌️ Ayusin nang mano-mano',cutHint:'✂️ I-tap para i-cutout ang tao',sh_cut:'Cutout (walang frame)',pOutline:'Outline',pPop:'Lumabas sa frame',pBack:'Kulay sa likod',hbErase:'Burahin',hbKeep:'Ibalik',hbSize:'Laki ng brush',hbUndo:'↶ Ibalik ang huli',hbDone:'✓ Tapos',hbCancel:'Kanselahin',hbTip:'Pinturahan ang bahaging aalisin. Gamitin ang “Ibalik” kung may nabura nang mali.',
 bgLoading:'Binubura ang background… (ilang segundo sa unang beses)',bgDone:'Nabura ang background.',bgFail:'Hindi mabura ang background dito (walang connection, o luma ang browser).',
 faceLoading:'Hinahanap ang mukha… (ilang segundo sa unang beses)',faceDone:'Nakagitna na ang mukha.',faceNone:'Walang nakitang mukha. I-drag na lang ang photo sa loob ng frame.',
 imported:(n,src)=>n+' pangalan ang na-import mula sa '+src+'.',impNone:'Walang nakitang Name column. Maglagay ng header row na may “Name”, o i-type ang listahan.',imgBig:'Malaki ang photo kaya baka hindi ma-save para sa susunod. Gumagana pa rin ang lahat.',
 noDate:'walang petsa',today:'Ngayon!',days:n=>n===1?'bukas':'sa '+n+' araw',years:n=>n+' taon',th:n=>{const s=['th','st','nd','rd'],v=n%100;return n+(s[(v-20)%10]||s[v]||s[0])},
 undone:'Naibalik.',iab:'Nasa loob ng ibang page ang tool na ito. Buksan nang buo para mas malaki ang card.',iabBtn:'Buksan nang buo'}};
/* words for the bigger libraries, text styles and effects */
Object.assign(TX.en,{dSearch:'Search: heart, cake, krus, bulaklak…',dMore:'Show more',dLoading:'Loading…',dNone:'Nothing found. Try another word.',dFail:'Could not load these. Check your connection and try again.',dResults:n=>n+' found',
 pk_st:'Stickers',pk_ln:'Line icons',pk_so:'Solid icons',pkClassic:'Emoji & doodles',libCredit:'Icons and stickers from <a href="lib/LICENSES.md" target="_blank" rel="noopener">Tabler, Phosphor and Microsoft Fluent Emoji</a> (MIT license). Free to use on your cards.',
 sc_basic:'Basic',sc_badge:'Badges & labels',sc_bubble:'Speech bubbles',sc_frame:'Frames & borders',sc_line:'Lines & dividers',sc_decor:'Decor',
 bc_plain:'Plain & gradient',bc_pattern:'Patterns',bc_party:'Party',bc_season:'Holidays & seasons',bc_faith:'Faith & elegant',bc_abstract:'Abstract',bc_soft:'Soft & nature',bgPal:'Color sets',bgAngle:'Direction',bgScale:'Pattern size',
 xc_color:'Color filters',xc_light:'Light',xc_over:'Overlays',xc_texture:'Texture',xc_frame:'Frames',xc_basic:'Basic',fxAmt:'Strength',fxDensity:'How many',fxWidth:'Width',fxOff:'None',fxWvig:'White corners',auto:'Auto',own:'Pick',
 fc_sans:'Clean',fc_display:'Bold & display',fc_serif:'Classic serif',fc_script:'Script',fc_hand:'Handwritten',fc_cute:'Cute & fun',fc_retro:'Retro',fc_season:'Holiday',
 pEffect:'Text effect',pStrength:'Strength',pEffColor:'Effect colors',pGrad:'Gradient',pCurve:'Curve',pLineH:'Line height',pThick:'Thickness',pIOutline:'Sticker border',pFlip:'Flip'});
Object.assign(TX.tl,{dSearch:'Hanapin: puso, cake, krus, bulaklak…',dMore:'Ipakita pa',dLoading:'Naglo-load…',dNone:'Walang nahanap. Subukan ang ibang salita.',dFail:'Hindi ma-load. Tingnan ang connection at subukan ulit.',dResults:n=>n+' ang nahanap',
 pk_st:'Stickers',pk_ln:'Line icons',pk_so:'Solid icons',pkClassic:'Emoji at doodles',libCredit:'Ang icons at stickers ay mula sa <a href="lib/LICENSES.md" target="_blank" rel="noopener">Tabler, Phosphor at Microsoft Fluent Emoji</a> (MIT license). Libreng gamitin sa cards mo.',
 sc_basic:'Hugis',sc_badge:'Badge at label',sc_bubble:'Speech bubble',sc_frame:'Frame at border',sc_line:'Linya at divider',sc_decor:'Palamuti',
 bc_plain:'Plain at gradient',bc_pattern:'Pattern',bc_party:'Party',bc_season:'Pasko at okasyon',bc_faith:'Simbahan at elegante',bc_abstract:'Abstract',bc_soft:'Malambot at kalikasan',bgPal:'Color set',bgAngle:'Direksyon',bgScale:'Laki ng pattern',
 xc_color:'Color filter',xc_light:'Liwanag',xc_over:'Overlay',xc_texture:'Texture',xc_frame:'Frame',xc_basic:'Basic',fxAmt:'Lakas',fxDensity:'Dami',fxWidth:'Kapal',fxOff:'Wala',fxWvig:'Puting sulok',auto:'Auto',own:'Pumili',
 fc_sans:'Malinis',fc_display:'Bold at display',fc_serif:'Classic serif',fc_script:'Script',fc_hand:'Sulat-kamay',fc_cute:'Cute at masaya',fc_retro:'Retro',fc_season:'Holiday',
 pEffect:'Text effect',pStrength:'Lakas',pEffColor:'Kulay ng effect',pGrad:'Gradient',pCurve:'Kurba',pLineH:'Pagitan ng linya',pThick:'Kapal',pIOutline:'Sticker border',pFlip:'Baligtad'});
const t=k=>TX[LANG][k]!=null?TX[LANG][k]:TX.en[k];

/* ---------- images (kept in this browser with IndexedDB) ---------- */
const IMG={_meta:S.meta},DATA={},ORIG={};
const DB=(()=>{let p=null;const open=()=>p||(p=new Promise((ok,no)=>{try{const r=indexedDB.open('pagbati',1);r.onupgradeneeded=()=>r.result.createObjectStore('img');r.onsuccess=()=>ok(r.result);r.onerror=()=>no(r.error)}catch(e){no(e)}}));
  const run=(mode,fn)=>open().then(db=>new Promise((ok,no)=>{const tx=db.transaction('img',mode);const q=fn(tx.objectStore('img'));tx.oncomplete=()=>ok(q&&q.result);tx.onerror=()=>no(tx.error)}));
  return{get:k=>run('readonly',s=>s.get(k)),set:(k,v)=>run('readwrite',s=>s.put(v,k)),del:k=>run('readwrite',s=>s.delete(k)),keys:()=>run('readonly',s=>s.getAllKeys())}})();
const imgKeys=()=>Object.keys(IMG).filter(k=>k!=='_meta'&&IMG[k]);
function useImg(k,url){return new Promise(ok=>{if(!url){delete IMG[k];delete DATA[k];return ok()}const im=new Image();im.onload=()=>{IMG[k]=im;DATA[k]=url;ok()};im.onerror=()=>ok();im.src=url})}
function storeImg(k,url){DB.set(k,url).catch(()=>msg(t('imgBig')))}
async function loadStoredImages(){
  try{const old=JSON.parse(localStorage.getItem(OLDIMG)||'null');if(old){for(const k of ['p1','p2','logo'])if(old[k]){await DB.set(k,old[k]).catch(()=>{})}localStorage.removeItem(OLDIMG)}}catch(e){}
  try{const keys=await DB.keys();for(const k of keys){const v=await DB.get(k);if(typeof v!=='string')continue;if(/_orig$/.test(k))ORIG[k.replace(/_orig$/,'')]=v;else await useImg(k,v)}}catch(e){}
}

/* ---------- occasion, words and data for the card ---------- */
const occ=id=>{const o=OCC.find(o=>o.id===id)||OCC[0];if(o.id!=='board'||!S.bxOn||!S.bxStyle)return o;
  const b=BXS.find(x=>x.id===S.bxStyle);if(!b)return o;return Object.assign({},o,{g:b.g,v:b.v,lab:S.bxLab?{en:S.bxLab,tl:S.bxLab}:b.lab})};
const boardName=n=>S.occ==='board'&&n&&(S.pre||S.suf)?((S.pre?S.pre+' ':'')+n+(S.suf||'')):n;
/* message library: each occasion has Heartfelt, Fun and Short lists (data.js first, then messages.js) */
function greetList(tone,lang){const o=occ(S.occ),l=(lang||S.gmode)==='en'?'en':'tl',m=MORE[o.id]||{};const more=k=>((m[k]||{})[l])||[];
  if(tone==='fun')return((FUN[o.id]||{})[l]||[]).concat(more('fun'));
  if(tone==='short')return(SHORT[o.id]?[SHORT[o.id][l==='en'?1:0]]:[]).concat(more('short'));
  return[o.g[l]].concat(OCC_NEW(o.id)?more('formal').slice(1):more('formal'))}
const OCC_NEW=id=>!FUN[id]&&!SHORT[id]&&!!MORE[id];
const curTone=()=>{const t0=S.gtone||'formal';return t0!=='formal'&&!greetList(t0).length?'formal':t0};
const wrap=(i,n)=>((i%n)+n)%n;
function greetDefault(){const a=greetList(curTone());return a[wrap(S.gi||0,a.length)]}
/* Bible verses: the occasion's own verse first, then more from messages.js */
function verseList(){const o=occ(S.occ);return[o.v].concat(VX[o.id]||[])}
function verseCur(){const a=verseList(),vl=S.vmode==='en'?'en':'tl';const v=a[wrap(S.vi||0,a.length)];return v[vl]}
function defaultLabel(years){const o=occ(S.occ),gl=S.gmode==='en'?'en':'tl';let l=(o.lab&&o.lab[gl])||'';if(years)l=gl==='en'?l.replace(/Anniversary/i,t('th')(years)+' Anniversary'):l.replace(/Anibersaryo/i,'Ika-'+years+' Anibersaryo');return l}
function stickers(){const v=(S.stick||'auto');if(v==='none')return[];const str=v==='own'?(S.stickTxt||''):(STICK[S.occ]||'');
  return Array.from(str.replace(/\s+/g,'')).reduce((a,ch)=>{if(/\p{Extended_Pictographic}|\u200d/u.test(ch)&&!/\uFE0F/.test(ch)||ch==='\u200d')a.push(ch);else if(a.length&&/[\uFE0F\u200d]|\p{Emoji_Modifier}/u.test(ch))a[a.length-1]+=ch;return a},[]).slice(0,6)}
function firstSentence(s){s=String(s||'').trim();const m=s.match(/^[\s\S]{12,150}?[.!?](?=\s|$)/);if(m)return m[0];if(s.length<=130)return s;return s.slice(0,120).replace(/\s+\S*$/,'')+'…'}
function photoCount(){return IMG.p3?3:IMG.p2?2:1}
function dataFor(p){
  const o=occ(S.occ);const vl=S.vmode==='en'?'en':'tl';
  const nm=p?(p.nick||p.name):S.name;
  let years=0;if(S.occ==='anniv'&&p&&p.date&&p.date.y)years=nextDate(p.date).getFullYear()-p.date.y;
  const raw=S.greet||greetDefault();const msg_=greetFor(p,raw);const sp=splitGreet(raw,p);
  const body=sp.lab?fillName(sp.body,p):msg_;
  const vc=verseCur();const verse=S.vmode==='none'?'':(S.verse||vc[0]),ref=S.vmode==='none'?'':(S.ref||vc[1]);
  const sub=p?subFor(p):S.sub;const label=S.label||defaultLabel(years);
  const now=new Date();const issue=(sub||now.toLocaleDateString(S.gmode==='en'?'en-PH':'fil-PH',{month:'long',year:'numeric'})).toUpperCase();
  const lw=String(label).trim().split(/\s+/),lab1=lw.length>1?lw[0]:label,lab2=lw.length>1?lw.slice(1).join(' '):'';
  return{label,lab1,lab2,labelLow:label.toLocaleLowerCase(),name:boardName(nm||''),sub,msg:msg_,body,short:S.ps||firstSentence(body),ps:S.ps,verse,ref,from:S.from,fromby:S.from?'\u2014 '+S.from:'',org:S.org,issue,
    emoji:stickers(),n:photoCount(),hasVerse:!!verse,hasFrom:!!S.from,hasOrg:!!S.org,hasLogo:!!IMG.logo,credit:S.credit}}
function fillName(s,p){let years='';if(S.occ==='anniv'&&p&&p.date&&p.date.y){years=t('th')(nextDate(p.date).getFullYear()-p.date.y)+' '}
  const nm=p?(p.nick||p.name):S.name;return String(s||'').replace(/\{name\}/g,nm||'').replace(/\{years\}/g,years).replace(/\s+,/g,',').replace(/ +/g,' ').trim()}
function splitGreet(raw,p){raw=String(raw||'');const m=raw.match(/^([^!.?\n]{1,50}?)[,\s]+\{name\}\s*([!.?])\s*([\s\S]*)$/);if(m&&m[1].trim()&&m[3].trim())return{lab:m[1].trim(),body:m[3].trim()};return{lab:null,body:raw}}
function greetFor(p,body){return fillName(body!=null?body:(S.greet||greetDefault()),p)}

/* ---------- documents: Simple builds from a template; Creative keeps its own copy ---------- */
function tplList(){return R.orderFor(S.occ)}
function tplId(){const l=tplList();return S.tpl&&l.some(x=>x.id===S.tpl)?S.tpl:l[0].id}
function tplObj(){return R.TPL.find(x=>x.id===tplId())}
function simpleDoc(size,D,tid,pal){const[W,H]=SIZES[size];const T=R.TPL.find(x=>x.id===(tid||tplId()));const pals=T.pals;const doc=R.build(T.id,W,H,D,pals[(pal==null?S.pal:pal)%pals.length]);
  if(!tid){const ov=((S.ov[size]||{})[T.id])||{};doc.layers.forEach(L=>{const o=ov[L.id];if(o)Object.assign(L,o)})}return doc}
function ensureCdoc(size){if(!S.cdoc[size]){const d=simpleDoc(size,dataFor(curP()));d.layers.forEach(L=>{if(!L.id)L.id=uid()});S.cdoc[size]=clone(d);markBase(size,d)}return S.cdoc[size]}
/* Simple to Creative: Creative starts from what Simple shows. If the Simple design changed since the Creative copy was made
   (template, colors, moved or resized parts, stickers, photos), rebuild it from Simple and keep what was added in Creative. */
const CB=()=>S.cbase||(S.cbase={});
const simpleSig=size=>JSON.stringify(simpleDoc(size,dataFor(curP())));
const isAdded=id=>/^n[0-9a-z]{10,}$/.test(id||'');
function markBase(size,d){CB()[size]={sig:simpleSig(size),ids:d.layers.map(L=>L.id),bg:JSON.stringify(d.bg||null),fx:JSON.stringify(d.fx||null)}}
function syncFromSimple(){Object.keys(S.cdoc).forEach(size=>{const old=S.cdoc[size],b=CB()[size];if(!old)return;if(b&&b.sig===simpleSig(size))return;
  const ids=b?new Set(b.ids):null;const extra=old.layers.filter(L=>ids?!ids.has(L.id):isAdded(L.id));
  const d=clone(simpleDoc(size,dataFor(curP())));d.layers.forEach(L=>{if(!L.id)L.id=uid()});
  const keepBg=b?JSON.stringify(old.bg||null)!==b.bg:false,keepFx=b?JSON.stringify(old.fx||null)!==b.fx:false;
  const base={sig:simpleSig(size),ids:d.layers.map(L=>L.id),bg:JSON.stringify(d.bg||null),fx:JSON.stringify(d.fx||null)};
  if(keepBg)d.bg=old.bg;if(keepFx)d.fx=old.fx;d.layers=d.layers.concat(clone(extra));S.cdoc[size]=d;CB()[size]=base})}
function settleBase(){Object.keys(S.cdoc).forEach(size=>{const b=CB()[size];if(b)b.sig=simpleSig(size);else if(S.cdoc[size]){const d=S.cdoc[size];CB()[size]={sig:simpleSig(size),ids:d.layers.filter(L=>!isAdded(L.id)).map(L=>L.id),bg:JSON.stringify(d.bg||null),fx:JSON.stringify(d.fx||null)}}})}
function docFor(size,D,forExport){if(S.mode==='creative'){if(S.cdoc[size])return S.cdoc[size];if(!forExport)return ensureCdoc(size)}return simpleDoc(size,D)}

/* ---------- undo ---------- */
const UNDO=[],REDO=[];
const hstate=()=>JSON.stringify({ov:S.ov,cdoc:S.cdoc,tpl:S.tpl,pal:S.pal});
function commit(before){if(before&&before!==hstate()){UNDO.push(before);if(UNDO.length>60)UNDO.shift();REDO.length=0}updHist();save()}
function act(fn){const b=hstate();fn();commit(b);draw();refreshPanels()}
function restoreH(s){const o=JSON.parse(s);S.ov=o.ov;S.cdoc=o.cdoc;S.tpl=o.tpl;S.pal=o.pal;if(sel&&!layerById(sel,true))sel=null;save();draw();refreshPanels();buildTpls();thumbsSoon()}
function undo(){if(!UNDO.length)return;REDO.push(hstate());restoreH(UNDO.pop());updHist()}
function redo(){if(!REDO.length)return;UNDO.push(hstate());restoreH(REDO.pop());updHist()}
function updHist(){$('undo').disabled=!UNDO.length;$('redo').disabled=!REDO.length}
$('undo').onclick=undo;$('redo').onclick=redo;

/* ---------- drawing the preview ---------- */
const cv=$('card'),cctx=cv.getContext('2d'),ov=$('ov'),selEl=$('sel');
let doc=null,D=null,sel=null,pan=false,op=null,raf=0;
const WH=()=>SIZES[S.size];
const U=()=>Math.min(...WH());
function draw(){if(raf)return;raf=requestAnimationFrame(paint)}
function paint(){raf=0;const[W,H]=WH();if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}
  D=dataFor(curP());doc=docFor(S.size,D);R.renderDoc(cctx,doc,W,H,D,IMG,{preview:true,addPhoto:t('addPhoto'),cutHint:t('cutHint')});placeSel()}
function layerById(id,fromState){if(fromState){const d=S.mode==='creative'?S.cdoc[S.size]:null;return d?d.layers.find(l=>l.id===id):true}if(!doc)return null;return doc.layers.find(l=>l.id===id)}
function scaleK(){return cv.getBoundingClientRect().width/WH()[0]}
function placeSel(){const L=sel&&layerById(sel);if(!L||L.hidden){selEl.hidden=true;return}const k=scaleK();selEl.hidden=false;
  selEl.style.left=L.x*k+'px';selEl.style.top=L.y*k+'px';selEl.style.width=Math.max(8,L.w*k)+'px';selEl.style.height=Math.max(8,L.h*k)+'px';selEl.style.transform='translate(-50%,-50%) rotate('+(L.rot||0)+'deg)';
  const cw=L.w*k,ch=L.h*k,cr=cv.getBoundingClientRect(),ex=L.x*k-cw/2<14||L.x*k+cw/2>cr.width-14||L.y*k-ch/2<14||L.y*k+ch/2>cr.height-14;
  selEl.className='sel'+(pan?' pan':'')+(L.lock?' lock':'')+(L.type==='icon'?' noside':'')+(ex&&!L.rot?' inset':'')}
window.addEventListener('resize',placeSel);

/* changing one layer: Simple keeps the change as an override of the template; Creative changes the layer itself */
function patch(id,p){if(S.mode==='creative'){const d=ensureCdoc(S.size);const L=d.layers.find(l=>l.id===id);if(L)Object.assign(L,p)}
  else{const tid=tplId();const a=S.ov[S.size]||(S.ov[S.size]={});const b=a[tid]||(a[tid]={});b[id]=Object.assign(b[id]||{},p)}
  const L=layerById(id);if(L)Object.assign(L,p)}
function patchAct(id,p){act(()=>patch(id,p))}

/* ---------- pointer: tap to select, drag to move, handles to resize and turn, pinch, double-tap to move the photo inside ---------- */
const ptrs=new Map();
function toCard(e){const r=cv.getBoundingClientRect();const[W,H]=WH();return[(e.clientX-r.left)/r.width*W,(e.clientY-r.top)/r.height*H]}
function localPt(L,px,py){const a=-(L.rot||0)*Math.PI/180;const dx=px-L.x,dy=py-L.y;return[dx*Math.cos(a)-dy*Math.sin(a),dx*Math.sin(a)+dy*Math.cos(a)]}
function selectable(L){if(L.hidden)return false;if(L.type==='shape'&&(L.k==='scrim'||L.k==='barcode'))return S.mode==='creative';if(L.type==='text'&&!String(R.resolve(L.text,D)).trim())return false;if(L.type==='photo'&&L.img==='logo'&&!IMG.logo)return false;return true}
function hit(px,py){if(!doc)return null;const pad=U()*.008;for(const allowLocked of [false,true])for(let i=doc.layers.length-1;i>=0;i--){const L=doc.layers[i];if(!selectable(L)||(!allowLocked&&L.lock))continue;const[lx,ly]=localPt(L,px,py);if(Math.abs(lx)<=L.w/2+pad&&Math.abs(ly)<=L.h/2+pad)return L}return null}
function innerWH(L){if(L.pop&&L.shape!=='cut'&&R.cutOf(IMG,L.img))return[L.w,L.h*(1+R.POPX)];if(L.shape==='polaroid'||L.shape==='snap'){const b=Math.min(L.w,L.h)*.06;return[L.w-b*2,L.shape==='polaroid'?L.h-b-Math.min(L.w,L.h)*.2:L.h-b*2]}return[L.w,L.h]}
function cropOf(L){const im=IMG[L.img];if(!im)return null;const[iw,ih]=innerWH(L);const[W,H]=WH();return R.cropFor(im,iw,ih,L.crop,Object.assign({full:iw*ih>W*H*.5},S.meta[L.img]))}
const isFull=L=>L.type==='photo'&&L.w>=WH()[0]*.97&&L.h>=WH()[1]*.97;
function snapL(L){return{x:L.x,y:L.y,w:L.w,h:L.h,rot:L.rot||0,fs:L.fs,crop:L.type==='photo'?cropOf(L):null}}
function setSel(id){if(id!==sel){sel=id;pan=false}placeSel();buildCtx();if(S.mode==='creative'){buildProps();buildLayers()}}
let lastTap={id:null,t:0};
ov.addEventListener('pointerdown',e=>{
  if(e.button>0)return;const p=toCard(e);ptrs.set(e.pointerId,p);
  try{ov.setPointerCapture(e.pointerId)}catch(_){}
  if(ptrs.size===2&&sel){const L=layerById(sel);if(!L)return;const[a,b]=[...ptrs.values()];
    op={kind:'pinch',id:sel,s:snapL(L),d0:Math.hypot(a[0]-b[0],a[1]-b[1])||1,a0:Math.atan2(b[1]-a[1],b[0]-a[0]),before:op?op.before:hstate(),moved:true,pan:(pan||isFull(L))&&L.type==='photo'&&!!IMG[L.img]};e.preventDefault();return}
  if(ptrs.size>2)return;
  const h=e.target&&e.target.dataset&&e.target.dataset.h;
  if(h&&sel){const L=layerById(sel);if(!L)return;op={kind:h,id:sel,s:snapL(L),p0:p,before:hstate(),moved:false};e.preventDefault();return}
  const L=hit(p[0],p[1]);
  if(!L){op=null;if(sel)setSel(null);return}
  const was=L.id===sel;if(!was)setSel(L.id);
  let kind='move';if(L.type==='photo'&&IMG[L.img]&&(pan||isFull(L)))kind='pan';if(L.lock)kind='none';
  op={kind,id:L.id,s:snapL(L),p0:p,before:hstate(),moved:false,was};e.preventDefault()});
ov.addEventListener('pointermove',e=>{
  if(!ptrs.has(e.pointerId)){if(e.pointerType==='mouse'&&!op){const p=toCard(e);ov.classList.toggle('hov',!!hit(p[0],p[1]))}return}
  const p=toCard(e);ptrs.set(e.pointerId,p);if(!op)return;
  const L=layerById(op.id);if(!L)return;const s=op.s,u=U();
  if(op.kind==='pinch'){if(ptrs.size<2)return;const[a,b]=[...ptrs.values()];const f=Math.hypot(a[0]-b[0],a[1]-b[1])/op.d0;const ang=Math.atan2(b[1]-a[1],b[0]-a[0]);
    if(op.pan){patch(op.id,{crop:{z:clamp(s.crop.z*f,1,6),cx:s.crop.cx,cy:s.crop.cy}})}
    else{const q={w:Math.max(u*.03,s.w*f),h:Math.max(u*.03,s.h*f),rot:Math.round((s.rot+(ang-op.a0)*180/Math.PI)*10)/10};if(s.fs)q.fs=s.fs*f;patch(op.id,q)}
    draw();return}
  const dx=p[0]-op.p0[0],dy=p[1]-op.p0[1];
  if(!op.moved){if(Math.hypot(dx,dy)*scaleK()<4)return;op.moved=true}
  const[W,H]=WH();const thr=u*.014;
  if(op.kind==='move'){let nx=s.x+dx,ny=s.y+dy;let gx=null,gy=null;
    if(Math.abs(nx-W/2)<thr){nx=W/2;gx=W/2}if(Math.abs(ny-H/2)<thr){ny=H/2;gy=H/2}
    showGuides(gx,gy);patch(op.id,{x:Math.round(nx),y:Math.round(ny)})}
  else if(op.kind==='pan'){const c=s.crop;if(!c)return;const a=-(s.rot)*Math.PI/180;let lx=dx*Math.cos(a)-dy*Math.sin(a),ly=dx*Math.sin(a)+dy*Math.cos(a);if(L.fl)lx=-lx;
    patch(op.id,{crop:{z:c.z,cx:c.cx-lx/c.dw,cy:c.cy-ly/c.dh}})}
  else if(op.kind==='rot'){const a0=Math.atan2(op.p0[1]-s.y,op.p0[0]-s.x),a1=Math.atan2(p[1]-s.y,p[0]-s.x);let r=s.rot+(a1-a0)*180/Math.PI;r=((r+180)%360+360)%360-180;
    for(const sn of [-180,-90,0,90,180,-135,-45,45,135])if(Math.abs(r-sn)<4)r=sn;patch(op.id,{rot:Math.round(r*10)/10})}
  else if(op.kind==='e'||op.kind==='s'){const[lx,ly]=localPt(Object.assign({},L,{x:s.x,y:s.y,rot:s.rot}),p[0],p[1]);
    if(op.kind==='e')patch(op.id,{w:Math.max(u*.03,Math.abs(lx)*2)});else patch(op.id,{h:Math.max(u*.03,Math.abs(ly)*2)})}
  else if(op.kind==='nw'||op.kind==='ne'||op.kind==='sw'||op.kind==='se'){const d0=Math.hypot(op.p0[0]-s.x,op.p0[1]-s.y)||1,d1=Math.hypot(p[0]-s.x,p[1]-s.y);const f=Math.max(.05,d1/d0);
    const q={w:Math.max(u*.03,s.w*f),h:Math.max(u*.03,s.h*f)};if(s.fs)q.fs=s.fs*f;patch(op.id,q)}
  draw();e.preventDefault()});
function endPtr(e){ptrs.delete(e.pointerId);if(!op)return;if(op.kind==='pinch'&&ptrs.size>0)return;
  const o=op;op=null;showGuides(null,null);
  if(!o.moved){const L=layerById(o.id);const now=Date.now();const dbl=lastTap.id===o.id&&now-lastTap.t<380;lastTap={id:o.id,t:now};if(L)tapLayer(L,o.was,dbl)}
  else{commit(o.before);refreshPanels()}}
ov.addEventListener('pointerup',endPtr);ov.addEventListener('pointercancel',endPtr);
function tapLayer(L,was,dbl){
  if(L.type==='photo'&&!IMG[L.img]){pickFor(L.img);return}
  if(L.type==='photo'&&dbl&&L.img!=='logo'){pan=!pan;placeSel();buildCtx();return}
  if(L.type==='text'&&(was||dbl))editText(L)}
ov.addEventListener('dblclick',e=>e.preventDefault());
let wheelB=null,wheelT=0;
ov.addEventListener('wheel',e=>{const L=sel&&layerById(sel);if(!L||L.type!=='photo'||!IMG[L.img])return;const p=toCard(e);const[lx,ly]=localPt(L,p[0],p[1]);if(Math.abs(lx)>L.w/2||Math.abs(ly)>L.h/2)return;
  e.preventDefault();if(!wheelB)wheelB=hstate();const c=cropOf(L);patch(L.id,{crop:{z:clamp(c.z*Math.pow(1.0018,-e.deltaY),1,6),cx:c.cx,cy:c.cy}});draw();clearTimeout(wheelT);wheelT=setTimeout(()=>{commit(wheelB);wheelB=null;buildCtx()},450)},{passive:false});
const gv=$('gv'),gh=$('gh');
function showGuides(x,y){const k=scaleK();gv.hidden=x==null;gh.hidden=y==null;if(x!=null)gv.style.left=x*k+'px';if(y!=null)gh.style.top=y*k+'px'}
ov.addEventListener('dragover',e=>{e.preventDefault()});
ov.addEventListener('drop',e=>{e.preventDefault();const f=e.dataTransfer&&e.dataTransfer.files[0];if(!f)return;const p=toCard(e);const L=hit(p[0],p[1]);
  if(L&&L.type==='photo')loadFile(L.img,f);else if(S.mode==='creative')addPhotoFromFile(f);else loadFile('p1',f)});
document.addEventListener('keydown',e=>{const tg=e.target;if(tg&&(/^(INPUT|TEXTAREA|SELECT)$/.test(tg.tagName)||tg.isContentEditable))return;
  if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='z'){e.preventDefault();e.shiftKey?redo():undo();return}
  if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='y'){e.preventDefault();redo();return}
  if(!sel)return;const L=layerById(sel);if(!L)return;
  if(e.key==='Escape'){if(pan){pan=false;placeSel();buildCtx()}else setSel(null);return}
  if((e.key==='Delete'||e.key==='Backspace')&&S.mode==='creative'){e.preventDefault();delLayer(sel);return}
  if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='d'&&S.mode==='creative'){e.preventDefault();dupLayer(sel);return}
  const st=e.shiftKey?U()*.02:U()*.003;const mv={ArrowLeft:[-st,0],ArrowRight:[st,0],ArrowUp:[0,-st],ArrowDown:[0,st]}[e.key];
  if(mv&&!L.lock){e.preventDefault();patchAct(sel,{x:L.x+mv[0],y:L.y+mv[1]})}});

/* ---------- the bar under the card for the selected thing ---------- */
function layerName(L){if(L.type==='photo')return L.img==='logo'?t('wLogo'):t('wPhoto');if(L.type==='text'){const s=String(R.resolve(L.text,D||{})).replace(/\s+/g,' ').trim();return s.length>26?s.slice(0,25)+'…':s||t('wText')}
  if(L.type==='icon')return L.lib?L.lib.n.replace(/-/g,' '):(L.emo||'')+' '+t('wIcon');return t('wShape')}
function ctxBtn(c,label,fn,pressed){const b=document.createElement('button');b.type='button';b.textContent=label;b.onclick=fn;if(pressed!=null)b.setAttribute('aria-pressed',pressed?'true':'false');c.appendChild(b);return b}
function buildCtx(){const c=$('ctx');c.innerHTML='';const L=sel&&layerById(sel);if(!L){c.hidden=true;return}c.hidden=false;
  const w=document.createElement('p');w.className='what';w.textContent=pan?t('hPan'):(L.type==='photo'&&!IMG[L.img]&&L.img!=='logo'?t('hEmpty'):layerName(L));c.appendChild(w);
  if(L.type==='photo'&&!pan&&!isFull(L)){ctxBtn(c,t('cSmaller'),()=>sizePhoto(L.id,1/1.15));ctxBtn(c,t('cBigger'),()=>sizePhoto(L.id,1.15));ctxBtn(c,t('cMax'),()=>sizePhoto(L.id,0))}
  if(L.type==='photo'){
    if(L.img==='logo'){ctxBtn(c,t('cChange'),()=>pickFor('logo'))}
    else{ctxBtn(c,IMG[L.img]?t('cChange'):t('cAdd'),()=>pickFor(L.img));
      if(IMG[L.img]){ctxBtn(c,pan?t('cDone'):t('cAdjust'),()=>{pan=!pan;placeSel();buildCtx()},pan);
        if(pan){const z=document.createElement('label');z.className='zoom';const cr=cropOf(L);z.innerHTML='<span>'+t('cZoom')+'</span>';const r=document.createElement('input');r.type='range';r.min=1;r.max=5;r.step=.01;r.value=cr?cr.z:1;let b=null;
          r.oninput=()=>{if(!b)b=hstate();const L2=layerById(sel);const c2=cropOf(L2);patch(L2.id,{crop:{z:+r.value,cx:c2.cx,cy:c2.cy}});draw()};r.onchange=()=>{commit(b);b=null};z.appendChild(r);c.appendChild(z)}
        ctxBtn(c,t('cFace'),()=>faceFocus(L.id,L.img));ctxBtn(c,t('cRot'),()=>rotImg(L.img));ctxBtn(c,t('cMirror'),()=>patchAct(L.id,{fl:!L.fl}),!!L.fl);
        ctxBtn(c,ORIG[L.img]?t('cRestore'):t('cErase'),()=>ORIG[L.img]?restoreBg(L.img):eraseBg(L.img));ctxBtn(c,t('cHand'),()=>handErase(L.img))}}}
  if(L.type==='text'){ctxBtn(c,'✏️ '+t('cEdit'),()=>editText(L));ctxBtn(c,'A−',()=>patchAct(L.id,{fs:L.fs*.9,h:L.h*.9,w:L.w*.95}));ctxBtn(c,'A+',()=>patchAct(L.id,{fs:L.fs*1.1,h:L.h*1.1,w:L.w*1.05}))}
  if(S.mode==='simple'){ctxBtn(c,t('cHide'),()=>{patchAct(L.id,{hidden:true});setSel(null)});ctxBtn(c,t('cReset'),()=>resetLayer(L.id))}
  else{ctxBtn(c,t('cDup'),()=>dupLayer(L.id));ctxBtn(c,t('cFront'),()=>orderLayer(L.id,'front'));ctxBtn(c,'🗑 '+t('cDel'),()=>delLayer(L.id))}}
/* photo size: grow or shrink the photo together with its frame, keeping it on the card; f=0 makes it as big as fits */
function sizePhoto(id,f){const L=layerById(id);if(!L)return;const[W,H]=WH();const u=U();const a=(L.rot||0)*Math.PI/180,ca=Math.abs(Math.cos(a)),sa=Math.abs(Math.sin(a));
  const ex=(L.bw||0)+(L.ring||0)*1.7+(L.ol?L.ol*Math.min(L.w,L.h):0),ow=L.w+ex*2,oh=L.h+ex*2;const bw=ow*ca+oh*sa,bh=ow*sa+oh*ca,m=u*.03;const fit=Math.min((W-m*2)/bw,(H-m*2)/bh);
  let k=f?f:fit;if(f>1)k=Math.min(k,Math.max(1,fit));k=Math.max(k,(u*.08)/Math.min(L.w,L.h));
  const w=L.w*k,h=L.h*k,ew=(bw*k)/2,eh=(bh*k)/2;const q={w:Math.round(w),h:Math.round(h)};
  q.x=Math.round(ew*2>=W?W/2:clamp(L.x,ew+m*(ew*2+m*2<=W?1:0),W-ew-m*(ew*2+m*2<=W?1:0)));q.y=Math.round(eh*2>=H?H/2:clamp(L.y,eh+m*(eh*2+m*2<=H?1:0),H-eh-m*(eh*2+m*2<=H?1:0)));
  if(L.bw)q.bw=L.bw*k;if(L.ring)q.ring=L.ring*k;patchAct(id,q);placeSel()}
function resetLayer(id){act(()=>{const a=(S.ov[S.size]||{})[tplId()];if(a)delete a[id]});pan=false;buildCtx()}
const FIELD={name:'name',sub:'sub',label:'label',lab1:'label',lab2:'label',labelLow:'label',msg:'greet',body:'greet',short:null,ps:'ps',verse:'verse',ref:'ref',from:'from',fromby:'from',org:'org',issue:'sub'};
function fieldsOf(L){const out=[];String(L.text||'').replace(/\{(\w+)\}/g,(m,k)=>{let f=FIELD[k];if(k==='short')f=S.ps?'ps':'greet';if(f&&out.indexOf(f)<0)out.push(f);return m});return out}
function editText(L){if(S.mode==='creative'){buildProps();const ta=$('props').querySelector('textarea,input[type=text]');if(ta){$('props').scrollIntoView({behavior:'smooth',block:'center'});setTimeout(()=>ta.focus({preventScroll:true}),350)}return}
  let f=fieldsOf(L)[0];if(!f)return;if(f==='name'&&S.many)f='list';const el=$(f);if(!el)return;el.scrollIntoView({behavior:'smooth',block:'center'});setTimeout(()=>{el.focus({preventScroll:true});try{el.select()}catch(e){}},350)}

/* ---------- Creative: add, order, duplicate, delete ---------- */
function addLayer(L){act(()=>{const d=ensureCdoc(S.size);L.id=L.id||uid();d.layers.push(L)});setSel(L.id)}
function dupLayer(id){const d=ensureCdoc(S.size);const L=d.layers.find(l=>l.id===id);if(!L)return;const n=clone(L);n.id=uid();n.x+=U()*.03;n.y+=U()*.03;n.lock=false;
  act(()=>{d.layers.splice(d.layers.indexOf(L)+1,0,n)});setSel(n.id)}
function delLayer(id){const d=ensureCdoc(S.size);act(()=>{d.layers=d.layers.filter(l=>l.id!==id)});setSel(null)}
function orderLayer(id,how){const d=ensureCdoc(S.size);const i=d.layers.findIndex(l=>l.id===id);if(i<0)return;act(()=>{const[L]=d.layers.splice(i,1);
  const j=how==='front'?d.layers.length:how==='back'?0:how==='fwd'?Math.min(d.layers.length,i+1):Math.max(0,i-1);d.layers.splice(j,0,L)});buildLayers()}
function bgColors(){const b=(doc&&doc.bg)||{};return[b.c1||'#ffffff',b.c2||b.c1||'#e3c786',b.c3||b.c2||'#8a6516']}
function addText(){const[W,H]=WH(),u=U();const c=bgColors();addLayer({type:'text',text:t('newText'),font:'Outfit',fw:700,fs:u*.075,col:R.inkOn(c[0]),al:'center',lh:1.15,x:W/2,y:H/2,w:W*.72,h:u*.18,rot:0});
  setTimeout(()=>{const ta=$('props').querySelector('textarea');if(ta){ta.focus();ta.select()}},60)}
function addIcon(o){const[W,H]=WH(),u=U();const c=bgColors();const ink=R.lum(c[0])>.6?(R.lum(c[2])<.6?c[2]:'#1d1a16'):'#ffffff';const sz=o.lib&&o.lib.k==='col'?u*.2:u*.16;
  addLayer(Object.assign({type:'icon',x:W/2+(Math.random()-.5)*u*.2,y:H/2+(Math.random()-.5)*u*.2,w:sz,h:sz,rot:0},o.lib?{lib:{p:o.lib.p,n:o.lib.n,k:o.lib.k,vb:o.lib.vb,d:o.lib.d},col:o.lib.k==='col'?null:ink}:o.emo?{emo:o.emo}:{ic:o.ic,col:ink,sw:1.8}))}
function shapeDefaults(k){const[W,H]=WH(),u=U();const c=bgColors();const acc=R.lum(c[1])>.85?c[2]:c[1];const base={type:'shape',k,x:W/2,y:H/2,w:u*.3,h:u*.3,rot:0,fill:acc};
  if(k==='line')Object.assign(base,{w:u*.4,h:Math.max(3,u*.008),fill:c[2]});if(k==='banner')Object.assign(base,{w:u*.6,h:u*.13});if(k==='tape')Object.assign(base,{w:u*.28,h:u*.07,fill:R.alpha('#ffffff',.6),rot:-8});
  if(k==='note')Object.assign(base,{fill:'#fff3a8',rot:3});if(k==='wave')Object.assign(base,{w:u*.4,h:u*.06,stroke:acc,sw:u*.012});if(k==='scrim')Object.assign(base,{x:W/2,y:H*.75,w:W,h:H*.5,fill:'#000000'});
  if(k==='barcode')Object.assign(base,{w:u*.2,h:u*.07,fill:R.inkOn(c[0])});if(k==='round')base.r=.12;
  const ink=R.inkOn(c[0]),def=PBX.SHP[k];
  if(def&&def.ln){if(/^f/.test(k))Object.assign(base,{w:u*.55,h:u*.55,fill:acc,sw:u*.012});else Object.assign(base,{w:u*.5,h:u*.07,fill:acc,sw:u*.008})}
  if(k==='fPola')Object.assign(base,{w:u*.45,h:u*.54,fill:'#ffffff',ssh:1});if(k==='fFilm')Object.assign(base,{w:u*.7,h:u*.3,fill:'#1d1a16'});
  if(/^(bub|bubO|think|shout)$/.test(k))Object.assign(base,{w:u*.42,h:u*.32,fill:'#ffffff',stroke:ink,sw:u*.008});
  if(/^(ribbon|label|ticket|tag|flag)$/.test(k))Object.assign(base,{w:u*.5,h:u*.15});if(k==='stamp')Object.assign(base,{w:u*.32,h:u*.4,fill:'#ffffff',ssh:1});if(k==='pill')Object.assign(base,{w:u*.45,h:u*.16});
  if(k==='rosette')Object.assign(base,{w:u*.3,h:u*.4});if(/^(bunting|lights)$/.test(k))Object.assign(base,{w:u*.75,h:u*.18,fill:acc});if(k==='swash')Object.assign(base,{w:u*.5,h:u*.22});if(/^(laurel|parol|balloons|confetti|sparks|hearts)$/.test(k))Object.assign(base,{w:u*.36,h:u*.36});if(k==='balloon')Object.assign(base,{w:u*.2,h:u*.36});if(k==='gift')Object.assign(base,{w:u*.24,h:u*.28,fill2:'#ffd23f'});if(k==='curl')Object.assign(base,{w:u*.1,h:u*.42});if(k==='cake')Object.assign(base,{w:u*.36,h:u*.42,fill:ink,fill2:'#ffb703'});if(k==='dotspray')Object.assign(base,{w:u*.5,h:u*.3});
  if(k==='para'||k==='trap'||k==='arrow'||k==='chev')Object.assign(base,{w:u*.38,h:u*.24});
  return base}
function addPhotoFromFile(f){const k='u'+Date.now().toString(36);loadFile(k,f,true)}

/* ---------- Creative: fonts, text styles and more settings for icons and shapes ---------- */
let fontOpen=false,fontCat=null;
const FONT_CATS=['sans','display','serif','script','hand','cute','retro','season'];
function fontList(){const a=(PBX.LIB.fonts||[]).slice();R.FONTS.forEach(f=>{if(!a.find(e=>e[0]===f))a.push([f,'sans','g'])});return a}
function fwFor(f,cur){const w=PBX.fontWeights(f);const e=fontList().find(x=>x[0]===f);if(e&&e[2]==='g')return/Anton|Archivo|Bebas|Great Vibes|Pacifico|Shrikhand|Permanent|Instrument|DM Serif|Bangers/.test(f)?400:(cur>=700?cur:700);return w.indexOf(700)>=0?(cur>=700?cur:700):400}
let fontFor=null;
function fontPicker(box,L,setA){if(fontFor!==L.id){fontFor=L.id;fontOpen=false;fontCat=null}const fl=fontList();const cur=fl.find(e=>e[0]===L.font);if(!fontCat)fontCat=cur?cur[1]:'sans';
  const b=document.createElement('button');b.type='button';b.className='fontbtn';b.textContent=(L.font||'Outfit')+'  ▾';b.style.fontFamily='"'+(L.font||'Outfit')+'",system-ui';b.setAttribute('aria-expanded',String(fontOpen));b.onclick=()=>{fontOpen=!fontOpen;buildProps()};prow(box,t('pFont'),b);
  if(!fontOpen)return;const pan=document.createElement('div');pan.className='fontpan';
  pan.appendChild(chipRow(FONT_CATS.filter(c=>fl.some(e=>e[1]===c)).map(c=>[c,t('fc_'+c)]),fontCat,c=>{fontCat=c;buildProps()}));
  const g=document.createElement('div');g.className='fontlist';fl.filter(e=>e[1]===fontCat).forEach(([f])=>{PBX.font(f);const o=document.createElement('button');o.type='button';o.textContent=f;o.style.fontFamily='"'+f+'",system-ui';o.setAttribute('aria-pressed',String(f===L.font));
    o.onclick=()=>{setA({font:f,fw:fwFor(f,L.fw||400),it:0})};g.appendChild(o)});pan.appendChild(g);box.appendChild(pan)}
const TE_NAMES={shadow:['Shadow','Anino'],lift:['Lift','Angat'],hard:['Drop','Drop'],long:['Long shadow','Mahabang anino'],extrude:['3D','3D'],outline:['Thick outline','Makapal na outline'],double:['Double outline','Dobleng outline'],sticker:['Sticker','Sticker'],hollow:['Hollow','Butas'],splice:['Splice','Splice'],stack:['Stack','Patong'],retro:['Retro','Retro'],echo:['Echo','Echo'],glitch:['Glitch','Glitch'],neon:['Neon','Neon'],glow:['Glow','Liwanag'],emboss:['Emboss','Emboss']};
function textExtras(box,L,set,setA,u){const te=L.te||null;const dark=R.lum(/^#[0-9a-f]{6}$/i.test(L.col||'')?L.col:'#000000')<.5;const tb=dark?'#f3efe6':'#2a2622';
  const h=flabel(t('pEffect'));h.style.marginTop='12px';box.appendChild(h);
  const g=document.createElement('div');g.className='grid tegrid';
  [null].concat(PBX.TE).forEach(k=>{const b=document.createElement('button');b.type='button';const nm=k?lab(TE_NAMES[k]):t('none');b.title=nm;b.setAttribute('aria-label',nm);b.setAttribute('aria-pressed',String((te?te.k:null)===k));
    const c=document.createElement('canvas');c.width=120;c.height=72;const x=c.getContext('2d');x.fillStyle=tb;x.fillRect(0,0,120,72);
    try{R.drawLayer(x,{type:'text',text:'Aa',font:L.font||'Outfit',fw:L.fw||700,it:L.it,fs:44,col:L.col||'#000000',al:'center',lh:1,x:60,y:36,w:110,h:62,rot:0,te:k?{k}:null},{},{},{})}catch(e){}
    b.appendChild(c);const s=document.createElement('span');s.textContent=nm;b.appendChild(s);b.onclick=()=>setA({te:k?{k,a:1}:null});g.appendChild(b)});box.appendChild(g);
  if(te&&te.k){const dc=PBX.teDefaults(te.k,L.col||'#000000');prow(box,t('pStrength'),slider(.3,2,.05,te.a==null?1:te.a,v=>set({te:Object.assign({},L.te,{a:v})})));
    if(dc.length){const cr=document.createElement('div');cr.className='seg';cr.appendChild(colorIn(te.c||dc[0],v=>set({te:Object.assign({},L.te,{c:v})})));if(dc.length>1)cr.appendChild(colorIn(te.c2||dc[1],v=>set({te:Object.assign({},L.te,{c2:v})})));prow(box,t('pEffColor'),cr)}}
  const gr=document.createElement('div');gr.className='seg';gr.appendChild(seg([[0,t('off')],[1,t('on')]],L.gf?1:0,v=>setA({gf:v?{a:L.col||'#ff5d8f',b:R.lum(L.col||'#000000')>.5?'#ff9f1c':'#5e60ce',ang:90}:null})));
  if(L.gf){gr.appendChild(colorIn(L.gf.a,v=>set({gf:Object.assign({},L.gf,{a:v})})));gr.appendChild(colorIn(L.gf.b,v=>set({gf:Object.assign({},L.gf,{b:v})})))}prow(box,t('pGrad'),gr);
  prow(box,t('pCurve'),slider(-1,1,.02,L.curve||0,v=>set({curve:Math.abs(v)<.03?0:v})));
  prow(box,t('pLineH'),slider(.75,2,.01,L.lh||1.15,v=>set({lh:v})))}
function iconExtras(box,L,set,setA,u){if(!L.lib)return;
  if(L.lib.k==='mono'&&L.lib.d.some(p=>p[0]===0))prow(box,t('pThick'),slider(.4,2.6,.05,L.lw||1,v=>set({lw:v})));
  const ol=document.createElement('div');ol.className='seg';ol.appendChild(seg([[0,t('off')],[1,t('on')]],L.iol?1:0,v=>setA(v?{iol:.05,ioc:L.ioc||'#ffffff'}:{iol:0})));if(L.iol){ol.appendChild(colorIn(L.ioc||'#ffffff',v=>set({ioc:v})));const s=slider(.015,.14,.005,L.iol,v=>set({iol:v}));s.style.flex='1';ol.appendChild(s)}prow(box,t('pIOutline'),ol);
  prow(box,t('pShadow'),seg([[0,t('off')],[1,t('on')]],L.ish?1:0,v=>setA({ish:v})));
  prow(box,t('pFlip'),seg([[0,t('off')],[1,t('on')]],L.fl?1:0,v=>setA({fl:v})))}
function shapeExtras(box,L,set,setA,u){const def=PBX.SHP[L.k];
  if(def&&def.multi){const cr=document.createElement('div');cr.className='seg';cr.appendChild(colorIn(L.fill,v=>set({fill:v})));cr.appendChild(colorIn(L.fill2||'#ffffff',v=>set({fill2:v})));prow(box,t('pColor'),cr);return true}
  if(def&&def.ln){prow(box,t('pColor'),colorIn(L.fill,v=>set({fill:v})));prow(box,t('pThick'),slider(1,u*.05,1,L.sw||u*.01,v=>set({sw:v})));return true}
  if(!def&&!/^(rect|round|circle|arch|heart|blob|star|hex)$/.test(L.k))return false;
  prow(box,t('pFill'),colorIn(L.fill,v=>set({fill:v})));
  const gr=document.createElement('div');gr.className='seg';gr.appendChild(seg([[0,t('off')],[1,t('on')]],L.fill2?1:0,v=>setA({fill2:v?(R.lum(L.fill||'#000000')>.5?'#ff9f1c':'#ffd23f'):null})));if(L.fill2)gr.appendChild(colorIn(L.fill2,v=>set({fill2:v})));prow(box,t('pGrad'),gr);
  const ol=document.createElement('div');ol.className='seg';ol.appendChild(seg([[0,t('off')],[1,t('on')]],L.stroke&&L.sw?1:0,v=>setA(v?{stroke:L.stroke||R.inkOn(L.fill||'#ffffff'),sw:L.sw||u*.01}:{sw:0})));
  if(L.stroke&&L.sw){ol.appendChild(colorIn(L.stroke,v=>set({stroke:v})));const s=slider(1,u*.04,1,L.sw,v=>set({sw:v}));s.style.flex='1';ol.appendChild(s)}prow(box,t('pOutline'),ol);
  prow(box,t('pShadow'),seg([[0,t('off')],[1,t('on')]],L.ssh?1:0,v=>setA({ssh:v})));return true}

/* ---------- Creative: the properties of the selected thing ---------- */
let pendB=null;const pb=()=>{if(!pendB)pendB=hstate()};const pc=()=>{commit(pendB);pendB=null;buildLayers()};
function prow(box,label,el){const r=document.createElement('div');r.className='pr';const s=document.createElement('span');s.textContent=label;r.appendChild(s);r.appendChild(el);box.appendChild(r);return r}
function slider(min,max,step,val,fn){const r=document.createElement('input');r.type='range';r.min=min;r.max=max;r.step=step;r.value=val;r.oninput=()=>{pb();fn(+r.value);draw()};r.onchange=pc;return r}
function colorIn(val,fn){const c=document.createElement('input');c.type='color';c.value=/^#[0-9a-f]{6}$/i.test(val||'')?val:'#000000';c.oninput=()=>{pb();fn(c.value);draw()};c.onchange=pc;return c}
function seg(opts,cur,fn){const w=document.createElement('div');w.className='seg';opts.forEach(([v,l])=>{const b=document.createElement('button');b.type='button';b.textContent=l;b.setAttribute('aria-pressed',String(cur===v));b.onclick=()=>{fn(v)};w.appendChild(b)});return w}
function buildProps(){const box=$('props');if(S.mode!=='creative'){box.hidden=true;return}const L=sel&&layerById(sel);if(!L){box.hidden=true;return}box.hidden=false;box.innerHTML='';
  const set=p=>patch(L.id,p),setA=p=>{patchAct(L.id,p);buildProps()};const u=U();
  const h=document.createElement('h4');h.textContent=layerName(L);const x=document.createElement('button');x.type='button';x.className='mini';x.textContent='✕';x.setAttribute('aria-label','Close');x.onclick=()=>setSel(null);h.appendChild(x);box.appendChild(h);
  if(L.type==='text'){const fl=fieldsOf(L);
    if(fl.length){const p=document.createElement('p');p.className='link';p.textContent=t('pLinked')(fl.map(f=>t('field_'+f)).join(', '));box.appendChild(p);
      fl.forEach(f=>{const src=$(f);if(!src)return;const inp=document.createElement(src.tagName==='TEXTAREA'?'textarea':'input');if(inp.tagName==='INPUT')inp.type='text';inp.value=src.value;inp.setAttribute('aria-label',t('field_'+f));
        inp.oninput=()=>{src.value=inp.value;src.dispatchEvent(new Event('input'))};box.appendChild(inp)});
      const ul=document.createElement('button');ul.type='button';ul.className='mini';ul.textContent=t('pUnlink');ul.style.marginTop='8px';ul.onclick=()=>setA({text:R.resolve(L.text,D)});box.appendChild(ul)}
    else{const ta=document.createElement('textarea');ta.value=L.text;ta.setAttribute('aria-label',t('pText'));ta.oninput=()=>{pb();set({text:ta.value});draw()};ta.onchange=pc;ta.onblur=()=>{if(pendB)pc()};box.appendChild(ta)}
    fontPicker(box,L,setA);
    prow(box,t('pSize'),slider(u*.015,u*.3,1,L.fs,v=>{const f=v/L.fs;set({fs:v,h:Math.max(L.h,L.h*f)})}));
    prow(box,t('pColor'),colorIn(L.col,v=>set({col:v})));
    prow(box,t('pAlign'),seg([['left','⇤'],['center','↔'],['right','⇥']],L.al||'center',v=>setA({al:v})));
    const st=document.createElement('div');st.className='seg';[['B',()=>({fw:(L.fw||400)>=700?400:800}),(L.fw||400)>=700],['I',()=>({it:L.it?0:1}),!!L.it],['AA',()=>({up:L.up?0:1}),!!L.up]].forEach(([l,f,on])=>{const b=document.createElement('button');b.type='button';b.textContent=l;b.setAttribute('aria-pressed',String(on));b.onclick=()=>setA(f());st.appendChild(b)});prow(box,t('pStyle'),st);
    const ol=document.createElement('div');ol.className='seg';ol.appendChild(seg([[0,t('off')],[1,t('on')]],L.st?1:0,v=>setA(v?{st:.14,sc:L.sc||R.inkOn(L.col||'#fff')}:{st:0})));if(L.st)ol.appendChild(colorIn(L.sc,v=>set({sc:v})));prow(box,t('pOutline'),ol);
    const gl=document.createElement('div');gl.className='seg';gl.appendChild(seg([[0,t('off')],[1,t('on')]],L.glow?1:0,v=>setA({glow:v?(L.col||'#ffffff'):null})));if(L.glow)gl.appendChild(colorIn(L.glow,v=>set({glow:v})));prow(box,t('pGlow'),gl);
    const hi=document.createElement('div');hi.className='seg';hi.appendChild(seg([['',t('none')],['box',t('box')],['line',t('line')]],L.bgc?(L.bgm==='line'?'line':'box'):'',v=>setA(v?{bgc:L.bgc||(R.lum(L.col||'#000')>.6?'#111111':'#ffffff'),bgm:v}:{bgc:null})));if(L.bgc)hi.appendChild(colorIn(L.bgc,v=>set({bgc:v})));prow(box,t('pHigh'),hi);
    prow(box,t('pSpacing'),slider(-.05,.4,.01,L.ls||0,v=>set({ls:v})));
    textExtras(box,L,set,setA,u)}
  if(L.type==='photo'&&L.img!=='logo'){
    const sh=document.createElement('select');['cut','rect','round','circle','arch','heart','blob','star','hex','polaroid','snap'].forEach(k=>{const o=document.createElement('option');o.value=k;o.textContent=t('sh_'+k);if((L.shape||'rect')===k)o.selected=true;sh.appendChild(o)});
    sh.onchange=()=>setA({shape:sh.value,crop:null});prow(box,t('pShape'),sh);
    const bw=document.createElement('div');bw.className='seg';bw.style.flexWrap='nowrap';bw.style.alignItems='center';const sl=slider(0,u*.04,1,L.bw||0,v=>set({bw:v,bc:L.bc||'#ffffff'}));sl.style.flex='1';bw.appendChild(sl);bw.appendChild(colorIn(L.bc||'#ffffff',v=>set({bc:v})));prow(box,t('pBorder'),bw);
    const fl=document.createElement('select');Object.keys(R.FILTERS).forEach(k=>{const o=document.createElement('option');o.value=k;o.textContent=t('f_'+k);if((L.flt||'none')===k)o.selected=true;fl.appendChild(o)});fl.onchange=()=>setA({flt:fl.value});prow(box,t('pFilter'),fl);
    prow(box,t('pShadow'),seg([[0,t('off')],[1,t('on')]],L.sh?1:0,v=>setA({sh:v})));
    if(R.cutOf(IMG,L.img)){const ol=document.createElement('div');ol.className='seg';ol.style.flexWrap='nowrap';ol.style.alignItems='center';const os=slider(0,.08,.002,L.ol||0,v=>set({ol:v,oc:L.oc||'#ffffff'}));os.style.flex='1';ol.appendChild(os);ol.appendChild(colorIn(L.oc||'#ffffff',v=>set({oc:v})));prow(box,t('pOutline'),ol);
      if(L.shape!=='cut'&&L.shape!=='polaroid'&&L.shape!=='snap'){prow(box,t('pPop'),seg([[0,t('off')],[1,t('on')]],L.pop?1:0,v=>setA({pop:v,crop:null})));prow(box,t('pBack'),colorIn(L.bk||L.mc1||'#ffffff',v=>set({bk:v})))}}}
  if(L.type==='icon'&&!L.emo&&!(L.lib&&L.lib.k==='col'))prow(box,t('pColor'),colorIn(L.col,v=>set({col:v})));
  if(L.type==='icon')iconExtras(box,L,set,setA,u);
  if(L.type==='shape'&&!shapeExtras(box,L,set,setA,u)){if(L.k==='wave')prow(box,t('pColor'),colorIn(L.stroke,v=>set({stroke:v})));else prow(box,t('pFill'),colorIn(L.fill,v=>set({fill:v})))}
  prow(box,t('pOpacity'),slider(.1,1,.01,L.op==null?1:L.op,v=>set({op:v})));
  prow(box,t('pRotate'),slider(-180,180,1,L.rot||0,v=>set({rot:v})));
  const ord=document.createElement('div');ord.className='seg';[['front','⤒ '+t('front')],['fwd','↑ '+t('fwd')],['bwd','↓ '+t('bwd')],['back','⤓ '+t('back')]].forEach(([k,l])=>{const b=document.createElement('button');b.type='button';b.textContent=l;b.onclick=()=>orderLayer(L.id,k);ord.appendChild(b)});prow(box,t('pOrder'),ord);
  const rw=document.createElement('div');rw.className='row';[[t('cDup'),()=>dupLayer(L.id)],[L.lock?t('pUnlock'):t('pLock'),()=>setA({lock:!L.lock})],['🗑 '+t('cDel'),()=>delLayer(L.id)]].forEach(([l,f])=>{const b=document.createElement('button');b.type='button';b.className='mini';b.textContent=l;b.onclick=f;rw.appendChild(b)});box.appendChild(rw)}
function buildLayers(){const ol=$('layers');if(S.mode!=='creative'){ol.innerHTML='';return}const d=ensureCdoc(S.size);if(!D)D=dataFor(curP());ol.innerHTML='';
  d.layers.slice().reverse().forEach(L=>{const li=document.createElement('li');if(L.id===sel)li.setAttribute('aria-current','true');if(L.hidden)li.className='off';
    const nm=document.createElement('span');nm.className='nm';nm.textContent=(L.type==='photo'?'🖼️':L.type==='text'?'Aa':L.type==='icon'?(L.emo||'★'):'⬢')+'  '+layerName(L).replace(/^\S+ (?=Sticker)/,'');nm.onclick=()=>{if(L.hidden)return;setSel(L.id)};li.appendChild(nm);
    const mk=(txt,lab,fn)=>{const b=document.createElement('button');b.type='button';b.textContent=txt;b.setAttribute('aria-label',lab);b.onclick=fn;li.appendChild(b)};
    mk(L.hidden?'🙈':'👁',L.hidden?'Show':'Hide',()=>{patchAct(L.id,{hidden:!L.hidden});if(sel===L.id)setSel(null);buildLayers()});
    mk('↑','Up',()=>orderLayer(L.id,'fwd'));mk('↓','Down',()=>orderLayer(L.id,'bwd'));ol.appendChild(li)})}

/* ---------- Creative: drawers for icons, shapes, background and effects ---------- */
let drawerK=null,iconTab='party',libPack='st',libQ='',libN=72,shapeCat='basic',bgCat='plain',fxCat='color';const libCat={};
document.querySelectorAll('#addbar button').forEach(b=>b.onclick=()=>{const k=b.dataset.add;
  if(k==='text'){addText();closeDrawer();return}if(k==='photo'){pickFor('u'+Date.now().toString(36),true);closeDrawer();return}
  drawerK=drawerK===k?null:k;buildDrawer()});
function closeDrawer(){drawerK=null;buildDrawer()}
function svgIcon(k){const ic=R.ICON[k];return'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+ic.d+'" '+(ic.s?'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"':'fill="currentColor" fill-rule="'+(/ring|smile|camera/.test(k)?'evenodd':'nonzero')+'"')+'/></svg>'}
const lab=a=>a?(LANG==='tl'?a[1]:a[0]):'';
function chipRow(items,cur,fn){const w=document.createElement('div');w.className='chips scroll';items.forEach(([k,l])=>{const b=document.createElement('button');b.type='button';b.textContent=l;b.setAttribute('aria-pressed',String(cur===k));b.onclick=()=>fn(k);w.appendChild(b)});return w}
function flabel(txt){const h=document.createElement('label');h.className='f';h.textContent=txt;return h}
/* Tagalog words people may search with, and the English words in the icon names */
const SYN={kaarawan:'birthday cake party',bertdey:'birthday cake',regalo:'gift',lobo:'balloon',puso:'heart',pagibig:'heart love',mahal:'heart love',bulaklak:'flower blossom rose tulip bouquet',rosas:'rose',pasko:'christmas santa snow gift tree',parol:'star',bituin:'star',krus:'cross',simbahan:'church',dasal:'pray',panalangin:'pray',biblia:'bible book',bibliya:'bible book',aklat:'book',libro:'book',kasal:'wedding ring bride groom',singsing:'ring',sanggol:'baby',paaralan:'school',eskwela:'school',guro:'teacher',estudyante:'student',pagtatapos:'graduat',araw:'sun',buwan:'moon',ulan:'rain umbrella',ulap:'cloud',bahaghari:'rainbow',ibon:'bird',aso:'dog',pusa:'cat',isda:'fish',paruparo:'butterfly',pagkain:'food meal',kape:'coffee',tinapay:'bread',prutas:'fruit apple banana mango',musika:'music note',kanta:'music microphone',korona:'crown',kandila:'candle',anghel:'angel',kalapati:'dove',pamilya:'family',nanay:'woman mother',ina:'mother',tatay:'man father',ama:'father',lola:'old',lolo:'old',kaibigan:'friend handshake people',salamat:'thank pray heart',masaya:'smil grin joy happy',malungkot:'sad cry',tawa:'laugh joy',bahay:'house home',tahanan:'house home',kotse:'car',sasakyan:'car bus',eroplano:'airplane',dagat:'sea wave beach',bundok:'mountain',puno:'tree',dahon:'leaf',apoy:'fire flame',tubig:'water drop',oras:'clock',kalendaryo:'calendar',litrato:'camera photo',larawan:'camera photo image',telepono:'phone',sulat:'mail letter envelope',pera:'money cash coin',gamot:'pill',doktor:'doctor stethoscope',kamay:'hand',tagumpay:'trophy medal',premyo:'trophy medal',kampana:'bell',bola:'ball',laro:'game',bata:'child',lalaki:'man boy',babae:'woman girl',ilaw:'light bulb lamp',bandila:'flag',susi:'key',tsinelas:'sandal',sapatos:'shoe',damit:'shirt dress'};
function libItems(data){return data.i.map(it=>({p:null,n:it[0],k:data.k,vb:it[2]||data.vb,d:it[1]}))}
function iconBtn(g,lb){const b=document.createElement('button');b.type='button';b.title=lb.n.replace(/-/g,' ');b.setAttribute('aria-label',b.title);b.innerHTML=PBX.iconSVG(lb,30);b.onclick=()=>addIcon({lib:lb});g.appendChild(b)}
function libGrid(box,pk){box.innerHTML='';const g=document.createElement('div');g.className='grid lib';box.appendChild(g);const st=document.createElement('p');st.className='hint';st.textContent=t('dLoading');box.appendChild(st);
  const more=n=>{if(n>libN){const b=document.createElement('button');b.type='button';b.className='mini';b.textContent=t('dMore')+' ('+(n-libN)+')';b.onclick=()=>{libN+=96;libGrid(box,pk)};box.appendChild(b)}};
  const fail=()=>{st.textContent=t('dFail')};
  if(libQ.trim()){const words=libQ.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').split(/\s+/).filter(Boolean).map(w=>{const k=w.replace(/[^a-z0-9]/g,'');return[k].concat(SYN[k]?SYN[k].split(' '):[])});
    PBX.loadSearch(pk).then(list=>{const hits=[];list.forEach(([c,n,tg])=>{const hay=n+' '+(tg||'');let sc=0;for(const alts of words){let ok=false;for(const a of alts)if(a&&hay.indexOf(a)>=0){ok=true;if(n.startsWith(a))sc+=2;else if(n.indexOf(a)>=0)sc+=1;break}if(!ok)return}hits.push([sc,c,n])});
      hits.sort((a,b)=>b[0]-a[0]||a[2].length-b[2].length);const show=hits.slice(0,libN);const cats=Array.from(new Set(show.map(h=>h[1])));
      st.textContent=hits.length?t('dResults')(hits.length):t('dNone');
      return Promise.all(cats.map(c=>PBX.loadCat(pk,c))).then(ds=>{const by={};ds.forEach((d,i)=>{libItems(d).forEach(it=>{it.p=pk;by[cats[i]+'/'+it.n]=it})});show.forEach(h=>{const it=by[h[1]+'/'+h[2]];if(it)iconBtn(g,it)});more(hits.length)})}).catch(fail);return}
  const c=libCat[pk]||PBX.LIB.packs.find(p=>p[0]===pk)[4][0][0];
  PBX.loadCat(pk,c).then(d=>{st.remove();const its=libItems(d);its.slice(0,libN).forEach(it=>{it.p=pk;iconBtn(g,it)});more(its.length)}).catch(fail)}
function iconDrawer(dr){const packs=PBX.LIB.packs;
  dr.appendChild(chipRow(packs.map(p=>[p[0],t('pk_'+p[0])]).concat([['classic',t('pkClassic')]]),libPack,k=>{libPack=k;libN=72;buildDrawer()}));
  if(libPack==='classic'){const tabs=document.createElement('div');tabs.className='dtabs';[['party',t('icParty')],['love',t('icLove')],['faith',t('icFaith')],['doodle',t('icDoodle')],['e:party',t('emParty')],['e:love',t('emLove')],['e:faith',t('emFaith')],['e:cute',t('emCute')],['e:vibes',t('emVibes')]].forEach(([k,l])=>{
      const b=document.createElement('button');b.type='button';b.textContent=l;b.setAttribute('aria-pressed',String(iconTab===k));b.onclick=()=>{iconTab=k;buildDrawer()};tabs.appendChild(b)});dr.appendChild(tabs);
    const g=document.createElement('div');g.className='grid';
    if(iconTab.startsWith('e:')){Array.from(new Intl.Segmenter?Array.from(new Intl.Segmenter('en',{granularity:'grapheme'}).segment(R.EMOJI[iconTab.slice(2)]),s=>s.segment):Array.from(R.EMOJI[iconTab.slice(2)])).forEach(em=>{if(!em.trim())return;const b=document.createElement('button');b.type='button';b.textContent=em;b.onclick=()=>addIcon({emo:em});g.appendChild(b)})}
    else R.ICON_GROUPS[iconTab].forEach(k=>{const b=document.createElement('button');b.type='button';b.innerHTML=svgIcon(k);b.setAttribute('aria-label',k);b.onclick=()=>addIcon({ic:k});g.appendChild(b)});
    dr.appendChild(g);return}
  const pk=packs.find(p=>p[0]===libPack)||packs[0];
  const q=document.createElement('input');q.type='search';q.className='lsearch';q.placeholder=t('dSearch');q.setAttribute('aria-label',t('dSearch'));q.value=libQ;dr.appendChild(q);
  const chips=chipRow(pk[4].map(([c,n])=>[c,lab(PBX.LIB.labels[c])+' '+n]),libQ.trim()?null:(libCat[pk[0]]||pk[4][0][0]),c=>{libCat[pk[0]]=c;libQ='';libN=72;buildDrawer()});dr.appendChild(chips);
  const box=document.createElement('div');dr.appendChild(box);let qt=0;
  q.oninput=()=>{clearTimeout(qt);qt=setTimeout(()=>{libQ=q.value;libN=72;chips.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed','false'));libGrid(box,pk[0])},260)};
  libGrid(box,pk[0]);
  const cr=document.createElement('p');cr.className='hint';cr.innerHTML=t('libCredit');dr.appendChild(cr)}
const SHN={balloon:'Balloon',gift:'Gift',curl:'Curly streamer',cake:'Line cake',dotspray:'Dot spray',round:'Rounded square',rect:'Square',circle:'Circle',squircle:'Squircle',pill:'Pill',tri:'Triangle',rtri:'Right triangle',diamond:'Diamond',pent:'Pentagon',hex:'Hexagon',oct:'Octagon',star:'Star',star5:'Star 5',star6:'Star 6',sparkle:'Sparkle',burst:'Burst',heart:'Heart',plus:'Plus',ring:'Ring',half:'Half circle',arch:'Arch',para:'Parallelogram',trap:'Trapezoid',arrow:'Arrow',chev:'Chevron',moon:'Moon',drop:'Drop',cloud:'Cloud',flower:'Flower',blob:'Blob',seal:'Seal',scallop:'Scallop',rosette:'Rosette',circle2:'Double circle',tag:'Tag',ticket:'Ticket',label:'Label',ribbon:'Ribbon',banner:'Banner',stamp:'Stamp',shield:'Shield',pennant:'Pennant',flag:'Flag',note:'Note',tape:'Tape',barcode:'Barcode',bub:'Speech bubble',bubO:'Round bubble',think:'Thought bubble',shout:'Shout bubble',fRect:'Square frame',fRound:'Rounded frame',fCircle:'Circle frame',fArch:'Arch frame',fDouble:'Double frame',fDash:'Dashed frame',fDots:'Dotted frame',fCorner:'Corner frame',fDeco:'Deco frame',fScallop:'Scallop frame',fPola:'Polaroid',fFilm:'Film strip',line:'Line',dline:'Double line',dash:'Dashed line',dots:'Dotted line',wave:'Wave',squig:'Squiggle',zig:'Zigzag',loops:'Loops',divD:'Diamond divider',divH:'Heart divider',divS:'Star divider',divF:'Flourish divider',arrowL:'Long arrow',confetti:'Confetti',sparks:'Sparks',hearts:'Hearts',balloons:'Balloons',bunting:'Bunting',lights:'String lights',parol:'Parol',laurel:'Laurel',rays:'Rays',dotgrid:'Dot grid',halftone:'Halftone',swash:'Swash',scrim:'Shade'};
function shapeDrawer(dr){dr.appendChild(chipRow(PBX.SHAPE_CATS.map(([c])=>[c,t('sc_'+c)]),shapeCat,c=>{shapeCat=c;buildDrawer()}));
  const g=document.createElement('div');g.className='grid big';(PBX.SHAPE_CATS.find(c=>c[0]===shapeCat)||PBX.SHAPE_CATS[0])[1].forEach(k=>{const b=document.createElement('button');b.type='button';b.title=SHN[k]||k;b.setAttribute('aria-label',b.title);const c=document.createElement('canvas');c.width=c.height=80;const x=c.getContext('2d');
    const L=shapeDefaults(k);const f=62/Math.max(L.w,L.h);try{R.drawLayer(x,Object.assign({},L,{x:40,y:40,rot:0,w:L.w*f,h:L.h*f,sw:L.sw?Math.max(1.5,L.sw*f):null,fill:k==='scrim'?'#333333':k==='tape'?'#c9b07a':L.fill}),{},{},{})}catch(e){}b.appendChild(c);b.onclick=()=>addLayer(shapeDefaults(k));g.appendChild(b)});dr.appendChild(g)}
const PAT_KINDS=/^(dots|polka|stripes|checker|gingham|plaid|chevron|scales|tris|argyle|plusp|hexgrid|wavyl|terrazzo|memphis|confetti|sprinkles|balloonsbg|stars|fireworks|disco|banderitas|xlights|parolbg|snow|candy|petals|leaves|crosses|damask|lowpoly|halftonebg|topo)$/;
const NM={solid:['Plain','Plain'],grad:['Gradient','Gradient'],radial:['Glow center','Liwanag sa gitna'],conic:['Swirl','Ikot'],mesh:['Mesh','Mesh'],aurora:['Aurora','Aurora'],glowc:['Spotlight','Spotlight'],sunset:['Sunset','Paglubog ng araw'],chrome:['Chrome','Chrome'],split:['Split','Hati'],bands:['Bands','Guhit'],
 dots:['Dots','Tuldok'],polka:['Polka','Polka'],stripes:['Stripes','Stripes'],checker:['Checker','Checker'],gingham:['Gingham','Gingham'],plaid:['Plaid','Plaid'],chevron:['Chevron','Chevron'],scales:['Scales','Kaliskis'],tris:['Triangles','Tatsulok'],argyle:['Argyle','Argyle'],plusp:['Plus','Plus'],hexgrid:['Hexagons','Hexagon'],wavyl:['Waves','Alon'],terrazzo:['Terrazzo','Terrazzo'],memphis:['Memphis','Memphis'],gridpaper:['Grid paper','Grid paper'],
 confetti:['Confetti','Confetti'],sprinkles:['Sprinkles','Sprinkles'],balloonsbg:['Balloons','Lobo'],streamers:['Streamers','Streamers'],stars:['Stars','Bituin'],bokeh:['Bokeh','Bokeh'],fireworks:['Fireworks','Paputok'],disco:['Disco','Disco'],rays:['Rays','Sinag'],groovy:['Groovy','Groovy'],neon:['Neon','Neon'],
 banderitas:['Banderitas','Banderitas'],xlights:['Christmas lights','Christmas lights'],parolbg:['Parol','Parol'],snow:['Snow','Niyebe'],candy:['Candy cane','Candy cane'],hearts:['Hearts','Puso'],petals:['Petals','Talulot'],leaves:['Leaves','Dahon'],
 glory:['Glory light','Liwanag mula sa itaas'],elegant:['Elegant','Elegante'],floral:['Floral','Bulaklak'],crosses:['Crosses','Krus'],damask:['Damask','Damask'],stained:['Stained glass','Stained glass'],
 blobs:['Blobs','Blobs'],layers:['Layers','Patong'],peaks:['Peaks','Bundok'],liquid:['Liquid','Liquid'],arcs:['Arcs','Arko'],circles:['Circles','Bilog'],topo:['Topo lines','Topo lines'],lowpoly:['Low poly','Low poly'],halftonebg:['Halftone','Halftone'],
 paper:['Paper','Papel'],watercolor:['Watercolor','Watercolor'],clouds:['Clouds','Ulap'],sky:['Sky','Langit'],sea:['Sea','Dagat'],hills:['Hills','Burol'],
 bw:['Black & white','Black & white'],noir:['Noir','Noir'],sepia:['Sepia','Sepia'],vintage:['Vintage','Vintage'],warm:['Warm','Mainit'],golden:['Golden hour','Golden hour'],cool:['Cool','Malamig'],fade:['Faded','Kupas'],dreamy:['Dreamy','Dreamy'],vivid:['Vivid','Matingkad'],duo:['Duotone','Duotone'],tint:['Tint','Tint'],
 'leak:1':['Light leak 1','Light leak 1'],'leak:2':['Light leak 2','Light leak 2'],'leak:3':['Rainbow leak','Rainbow leak'],'leak:4':['Warm glow','Mainit na liwanag'],glow:['Soft glow','Malambot na liwanag'],flare:['Lens flare','Lens flare'],sunrise:['Sunrise','Bukang-liwayway'],
 sparkle:['Sparkle','Kislap'],glitter:['Glitter','Glitter'],bubbles:['Bubbles','Bula'],
 dust:['Dust','Alikabok'],halftone:['Halftone','Halftone'],scan:['Scan lines','Scan lines'],canvas:['Canvas','Canvas'],crumple:['Crumpled','Lukot'],
 border:['Border','Border'],line:['Thin line','Manipis na linya'],double:['Double line','Dobleng linya'],round:['Rounded','Bilugan'],polaroid:['Polaroid','Polaroid'],film:['Film','Film'],dashed:['Dashed','Putol-putol'],corners:['Corners','Sulok'],scallop:['Scallop','Scallop'],stamp:['Stamp','Selyo'],gold:['Gold','Ginto']};
const nm=k=>{const v=NM[k];return v?v[LANG==='tl'?1:0]:k};
function lbl(b,k){const s=document.createElement('span');s.textContent=nm(k);b.appendChild(s);b.setAttribute('aria-label',nm(k))}
function bgDrawer(dr){const d=ensureCdoc(S.size);const bg=d.bg||(d.bg={k:'solid',c1:'#ffffff'});
  dr.appendChild(chipRow(PBX.BG_CATS.map(([c])=>[c,t('bc_'+c)]),bgCat,c=>{bgCat=c;buildDrawer()}));
  const g=document.createElement('div');g.className='grid big lbl';(PBX.BG_CATS.find(c=>c[0]===bgCat)||PBX.BG_CATS[0])[1].forEach(k=>{const b=document.createElement('button');b.type='button';b.setAttribute('aria-label',k);b.setAttribute('aria-pressed',String(bg.k===k));const c=document.createElement('canvas');c.width=c.height=90;
    try{R.drawBG(c.getContext('2d'),90,90,{k,c1:bg.c1,c2:bg.c2||'#e3c786',c3:bg.c3||'#8a6516',ang:bg.ang})}catch(e){}b.appendChild(c);lbl(b,k);b.onclick=()=>{act(()=>{bg.k=k;if(!bg.c2)bg.c2='#e3c786';if(!bg.c3)bg.c3='#8a6516'});buildDrawer()};g.appendChild(b)});dr.appendChild(g);
  dr.appendChild(flabel(t('bgPal')));const pr0=document.createElement('div');pr0.className='pals';PBX.BG_PAL.forEach(p=>{const b=document.createElement('button');b.type='button';b.setAttribute('aria-label',p.join(' '));b.style.background='linear-gradient(90deg,'+p[0]+' 0 34%,'+p[1]+' 34% 67%,'+p[2]+' 67%)';
    b.onclick=()=>{act(()=>{bg.c1=p[0];bg.c2=p[1];bg.c3=p[2]});buildDrawer()};pr0.appendChild(b)});dr.appendChild(pr0);
  dr.appendChild(flabel(t('bgColors')));const cr=document.createElement('div');cr.className='row';
  ['c1','c2','c3'].forEach(k=>cr.appendChild(colorIn(bg[k]||'#ffffff',v=>{bg[k]=v;draw()})));cr.querySelectorAll('input').forEach(i=>i.addEventListener('change',()=>buildDrawer()));dr.appendChild(cr);
  const bx=document.createElement('div');
  if(bg.k==='grad'||bg.k==='conic')prow(bx,t('bgAngle'),slider(0,360,1,bg.ang==null?(bg.k==='grad'?135:0):bg.ang,v=>{bg.ang=v}));
  if(PAT_KINDS.test(bg.k||''))prow(bx,t('bgScale'),slider(.5,2,.05,bg.sc||1,v=>{bg.sc=v}));dr.appendChild(bx);
  const pr=document.createElement('div');pr.className='row';const pbn=document.createElement('button');pbn.type='button';pbn.className='mini';pbn.textContent=t('bgPhoto');pbn.onclick=()=>pickFor('bgimg',false,true);pr.appendChild(pbn);
  if(bg.img){const rm=document.createElement('button');rm.type='button';rm.className='mini';rm.textContent=t('bgPhotoRm');rm.onclick=()=>{act(()=>{delete bg.img});buildDrawer()};pr.appendChild(rm)}dr.appendChild(pr);
  if(bg.img){const bx2=document.createElement('div');prow(bx2,t('bgBlur'),slider(0,1,.01,bg.blur||0,v=>{bg.blur=v}));prow(bx2,t('bgDim'),slider(0,.8,.01,bg.dim||0,v=>{bg.dim=v}));dr.appendChild(bx2)}}
function cardThumb(tw){const[W,H]=WH();const th=Math.round(tw*H/W);const c=document.createElement('canvas');c.width=tw;c.height=th;const x=c.getContext('2d');
  try{x.save();x.scale(tw/W,th/H);R.renderDoc(x,Object.assign({},doc||ensureCdoc(S.size),{fx:{}}),W,H,Object.assign({},D,{credit:false}),IMG,{preview:false});x.restore()}catch(e){}return c}
function fxDrawer(dr){const d=ensureCdoc(S.size);const fx=d.fx||(d.fx={});
  dr.appendChild(chipRow(PBX.FX_CATS.map(([c])=>[c,t('xc_'+c)]).concat([['basic',t('xc_basic')]]),fxCat,c=>{fxCat=c;buildDrawer()}));
  const bx=document.createElement('div');
  if(fxCat==='basic'){prow(bx,t('fxGrain'),slider(0,1,.01,fx.grain||0,v=>{fx.grain=v}));prow(bx,t('fxVig'),slider(0,1,.01,fx.vig||0,v=>{fx.vig=v}));prow(bx,t('fxWvig'),slider(0,1,.01,fx.wvig||0,v=>{fx.wvig=v}));
    prow(bx,t('fxLeak'),seg([[0,t('off')],[1,t('on')]],fx.leak===1||fx.leak===true?1:0,v=>{act(()=>{fx.leak=v});buildDrawer()}));dr.appendChild(bx);return}
  const cat=PBX.FX_CATS.find(c=>c[0]===fxCat)||PBX.FX_CATS[0],prop=cat[1];
  const base=cardThumb(150);const g=document.createElement('div');g.className='grid big lbl fxg';
  const isOn=k=>k.startsWith('leak:')?String(fx.leak)===k.slice(5):fx[prop]===k;
  const none=document.createElement('button');none.type='button';none.textContent='✕ '+t('fxOff');none.setAttribute('aria-pressed',String(!cat[2].some(isOn)));none.onclick=()=>{act(()=>{delete fx[prop];if(prop==='light')delete fx.leak});buildDrawer()};g.appendChild(none);
  cat[2].forEach(k=>{const b=document.createElement('button');b.type='button';b.setAttribute('aria-label',k);b.setAttribute('aria-pressed',String(isOn(k)));const c=document.createElement('canvas');c.width=base.width;c.height=base.height;const x=c.getContext('2d');x.drawImage(base,0,0);
    const o=k.startsWith('leak:')?{leak:+k.slice(5)}:{[prop]:k};if(prop==='col'&&k==='tint')o.tc=fx.tc||'#c9184a';if(prop==='frame'){o.fc=fx.fc;o.fw=fx.fw}if(prop==='ov')o.oc=fx.oc;try{R.drawFX(x,c.width,c.height,o)}catch(e){}b.appendChild(c);lbl(b,k);
    b.onclick=()=>{act(()=>{if(k.startsWith('leak:')){const n=+k.slice(5);fx.leak=fx.leak===n?0:n}else fx[prop]=fx[prop]===k?undefined:k;if(fx[prop]===undefined)delete fx[prop]});buildDrawer()};g.appendChild(b)});dr.appendChild(g);
  if(prop==='col'){prow(bx,t('fxAmt'),slider(.1,1,.01,fx.ca==null?1:fx.ca,v=>{fx.ca=v}));if(fx.col==='tint')prow(bx,t('pColor'),colorIn(fx.tc||'#c9184a',v=>{fx.tc=v}))}
  if(prop==='light')prow(bx,t('fxAmt'),slider(.2,1.6,.01,fx.la==null?1:fx.la,v=>{fx.la=v}));
  if(prop==='ov'){prow(bx,t('fxDensity'),slider(.3,2.2,.05,fx.oa==null?1:fx.oa,v=>{fx.oa=v}));const oc=document.createElement('div');oc.className='seg';oc.appendChild(seg([[0,t('auto')],[1,t('own')]],fx.oc?1:0,v=>{act(()=>{if(v)fx.oc=fx.oc||'#ffd23f';else delete fx.oc});buildDrawer()}));if(fx.oc)oc.appendChild(colorIn(fx.oc,v=>{fx.oc=v}));prow(bx,t('pColor'),oc)}
  if(prop==='tex')prow(bx,t('fxAmt'),slider(.2,2,.05,fx.ta==null?1:fx.ta,v=>{fx.ta=v}));
  if(prop==='frame'){prow(bx,t('pColor'),colorIn(fx.fc||'#ffffff',v=>{fx.fc=v}));prow(bx,t('fxWidth'),slider(.015,.08,.001,fx.fw||.035,v=>{fx.fw=v}))}
  dr.appendChild(bx)}
function buildDrawer(){const dr=$('drawer');document.querySelectorAll('#addbar button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.add===drawerK)));
  if(!drawerK||S.mode!=='creative'){dr.hidden=true;dr.innerHTML='';return}dr.hidden=false;dr.innerHTML='';
  if(drawerK==='icon')iconDrawer(dr);if(drawerK==='shape')shapeDrawer(dr);if(drawerK==='bg')bgDrawer(dr);if(drawerK==='fx')fxDrawer(dr)}

/* ---------- photos: pick, load, turn, erase background, find the face ---------- */
let pickK=null,pickAdd=false,pickBg=false;
function pickFor(k,add,bg){pickK=k;pickAdd=!!add;pickBg=!!bg;const p=$('pick');p.value='';p.click()}
$('pick').addEventListener('change',e=>{const f=e.target.files[0];if(!f||!pickK)return;loadFile(pickK,f,pickAdd,pickBg)});
async function decode(f){let bmp=null;try{if(window.createImageBitmap)bmp=await createImageBitmap(f,{imageOrientation:'from-image'})}catch(e){bmp=null}
  if(!bmp)bmp=await new Promise((ok,no)=>{const u=URL.createObjectURL(f);const im=new Image();im.onload=()=>{URL.revokeObjectURL(u);ok(im)};im.onerror=()=>{URL.revokeObjectURL(u);no(new Error('decode'))};im.src=u});return bmp}
async function loadFile(k,f,add,asBg){if(!f)return;const ok=/^image\//.test(f.type||'')||/\.(jpe?g|png|gif|webp|bmp|heic|heif|avif)$/i.test(f.name||'')||!f.type;if(!ok)return msg(t('phBad'));
  msg(t('phLoading'));let bmp;try{bmp=await decode(f)}catch(e){return msg(t('phBad'))}
  const max=k==='logo'?800:1600,sc=Math.min(1,max/Math.max(bmp.width,bmp.height));const c=document.createElement('canvas');c.width=Math.round(bmp.width*sc);c.height=Math.round(bmp.height*sc);c.getContext('2d').drawImage(bmp,0,0,c.width,c.height);if(bmp.close)bmp.close();
  const url=k==='logo'?c.toDataURL('image/png'):c.toDataURL('image/jpeg',.88);
  await setImage(k,url,true);msg(t('phOk'));
  if(asBg){act(()=>{const d=ensureCdoc(S.size);d.bg=d.bg||{k:'solid',c1:'#ffffff'};d.bg.img=k;d.bg.dim=d.bg.dim||.15});buildDrawer();return}
  if(add){const im=IMG[k];const[W,H]=WH(),u=U();let w=u*.5,h=w*im.height/im.width;if(h>H*.6){h=H*.6;w=h*im.width/im.height}addLayer({type:'photo',img:k,shape:'round',r:.06,x:W/2,y:H/2,w,h,rot:0})}
  else if(k!=='logo'&&k!=='bgimg'){const L=doc&&doc.layers.find(l=>l.type==='photo'&&l.img===k);if(L)setSel(L.id)}}
async function setImage(k,url,fresh){if(fresh){delete ORIG[k];DB.del(k+'_orig').catch(()=>{});delete S.meta[k];clearCrops(k)}
  await useImg(k,url);storeImg(k,url);buildSlots();draw();thumbsSoon();buildCtx();if(fresh&&k!=='logo')autoFace(k)}
function clearCrops(k){const id={p1:'ph1',p2:'ph2',p3:'ph3'}[k];if(id)Object.values(S.ov).forEach(a=>Object.values(a).forEach(b=>{if(b[id])delete b[id].crop}));
  Object.values(S.cdoc).forEach(d=>d.layers.forEach(L=>{if(L.img===k)delete L.crop}));save()}
function removeImage(k){delete IMG[k];delete DATA[k];delete ORIG[k];delete S.meta[k];DB.del(k).catch(()=>{});DB.del(k+'_orig').catch(()=>{});save();buildSlots();draw();thumbsSoon();buildCtx()}
function rotImg(k){const im=IMG[k];if(!im)return;const c=document.createElement('canvas');c.width=im.height;c.height=im.width;const x=c.getContext('2d');x.translate(c.width/2,c.height/2);x.rotate(Math.PI/2);x.drawImage(im,-im.width/2,-im.height/2);
  const png=(DATA[k]||'').startsWith('data:image/png');const wasCut=R.cutOf(IMG,k);setImage(k,png?c.toDataURL('image/png'):c.toDataURL('image/jpeg',.88),true).then(()=>{if(wasCut){S.meta[k]=Object.assign({},S.meta[k],{cut:1});save();draw();buildCtx()}})}
let segP=null;
function loadVision(){return import('https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10/vision_bundle.mjs').then(async m=>({m,files:await m.FilesetResolver.forVisionTasks('https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10/wasm')}))}
function loadSeg(){if(segP)return segP;segP=loadVision().then(({m,files})=>m.ImageSegmenter.createFromOptions(files,{baseOptions:{modelAssetPath:'https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_segmenter/float16/latest/selfie_segmenter.tflite'},runningMode:'IMAGE',outputConfidenceMasks:true,outputCategoryMask:false}));segP.catch(()=>{segP=null});return segP}
/* cut the person out: MODNet portrait matting (Apache-2.0, lib/cut) on onnxruntime-web, loaded only when tapped;
   falls back to MediaPipe's selfie segmenter, then to painting by hand */
const ORT='https://cdn.jsdelivr.net/npm/onnxruntime-web@1.20.1/dist/';let cutP=null,busyCut=0;
function loadScript(src){return new Promise((ok,no)=>{const e=document.createElement('script');e.src=src;e.crossOrigin='anonymous';e.onload=ok;e.onerror=()=>no(new Error('script'));document.head.appendChild(e)})}
async function fetchBytes(url,size,on){const r=await fetch(url);if(!r.ok)throw new Error('http '+r.status);if(!r.body||!r.body.getReader)return new Uint8Array(await r.arrayBuffer());
  const rd=r.body.getReader(),parts=[];let got=0;for(;;){const{done,value}=await rd.read();if(done)break;parts.push(value);got+=value.length;on(Math.min(.99,got/size))}
  const out=new Uint8Array(got);let o=0;parts.forEach(q=>{out.set(q,o);o+=q.length});return out}
function loadCut(on){if(cutP)return cutP;cutP=(async()=>{if(!window.ort)await loadScript(ORT+'ort.wasm.min.js');ort.env.wasm.wasmPaths=ORT;ort.env.wasm.numThreads=1;
  const buf=await fetchBytes('lib/cut/modnet.onnx?v=1',6632188,on);return ort.InferenceSession.create(buf,{executionProviders:['wasm'],graphOptimizationLevel:'all'})})();cutP.catch(()=>{cutP=null});return cutP}
async function modnetMask(sess,c){let s=512/Math.min(c.width,c.height);s=Math.min(s,1024/Math.max(c.width,c.height));
  const w=Math.max(32,Math.round(c.width*s/32)*32),h=Math.max(32,Math.round(c.height*s/32)*32);const t0=document.createElement('canvas');t0.width=w;t0.height=h;const tx=t0.getContext('2d');tx.drawImage(c,0,0,w,h);
  const px=tx.getImageData(0,0,w,h).data,n=w*h,f=new Float32Array(3*n);for(let i=0;i<n;i++){f[i]=px[i*4]/127.5-1;f[i+n]=px[i*4+1]/127.5-1;f[i+2*n]=px[i*4+2]/127.5-1}
  const out=await sess.run({[sess.inputNames[0]]:new ort.Tensor('float32',f,[1,3,h,w])});const a=out[sess.outputNames[0]].data;
  const al=new Uint8Array(n);for(let i=0;i<n;i++){let v=(a[i]-.04)/.92;v=v<0?0:v>1?1:v;al[i]=Math.round(v*255)}keepMain(al,w,h);
  const md=tx.createImageData(w,h);for(let i=0;i<n;i++)md.data[i*4+3]=al[i];tx.clearRect(0,0,w,h);tx.putImageData(md,0,0);return t0}
/* drop stray bits (a lamp, a far-off face) that are not joined to the main person */
function keepMain(al,w,h){const n=w*h,T=140,lab=new Int32Array(n),st=new Int32Array(n),sz=[0];let k=0;
  for(let i=0;i<n;i++){if(al[i]<T||lab[i])continue;k++;let t=0,c=0;st[t++]=i;lab[i]=k;while(t){const j=st[--t];c++;const x=j%w;
    if(x>0&&!lab[j-1]&&al[j-1]>=T){lab[j-1]=k;st[t++]=j-1}if(x<w-1&&!lab[j+1]&&al[j+1]>=T){lab[j+1]=k;st[t++]=j+1}
    if(j>=w&&!lab[j-w]&&al[j-w]>=T){lab[j-w]=k;st[t++]=j-w}if(j<n-w&&!lab[j+w]&&al[j+w]>=T){lab[j+w]=k;st[t++]=j+w}}sz.push(c)}
  if(!k)return;const big=Math.max(...sz);const keep=new Uint8Array(n);for(let i=0;i<n;i++)if(lab[i]&&sz[lab[i]]>=big*.25)keep[i]=1;
  /* let soft edges (hair) stay only near what is kept */
  const r=Math.max(4,Math.round(Math.min(w,h)/40));let d=keep;for(let p=0;p<r;p++){const e=d.slice();for(let i=0;i<n;i++)if(!d[i]){const x=i%w;if((x>0&&d[i-1])||(x<w-1&&d[i+1])||(i>=w&&d[i-w])||(i<n-w&&d[i+w]))e[i]=1}d=e}
  for(let i=0;i<n;i++)if(!d[i]||(al[i]>=T&&!keep[i]))al[i]=0}
async function mpMask(c){const seg=await loadSeg();const res=seg.segment(c);const cms=res.confidenceMasks;const mk=cms[cms.length-1];const mw=mk.width,mh=mk.height;let d=mk.getAsFloat32Array();
  {const at=(u,v)=>d[Math.min(mh-1,Math.floor(v*mh))*mw+Math.min(mw-1,Math.floor(u*mw))];const ctr=(at(.5,.45)+at(.5,.6)+at(.45,.5)+at(.55,.5))/4,cor=(at(.03,.03)+at(.97,.03)+at(.03,.97)+at(.97,.97))/4;if(cor>ctr)d=d.map(v=>1-v)}
  const mc=document.createElement('canvas');mc.width=mw;mc.height=mh;const mx=mc.getContext('2d');const md=mx.createImageData(mw,mh);for(let i=0;i<mw*mh;i++){let a=(d[i]-.25)/.5;a=a<0?0:a>1?1:a;md.data[i*4+3]=Math.round(a*255)}mx.putImageData(md,0,0);if(res.close)res.close();return mc}
function applyMask(c,mask){const sm=document.createElement('canvas');sm.width=c.width;sm.height=c.height;const sx=sm.getContext('2d');sx.imageSmoothingQuality='high';sx.filter='blur(.6px)';sx.drawImage(mask,0,0,c.width,c.height);
  const x=c.getContext('2d');x.globalCompositeOperation='destination-in';x.drawImage(sm,0,0);x.globalCompositeOperation='source-over'}
function alphaBox(c){const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data,W=c.width,H=c.height;let x0=W,y0=H,x1=-1,y1=-1;
  for(let y=0;y<H;y++)for(let x=0;x<W;x++)if(d[(y*W+x)*4+3]>12){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y}
  if(x1<0||(x1-x0)*(y1-y0)<W*H*.01)return null;const m=2;x0=Math.max(0,x0-m);y0=Math.max(0,y0-m);x1=Math.min(W-1,x1+m);y1=Math.min(H-1,y1+m);return{x:x0,y:y0,w:x1-x0+1,h:y1-y0+1}}
function imgFrom(url){return new Promise((ok,no)=>{const im=new Image();im.onload=()=>ok(im);im.onerror=no;im.src=url})}
/* keep only the person's box, remember where it sat in the original so the hand brush can line it up */
async function finishCut(k,c){const b=alphaBox(c);if(!b)return false;const o=document.createElement('canvas');o.width=b.w;o.height=b.h;o.getContext('2d').drawImage(c,-b.x,-b.y);
  if(!ORIG[k]){ORIG[k]=DATA[k];DB.set(k+'_orig',DATA[k]).catch(()=>{})}
  const m=Object.assign({},S.meta[k],{cut:1,trim:{x:b.x,y:b.y,W:c.width,H:c.height}});delete m.face;S.meta[k]=m;clearCrops(k);
  await setImage(k,o.toDataURL('image/png'),false);save();draw();buildProps();autoFace(k);return true}
async function eraseBg(k){if(busyCut||!IMG[k])return;busyCut=1;
  try{const src=ORIG[k]?await imgFrom(ORIG[k]):IMG[k];const c=document.createElement('canvas');c.width=src.width;c.height=src.height;c.getContext('2d').drawImage(src,0,0);
    let mask=null;const say=p=>msg(t('cutLoad').replace('{p}',Math.round(p*100)));
    try{say(0);const sess=await loadCut(say);msg(t('cutRun'));await new Promise(r=>setTimeout(r,40));mask=await modnetMask(sess,c)}catch(e){console.warn('cutout',e)}
    if(!mask){try{msg(t('bgLoading'));mask=await mpMask(c)}catch(e){console.warn('segmenter',e)}}
    if(!mask){msg(t('bgFail'));return}
    applyMask(c,mask);if(!await finishCut(k,c)){msg(t('cutNone'));return}msg(t('cutDone'))}
  catch(e){console.error(e);msg(t('bgFail'))}finally{busyCut=0}}
async function restoreBg(k){const o=ORIG[k];if(!o)return;delete ORIG[k];DB.del(k+'_orig').catch(()=>{});
  if(S.meta[k]){const m=Object.assign({},S.meta[k]);delete m.cut;delete m.trim;delete m.face;S.meta[k]=m}clearCrops(k);await setImage(k,o,false);save();buildProps();autoFace(k)}
/* paint by hand: erase the background, or bring parts back from the original photo */
async function handErase(k){if(!IMG[k]||$('hb'))return;const cur=IMG[k];const m=S.meta[k]||{};const tr=R.cutOf(IMG,k)&&m.trim;
  const org=ORIG[k]?await imgFrom(ORIG[k]):cur;const W=tr?tr.W:org.width,H=tr?tr.H:org.height;
  const c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');if(tr)x.drawImage(cur,tr.x,tr.y);else x.drawImage(cur,0,0,W,H);
  const ov=document.createElement('div');ov.id='hb';ov.className='hb';ov.setAttribute('role','dialog');ov.setAttribute('aria-modal','true');
  ov.innerHTML='<div class="hbbar"><p class="hbtip"></p><div class="hbrow"><div class="seg hbm"></div><label class="hbsz"><span></span><input type="range" min="0.01" max="0.2" step="0.005" value="0.06"></label></div><div class="hbrow"><button type="button" class="hbu"></button><button type="button" class="hbc"></button><button type="button" class="hbd"></button></div></div><div class="hbwrap"></div>';
  ov.querySelector('.hbtip').textContent=t('hbTip');ov.querySelector('.hbsz span').textContent=t('hbSize');ov.querySelector('.hbu').textContent=t('hbUndo');ov.querySelector('.hbc').textContent=t('hbCancel');const done=ov.querySelector('.hbd');done.textContent=t('hbDone');done.className='hbd pri';
  let mode='erase';const mb=ov.querySelector('.hbm');const setM=()=>{mb.innerHTML='';mb.appendChild(seg([['erase',t('hbErase')],['keep',t('hbKeep')]],mode,v=>{mode=v;setM()}))};setM();
  ov.querySelector('.hbwrap').appendChild(c);document.body.appendChild(ov);document.body.style.overflow='hidden';
  const sz=ov.querySelector('.hbsz input');const undo=[];let last=null;
  const pt=e=>{const r=c.getBoundingClientRect();return[(e.clientX-r.left)*W/r.width,(e.clientY-r.top)*H/r.height]};
  const dab=(px,py)=>{const rr=+sz.value*Math.min(W,H);x.save();x.beginPath();x.arc(px,py,rr,0,Math.PI*2);if(mode==='erase'){x.globalCompositeOperation='destination-out';x.fill()}else{x.clip();x.drawImage(org,0,0,W,H)}x.restore()};
  const line=(a,b)=>{const rr=+sz.value*Math.min(W,H);const n=Math.max(1,Math.ceil(Math.hypot(b[0]-a[0],b[1]-a[1])/(rr*.3)));for(let i=1;i<=n;i++)dab(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n)};
  c.addEventListener('pointerdown',e=>{e.preventDefault();c.setPointerCapture(e.pointerId);undo.push(x.getImageData(0,0,W,H));if(undo.length>5)undo.shift();last=pt(e);dab(...last)});
  c.addEventListener('pointermove',e=>{if(!last)return;e.preventDefault();const p=pt(e);line(last,p);last=p});
  const up=()=>{last=null};c.addEventListener('pointerup',up);c.addEventListener('pointercancel',up);
  const close=()=>{ov.remove();document.body.style.overflow=''};
  ov.querySelector('.hbu').onclick=()=>{const d=undo.pop();if(d)x.putImageData(d,0,0)};ov.querySelector('.hbc').onclick=close;
  done.onclick=async()=>{close();if(!await finishCut(k,c))msg(t('cutNone'));else msg(t('bgDone'))}}
let fdP=null;
function loadFD(){if(fdP)return fdP;fdP=loadVision().then(({m,files})=>m.FaceDetector.createFromOptions(files,{baseOptions:{modelAssetPath:'https://storage.googleapis.com/mediapipe-models/face_detector/blaze_face_short_range/float16/1/blaze_face_short_range.tflite'},runningMode:'IMAGE',minDetectionConfidence:.5}));fdP.catch(()=>{fdP=null});return fdP}
async function findFaces(k,heavy){const im=IMG[k];if(!im)return null;const c=document.createElement('canvas');const sc=Math.min(1,640/Math.max(im.width,im.height));c.width=Math.round(im.width*sc);c.height=Math.round(im.height*sc);c.getContext('2d').drawImage(im,0,0,c.width,c.height);
  let b=[];if('FaceDetector' in window){try{const r=await new window.FaceDetector({maxDetectedFaces:6,fastMode:true}).detect(c);b=r.map(f=>f.boundingBox).map(q=>({x:q.x,y:q.y,w:q.width,h:q.height}))}catch(e){}}
  if(!b.length&&heavy){const fd=await loadFD();const r=fd.detect(c);b=(r.detections||[]).map(d=>d.boundingBox).map(q=>({x:q.originX,y:q.originY,w:q.width,h:q.height}))}
  if(!b.length)return null;const big=Math.max(...b.map(q=>q.h));b=b.filter(q=>q.h>big*.45);
  const x0=Math.min(...b.map(q=>q.x)),y0=Math.min(...b.map(q=>q.y)),x1=Math.max(...b.map(q=>q.x+q.w)),y1=Math.max(...b.map(q=>q.y+q.h));
  return{x:x0/c.width,y:y0/c.height,w:(x1-x0)/c.width,h:(y1-y0)/c.height,n:b.length}}
async function autoFace(k){try{const f=await findFaces(k,false);if(f&&IMG[k]){S.meta[k]=Object.assign({},S.meta[k],{face:f});save();draw();thumbsSoon()}}catch(e){}}
async function faceFocus(id,k){msg(t('faceLoading'));try{const f=await findFaces(k,true);if(!f){msg(t('faceNone'));return}S.meta[k]=Object.assign({},S.meta[k],{face:f});act(()=>patch(id,{crop:null}));msg(t('faceDone'))}catch(e){msg(t('faceNone'))}}

/* ---------- photo slots in the panel ---------- */
function slotEl(k,label,isLogo){const d=document.createElement('div');d.className='slot'+(isLogo?' logo':'')+(IMG[k]?' has':'');d.tabIndex=0;d.setAttribute('role','button');d.setAttribute('aria-label',label);
  if(IMG[k]){const im=document.createElement('img');im.src=DATA[k];im.alt='';d.appendChild(im);const x=document.createElement('button');x.type='button';x.className='x';x.textContent='×';x.setAttribute('aria-label',t('rmPhoto'));x.onclick=e=>{e.stopPropagation();removeImage(k)};d.appendChild(x)}
  else{d.innerHTML='<span><b>+</b>'+label+'</span>'}
  d.onclick=()=>pickFor(k);d.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();pickFor(k)}};
  d.addEventListener('dragover',e=>{e.preventDefault();d.classList.add('over')});d.addEventListener('dragleave',()=>d.classList.remove('over'));d.addEventListener('drop',e=>{e.preventDefault();d.classList.remove('over');loadFile(k,e.dataTransfer.files[0])});return d}
function buildSlots(){const w=$('slots');w.innerHTML='';w.appendChild(slotEl('p1',t('slotMain')));w.appendChild(slotEl('p2',t('slot2')));if(IMG.p2||IMG.p3)w.appendChild(slotEl('p3',t('slot3')));
  if(S.mode==='creative'){const used=new Set();Object.values(S.cdoc).forEach(d=>d.layers.forEach(L=>{if(L.type==='photo'&&/^u/.test(L.img)&&IMG[L.img])used.add(L.img)}));used.forEach(k=>w.appendChild(slotEl(k,t('slotMore'))))}
  const l=$('logoSlot');l.innerHTML='';l.appendChild(slotEl('logo',t('slotLogo'),true))}

/* ---------- template gallery ---------- */
let thumbT=0;function thumbsSoon(){clearTimeout(thumbT);thumbT=setTimeout(renderThumbs,280)}
const TH={sq:[220,220],st:[180,320],wd:[320,180]};
/* look categories: Best for this, All, then each vibe (only the ones this occasion has) */
function tcatsFor(){const l=tplList(),out=[{id:'best',lab:t('catBest'),list:l.slice(0,8)},{id:'all',lab:t('catAll'),list:l}];
  (R.CATS||[]).forEach(c=>{const m=l.filter(x=>(x.cats||[]).indexOf(c.id)>=0);if(m.length)out.push({id:c.id,lab:c.i+' '+(c[LANG]||c.en),list:m})});return out}
function shownTpls(){const cs=tcatsFor();let c=cs.find(x=>x.id===S.tcat);if(!c){c=cs[0];S.tcat='best'}return c.list}
function buildTcats(){const w=$('tcats');if(!w)return;const sx=w.scrollLeft;w.innerHTML='';const cs=tcatsFor();if(!cs.some(x=>x.id===S.tcat))S.tcat='best';
  cs.forEach(c=>{const b=document.createElement('button');b.type='button';b.textContent=c.lab;b.setAttribute('aria-pressed',String(S.tcat===c.id));
    b.onclick=()=>{S.tcat=c.id;save();buildTpls()};w.appendChild(b)});
  const k=cs.map(x=>x.id).join();if(w.dataset.k===k){w.scrollLeft=sx;return}w.dataset.k=k;w.scrollLeft=0;const on=w.querySelector('[aria-pressed=true]');if(on){const x=on.getBoundingClientRect().left-w.getBoundingClientRect().left;if(x+on.offsetWidth>w.clientWidth)w.scrollLeft=x-12}}
function buildTpls(){const w=$('tpls');w.innerHTML='';const cur=tplId();buildTcats();
  shownTpls().forEach(T=>{const b=document.createElement('button');b.type='button';b.dataset.tpl=T.id;b.setAttribute('aria-pressed',String(T.id===cur));const c=document.createElement('canvas');[c.width,c.height]=TH[S.size];b.appendChild(c);
    const s=document.createElement('span');s.textContent=T[LANG]||T.en;b.appendChild(s);b.onclick=()=>chooseTpl(T.id,T.id===cur?S.pal:0);w.appendChild(b)});
  buildPals();renderThumbs()}
function renderThumbs(){if(S.mode!=='simple')return;const Dd=Object.assign(dataFor(curP()),{credit:false});const cur=tplId();const btns=[...$('tpls').querySelectorAll('button')];let i=0;
  const step=()=>{const t0=performance.now();while(i<btns.length&&performance.now()-t0<24){const b=btns[i++];const c=b.querySelector('canvas');const[W,H]=TH[S.size];if(c.width!==W){c.width=W;c.height=H}
      const id=b.dataset.tpl;const d=R.build(id,W,H,Dd,R.TPL.find(x=>x.id===id).pals[id===cur?S.pal%4:0]);R.renderDoc(c.getContext('2d'),d,W,H,Dd,IMG,{preview:false})}
    if(i<btns.length)requestAnimationFrame(step)};step()}
function buildPals(){const w=$('pals');w.innerHTML='';const T=tplObj();T.pals.forEach((p,i)=>{const b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Colors '+(i+1));b.setAttribute('aria-pressed',String(S.pal%T.pals.length===i));
  p.forEach(c=>{const s=document.createElement('i');s.style.background=c;b.appendChild(s)});b.onclick=()=>chooseTpl(T.id,i);w.appendChild(b)})}
function chooseTpl(id,pal){act(()=>{S.tpl=id;S.pal=pal});setSel(null);$('tpls').querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.tpl===id)));buildPals();thumbsSoon()}
$('surprise').onclick=()=>{const v=S.tcat==='best'?tplList().slice(0,9):shownTpls();const l=v.length?v:tplList();let T,p;do{T=l[Math.floor(Math.random()*l.length)];p=Math.floor(Math.random()*T.pals.length)}while(l.length>1&&T.id===tplId()&&p===S.pal);chooseTpl(T.id,p);buildTpls()};
$('resetLay').onclick=()=>{act(()=>{const a=S.ov[S.size];if(a)delete a[tplId()]});setSel(null)};
function buildSticks(){const w=$('sticks');w.innerHTML='';[['auto',t('stickAuto')+' '+(STICK[S.occ]||'')],['none',t('stickNone')],['own',t('stickOwn')]].forEach(([id,lab])=>{const b=document.createElement('button');b.type='button';b.textContent=lab.trim();b.setAttribute('aria-pressed',String((S.stick||'auto')===id));
  b.onclick=()=>{S.stick=id;buildSticks();save();draw();thumbsSoon()};w.appendChild(b)});$('stickTxt').hidden=(S.stick||'auto')!=='own';$('stickTxt').value=S.stickTxt||''}
$('stickTxt').addEventListener('input',()=>{S.stickTxt=$('stickTxt').value;save();draw();thumbsSoon()});

/* ---------- modes and sizes ---------- */
function setMode(m){if(m===S.mode)return;if(m==='creative'){const b=hstate();syncFromSimple();ensureCdoc(S.size);commit(b)}else settleBase();S.mode=m;sel=null;pan=false;drawerK=null;save();refreshMode();draw()}
function refreshMode(){$('app').dataset.mode=S.mode;document.querySelectorAll('.modes button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.mode===S.mode)));
  $('tip').textContent=S.mode==='simple'?t('tipS'):t('tipC');placeSel();buildCtx();buildProps();buildLayers();buildDrawer();buildSlots();if(S.mode==='simple')buildTpls()}
document.querySelectorAll('.modes button').forEach(b=>b.onclick=()=>setMode(b.dataset.mode));
$('toCreative').onclick=()=>{setMode('creative');$('crSet').scrollIntoView({behavior:'smooth',block:'start'})};
$('crReset').onclick=()=>{act(()=>{delete S.cdoc[S.size];ensureCdoc(S.size)});setSel(null);buildDrawer()};
function buildSizes(){document.querySelectorAll('.sizes button').forEach(b=>{b.setAttribute('aria-pressed',String(b.dataset.size===S.size));b.onclick=()=>{S.size=b.dataset.size;sel=null;pan=false;if(S.mode==='creative')ensureCdoc(S.size);save();buildSizes();refreshMode();draw()}})}
function refreshPanels(){buildCtx();buildProps();buildLayers()}

/* ---------- occasion, board exam ---------- */
function buildOcc(){buildBx();const w=$('occ');w.innerHTML='';
  const used=new Set(),groups=GROUPS.map(g=>({lab:g[LANG],ids:g.ids.filter(id=>OCC.some(o=>o.id===id))}));groups.forEach(g=>g.ids.forEach(id=>used.add(id)));
  const rest=OCC.filter(o=>!used.has(o.id)).map(o=>o.id);if(rest.length)groups.push({lab:groups.length?t('occOther'):'',ids:rest});
  groups.forEach(g=>{if(!g.ids.length)return;if(g.lab){const h=document.createElement('h4');h.textContent=g.lab;w.appendChild(h)}
    const row=document.createElement('div');row.className='chips scroll';w.appendChild(row);
    g.ids.forEach(id=>{const o=OCC.find(x=>x.id===id);const b=document.createElement('button');b.type='button';b.innerHTML='<span>'+o.i+'</span><span>'+o[LANG]+'</span>';b.setAttribute('aria-pressed',String(S.occ===o.id));
    b.onclick=()=>{const sx=[...w.querySelectorAll('.chips')].map(r=>r.scrollLeft);S.occ=o.id;S.greet='';S.verse='';S.ref='';S.label='';S.gi=0;S.vi=0;if(S.tpl&&!tplList().some(x=>x.id===S.tpl)){S.tpl=null;S.pal=0}sel=null;fillTexts();buildOcc();[...w.querySelectorAll('.chips')].forEach((r,i)=>{r.scrollLeft=sx[i]||0});buildSticks();updCount();save();draw();buildCtx();if(S.mode==='simple')buildTpls();else buildLayers()};row.appendChild(b)})});
  const a=w.querySelector('[aria-pressed=true]');if(a){const r=a.parentNode;if(r.scrollWidth>r.clientWidth)r.scrollLeft+=a.getBoundingClientRect().left-r.getBoundingClientRect().left-r.clientWidth/2+a.clientWidth/2}}
function buildBx(){const on=S.bxOn&&S.occ==='board';$('bxset').hidden=!on;if(!on)return;
  const w=$('bxStyles');w.innerHTML='';BXS.forEach(b=>{const bt=document.createElement('button');bt.type='button';bt.textContent=b.i+' '+b[LANG];bt.setAttribute('aria-pressed',String(S.bxStyle===b.id));bt.onclick=()=>setBx(b.id);w.appendChild(bt)});
  const l=$('bxLabs');l.innerHTML='';[''].concat(BX_LABS).forEach(v=>{const bt=document.createElement('button');bt.type='button';bt.textContent=v||t('bxAuto');bt.setAttribute('aria-pressed',String((S.bxLab||'')===v));bt.onclick=()=>{S.bxLab=v;S.label='';buildBx();fillTexts();save();draw();thumbsSoon()};l.appendChild(bt)});
  const ti=$('bxTitles');ti.innerHTML='';BX_TITLES.forEach(([a,b])=>{const bt=document.createElement('button');bt.type='button';bt.textContent=a||b?((a?a+' ':'')+'Name'+(b||'')):t('bxNone');
    bt.setAttribute('aria-pressed',String((S.pre||'')===a&&(S.suf||'')===b));bt.onclick=()=>{S.pre=a;S.suf=b;buildBx();save();draw();thumbsSoon()};ti.appendChild(bt)})}
function setBx(id){const b=BXS.find(x=>x.id===id);if(!b)return;S.bxStyle=id;S.bxLab='';S.label='';S.greet='';S.verse='';S.ref='';if(S.vmode==='none')S.vmode='tl';const m=BXMAP[id];if(m){S.tpl=m[0];S.pal=m[1]}
  fillTexts();buildBx();save();draw();if(S.mode==='simple')buildTpls()}
$('bxRand').onclick=()=>{const rest=BXS.filter(b=>b.id!==S.bxStyle);setBx(rest[Math.floor(Math.random()*rest.length)].id)};

/* ---------- words ---------- */
function fillTexts(){const o=occ(S.occ);
  ['name','sub','org','ps','from','label'].forEach(k=>{$(k).value=S[k]||''});$('list').value=S.list;$('which').value=S.which;
  $('label').placeholder=defaultLabel(0);$('greet').value=S.greet||greetDefault();
  const vl=S.vmode==='en'?'en':'tl';if(S.vmode==='none'){$('verse').value=S.verse||'';$('ref').value=S.ref||''}else{const vc=verseCur();$('verse').value=S.verse||vc[0];$('ref').value=S.ref||vc[1]}
  const ct=curTone();document.querySelectorAll('#tone button[data-tone]').forEach(b=>{b.setAttribute('aria-pressed',String(b.dataset.tone===ct));b.hidden=b.dataset.tone!=='formal'&&!greetList(b.dataset.tone).length});$('another').hidden=greetList(ct).length<2;
  $('verseNext').hidden=S.vmode==='none'||verseList().length<2;buildMsgPick();
  $('greetTl').setAttribute('aria-pressed',String(S.gmode!=='en'));$('greetEn').setAttribute('aria-pressed',String(S.gmode==='en'));
  $('verseTl').setAttribute('aria-pressed',String(S.vmode==='tl'));$('verseEn').setAttribute('aria-pressed',String(S.vmode==='en'));$('verseNo').setAttribute('aria-pressed',String(S.vmode==='none'));
  $('verse').hidden=$('ref').hidden=S.vmode==='none';
  $('tabOne').setAttribute('aria-pressed',String(!S.many));$('tabMany').setAttribute('aria-pressed',String(!!S.many));$('one').hidden=!!S.many;$('many').hidden=!S.many;$('credit').checked=S.credit!==false}
const wordsChanged=()=>{save();draw();thumbsSoon();if(S.mode==='creative'&&sel)buildLayers()};
['name','sub','org','ps','from','label'].forEach(id=>$(id).addEventListener('input',()=>{S[id]=$(id).value;wordsChanged()}));
$('greet').addEventListener('input',()=>{S.greet=$('greet').value;wordsChanged()});
$('verse').addEventListener('input',()=>{S.verse=$('verse').value;wordsChanged()});
$('ref').addEventListener('input',()=>{S.ref=$('ref').value;wordsChanged()});
document.querySelectorAll('#tone button[data-tone]').forEach(b=>b.onclick=()=>{S.gtone=b.dataset.tone;S.gi=0;S.greet='';fillTexts();wordsChanged()});
$('another').onclick=()=>{S.gi=(S.gi||0)+1;S.greet='';fillTexts();wordsChanged()};
$('greetTl').onclick=()=>{S.gmode='tl';S.greet='';fillTexts();wordsChanged()};$('greetEn').onclick=()=>{S.gmode='en';S.greet='';fillTexts();wordsChanged()};
$('verseEn').onclick=()=>{S.vmode='en';S.verse='';S.ref='';fillTexts();wordsChanged()};$('verseTl').onclick=()=>{S.vmode='tl';S.verse='';S.ref='';fillTexts();wordsChanged()};
$('verseNo').onclick=()=>{S.vmode='none';S.verse='';S.ref='';fillTexts();wordsChanged()};
$('verseNext').onclick=()=>{if(S.vmode==='none')S.vmode='tl';S.vi=(S.vi||0)+1;S.verse='';S.ref='';fillTexts();wordsChanged()};
let pickOpen=false;
function buildMsgPick(){const btn=$('msgPickBtn'),box=$('msgPick');const tones=[['formal','toneFormal'],['fun','toneFun'],['short','toneShort']];
  const n=tones.reduce((a,[k])=>a+greetList(k).length,0);btn.textContent=pickOpen?t('pickClose'):t('pickOpen')(n);btn.setAttribute('aria-expanded',String(pickOpen));box.hidden=!pickOpen;if(!pickOpen){box.innerHTML='';return}
  box.innerHTML='';const ct=curTone(),cur=S.greet?null:wrap(S.gi||0,greetList(ct).length),nm=S.name||t('pickName');
  tones.forEach(([k,lab])=>{const a=greetList(k);if(!a.length)return;const h=document.createElement('h4');h.textContent=t(lab)+' · '+a.length;box.appendChild(h);
    a.forEach((g,i)=>{const b=document.createElement('button');b.type='button';b.textContent=g.replace(/\{name\}/g,nm).replace(/\{years\}/g,'');b.setAttribute('aria-pressed',String(k===ct&&i===cur));
      b.onclick=()=>{S.gtone=k;S.gi=i;S.greet='';fillTexts();wordsChanged();msg(t('pickDone'))};box.appendChild(b)})})}
$('msgPickBtn').onclick=()=>{pickOpen=!pickOpen;buildMsgPick();if(pickOpen)$('msgPick').scrollTop=0};
/* tip on the card: tap any part to move or resize; stays closed once closed */
const HINTK='pagbati-hint-closed';function hintClosed(){try{return localStorage.getItem(HINTK)==='1'}catch(e){return false}}
function showHint(){$('hintpopTxt').textContent=t('hintTxt');$('hintpopX').setAttribute('aria-label',t('hintX'));$('hintpop').hidden=hintClosed()}
$('hintpopX').onclick=()=>{$('hintpop').hidden=true;try{localStorage.setItem(HINTK,'1')}catch(e){}};
$('credit').addEventListener('change',()=>{S.credit=$('credit').checked;save();draw()});
$('tabOne').onclick=()=>{S.many=false;fillTexts();wordsChanged()};$('tabMany').onclick=()=>{S.many=true;fillTexts();updCount();renderUpcoming();wordsChanged()};
$('blank').onclick=()=>{const keep={org:S.org,from:S.from,credit:S.credit,occ:S.occ,size:S.size,mode:S.mode,tpl:S.tpl,pal:S.pal,ov:S.ov,cdoc:S.cdoc,meta:S.meta,gmode:S.gmode,vmode:S.vmode,list:S.list,which:S.which};
  S=Object.assign(defaults(),keep,{bxOn:BX});fillTexts();buildOcc();buildSticks();save();draw();thumbsSoon()};
$('sample').onclick=()=>{const keep={size:S.size,mode:S.mode,ov:S.ov,cdoc:S.cdoc,meta:S.meta,list:S.list};S=Object.assign(sample(),keep,{bxOn:BX});fillTexts();buildOcc();buildSticks();save();refreshMode();draw()};

/* ---------- many cards from a list ---------- */
let batch=[],bi=0;
const MON={jan:0,feb:1,mar:2,apr:3,may:4,jun:5,jul:6,aug:7,sep:8,oct:9,nov:10,dec:11,ene:0,peb:1,abr:3,hun:5,hul:6,ago:7,set:8,okt:9,nob:10,dis:11,mayo:4};
function parseDate(s){s=String(s||'').trim();if(!s)return null;
  let m=s.match(/^(\d{4})-(\d{1,2})-(\d{1,2})/);if(m)return{y:+m[1],m:+m[2]-1,d:+m[3]};
  m=s.match(/^(\d{1,2})[\/.-](\d{1,2})(?:[\/.-](\d{2,4}))?$/);if(m){let y=m[3]?+m[3]:null;if(y!=null&&y<100)y+=y<50?2000:1900;return{y:y,m:+m[1]-1,d:+m[2]}}
  m=s.match(/^([A-Za-z]+)\.?\s+(\d{1,2})(?:,?\s*(\d{4}))?$/);if(m&&MON[m[1].slice(0,3).toLowerCase()]!=null)return{y:m[3]?+m[3]:null,m:MON[m[1].slice(0,3).toLowerCase()],d:+m[2]};
  m=s.match(/^(\d{1,2})\s+([A-Za-z]+)\.?(?:,?\s*(\d{4}))?$/);if(m&&MON[m[2].slice(0,3).toLowerCase()]!=null)return{y:m[3]?+m[3]:null,m:MON[m[2].slice(0,3).toLowerCase()],d:+m[1]};
  const d=new Date(s);if(!isNaN(d))return{y:d.getFullYear(),m:d.getMonth(),d:d.getDate()};return null}
const HN=/^(full\s*name|complete\s*name|name|names|pangalan|buong\s*pangalan|member)$/i,HNK=/^(nickname|palayaw)$/i,HB=/^(birthday|birthdate|birth\s*date|date\s*of\s*birth|kaarawan|bday)$/i,HA=/^(anniversary|wedding\s*anniversary|wedding\s*date|anibersaryo|kasal)$/i,HS=/^(spouse|asawa|partner)$/i,HF=/^(first\s*name|given\s*name)$/i,HL=/^(last\s*name|surname|family\s*name|apelyido)$/i;
function rowsToLines(rows){rows=rows.map(r=>r.map(c=>String(c==null?'':c).trim()));let h=-1;for(let i=0;i<Math.min(10,rows.length);i++)if(rows[i].some(c=>HN.test(c)||HF.test(c))){h=i;break}if(h<0)return null;
  const Hh=rows[h],ix=re=>Hh.findIndex(c=>re.test(c));const ni=ix(HN),fi=ix(HF),li=ix(HL),ki=ix(HNK),bi_=ix(HB),ai=ix(HA),si=ix(HS);const anniv=S.occ==='anniv';const out=[];
  rows.slice(h+1).forEach(r=>{let name=ni>=0?r[ni]:[r[fi],li>=0?r[li]:''].filter(Boolean).join(' ');if(!name)return;if(anniv&&si>=0&&r[si])name=name+(LANG==='tl'?' at ':' and ')+r[si];
    const date=anniv?(ai>=0?r[ai]:''):(bi_>=0?r[bi_]:'');const nick=ki>=0&&r[ki]&&!anniv?r[ki]:'';out.push(name+(date?' | '+date:'')+(nick?' | '+nick:''))});return out}
function people(){return S.list.split(/\r?\n/).map(l=>l.trim()).filter(Boolean).map(l=>{const p=l.split('|').map(x=>x.trim());return{name:p[0],date:parseDate(p[1]),raw:p[1]||'',nick:p[2]||''}}).filter(p=>p.name)}
function nextDate(d){if(!d)return null;const now=new Date();now.setHours(0,0,0,0);let n=new Date(now.getFullYear(),d.m,d.d);if(n<now)n=new Date(now.getFullYear()+1,d.m,d.d);return n}
function filterPeople(){const all=people(),now=new Date();now.setHours(0,0,0,0);if(S.which==='all')return all;
  return all.filter(p=>{if(!p.date)return false;if(S.which==='month')return p.date.m===now.getMonth();if(S.which==='nextm')return p.date.m===(now.getMonth()+1)%12;const n=nextDate(p.date),diff=(n-now)/864e5;return diff>=0&&diff<=7})}
function curP(){return S.many&&batch.length?batch[bi]:null}
function updCount(){batch=filterPeople();if(bi>=batch.length)bi=0;$('count').textContent=batch.length?t('count')(batch.length,people().length):(S.list.trim()?t('none2'):'');updPos()}
function updPos(){$('pos').textContent=batch.length?t('of')(bi+1,batch.length):''}
function subFor(p){if(!p.date)return'';const n=nextDate(p.date);const ds=n.toLocaleDateString(LANG==='tl'?'fil-PH':'en-PH',{month:'long',day:'numeric'});if(S.occ==='anniv'&&p.date.y){const y=n.getFullYear()-p.date.y;return ds+' · '+t('years')(y)}return ds}
function renderUpcoming(){const ul=$('upc');ul.innerHTML='';const now=new Date();now.setHours(0,0,0,0);
  const ps=people().map(p=>({p,n:nextDate(p.date)})).sort((a,b)=>(a.n?a.n:Infinity)-(b.n?b.n:Infinity)).slice(0,40);
  ps.forEach(({p,n})=>{const li=document.createElement('li');const d=document.createElement('span');d.className='d';
    if(n){const diff=Math.round((n-now)/864e5);d.textContent=n.toLocaleDateString(LANG==='tl'?'fil-PH':'en-PH',{month:'short',day:'numeric'});if(diff<=7){const s=document.createElement('span');s.className='soon';s.textContent=diff===0?t('today'):t('days')(diff);li.appendChild(s)}}else d.textContent=t('noDate');
    const nm=document.createElement('span');nm.className='n';nm.textContent=p.name;
    const b=document.createElement('button');b.type='button';b.textContent='→';b.setAttribute('aria-label','Make a card for '+p.name);b.onclick=()=>{S.many=false;S.name=p.nick||p.name;S.sub=subFor(p);fillTexts();wordsChanged();cv.scrollIntoView({behavior:'smooth',block:'center'})};
    li.prepend(d);li.appendChild(nm);li.appendChild(b);ul.appendChild(li)});ul.hidden=!ps.length}
$('list').addEventListener('input',()=>{S.list=$('list').value;updCount();renderUpcoming();wordsChanged()});
$('which').addEventListener('change',()=>{S.which=$('which').value;bi=0;updCount();wordsChanged()});
$('prevP').onclick=()=>{if(batch.length){bi=(bi-1+batch.length)%batch.length;updPos();draw()}};
$('nextP').onclick=()=>{if(batch.length){bi=(bi+1)%batch.length;updPos();draw()}};
$('impBtn').onclick=()=>$('impFile').click();
$('impFile').addEventListener('change',async e=>{const f=e.target.files[0];e.target.value='';if(!f||!window.DunongImport)return;
  try{const r=await DunongImport.fromFile(f);if(!r)return;const lines=rowsToLines(r.data.rows||[]);if(!lines||!lines.length)return msg(t('impNone'));
    S.list=lines.join('\n');$('list').value=S.list;S.many=true;fillTexts();updCount();renderUpcoming();wordsChanged();msg(t('imported')(lines.length,r.name||'Excel'))}catch(err){msg(String(err.message||err))}});
$('list').addEventListener('paste',e=>{const txt=(e.clipboardData||{}).getData?e.clipboardData.getData('text/plain'):'';if(!txt||txt.indexOf('\t')<0)return;
  const rows=txt.split(/\r?\n/).map(l=>l.split('\t'));const lines=rowsToLines(rows);if(!lines||!lines.length)return;
  e.preventDefault();S.list=($('list').value.trim()?$('list').value.trim()+'\n':'')+lines.join('\n');$('list').value=S.list;updCount();renderUpcoming();wordsChanged();msg(t('imported')(lines.length,'Google Sheets'))});

/* ---------- language ---------- */
function applyLang(){
  document.querySelectorAll('[data-t]').forEach(e=>{const v=t(e.dataset.t);if(typeof v==='string')e.textContent=v});document.querySelectorAll('[data-ta]').forEach(e=>e.setAttribute('aria-label',t(e.dataset.ta)));
  [['name','nameP'],['sub','subP'],['org','orgP'],['ps','psP'],['from','fromP'],['ref','refP']].forEach(([id,k])=>{$(id).placeholder=t(k)});
  document.querySelectorAll('.lang button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.lang===LANG)));
  document.documentElement.lang=LANG==='tl'?'fil':'en';
  if(inFrame&&!EMBED){$('iab').hidden=false;$('iabTxt').textContent=t('iab');$('iabCopy').textContent=t('iabBtn');$('iabCopy').onclick=()=>window.open(location.href,'_blank')}
  fillTexts();buildOcc();buildSticks();buildSizes();refreshMode();updCount();renderUpcoming();showHint();draw()}
document.querySelectorAll('.lang button').forEach(b=>b.onclick=()=>{LANG=b.dataset.lang;try{localStorage.setItem('pagbati-lang',LANG);localStorage.setItem('agapay-lang',LANG);window.AgapayLang&&AgapayLang.show(LANG)}catch(e){}applyLang()});

/* ---------- export ---------- */
const FONT_LOADS=()=>{const a=[];R.FONTS.forEach(f=>{a.push('400 40px "'+f+'"','700 40px "'+f+'"')});a.push('800 40px Outfit','800 40px Montserrat','italic 400 40px "Instrument Serif"','italic 500 40px Lora','500 40px Lora','500 40px Fredoka','500 40px Caveat','600 40px Caveat','500 40px "Space Grotesk"');return a};
let fontsP=null;const fontsReady=()=>Promise.all([fontsP||(fontsP=Promise.all(FONT_LOADS().map(f=>document.fonts.load(f).catch(()=>{}))).then(()=>document.fonts.ready).catch(()=>{})),PBX.ready(S),PBX.ready({d:docFor(S.size,dataFor(curP()),true)})]);
const slug=s=>String(s||'card').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^A-Za-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,48)||'card';
function blobOf(size,p){return new Promise(res=>{const[W,H]=SIZES[size];const c=document.createElement('canvas');c.width=W;c.height=H;const Dd=dataFor(p);R.renderDoc(c.getContext('2d'),docFor(size,Dd,true),W,H,Dd,IMG,{preview:false});c.toBlob(res,'image/png')})}
function dlBlob(b,name){const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1500)}
const fname=(p,size)=>'pagbati-'+S.occ+'-'+slug(p?p.name:S.name)+'-'+size+'.png';
$('dl').onclick=async()=>{await fontsReady();const b=await blobOf(S.size,curP());dlBlob(b,fname(curP(),S.size));msg(t('saved'))};
$('share').onclick=async()=>{await fontsReady();const b=await blobOf(S.size,curP());const f=new File([b],fname(curP(),S.size),{type:'image/png'});
  if(navigator.canShare&&navigator.canShare({files:[f]})){try{await navigator.share({files:[f],title:'Pagbati'});msg(t('shared'))}catch(e){}}else{dlBlob(b,f.name);msg(t('noShare'))}};
$('print').onclick=async()=>{await fontsReady();msg(t('printing'));const b=await blobOf(S.size,curP());const u=await new Promise(r=>{const fr=new FileReader();fr.onload=()=>r(fr.result);fr.readAsDataURL(b)});
  const f=document.createElement('iframe');f.setAttribute('aria-hidden','true');f.style.cssText='position:fixed;right:0;bottom:0;width:0;height:0;border:0';document.body.appendChild(f);
  const d=f.contentDocument;d.open();d.write('<!doctype html><title>Pagbati</title><style>@page{margin:10mm}html,body{margin:0;height:100%}body{display:flex;align-items:center;justify-content:center}img{max-width:100%;max-height:100vh}</style><img alt="">');d.close();
  const im=d.querySelector('img');im.onload=()=>{setTimeout(()=>{try{f.contentWindow.focus();f.contentWindow.print()}catch(e){window.open(u,'_blank')}msg('');setTimeout(()=>f.remove(),60000)},50)};im.src=u};
function loadZip(){if(window.JSZip)return Promise.resolve();return new Promise((ok,no)=>{const s=document.createElement('script');s.src='https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js';s.onload=ok;s.onerror=no;document.head.appendChild(s)})}
$('dlAll').onclick=async()=>{await fontsReady();await loadZip();const z=new JSZip();const p=curP();for(const s of Object.keys(SIZES))z.file(fname(p,s),await blobOf(s,p));dlBlob(await z.generateAsync({type:'blob'}),'pagbati-'+slug(p?p.name:S.name)+'.zip');msg(t('saved'))};
$('zipAll').onclick=async()=>{if(!batch.length)return msg(t('none2'));await fontsReady();await loadZip();const z=new JSZip();const pr=$('prog');pr.hidden=false;
  for(let i=0;i<batch.length;i++){z.file(fname(batch[i],S.size),await blobOf(S.size,batch[i]));pr.firstElementChild.style.width=((i+1)/batch.length*100)+'%';msg(t('zipping')(batch.length));await new Promise(r=>setTimeout(r,0))}
  dlBlob(await z.generateAsync({type:'blob'}),'pagbati-'+S.occ+'-'+S.which+'.zip');pr.hidden=true;msg(t('zipped')(batch.length))};

/* ---------- start ---------- */
updHist();applyLang();
loadStoredImages().then(()=>{buildSlots();draw();thumbsSoon()});
fontsReady().then(()=>{draw();thumbsSoon()});
if('ResizeObserver' in window)new ResizeObserver(placeSel).observe(cv);
PBX.onAsset=()=>{draw();thumbsSoon()};
window.Pagbati={state:()=>S,doc:()=>doc,select:setSel};
})();
