/* Awitan Presenter (Dunong Agapay). Made by Dunong (https://dunong.org).
   The operator page: picks songs and lineups from an Awitan library (a team on the songs-api server,
   or Awitan's own library on this computer), turns them into slides, and sends the live slide to the
   TV and stage windows (/presenter/screen/) through the BroadcastChannel "awitan-presenter".
   Team libraries are checked for changes every few seconds, so what the worship team saves in Awitan
   shows up here, even on the slide that is on the TV. */
(function(){
'use strict';
const C=window.Chords,A=window.AwScreen;
const API=(window.SONGS_API||'https://songs-api.dunong.org').replace(/\/+$/,'');
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=A.esc,now=()=>Date.now();
const uid=(n=10)=>{const a='abcdefghijkmnpqrstuvwxyz23456789';let s='';for(const b of crypto.getRandomValues(new Uint8Array(n)))s+=a[b%a.length];return s};
const debounce=(f,ms)=>{let t;return(...a)=>{clearTimeout(t);t=setTimeout(()=>f(...a),ms)}};

/* ---------------- words ---------------- */
const TX={en:{
  home:'Agapay',lineup:'Lineup',songs:'Songs',bible:'Bible',more:'More',media:'Media',
  stop:'Stop',stopT:'Take everything off the TV (X). The TV keeps only the background.',
  sizeOnlySongs:'Size works on song slides. For Bible verses and announcements, use 🎨 Look.',sizeNow:n=>'This slide: '+n+'% (saved)',szS:'Smaller (− key)',szB:'Bigger (+ key)',
  editCuts:'Edit slides',edHow:'Each line in a box is one line on the TV. Enter starts a new line; Backspace at the start of a line joins it to the line above. An empty line starts a new slide. The TV changes as you type.',edFix:'Type over a wrong word to fix it in the song. It is saved for the whole team: Awitan, the TV, phones and the livestream.',edFixNo:'Fixing words needs the editor or worship team link. Here you can change lines and slides only; fix words in Awitan.',fixSaved:'Fixed in the song for the whole team',fixFail:'Could not fix that word here. Fix it in Awitan.',cantFix:'This link cannot change songs. Fix it in Awitan with the editor or worship team link.',bigMax:'That is as big as this slide can be',slidesN:n=>n+(n===1?' slide':' slides'),cutsDone:'Done',cutHere:'✂ New slide here',joinUp:'Join with the slide above',autoCuts:'Automatic',resetCuts:'Back to automatic',joinLine:'Join with the line above',newLine:'New line here',tvOnly:'Line breaks and cuts here are for the TV on this laptop. The song in Awitan stays as written. Fix wrong words in Awitan.',
  cutsHint:'Click between two words to start a new line there. ⤴ joins a line to the one above. Click between two lines to start a new slide. A− and A+ make a slide smaller or bigger (bigger only while it fits). The box beside each slide is a quick view. The slide you just changed shows exactly what goes on the TV. To make the slide on the TV smaller or bigger during the service, press − or + (or A− A+ above the Live slides).',
  slideN:n=>'Slide '+n,cutsOn:'Own slide cuts',
  outB:'Livestream',outT:'Lyrics on the livestream',outP:'Put the lyrics, Bible verses and sermon points over the camera picture in OBS Studio, vMix or any streaming app that can show a web page or capture a window. Only the words show, in the look you choose here. Pictures, videos and the countdown stay on the church TV.',outA:'Way 1: OBS browser source (see-through, best)',outAP:'In OBS, add a source: + › Browser. Paste this link as the URL, set Width 1920 and Height 1080, and click OK. It works on this laptop or on a separate streaming computer.',outAOn:'Send the words to the livestream link',outANeed:'Way 1 needs a team library from Awitan and internet. Choose or add a team library at the top left, or use Way 2.',outB2:'Way 2: window capture (works offline, no team needed)',outBP:'Click the button to open a green window on this laptop. In OBS add + › Window Capture and pick “Awitan Presenter · Livestream”. Right-click the source › Filters › add Chroma Key (green). The green disappears and only the words stay.',outOpen:'Open livestream window',outStyle:'Style',outBox:'Words on a dark band (easiest to read)',outPlain:'Words only, with a shadow',outTip:'When you blank the TV or hide the words, they leave the livestream too. Song credits and the verse label stay off the livestream.',outDelay:'Over the internet the words arrive about 1 second after the TV. Livestreams usually run 5 to 30 seconds behind, so viewers do not notice.',outGuide:'Step-by-step guide',olT:'Look of the words on the livestream',olNote:'Separate from the church TV, so the TV can keep big words in the middle.',olRows:'Lines on screen',olAsTV:'Same as each TV slide',ol2:'Two lines',ol1:'One line',olPos:'Place',olBottom:'Bottom',olTop:'Top',olOff:'Distance from the edge',olBand:'Behind the words',olFull:'Wide band',olFit:'Box around the words',olNone:'Nothing (shadow only)',olDark:'How dark',olPv:'Preview over a camera picture. The livestream changes right away.',
  phones:'Phones',phT:'Lyrics on phones',phP:'Members open this link on their phones: the lyrics of the whole lineup in big letters, with a Chords button for musicians. No app and no sign-up. Their phones follow the part on the TV.',
  phWhat:'Phones follow songs and sermon slides in the lineup. Bible verses, announcements and media show on the TV only.',
  phCopy:'Copy link',phShare:'Share',phTV:'Show QR code on TV',phTVt:'Lyrics on your phone',phTVs:'Scan with your phone camera',phFollow:'Phones follow the TV',
  phNoTeam:'Phones can follow when the Presenter uses a team library from Awitan. Choose or add a team library at the top left.',phErr:'Could not make the link. Check the internet and try again.',copied:'Copied',
  toLineup:'Add to the lineup',addedTo:(t,l)=>'Added "'+t+'" to '+l,noLineup:'There is no lineup yet. Make one in Awitan first.',moveUp:'Move up',moveDown:'Move down',rmLine:'Remove from the lineup',removedFrom:t=>'Removed "'+t+'"',undo:'Undo',
  dragHint:'Drag to change the order',cantEdit:'This link cannot change this lineup. Ask the song leader, or change it in Awitan.',localEdit:'To change this lineup, open Awitan on this laptop.',
  mediaAdd:'Add PDF, photos or videos',mediaP:'PDF slides (from PowerPoint, Google Slides or Canva), photos and videos. They stay on this laptop and work without internet.',mediaDrop:'You can also drop files here.',
  adding:(n,i,k)=>'Adding '+n+': '+i+' of '+k+'…',addingV:n=>'Adding '+n+'…',added:n=>'Added: '+n,photosN:n=>n+' photos',pagesN:n=>n+(n===1?' slide':' slides'),
  pdfErr:'This PDF could not be opened. If it has a password, save it again without one.',vidErr:'This video cannot play in this browser. Save or convert it as MP4 (H.264). iPhone videos: in Settings › Camera › Formats, choose Most Compatible, or share the video as MP4.',
  notSupported:n=>'This kind of file cannot be added: '+n,
  pptT:'Save the slides as a PDF first',pptP:'Awitan Presenter shows slides from a PDF. Save the PowerPoint as a PDF with your own app, then add the PDF here. Every page becomes a slide.',pptApp:'App',pptHow:'How to save as PDF',pptPick:'Choose the PDF',
  storageUse:(m,f)=>'Media on this laptop: '+m+(f?' · free space: '+f:''),delQ:n=>'Delete "'+n+'" from this laptop?',delBtn:'Delete',cancel:'Cancel',
  vPlay:'Play',vPause:'Pause',vRestart:'From the start',vLoop:'Repeat',vVol:'Volume',soundBlocked:'The TV is playing the video without sound. Click the TV window once to turn the sound on.',
  trans:'Change between slides',tFade:'Fade',tCut:'Cut (instant)',tSlide:'Slide',speed:'Speed',sQuick:'Quick',sNormal:'Normal',sSlow:'Slow',preview:'PREVIEW',live:'LIVE',goLive:'Show on TV',prev:'Back',next:'Next',black:'Black',clear:'Hide text',logo:'Logo',
  nextItem:'Next song',send:'Send',clearMsg:'Clear',stageMsg:'Message to singers (stage screen)',openTV:'Open TV screen',stage:'Stage screen',look:'Look',follow:'Phones follow',
  followTip:'Phones that opened this lineup\'s link from Awitan highlight the part on the TV',
  local:'This laptop (Awitan)',addTeam:'+ Add a team library…',synced:t=>'Updated '+t,syncing:'Checking…',offline:'Offline: showing saved songs',syncErr:'Cannot reach the team server: showing saved songs',nbOff:'Offline. Using the saved copy of the songs and lineup; the TV still works. Changes made in Awitan will come in when the signal returns.',nbErr:'Cannot reach the team server. Using the saved copy; the TV still works. Changes made in Awitan will come in when it is back.',nbQueued:n=>n+(n>1?' fixes':' fix')+' saved here, waiting to be sent.',badLink:'This team link does not work anymore. Ask for the new one.',
  pickSet:'Lineup',loadingLib:'Loading your team’s songs and lineups… The first time can take a little while; after that it opens at once.',noSets:'No lineups yet',noSetsT:'Make a lineup in Awitan. It will show up here by itself.',openAwitan:'Open Awitan',
  noSongs:'No songs yet',noSongsT:'Add songs in Awitan. They show up here by itself.',search:'Search songs',
  emptyPv:'Click a song, verse or slide on the left to see it here.',emptyLv:'Nothing on the TV yet. Click a slide to show it.',
  deck:'Sermon slides',deckSub:n=>n+' slides · Pangaral',deckGone:'These sermon slides have not arrived yet. Check the internet, or send them again from Pangaral.',deckChanged:'The sermon slides were updated',decks:'Sermon slides',decksT:'Made in Pangaral: send a sermon to a lineup there, or open it in Presenter on this computer.',makeDeck:'Open Pangaral',
  notOnSet:'Not in the lineup',key:'Key',updated:'Updated from Awitan',songChanged:t=>'Updated from Awitan: '+t,lineupChanged:'The lineup was changed in Awitan',removed:'This song was removed in Awitan',
  ref:'Bible verses',refPh:'e.g. John 3:16-18, Awit 23',version:'Version',showVerses:'Show verses',versesPer:'Verses per slide',auto:'Auto',badRef:'I could not read that verse. Try John 3:16 or Juan 3:16-18.',loadingBible:'Loading the Bible…',bibleErr:'Could not load this Bible. Check the internet once, after that it works offline.',
  recent:'Recent',
  ann:'Announcement',annTitle:'Title',annBody:'Text (an empty line starts a new slide)',annAdd:'Save announcement',
  annTeam:'Saved in the team library: every Presenter laptop of the team has them, and you can put them in the lineup.',annLocal:'Saved on this laptop. With a team library they are shared with the team and can go in the lineup.',
  addLn:'＋ Lineup',addLnT:'Add to the lineup (then drag it to its place)',cdAdd:'＋ Put in the lineup',cdItem:'Countdown',picItem:'Picture',picT:'Pictures can go in a lineup: click ＋ beside one. PDF slides and videos stay on this laptop.',
  picBig:'This picture is too big to share with the team even after making it smaller.',picWait:'Preparing the picture…',
  delAnn:n=>'Delete the announcement "'+n+'"?',delAnnTeam:'It is removed for the whole team, and from lineups that use it.',delDeck:n=>'Delete the sermon slides "'+n+'"?',
  delDeckTeam:'They are removed from the team and from lineups that use them. Pangaral keeps its own copy on the computer that made them.',delDeckLocal:'They are removed from this computer (also from Pangaral\'s list here).',
  usedIn:n=>'Used in '+n+(n===1?' lineup.':' lineups.'),deleted:'Deleted',
  loopT:'Loop: change slides by themselves and start over',loopSetT:'Loop settings',loopH:'Loop',loopSec:'Seconds per slide',loopUntil:'Stop at (optional)',loopThen:'When it stops',loopStay:'Stay on the last slide',loopNext:'Show the next lineup item',
  loopStart:'⟳ Start',loopHow:'The slides on the TV change by themselves and start over. Rows marked ⟳ in the lineup loop together as one set. The loop stops when you press Next or Back, click a slide, or put something else on the TV.',
  loopOn:(n,u)=>'Loop on: '+n+' s per slide'+(u?', until '+u:''),loopOff:'Loop stopped',loopNone:'Put something on the TV first, or mark lineup rows with ⟳.',loopRow:'Part of the loop (announcements before the service)',
  loopGo:n=>'⟳ Start the loop ('+n+')',loopStopB:'■ Stop the loop',
  pickTo:'Add to which lineup?',moveTo:'Move to which lineup?',mvRow:'Move to another lineup',nItems:n=>n+(n===1?' item':' items'),onScreen:'open now',
  already:n=>'Already in the lineup “'+n+'”.',movedTo:n=>'Moved to the lineup “'+n+'”.',deckBig:'These slides are too big to share with the team. Send them from Pangaral instead.',
  dq:'Search sermon slides',noDq:'No sermon slides match.',inSets:n=>'in '+n+(n===1?' lineup':' lineups'),cdMinN:n=>n+' min',annSub:n=>n+(n===1?' slide':' slides')+' · announcement',
  cd:'Countdown',cdMin:'Minutes',cdUntil:'Or until (time)',cdLabel:'Words above it',cdLabelDef:'The service starts in',cdShow:'Show countdown',
  pics:'Pictures',picsAdd:'Add pictures',picsT:'Posters and announcement pictures. They stay on this laptop.',
  notice:'Scrolling notice',noticePh:'e.g. Please silence your phones · Fellowship lunch after the service',noticeOn:'Show',noticeOff:'Stop',
  blank:'Blank slide (background only)',logoS:'Logo screen',saved:'Saved',del:'Delete',edit:'Edit',
  deckLook:'Sermon slides',deckOwn:'As made in Pangaral',deckMatch:'Same look as the songs',deckLookT:'With “Bottom (livestream)”, sermon slides always use the same look as the songs.',
  lookT:'Look of the TV',font:'Font',size:'Text size',color:'Text color',shadow:'Shadow',outline:'Outline',upper:'ALL CAPITAL LETTERS',boldT:'Bold',align:'Alignment',center:'Center',left:'Left',pos:'Where',middle:'Middle',bottom:'Bottom (livestream)',top:'Top',
  dim:'Darken the background',bgT:'Background',bgAdd:'+ Picture or video',bgColor:'Color',linesPer:'Lines per slide',whole:'Whole part',songInfo:'Song title and writer on the first slide',labelT:'Show the part name (Verse, Chorus)',fade:'Fade between slides',
  logoT:'Logo and church name',logoUp:'Upload logo',logoRm:'Remove logo',church:'Church name (shown on the logo screen)',done:'Done',
  joinT:'Add a team library',joinP:'Paste the team link from Awitan (Team and sharing page, "Team link"). It starts with agapay.dunong.org/songs/#join=',joinBtn:'Add',
  wtL:'New to this? Follow the step-by-step walkthroughs, with a picture of every step',wtS:'From Awitan to the church TV, the Sunday service, announcements and more',wtT:'Step-by-step walkthroughs',
  helpT:'How to use Awitan Presenter',
  instT:'Install on home screen',instS:'Opens like an app in its own window, even offline',setHelp:'Settings and help',helpS:'Steps, keys and the clicker',
  instAnd:'In Chrome, tap ⋮ at the top right, then “Add to home screen” › “Install”. In Samsung Internet: ☰ › “Add page to” › “Home screen”.',
  instIos:'In Safari, tap Share ⬆ (on iOS 26 it may be inside the ⋯ menu), then “Add to Home Screen” › “Add”.',
  instPcL:'Computer',instPc:'In Chrome, click the install icon at the right end of the address bar, or ⋮ › “Cast, save, and share” › “Install page as app”. In Edge: ⋯ › “Apps” › “Install this site as an app”.',
  instAfter:'After that, Awitan Presenter opens from its own icon in its own window, and the TV screen still opens as a second window. It keeps working without internet.',
  instIosNote:'On iPhone and iPad the installed app keeps its own storage, separate from Safari. Open it from the icon and add your team library again with the team link.',
  instNone:'No Install option? The app may already be installed: look for its icon. Private or incognito windows cannot install.',
  instInApp:'You are inside Messenger or Facebook, where apps cannot be installed. Tap ⋮ or ⋯, choose “Open in browser” (Chrome or Safari), then try again.',
  instHave:'Awitan Presenter is already installed, and this is the app.',instDone:'Installed. Find the icon in your Start menu, Applications, home screen or app list.',instHelp:'Install help and fixes ›',
  tvBlocked:'The browser blocked the new window. Allow pop-ups for this site, then click again.',tvOpen:'TV screen is open',
  keysT:'Keys and clicker',
  setupDone:'Got it',
  phonesOn:'Phones that opened the lineup link now follow the TV.',phonesNeed:'Phones follow works with a team library and a song from the lineup.',
  slides:n=>n+(n===1?' slide':' slides'),
  tl:'Tagalog'
},tl:{
  home:'Agapay',lineup:'Lineup',songs:'Songs',bible:'Bible',more:'Iba pa',media:'Media',
  stop:'Stop',stopT:'Alisin ang lahat sa TV (X). Background na lang ang matitira.',
  sizeOnlySongs:'Para sa slides ng kanta ang size. Sa Bible verses at announcements, gamitin ang 🎨 Itsura.',sizeNow:n=>'Slide na ito: '+n+'% (naka-save)',szS:'Paliitin (− key)',szB:'Palakihin (+ key)',
  editCuts:'Ayusin ang slides',edHow:'Isang line sa TV ang bawat line sa box. Bagong line ang Enter; ang Backspace sa simula ng line ay nagsasama nito sa line sa itaas. Bagong slide ang walang lamang line. Nagbabago ang TV habang nagta-type.',edFix:'I-type sa ibabaw ng maling salita para ayusin ito sa song. Naka-save ito para sa buong team: Awitan, TV, phones at livestream.',edFixNo:'Kailangan ng editor o worship team link para mag-ayos ng salita. Lines at slides lang ang mababago rito; ayusin ang salita sa Awitan.',fixSaved:'Naayos sa song para sa buong team',fixFail:'Hindi maayos dito ang salitang iyon. Ayusin ito sa Awitan.',cantFix:'Hindi kayang baguhin ng link na ito ang songs. Ayusin ito sa Awitan gamit ang editor o worship team link.',bigMax:'Iyan na ang pinakamalaki para sa slide na ito',slidesN:n=>n+' slide',cutsDone:'Tapos',cutHere:'✂ Bagong slide dito',joinUp:'Isama sa slide sa itaas',autoCuts:'Automatic',resetCuts:'Ibalik sa automatic',joinLine:'Isama sa line sa itaas',newLine:'Bagong line dito',tvOnly:'Para sa TV sa laptop na ito ang hati ng lines at slides dito. Hindi nagbabago ang kanta sa Awitan. Ayusin sa Awitan ang maling salita.',
  cutsHint:'I-click ang pagitan ng dalawang salita para magsimula ng bagong line doon. Ang ⤴ ay nagsasama ng line sa nasa itaas. I-click ang pagitan ng dalawang line para sa bagong slide. Ang A− at A+ ay nagpapaliit o nagpapalaki ng slide (lumalaki lang hangga\'t kasya). Mabilisang tingin ang kahon sa tabi ng bawat slide. Ang slide na kababago mo lang ang eksaktong lalabas sa TV. Para paliitin o palakihin ang slide sa TV habang may service, pindutin ang − o + (o ang A− A+ sa itaas ng Live slides).',
  slideN:n=>'Slide '+n,cutsOn:'Sariling hati ng slides',
  outB:'Livestream',outT:'Lyrics sa livestream',outP:'Ilagay ang lyrics, Bible verses at sermon points sa ibabaw ng camera sa OBS Studio, vMix o kahit anong streaming app na kayang magpakita ng web page o mag-capture ng window. Words lang ang lalabas, sa itsurang pipiliin mo rito. Mananatili sa church TV ang pictures, videos at countdown.',outA:'Paraan 1: OBS browser source (see-through, pinakamaganda)',outAP:'Sa OBS, magdagdag ng source: + › Browser. I-paste ang link na ito bilang URL, gawing 1920 ang Width at 1080 ang Height, at i-click ang OK. Gumagana ito sa laptop na ito o sa hiwalay na streaming computer.',outAOn:'Ipadala ang words sa livestream link',outANeed:'Kailangan ng Paraan 1 ang team library mula sa Awitan at internet. Pumili o magdagdag ng team library sa kaliwang itaas, o gamitin ang Paraan 2.',outB2:'Paraan 2: window capture (gumagana kahit offline, walang team na kailangan)',outBP:'I-click ang button para magbukas ng green na window sa laptop na ito. Sa OBS, magdagdag ng + › Window Capture at piliin ang “Awitan Presenter · Livestream”. I-right-click ang source › Filters › magdagdag ng Chroma Key (green). Mawawala ang green at words na lang ang matitira.',outOpen:'Buksan ang livestream window',outStyle:'Style',outBox:'Words sa madilim na band (pinakamadaling basahin)',outPlain:'Words lang, may shadow',outTip:'Kapag binlangko mo ang TV o itinago ang words, mawawala rin sila sa livestream. Hindi lumalabas sa livestream ang song credits at label ng verse.',outDelay:'Sa internet, mga 1 segundo pagkatapos ng TV dumarating ang words. Karaniwang 5 hanggang 30 segundong huli ang livestreams, kaya hindi ito napapansin ng viewers.',outGuide:'Hakbang-hakbang na gabay',olT:'Itsura ng words sa livestream',olNote:'Hiwalay sa TV ng church, kaya puwedeng manatiling malaki at nasa gitna ang words sa TV.',olRows:'Lines sa screen',olAsTV:'Kapareho ng bawat slide sa TV',ol2:'Dalawang line',ol1:'Isang line',olPos:'Puwesto',olBottom:'Ibaba',olTop:'Itaas',olOff:'Layo mula sa gilid',olBand:'Sa likod ng words',olFull:'Malapad na band',olFit:'Box sa paligid ng words',olNone:'Wala (shadow lang)',olDark:'Gaano kadilim',olPv:'Preview sa ibabaw ng camera. Nagbabago agad ang livestream.',
  phones:'Phones',phT:'Lyrics sa phones',phP:'Bubuksan ng members ang link na ito sa phone nila: lyrics ng buong lineup sa malalaking letters, may Chords button para sa musicians. Walang app at walang sign-up. Sumusunod ang phones nila sa bahaging nasa TV.',
  phWhat:'Sumusunod ang phones sa songs at sermon slides na nasa lineup. Sa TV lang lumalabas ang Bible verses, announcements at media.',
  phCopy:'I-copy ang link',phShare:'I-share',phTV:'Ipakita ang QR code sa TV',phTVt:'Lyrics sa phone mo',phTVs:'I-scan gamit ang camera ng phone',phFollow:'Sumunod ang phones sa TV',
  phNoTeam:'Makakasunod ang phones kapag team library mula sa Awitan ang gamit ng Presenter. Pumili o magdagdag ng team library sa kaliwang itaas.',phErr:'Hindi magawa ang link. I-check ang internet at subukan ulit.',copied:'Na-copy',
  toLineup:'Idagdag sa lineup',addedTo:(t,l)=>'Naidagdag ang "'+t+'" sa '+l,noLineup:'Wala pang lineup. Gumawa muna sa Awitan.',moveUp:'Itaas',moveDown:'Ibaba',rmLine:'Alisin sa lineup',removedFrom:t=>'Inalis ang "'+t+'"',undo:'Ibalik',
  dragHint:'I-drag para palitan ang order',cantEdit:'Hindi kayang baguhin ng link na ito ang lineup na ito. Sabihan ang song leader, o baguhin sa Awitan.',localEdit:'Para baguhin ang lineup na ito, buksan ang Awitan sa laptop na ito.',
  mediaAdd:'Magdagdag ng PDF, photos o videos',mediaP:'PDF slides (mula sa PowerPoint, Google Slides o Canva), photos at videos. Nasa laptop na ito lang sila at gumagana kahit walang internet.',mediaDrop:'Puwede ring i-drop dito ang files.',
  adding:(n,i,k)=>'Idinadagdag ang '+n+': '+i+' sa '+k+'…',addingV:n=>'Idinadagdag ang '+n+'…',added:n=>'Naidagdag: '+n,photosN:n=>n+' photos',pagesN:n=>n+' slide'+(n===1?'':'s'),
  pdfErr:'Hindi mabuksan ang PDF na ito. Kung may password, i-save ulit nang walang password.',vidErr:'Hindi ma-play ang video na ito sa browser. I-save o i-convert bilang MP4 (H.264). Sa iPhone: Settings › Camera › Formats, piliin ang Most Compatible, o i-share ang video bilang MP4.',
  notSupported:n=>'Hindi puwedeng idagdag ang ganitong file: '+n,
  pptT:'I-save muna bilang PDF ang slides',pptP:'Sa PDF kumukuha ng slides ang Awitan Presenter. I-save ang PowerPoint bilang PDF gamit ang sarili mong app, saka idagdag dito ang PDF. Bawat page ay magiging slide.',pptApp:'App',pptHow:'Paano i-save bilang PDF',pptPick:'Piliin ang PDF',
  storageUse:(m,f)=>'Media sa laptop na ito: '+m+(f?' · bakanteng space: '+f:''),delQ:n=>'Burahin ang "'+n+'" sa laptop na ito?',delBtn:'Burahin',cancel:'Huwag na',
  vPlay:'I-play',vPause:'I-pause',vRestart:'Mula sa simula',vLoop:'Ulitin',vVol:'Lakas ng tunog',soundBlocked:'Walang tunog ang video sa TV. I-click nang isang beses ang TV window para lumabas ang tunog.',
  trans:'Paglipat ng slides',tFade:'Fade',tCut:'Cut (biglaan)',tSlide:'Slide',speed:'Bilis',sQuick:'Mabilis',sNormal:'Katamtaman',sSlow:'Mabagal',preview:'PREVIEW',live:'LIVE',goLive:'Ilabas sa TV',prev:'Bumalik',next:'Susunod',black:'Black',clear:'Itago ang text',logo:'Logo',
  nextItem:'Susunod na kanta',send:'Ipadala',clearMsg:'Alisin',stageMsg:'Message sa singers (stage screen)',openTV:'Buksan ang TV screen',stage:'Stage screen',look:'Itsura',follow:'Sumunod ang phones',
  followTip:'Ang phones na nagbukas ng lineup link mula sa Awitan ay magha-highlight ng bahaging nasa TV',
  local:'Ang laptop na ito (Awitan)',addTeam:'+ Magdagdag ng team library…',synced:t=>'Updated '+t,syncing:'Tinitingnan…',offline:'Offline: naka-save na songs ang ipinapakita',syncErr:'Hindi maabot ang team server: naka-save na songs ang ipinapakita',nbOff:'Offline. Ginagamit ang naka-save na kopya ng songs at lineup; gumagana pa rin ang TV. Papasok ang changes mula sa Awitan pagbalik ng signal.',nbErr:'Hindi maabot ang team server. Ginagamit ang naka-save na kopya; gumagana pa rin ang TV. Papasok ang changes mula sa Awitan pagbalik nito.',nbQueued:n=>n+' fix ang naka-save dito, naghihintay na maipadala.',badLink:'Hindi na gumagana ang team link na ito. Hingin ang bago.',
  pickSet:'Lineup',loadingLib:'Kinukuha ang songs at lineups ng team… Medyo matagal sa unang bukas; pagkatapos noon, mabilis na itong bubukas.',noSets:'Wala pang lineup',noSetsT:'Gumawa ng lineup sa Awitan. Lalabas ito rito nang kusa.',openAwitan:'Buksan ang Awitan',
  noSongs:'Wala pang songs',noSongsT:'Magdagdag ng songs sa Awitan. Lalabas ang mga ito rito nang kusa.',search:'Hanapin ang kanta',
  emptyPv:'I-click ang kanta, verse o slide sa kaliwa para makita rito.',emptyLv:'Wala pang nasa TV. I-click ang slide para ilabas.',
  deck:'Sermon slides',deckSub:n=>n+' slides · Pangaral',deckGone:'Hindi pa dumarating ang sermon slides na ito. Tingnan ang internet, o ipadala ulit mula sa Pangaral.',deckChanged:'Na-update ang sermon slides',decks:'Sermon slides',decksT:'Gawa sa Pangaral: ipadala roon ang sermon sa isang lineup, o buksan ito sa Presenter sa computer na ito.',makeDeck:'Buksan ang Pangaral',
  notOnSet:'Wala sa lineup',key:'Key',updated:'Na-update mula sa Awitan',songChanged:t=>'Na-update mula sa Awitan: '+t,lineupChanged:'Binago ang lineup sa Awitan',removed:'Tinanggal ang kantang ito sa Awitan',
  ref:'Bible verses',refPh:'hal. Juan 3:16-18, Awit 23',version:'Version',showVerses:'Ipakita ang verses',versesPer:'Verses bawat slide',auto:'Auto',badRef:'Hindi ko mabasa ang verse. Subukan ang Juan 3:16 o John 3:16-18.',loadingBible:'Nilo-load ang Bible…',bibleErr:'Hindi ma-load ang Bible. Mag-internet muna minsan, pagkatapos gagana na kahit offline.',
  recent:'Kamakailan',
  ann:'Announcement',annTitle:'Title',annBody:'Text (ang bakanteng line ay bagong slide)',annAdd:'I-save ang announcement',
  annTeam:'Naka-save sa team library: nasa bawat Presenter laptop ng team, at puwedeng ilagay sa lineup.',annLocal:'Naka-save sa laptop na ito. Kapag may team library, kasama ito ng team at puwedeng ilagay sa lineup.',
  addLn:'＋ Lineup',addLnT:'Idagdag sa lineup (tapos i-drag sa tamang puwesto)',cdAdd:'＋ Ilagay sa lineup',cdItem:'Countdown',picItem:'Picture',picT:'Puwedeng ilagay sa lineup ang pictures: i-click ang ＋ sa tabi nito. Nasa laptop na ito lang ang PDF slides at videos.',
  picBig:'Masyadong malaki ang picture na ito para i-share sa team kahit pinaliit na.',picWait:'Inihahanda ang picture…',
  delAnn:n=>'Burahin ang announcement na "'+n+'"?',delAnnTeam:'Mabubura ito para sa buong team, at sa lineups na gumagamit nito.',delDeck:n=>'Burahin ang sermon slides na "'+n+'"?',
  delDeckTeam:'Mabubura ito sa team at sa lineups na gumagamit nito. May sariling kopya ang Pangaral sa computer na gumawa nito.',delDeckLocal:'Mabubura ito sa computer na ito (pati sa listahan ng Pangaral dito).',
  usedIn:n=>'Ginagamit sa '+n+' lineup.',deleted:'Nabura na',
  loopT:'Loop: kusang nagpapalit ng slides at umuulit',loopSetT:'Settings ng loop',loopH:'Loop',loopSec:'Segundo bawat slide',loopUntil:'Ihinto sa oras na (optional)',loopThen:'Pagkahinto',loopStay:'Manatili sa huling slide',loopNext:'Ilabas ang susunod sa lineup',
  loopStart:'⟳ Simulan',loopHow:'Kusang nagpapalit ang slides sa TV at umuulit. Magkakasamang umiikot bilang isang set ang rows na may ⟳ sa lineup. Hihinto ang loop kapag pinindot ang Next o Back, nag-click ng slide, o may ibang inilabas sa TV.',
  loopOn:(n,u)=>'Naka-on ang loop: '+n+' s bawat slide'+(u?', hanggang '+u:''),loopOff:'Inihinto ang loop',loopNone:'Maglabas muna ng kahit ano sa TV, o lagyan ng ⟳ ang rows sa lineup.',loopRow:'Kasama sa loop (announcements bago mag-service)',
  loopGo:n=>'⟳ Simulan ang loop ('+n+')',loopStopB:'■ Ihinto ang loop',
  pickTo:'Saang lineup idadagdag?',moveTo:'Saang lineup ililipat?',mvRow:'Ilipat sa ibang lineup',nItems:n=>n+' item',onScreen:'bukas ngayon',
  already:n=>'Nasa lineup na “'+n+'” na ito.',movedTo:n=>'Nailipat sa lineup na “'+n+'”.',deckBig:'Masyadong malaki ang slides na ito para i-share sa team. Ipadala na lang mula sa Pangaral.',
  dq:'Hanapin ang sermon slides',noDq:'Walang sermon slides na tugma.',inSets:n=>'nasa '+n+' lineup',cdMinN:n=>n+' min',annSub:n=>n+' slide · announcement',
  cd:'Countdown',cdMin:'Minutes',cdUntil:'O hanggang (oras)',cdLabel:'Salita sa itaas',cdLabelDef:'Magsisimula ang service sa',cdShow:'Ipakita ang countdown',
  pics:'Pictures',picsAdd:'Magdagdag ng pictures',picsT:'Posters at announcement pictures. Nasa laptop na ito lang.',
  notice:'Tumatakbong notice',noticePh:'hal. Paki-silent ang phones · May fellowship lunch pagkatapos ng service',noticeOn:'Ipakita',noticeOff:'Itigil',
  blank:'Blank slide (background lang)',logoS:'Logo screen',saved:'Na-save',del:'Burahin',edit:'I-edit',
  deckLook:'Sermon slides',deckOwn:'Gaya ng ginawa sa Pangaral',deckMatch:'Kapareho ng itsura ng songs',deckLookT:'Kapag “Ibaba (livestream)”, laging kapareho ng itsura ng songs ang sermon slides.',
  lookT:'Itsura ng TV',font:'Font',size:'Laki ng text',color:'Kulay ng text',shadow:'Shadow',outline:'Outline',upper:'LAHAT CAPITAL LETTERS',boldT:'Bold',align:'Ayos',center:'Gitna',left:'Kaliwa',pos:'Saan',middle:'Gitna',bottom:'Ibaba (livestream)',top:'Itaas',
  dim:'Padilimin ang background',bgT:'Background',bgAdd:'+ Picture o video',bgColor:'Kulay',linesPer:'Lines bawat slide',whole:'Buong bahagi',songInfo:'Title at writer ng kanta sa unang slide',labelT:'Ipakita ang pangalan ng bahagi (Verse, Chorus)',fade:'Fade sa pagitan ng slides',
  logoT:'Logo at pangalan ng church',logoUp:'I-upload ang logo',logoRm:'Alisin ang logo',church:'Pangalan ng church (nasa logo screen)',done:'Tapos',
  joinT:'Magdagdag ng team library',joinP:'I-paste ang team link mula sa Awitan (Team and sharing page, "Team link"). Nagsisimula ito sa agapay.dunong.org/songs/#join=',joinBtn:'Idagdag',
  wtL:'Bago rito? Sundan ang hakbang-hakbang na walkthroughs, may picture ng bawat hakbang',wtS:'Mula Awitan hanggang TV ng church, Sunday service, announcements at iba pa',wtT:'Hakbang-hakbang na walkthroughs',
  helpT:'Paano gamitin ang Awitan Presenter',
  instT:'Ilagay sa home screen',instS:'Bubukas na parang app sa sarili nitong window, kahit offline',setHelp:'Settings at tulong',helpS:'Steps, keys at clicker',
  instAnd:'Sa Chrome, pindutin ang ⋮ sa kanang itaas, tapos “Add to home screen” › “Install”. Sa Samsung Internet: ☰ › “Add page to” › “Home screen”.',
  instIos:'Sa Safari, pindutin ang Share ⬆ (sa iOS 26, puwedeng nasa ⋯ menu ito), tapos “Add to Home Screen” › “Add”.',
  instPcL:'Computer',instPc:'Sa Chrome, i-click ang install icon sa dulo ng address bar, o ⋮ › “Cast, save, and share” › “Install page as app”. Sa Edge: ⋯ › “Apps” › “Install this site as an app”.',
  instAfter:'Pagkatapos, bubukas ang Awitan Presenter mula sa sarili nitong icon at sariling window, at magbubukas pa rin ang TV screen bilang pangalawang window. Gagana ito kahit walang internet.',
  instIosNote:'Sa iPhone at iPad, may sariling storage ang naka-install na app, hiwalay sa Safari. Buksan ito mula sa icon at idagdag ulit ang team library gamit ang team link.',
  instNone:'Walang Install? Baka naka-install na ito: hanapin ang icon. Hindi rin makaka-install sa private o incognito window.',
  instInApp:'Nasa loob ka ng Messenger o Facebook, kaya hindi ito ma-install dito. Pindutin ang ⋮ o ⋯, piliin ang “Open in browser” (Chrome o Safari), tapos subukan ulit.',
  instHave:'Naka-install na ang Awitan Presenter, at ito na ang app.',instDone:'Na-install na. Hanapin ang icon sa Start menu, Applications, home screen o listahan ng apps.',instHelp:'Tulong sa pag-install ›',
  tvBlocked:'Hinarangan ng browser ang bagong window. I-allow ang pop-ups para sa site na ito, saka i-click ulit.',tvOpen:'Bukas na ang TV screen',
  keysT:'Keys at clicker',
  setupDone:'Sige',
  phonesOn:'Sumusunod na sa TV ang phones na nagbukas ng lineup link.',phonesNeed:'Gumagana ang Sumunod ang phones sa team library at kantang nasa lineup.',
  slides:n=>n+' slide'+(n===1?'':'s'),
  tl:'English'
}};
let LANG=localStorage.getItem('agapay-lang')||localStorage.getItem('presenter-lang')||('tl');
const T=(k,...a)=>{const v=(TX[LANG]||TX.en)[k];return typeof v==='function'?v(...a):(v==null?(TX.en[k]==null?k:(typeof TX.en[k]==='function'?TX.en[k](...a):TX.en[k])):v)};

/* ---------------- settings on this laptop ---------------- */
const PKEY='presenter-prefs';
const P=Object.assign({src:'',set:{},theme:{...A.DEF_THEME},lines:4,songInfo:true,logo:'',name:'',media:[],extras:[],notice:'',recent:[],ver:'bsb',vps:0,helpSeen:false,follow:false,cdMin:5,cdLabel:''},JSON.parse(localStorage.getItem(PKEY)||'{}'));
P.theme={...A.DEF_THEME,...P.theme};if(!P.cuts||typeof P.cuts!=='object')P.cuts={};if(P.theme.fade===false&&!P.theme.transSet){P.theme.trans='cut'}delete P.theme.fade;if(P.vol==null)P.vol=1;
const saveP=debounce(()=>{try{localStorage.setItem(PKEY,JSON.stringify(P))}catch(e){}},200);
let TEAMS=[];try{TEAMS=JSON.parse(localStorage.getItem('presenter-teams')||'[]')}catch(e){}
const saveTeams=()=>{try{localStorage.setItem('presenter-teams',JSON.stringify(TEAMS))}catch(e){}};

/* team libraries Awitan already knows on this computer (same website, same storage) */
function awitanTeams(){try{return (JSON.parse(localStorage.getItem('songs-wslist')||'[]')).filter(w=>w.team&&w.team.id&&w.team.key).map(w=>({id:w.team.id,key:w.team.key,name:w.name||''}))}catch(e){return []}}
function sources(){
  const m=new Map();for(const t of [...awitanTeams(),...TEAMS])if(!m.has(t.id))m.set(t.id,{...t});else{const x=m.get(t.id);if(!x.name&&t.name)x.name=t.name;x.key=t.key||x.key}
  return [...m.values()];
}
function curSource(){const list=sources();if(P.src==='local')return {local:true};return list.find(t=>t.id===P.src)||(list[0]||{local:true})}

/* ---------------- the library copy ---------------- */
let D={songs:{},sets:{},decks:{},cursor:0,synced:0};let SRC=null;
const dkey=s=>s.local?'local':'team:'+s.id;
async function loadData(){
  SRC=curSource();if(!SRC.local)P.src=SRC.id;else P.src='local';saveP();
  if(SRC.local)D=await readAwitanLocal()||{songs:{},sets:{},cursor:0,synced:0};
  else D=await A.idbGet('data',dkey(SRC)).catch(()=>null)||await seedFromAwitan(SRC)||{songs:{},sets:{},cursor:0,synced:0};
  D.songs=D.songs||{};D.sets=D.sets||{};D.decks=D.decks||{};D.groups=D.groups||{};
  for(const [k,d] of Object.entries(D.decks))if(d&&d.deleted&&(d.slides||d.img)){D.decks[k]=slimGone(d);OLDGONE.add(k)}
}
const persist=debounce(()=>{if(SRC&&!SRC.local)A.idbPut('data',dkey(SRC),D).catch(()=>{})},400);

/* Awitan's own library on this computer (IndexedDB dunong-songs › data › local), read only */
function readAwitanLocal(wsid){return new Promise(ok=>{let r;try{r=indexedDB.open('dunong-songs',1)}catch(e){ok(null);return}
  r.onupgradeneeded=()=>{const d=r.result;if(!d.objectStoreNames.contains('data'))d.createObjectStore('data');if(!d.objectStoreNames.contains('blobs'))d.createObjectStore('blobs')};
  r.onerror=()=>ok(null);r.onsuccess=()=>{const d=r.result;try{const q=d.transaction('data').objectStore('data').get(wsid||'local');q.onsuccess=()=>{d.close();const x=q.result;ok(x?{songs:x.songs||{},sets:x.sets||{},groups:x.groups||{},decks:x.decks||{},cursor:x.cursor||0,synced:now()}:null)};q.onerror=()=>{d.close();ok(null)}}catch(e){d.close();ok(null)}}})}
/* the first time a team opens here, start from the copy Awitan already keeps on this computer (same team, same link),
   so the songs show at once and only what changed since then is downloaded */
async function seedFromAwitan(src){try{const w=(JSON.parse(localStorage.getItem('songs-wslist')||'[]')).find(x=>x.team&&x.team.id===src.id&&x.team.key===src.key);
  if(!w)return null;const x=await readAwitanLocal(w.id);if(!x||!x.cursor)return null;return {songs:x.songs,sets:x.sets,groups:x.groups,decks:x.decks,cursor:x.cursor,synced:0}}catch(e){return null}}

/* ---------------- staying in step with Awitan ---------------- */
let syncState='',syncing=false,syncT=null,fails=0;
/* lineups changed here and not yet on the team server (kept if the internet is down) */
let PENDING={};try{PENDING=JSON.parse(localStorage.getItem('presenter-pending')||'{}')}catch(e){}
const savePending=()=>{try{localStorage.setItem('presenter-pending',JSON.stringify(PENDING))}catch(e){}};
/* songs fixed here (quick text fix), waiting to be sent: {songId: updated} */
let PDECK={};try{PDECK=JSON.parse(localStorage.getItem('presenter-pdeck')||'{}')}catch(e){}
const savePdeck=()=>{try{localStorage.setItem('presenter-pdeck',JSON.stringify(PDECK))}catch(e){}};
let PSONG={};try{PSONG=JSON.parse(localStorage.getItem('presenter-psong')||'{}')}catch(e){}
const savePsong=()=>{try{localStorage.setItem('presenter-psong',JSON.stringify(PSONG))}catch(e){}};
async function api(path,opt={}){
  const h={'Content-Type':'application/json'};if(SRC&&SRC.key)h.Authorization='Bearer '+SRC.key;
  const r=await fetch(API+path,{method:opt.method||'GET',headers:h,body:opt.body?JSON.stringify(opt.body):undefined,cache:'no-store',keepalive:!!opt.keepalive});
  if(r.status===401){const e=new Error('badkey');e.code=401;throw e}
  if(!r.ok){let m='HTTP '+r.status;try{m=(await r.json()).error||m}catch(e){}const e=new Error(m);e.status=r.status;throw e}
  return r.json();
}
function setSync(s){syncState=s;const el=$('#sync');const map={ok:['',T('synced',ago(D.synced))],busy:['busy',T('syncing')],off:['off',T('offline')],err:['err',T('syncErr')],bad:['err',T('badLink')]};
  const [c,t]=map[s]||['',''];el.className='sync '+c;el.textContent=s==='ok'?T('synced',ago(D.synced)):t.split(':')[0];el.title=t;
  /* a plain line under the top bar when the team server cannot be reached, so a volunteer knows the TV keeps working */
  const nb=$('#netbar');if(nb&&!(SRC&&SRC.local)){const q=Object.keys(PENDING).filter(id=>D.sets[id]).length+Object.keys(PSONG).filter(id=>D.songs[id]).length+Object.keys(PDECK).filter(id=>D.decks[id]).length;let m=s==='off'?T('nbOff'):s==='err'?T('nbErr'):s==='bad'?T('badLink'):'';
    if(m&&q)m+=' '+T('nbQueued',q);const was=nb.hidden;nb.hidden=!m;nb.textContent=m;if(was!==nb.hidden&&typeof fitTop==='function')fitTop()}else if(nb&&!nb.hidden){nb.hidden=true;fitTop()}}
function ago(t){if(!t)return '';const s=Math.round((now()-t)/1000);if(s<10)return LANG==='tl'?'ngayon lang':'just now';if(s<60)return s+'s';const m=Math.round(s/60);return m<60?m+' min':new Date(t).toLocaleTimeString([],{hour:'numeric',minute:'2-digit'})}
setInterval(()=>{if(syncState==='ok')setSync('ok')},10000);
/* a change made while a sync is on its way is sent right after it, not on the next round */
let pullAgain=false;
/* sermon slides deleted before deletes freed the space: the server still holds their slides, so send the delete again without them */
const OLDGONE=new Set();
function freeOldGone(){if(!OLDGONE.size||!canEditSets())return;for(const id of OLDGONE){const d=D.decks[id];if(d&&d.deleted){PDECK[id]=d.updated=Math.max(now(),(d.updated||0)+1)}}OLDGONE.clear();savePdeck();persist();setTimeout(()=>pull(),50)}
async function pull(){
  if(syncing){pullAgain=true;return}if(!SRC)return;syncing=true;const S0=SRC;
  try{
    if(S0.local){const nd=await readAwitanLocal();if(nd&&SRC===S0)applyAll(nd);if(SRC===S0){D.synced=now();setSync('ok')}return}
    if(!navigator.onLine){setSync('off');return}
    let more=true,g=0;const changed={songs:new Set(),sets:new Set(),decks:new Set()};const had=Object.keys(D.songs).length>0;
    while(more&&g++<30){
      const sent=Object.keys(PENDING).filter(id=>D.sets[id]).map(id=>({kind:'set',id,data:{...D.sets[id]},updated:D.sets[id].updated}))
        .concat(Object.keys(PSONG).filter(id=>D.songs[id]).map(id=>({kind:'song',id,data:{...D.songs[id]},updated:D.songs[id].updated})))
        .concat(Object.keys(PDECK).filter(id=>D.decks[id]).map(id=>({kind:'deck',id,data:D.decks[id].deleted?null:{...D.decks[id]},updated:D.decks[id].updated,deleted:!!D.decks[id].deleted})));
      const r=await api('/api/t/'+S0.id+'/sync',{method:'POST',body:{since:D.cursor||0,changes:sent}});
      if(SRC!==S0)return;
      for(const c of sent){if(c.kind==='set'&&PENDING[c.id]===c.updated)delete PENDING[c.id];if(c.kind==='song'&&PSONG[c.id]===c.updated)delete PSONG[c.id];if(c.kind==='deck'&&PDECK[c.id]===c.updated)delete PDECK[c.id]}savePending();savePsong();savePdeck();
      if(r.grp!==undefined)SRC.grp=r.grp;if(r.role&&SRC.role!==r.role){SRC.role=r.role;const tm=TEAMS.find(x=>x.id===SRC.id);if(tm){tm.role=r.role;saveTeams()}if(PV&&PV.edit)drawPreview()}
      for(const b of r.rejected||[]){if(b.kind==='song'){if(!b.gone&&b.data)D.songs[b.id]={...b.data,id:b.id,updated:b.updated};changed.songs.add(b.id);toast(T('cantFix'),7000);continue}
        if(b.kind!=='set')continue;if(b.gone)delete D.sets[b.id];else D.sets[b.id]={...(b.data||{}),id:b.id,updated:b.updated,deleted:!!b.deleted};changed.sets.add(b.id);toast(T('cantEdit'),6000)}
      for(const it of r.items){
        if(it.kind==='grp'){D.groups=D.groups||{};D.groups[it.id]={...(it.data||{}),id:it.id,deleted:!!it.deleted,updated:it.updated};changed.sets.add('');continue}/* small group names, for the lineup list */
        const coll=it.kind==='song'?D.songs:it.kind==='set'?D.sets:it.kind==='deck'?D.decks:null;if(!coll)continue;
        const loc=coll[it.id];if(loc&&loc.updated>=it.updated&&!!loc.deleted===!!it.deleted)continue;
        if(loc&&loc.updated>it.updated&&(PDECK[it.id]||PSONG[it.id]||PENDING[it.id]))continue;/* our newer change is still on its way */
        coll[it.id]=it.deleted?(it.kind==='deck'?slimGone({...(it.data||{}),id:it.id,updated:it.updated}):{...(it.data||{}),id:it.id,deleted:true,updated:it.updated}):{...it.data,id:it.id,updated:it.updated};
        if(it.kind==='deck'&&it.deleted&&it.data&&(it.data.slides||it.data.img))OLDGONE.add(it.id);
        (it.kind==='song'?changed.songs:it.kind==='deck'?changed.decks:changed.sets).add(it.id);
      }
      D.cursor=r.cursor;more=r.more;
      if(r.name&&SRC.name!==r.name){SRC.name=r.name;const t=TEAMS.find(x=>x.id===SRC.id);if(t){t.name=r.name;saveTeams()}drawSources()}
    }
    D.synced=now();persist();setSync('ok');fails=0;
    const any=changed.songs.size||changed.sets.size||changed.decks.size;if(any&&had)onChanged(changed);else if(any)drawLeft(true);
  }catch(e){fails++;setSync(e.code===401?'bad':navigator.onLine?'err':'off')}
  finally{syncing=false;if(pullAgain){pullAgain=false;setTimeout(()=>pull(),0)}else if(OLDGONE.size)freeOldGone()}
}
function applyAll(nd){
  const changed={songs:new Set(),sets:new Set(),decks:new Set()};
  for(const k of ['songs','sets'])for(const [id,x] of Object.entries(nd[k]||{})){const o=D[k][id];if(!o||o.updated!==x.updated||!!o.deleted!==!!x.deleted)changed[k].add(id)}
  for(const k of ['songs','sets'])for(const id of Object.keys(D[k]))if(!(nd[k]||{})[id])changed[k].add(id);
  D.songs=nd.songs||{};D.sets=nd.sets||{};D.groups=nd.groups||{};
  if(changed.songs.size||changed.sets.size)onChanged(changed);
}
/* With a team: ask the server to answer the moment anything changes (one waiting request instead of asking every 3 s),
   then pull at once. An older team server without /wait, or any error: fall back to asking every few seconds. */
let waitOK=true,waitTok=0,quiet=0;
function loop(){clearTimeout(syncT);const tok=++waitTok;const vis=document.visibilityState==='visible'||TVW&&!TVW.closed;
  if(waitOK&&!fails&&vis&&SRC&&!SRC.local&&navigator.onLine&&D.synced){const S0=SRC,t0=Date.now();
    api('/api/t/'+S0.id+'/wait?since='+(D.cursor||0)).then(async w=>{if(tok!==waitTok||SRC!==S0)return;
        /* nothing changed: ask again without pulling (pull anyway every 10th time, about every 4 minutes, to be safe) */
        if(w&&w.changed===false&&++quiet<10){loop();return}quiet=0;
        if(Date.now()-t0<400)await new Promise(r=>setTimeout(r,600));if(tok!==waitTok)return;await pull();if(tok===waitTok)loop()},
      e=>{if(tok!==waitTok||SRC!==S0)return;if(e.status===404||e.status===405)waitOK=false;syncT=setTimeout(async()=>{await pull();loop()},3000)});
    return}
  const ms=fails?Math.min(12000,3000*fails):(SRC&&SRC.local?2000:(vis?3000:15000));
  syncT=setTimeout(async()=>{await pull();loop()},ms)}
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible'){pull().then(loop)}});
addEventListener('storage',e=>{if(e.key==='ss-decks'){const ids=new Set(Object.keys(localDecks()));onChanged({songs:new Set(),sets:new Set(),decks:ids});if(TAB==='more')drawLeft()}});
addEventListener('online',()=>{fails=0;pull().then(loop)});

/* something came in from Awitan: redraw what uses it, and the slide on the TV too */
function onChanged(ch){
  drawLeft(true,ch);
  const touches=it=>it&&(it.type==='song'&&ch.songs.has(it.song)||it.type==='deck'&&ch.decks&&ch.decks.has(it.deck)||it.setId&&ch.sets.has(it.setId));
  if(PV&&touches(PV.item)){PV.item=refreshItem(PV.item);if(PV.item)PV.slides=slidesFor(PV.item);drawPreview()}
  if(LV&&touches(LV.item)){
    const it=refreshItem(LV.item);
    if(!it){toast(T('removed'));}
    else{const old=LV.slides[LV.i]||{};LV.item=it;LV.slides=slidesFor(it);
      /* stay on the same part of the song if it is still there */
      let j=it.type==='deck'?-1:LV.slides.findIndex(s=>s.sec===old.sec&&s.part===old.part);if(j<0&&it.type!=='deck')j=LV.slides.findIndex(s=>s.sec===old.sec);if(j<0)j=Math.min(LV.i,LV.slides.length-1);
      LV.i=Math.max(0,j);if(it.type==='song'&&ch.songs.has(it.song))toast(T('songChanged',(D.songs[it.song]||{}).title||''));if(it.type==='deck'&&ch.decks&&ch.decks.has(it.deck))toast(T('deckChanged'));
      drawLive();sendState()}
  }
  if(LV&&LV.item&&LV.item.setId&&ch.sets.has(LV.item.setId))$('#nextItem').hidden=!nextLineupItem();
}
/* the newest copy of a lineup or song item, or null when it was removed */
function refreshItem(it){
  if(it.type==='deck'){if(!it.setId)return it;const items=lineupItems(D.sets[it.setId]);let idx=items.findIndex((x,i)=>x.deck===it.deck&&i===it.idx);if(idx<0)idx=items.findIndex(x=>x.deck===it.deck);return idx>=0?{...it,idx}:{...it,setId:'',idx:-1}}
  if(it.type!=='song')return it;
  const s=D.songs[it.song];if(!s||s.deleted)return null;
  if(it.setId){const st=D.sets[it.setId];const items=lineupItems(st);
    let idx=items.findIndex((x,i)=>x.song===it.song&&i===it.idx);if(idx<0)idx=items.findIndex(x=>x.song===it.song);
    if(idx>=0)return {...it,idx,setKey:items[idx].key||'',note:items[idx].note||''};
    return {...it,setId:'',idx:-1};
  }
  return it;
}

/* ---------------- lineups ---------------- */
/* private Awitan lineups show only where Awitan on this browser may see them: its maker's device, or a team member who opened its link */
const AWP=()=>{try{return JSON.parse(localStorage.getItem('songs-prefs')||'{}')}catch(e){return {}}};
const seePriv=s=>{if(!s.priv)return true;const p=AWP();return !!(p.dev&&s.cbyd===p.dev||p.privSeen&&p.privSeen[s.id])};
const liveSets=()=>Object.values(D.sets).filter(s=>s&&!s.deleted&&s.id&&seePriv(s));
const lineupItems=st=>st&&!st.deleted?(st.items||[]).filter(i=>i&&(i.deck||D.songs[i.song]&&!D.songs[i.song].deleted)):[];
/* changing a lineup from the Presenter: saved like Awitan does (the whole lineup, newest wins) and sent at once */
const canEditSets=()=>SRC&&!SRC.local;
function saveSet(st){st.updated=now();PENDING[st.id]=st.updated;savePending();persist();
  onChanged({songs:new Set(),sets:new Set([st.id]),decks:new Set(),own:true});
  clearTimeout(syncT);fails=0;pull().then(loop)}
function moveRow(st,from,to){const items=lineupItems(st);if(to<0||to>=items.length||from===to)return;
  const raw=st.items,a=raw.indexOf(items[from]),b=raw.indexOf(items[to]);if(a<0||b<0)return;
  const [m]=raw.splice(a,1);raw.splice(raw.indexOf(items[to])+(to>from?1:0),0,m);saveSet(st)}
/* a row to another lineup in one step (with undo) */
function moveRowTo(st,k){const items=lineupItems(st);const x=items[k];if(!x)return;
  pickLineup(T('moveTo'),st.id,to=>{
    if(x.deck&&(to.items||[]).some(i=>i&&i.deck===x.deck)){toast(T('already',to.name||T('lineup')));return}
    const pos=st.items.indexOf(x);if(pos<0)return;st.items.splice(pos,1);to.items=to.items||[];to.items.push(x);saveSet(st);saveSet(to);
    toastAct(T('movedTo',to.name||T('lineup')),T('undo'),()=>{const j=to.items.indexOf(x);if(j>=0){to.items.splice(j,1);st.items.splice(Math.min(pos,st.items.length),0,x);saveSet(to);saveSet(st)}})})}
function removeRow(st,k){const items=lineupItems(st);const x=items[k];if(!x)return;const pos=st.items.indexOf(x);st.items.splice(pos,1);saveSet(st);
  const xd=x.deck&&D.decks[x.deck];const keep=xd&&{...xd};const drop=xd&&!xd.deleted&&(xd.type==='cd'||xd.type==='pic')&&!setsUsing(x.deck).length;if(drop)saveDeck({...xd,deleted:true});
  const name=x.deck?((getDeck(x.deck)||{}).title||x.title||T('deck')):((D.songs[x.song]||{}).title||'');
  toastAct(T('removedFrom',name),T('undo'),()=>{if(st.items.indexOf(x)<0){if(drop)saveDeck({...keep,deleted:false});st.items.splice(Math.min(pos,st.items.length),0,x);saveSet(st)}})}
function addSongToLineup(songId){
  if(!canEditSets()){toast(T('localEdit'),5000);return}
  const id=curSetId(),st=D.sets[id];if(!st){toast(T('noLineup'),5000);return}
  st.items=st.items||[];st.items.push({song:songId,key:'',note:''});saveSet(st);
  toast(T('addedTo',(D.songs[songId]||{}).title||'',st.name||T('lineup')))}
/* announcements, countdowns and pictures for the lineup live in the team library as "deck" items with a type
   (ann, cd, pic), next to Pangaral's sermon slides, so Awitan, phones and every Presenter laptop of the team see them */
const XT=['ann','cd','pic'];const isX=d=>!!(d&&XT.includes(d.type));
const deckIcon=d=>!d?'📖':d.type==='ann'?'📢':d.type==='cd'?'⏱':d.type==='pic'?'🖼':'📖';
/* a deleted one keeps only its name: the slides, pictures and words are gone from this laptop and from the team server */
const slimGone=d=>({id:d.id,type:d.type||'',title:d.title||'',deleted:true,updated:d.updated});
function saveDeck(d){d.updated=now();if(d.deleted)d=slimGone(d);D.decks[d.id]=d;PDECK[d.id]=d.updated;savePdeck();persist();
  onChanged({songs:new Set(),sets:new Set(),decks:new Set([d.id]),own:true});clearTimeout(syncT);fails=0;pull().then(loop)}
const annParas=b=>String(b||'').replace(/\r/g,'').split(/\n\s*\n/).map(p=>p.split('\n').map(x=>x.trim()).filter(Boolean)).filter(p=>p.length);
/* what phones and Awitan read: one slide here for each slide on the TV */
const annDeck=x=>({id:x.id,type:'ann',title:x.title||'',body:x.body||'',slides:(annParas(x.body).length?annParas(x.body):[[]]).map(lines=>({type:'c',lines}))});
const teamAnns=()=>Object.values(D.decks||{}).filter(d=>d&&!d.deleted&&d.type==='ann').sort((a,b)=>(a.title||'').localeCompare(b.title||''));
const setsUsing=id=>liveSets().filter(st=>(st.items||[]).some(i=>i&&i.deck===id));
/* choose a lineup: today's first, then the coming ones, then the past ones; a small group link sees its own group's */
function pickLineup(title,skip,cb){
  const sets=sortedSets().filter(x=>x.id!==skip&&(SRC.role!=='group'||!SRC.grp||x.grp===SRC.grp));
  if(!sets.length){toast(T('noLineup'),5000);return}
  const cur=curSetId();
  openDlg(`<h2>${esc(title)}</h2><ul class="list pickl" style="max-height:60vh;overflow:auto">${sets.slice(0,60).map(x=>`<li data-set="${esc(x.id)}" tabindex="0"><span class="t"><b>${esc(x.name||'—')}</b><small>${esc([x.date?fmtDate(x.date):'',x.grp?grpLabel(x.grp):'',T('nItems',lineupItems(x).length)].filter(Boolean).join(' · '))}</small></span>${x.id===cur?`<span class="k">${esc(T('onScreen'))}</span>`:''}</li>`).join('')}</ul>
    <div class="row" style="justify-content:flex-end;margin-top:10px"><button class="btn" id="pkNo">${T('cancel')}</button></div>`);
  const go=li=>{const st=D.sets[li.dataset.set];closeDlg();if(st)cb(st)};
  $('#pkNo').onclick=closeDlg;$('#dlgIn').onclick=e=>{const li=e.target.closest('li[data-set]');if(li)go(li)};
  $('#dlgIn').onkeydown=e=>{const li=e.target.closest('li[data-set]');if(li&&e.key==='Enter')go(li)}}
function addDeckToLineup(d,st){
  if(!canEditSets()){toast(T('localEdit'),5000);return false}
  st=st||D.sets[curSetId()];if(!st){toast(T('noLineup'),5000);return false}
  if((st.items||[]).some(i=>i&&i.deck===d.id)){toast(T('already',st.name||T('lineup')));return false}
  st.items=st.items||[];st.items.push({deck:d.id,title:d.title||'',n:(d.slides||[]).length,t:d.type||''});saveSet(st);
  toast(T('addedTo',d.title||T(d.type==='cd'?'cdItem':d.type==='pic'?'picItem':'ann'),st.name||T('lineup')));return true}
/* a picture for the team: made small enough to travel with the lineup (a JPEG of at most about 170 KB) */
async function picData(blob){const bm=await createImageBitmap(blob);
  for(const [w,q] of [[1600,.82],[1280,.8],[1280,.68],[1024,.66],[960,.55],[800,.5]]){const k=Math.min(1,w/Math.max(bm.width,bm.height*16/9));
    const c=document.createElement('canvas');c.width=Math.round(bm.width*k);c.height=Math.round(bm.height*k);const g=c.getContext('2d');g.fillStyle='#000';g.fillRect(0,0,c.width,c.height);g.drawImage(bm,0,0,c.width,c.height);
    const u=c.toDataURL('image/jpeg',q);if(u.length<=170000)return u}
  return ''}
const isPic=x=>x.kind==='image'||x.kind==='deck'&&x.src!=='pdf'&&(x.pages||[]).length===1;
async function addPicToLineup(x,st){
  if(!canEditSets()){toast(T('localEdit'),5000);return}
  let d=Object.values(D.decks).find(z=>z&&!z.deleted&&z.type==='pic'&&z.src===x.id);
  if(!d){toast(T('picWait'));const b=await A.idbGet('media',x.media||(x.pages||[])[0]).catch(()=>null);const u=b?await picData(b).catch(()=>''):'';if(!u){toast(T('picBig'),6000);return}
    d={id:uid(),type:'pic',src:x.id,title:x.name||T('picItem'),img:u,slides:[{type:'h',text:x.name||T('picItem')}]};saveDeck(d)}
  addDeckToLineup(d,st)}
function addCdToLineup(st){const d={id:uid(),type:'cd',title:T('cdItem'),min:+P.cdMin||5,until:P.cdUntil||'',label:P.cdLabel||T('cdLabelDef'),slides:[{type:'h',text:P.cdLabel||T('cdLabelDef')}]};
  if(!canEditSets()){toast(T('localEdit'),5000);return}st=st||D.sets[curSetId()];if(!st){toast(T('noLineup'),5000);return}saveDeck(d);addDeckToLineup(d,st)}
/* one lineup row as a Presenter item: a song, or sermon slides from Pangaral */
function rowItem(st,items,k){const x=items[k];if(!x)return null;if(x.deck)return {type:'deck',deck:x.deck,setId:st.id,idx:k,title:x.title||'',t:x.t||''};return {type:'song',song:x.song,setId:st.id,idx:k,setKey:x.key||'',note:x.note||''}}
/* sermon decks: from the team (Pangaral › Send to the lineup) or this computer (› Open in Presenter) */
function localDecks(){try{return JSON.parse(localStorage.getItem('ss-decks')||'{}')}catch(e){return {}}}
function getDeck(id){let d=D.decks&&D.decks[id];if(!d||d.deleted||!d.slides)d=null;let l=localDecks()[id];if(!l||!l.slides)l=null;if(d&&l)return (l.updated||0)>(d.updated||0)?l:d;return d||l}
/* sermon slides as made in Pangaral (their own colors), or in this Presenter's look like the songs.
   The livestream position (Bottom) always uses the Presenter's look, so the words sit low over the camera picture.
   Either way there is one slide here for each slide there, so phones can follow by number. */
const deckMatch=()=>P.deckLook==='match'||(P.theme&&P.theme.pos==='bottom');
function deckToSlide(s,base){
  const vn=u=>!u.nonum&&!u.all&&!(u.part>0)?String(u.v):'';
  if(s.type==='v')return {...base,kind:'bible',head:s.head||'',verses:(s.vs||[]).filter(u=>(u.t||'').trim()).map(u=>({n:vn(u),t:u.t})),alt:(s.vs||[]).map(u=>u.t2||'').filter(Boolean).join(' '),ref:(s.ref||'')+(s.label?' · '+s.label:'')};
  if(s.type==='h')return {...base,kind:'text',title:s.text||'',lines:[]};
  if(s.type==='p')return {...base,kind:'text',head:s.head||'',title:s.text||'',lines:[]};
  if(s.type==='t')return {...base,kind:'text',title:s.title||'',lines:[s.spk,s.date].filter(Boolean)};
  if(s.type==='c')return {...base,kind:'text',title:'',lines:s.lines||[],small:true};
  if(s.type==='l')return {...base,kind:'text',head:s.head||'',title:'',lines:(s.rows||[]).slice(0,s.show===undefined?99:s.show).map(x=>(x.mk==='•'?'• ':x.mk+' ')+x.t)};
  return {...base,kind:'blank'};
}
function deckSlides(d){
  if(d.type==='ann')return textItem(d).slides;
  if(d.type==='cd')return [{kind:'countdown',label:d.label||T('cdLabelDef'),min:d.min,until:d.until,to:0}];
  if(d.type==='pic')return d.img?[{kind:'image',media:d.img,label:d.title||''}]:[];
  const m=deckMatch();return (d.slides||[]).map(s=>{const base={s,label:A.deckLabel(s,LANG),fromDeck:true};return m&&s.type!=='im'&&s.type!=='tb'?deckToSlide(s,base):{...base,kind:'deck',look:d.look||{},bg:d.bg||'',words:d.words||{}}})}
function sortedSets(){const today=new Date().toLocaleDateString('en-CA');
  return liveSets().sort((a,b)=>{const da=a.date||'',db=b.date||'';
    /* today first, then the coming ones (nearest first), then the past ones (newest first) */
    const ra=da===today?0:da>today?1:2,rb=db===today?0:db>today?1:2;if(ra!==rb)return ra-rb;
    if(ra===1&&da!==db)return da.localeCompare(db);if(da!==db)return db.localeCompare(da);
    const ea=lineupItems(a).length?0:1,eb=lineupItems(b).length?0:1;return ea-eb||(b.updated||0)-(a.updated||0)})}
/* small group lineups (Awitan "grp"): listed under the group's name, after the worship team's */
/* the lineup on screen: the one picked (or shown) today stays put, even when the team adds another lineup for today */
const today=()=>new Date().toLocaleDateString('en-CA');
function pinSet(id){P.set[dkey(SRC)]={id,day:today()};saveP()}
function curSetId(){const k=dkey(SRC);let p=P.set[k];if(typeof p==='string')p={id:p,day:today()};
  if(p&&p.day===today()&&D.sets[p.id]&&!D.sets[p.id].deleted)return p.id;
  /* on its own, pick today's worship team lineup over a small group's (several groups can have a lineup today) */
  const L=sortedSets(),s=L.find(x=>!x.grp&&x.date===today()&&lineupItems(x).length)||L[0];if(s&&lineupItems(s).length)pinSet(s.id);return s?s.id:''}
const grpLabel=g=>g?((D.groups&&D.groups[g]&&!D.groups[g].deleted&&D.groups[g].name)||(LANG==='tl'?'Small group':'Small group')):'Worship team';
function setOptions(sets,id){const opt=s=>`<option value="${esc(s.id)}"${s.id===id?' selected':''}>${esc((s.name||'—')+(s.date?' · '+fmtDate(s.date):''))}</option>`;
  if(!sets.some(s=>s.grp))return sets.map(opt).join('');
  /* worship team lineups first, then each small group under its own name */
  const keys=[...new Set(['',...sets.map(s=>s.grp||'')])];
  return keys.map(g=>{const L=sets.filter(s=>(s.grp||'')===g);return L.length?`<optgroup label="${esc(grpLabel(g))}">${L.map(opt).join('')}</optgroup>`:''}).join('')}
function fmtDate(d){if(!d)return '';try{return new Date(d+'T00:00').toLocaleDateString(LANG==='tl'?'fil-PH':undefined,{weekday:'short',month:'short',day:'numeric'})}catch(e){return d}}

/* ---------------- songs into slides ---------------- */
const isChorus=l=>/chorus|koro|refrain/i.test(l||'');
function chordLine(segs,st,flats){let cl='',ly='';
  for(const s of segs){if(s.c!=null){const c=C.isChord(s.c)?C.transposeChord(s.c,st,flats):s.c;if(cl.length>ly.length)ly+=' '.repeat(cl.length-ly.length);if(cl.length<ly.length)cl+=' '.repeat(ly.length-cl.length);cl+=c+' '}ly+=s.t}
  return {c:cl.replace(/\s+$/,''),l:ly.replace(/\s+$/,'')}}
/* the parts of a song, in its order, the same way Awitan draws them (so "sec" matches the phones' highlight) */
/* the words of a lyric line, each with the chords that sit on it ({w, ch:[{off, c}]}) */
function wordsOf(segs,st,flats,plain){let F='';const P=[];
  for(const g of segs){if(!plain&&g.c!=null&&g.c!=='')P.push({pos:F.length,c:C.isChord(g.c)?C.transposeChord(g.c,st,flats):g.c});F+=g.t||''}
  const W=[];const re=/\S+/g;let m;while((m=re.exec(F)))W.push({w:m[0],s:m.index,ch:[]});
  for(const p of P){if(!W.length)break;let x=W.find(t=>p.pos>=t.s&&p.pos<t.s+t.w.length);if(!x)x=W.find(t=>t.s>=p.pos)||W[W.length-1];x.ch.push({off:Math.max(0,Math.min(x.w.length,p.pos-x.s)),c:p.c})}
  return W.map(t=>({w:t.w,ch:t.ch}))}
/* chords over lyrics for the stage screen, from words */
function stageOf(toks){let l='',c='';for(const t of toks){if(l)l+=' ';for(const h of t.ch){let p=l.length+h.off;if(c.length&&c.length>=p){const pad=c.length+1-p;l+=' '.repeat(pad);p+=pad}c=c.padEnd(p,' ')+h.c}l+=t.w}
  return c.trim()?{c:c.replace(/\s+$/,''),l}:{l}}
function songBlocks(song,key){
  const st=key&&song.key?C.semis(song.key,key):0,flats=C.useFlats(key||song.key||'C');
  const {lines}=C.parse(C.arrange(song.body||'',song.flow||''));
  const blocks=[];let cur=null;
  const close=()=>{if(cur){blocks.push(cur);cur=null}};
  const start=(label,kind)=>{close();cur={label:label||'',chorus:kind==='chorus'||isChorus(label),ln:[]}};
  for(let i=0;i<lines.length;i++){const l=lines[i];
    if(l.type==='section'){start(l.label,l.kind);continue}
    if(l.type==='blockend'){close();continue}
    if(l.type==='repeat'){close();blocks.push({label:l.label,chorus:isChorus(l.label),ln:[],rep:true});continue}
    if(l.type==='empty'&&!cur)continue;
    if(!cur)start('','');
    if(l.type==='empty'){const n=lines[i+1];if(n&&n.type!=='empty'&&n.type!=='section'&&n.type!=='blockend')close();continue}
    if(l.type==='comment'){cur.ln.push({cmt:l.text});continue}
    if(l.type==='tab')continue;
    if(l.type==='chords'){cur.ln.push({c:l.segs.map(s=>s.c?(C.isChord(s.c)?C.transposeChord(s.c,st,flats):s.c):s.t.trim()).filter(Boolean).join('  ')});continue}
    const text=l.segs.map(s=>s.t).join('').replace(/\s+/g,' ').trim();
    if(l.type==='text'){cur.ln.push({t:text,l:text,w:wordsOf(l.segs,0,flats,true)});continue}
    const cl=chordLine(l.segs,st,flats);cur.ln.push({t:text,c:cl.c,l:cl.l,w:wordsOf(l.segs,st,flats)});
  }
  close();return blocks;
}
/* How a part of a song is laid out on the TV. Everything is counted in words, so a line can be split between any two
   words, joined to the line above, and cut into slides; the song in Awitan is not changed. Kept per song and per part
   name in P.cuts[songId].p[partName] = {n: words in the part, L: [words where a line starts] or null (as written),
   S: [words where a slide starts] or null (automatic, from Lines per slide)}; sizes in .s['partName#slide'].
   If the words of the part change in Awitan (n differs), the part goes back to as written. */
const partKey=(b,bi)=>b.label||('#'+bi);
function autoBreaks(textN){const N=+P.lines||0;if(!N)return [];const k=Math.ceil(textN/N),per=Math.ceil(textN/k);const br=[];for(let i=per;i<textN;i+=per)br.push(i);return br}
function partLayout(song,b,bi){
  const toks=[],orig=[],pre={};
  const src=[];
  for(const x of b.ln){if(x.w&&x.w.length){orig.push(toks.length);toks.push(...x.w);x.w.forEach((_,k)=>src.push({x,k}))}else if(x.c||x.cmt){(pre[toks.length]=pre[toks.length]||[]).push(x.c?{c:x.c}:{l:'('+x.cmt+')'})}}
  const n=toks.length,pk=partKey(b,bi),cut=P.cuts[song.id]||{};
  let e=cut.p&&cut.p[pk];if(e&&e.n!==n)e=null;
  /* cuts made before words were counted (line numbers) */
  if(!e&&cut.b&&Array.isArray(cut.b[pk]))e={n,L:null,S:cut.b[pk].filter(i=>i>0&&i<orig.length).map(i=>orig[i])};
  const clean=a=>[0,...new Set((a||[]).filter(i=>Number.isInteger(i)&&i>0&&i<n))].sort((x,y)=>x-y);
  const L=e&&e.L?clean(e.L):orig.slice();
  const S=e&&e.S?clean(e.S).filter(i=>L.includes(i)):[0,...autoBreaks(L.length).map(i=>L[i])];
  return {pk,n,toks,L,S,pre,own:!!e,orig,src};
}
function songSlides(song,key,o){
  o=o||{};const blocks=songBlocks(song,key);const out=[];const cut=P.cuts[song.id]||{};
  blocks.forEach((b,bi)=>{
    const P0=partLayout(song,b,bi);if(!P0.n)return;const {pk,n,toks,L,S,pre}=P0,k=S.length;
    S.forEach((s0,part)=>{const s1=part+1<k?S[part+1]:n;const lines=[],stage=[];
      L.filter(i=>i>=s0&&i<s1).forEach((l0,j,arr)=>{const l1=j+1<arr.length?arr[j+1]:s1;const t=toks.slice(l0,l1);
        for(let q=l0;q<l1;q++)if(pre[q]&&(q===l0||!L.includes(q)))stage.push(...pre[q]);
        lines.push(t.map(x=>x.w).join(' '));stage.push(stageOf(t))});
      if(s1===n&&pre[n])stage.push(...pre[n]);
      const sz=cut.s&&cut.s[pk+'#'+part];
      out.push({kind:'lyrics',sec:bi,part,pk,ws:s0,we:s1,label:b.label+(k>1?' ('+(part+1)+'/'+k+')':''),baseLabel:b.label,chorus:b.chorus,lines,stage,...(sz&&sz!==100?{size:sz}:{})})});
  });
  if(out.length&&P.songInfo){const info=[song.title,song.artist].filter(Boolean).join(' · ')+(song.ccli?' · CCLI '+song.ccli:'');out[0].foot=info}
  return out;
}
function slidesFor(it){
  if(it.type==='song'){const s=D.songs[it.song];if(!s)return [];return songSlides(s,it.setKey||s.key)}
  if(it.type==='deck'){const d=getDeck(it.deck);return d?deckSlides(d):[]}
  if(it.type==='media'){const x=(P.extras||[]).find(y=>y.id===it.id);if(!x)return it.slides||[];return mediaSlides(x)}
  if(it.slides)return it.slides;
  return [];
}
function itemTitle(it){if(!it)return '';if(it.type==='song'){const s=D.songs[it.song]||{};return s.title||''}if(it.type==='deck'){const d=getDeck(it.deck);return deckIcon(d||{type:it.t})+' '+((d&&d.title)||it.title||T('deck'))}return it.title||''}

/* ---------------- Bible ---------------- */
const BK=`Genesis|Genesis||genesis gen ge gn
Exodus|Exodo||exodus exod exo ex exodo
Leviticus|Levitico||leviticus lev le lv levitico
Numbers|Mga Bilang||numbers num nu nm bilang mga_bilang
Deuteronomy|Deuteronomio||deuteronomy deut deu dt deuteronomio
Joshua|Josue||joshua josh jos jsh josue
Judges|Mga Hukom||judges judg jdg jdgs hukom mga_hukom
Ruth|Ruth||ruth rut ru
Samuel|Samuel|1|samuel sam sa sm
Samuel|Samuel|2|samuel sam sa sm
Kings|Hari|1|kings kgs ki hari mga_hari
Kings|Hari|2|kings kgs ki hari mga_hari
Chronicles|Cronica|1|chronicles chron chr cronica cronicas kronika
Chronicles|Cronica|2|chronicles chron chr cronica cronicas kronika
Ezra|Ezra||ezra ezr esdras
Nehemiah|Nehemias||nehemiah neh ne nehemias
Esther|Ester||esther esth est es ester
Job|Job||job jb
Psalm|Awit||psalms psalm psa ps pss psm awit mga_awit salmo salmos
Proverbs|Kawikaan||proverbs prov pro prv pr kawikaan mga_kawikaan
Ecclesiastes|Mangangaral||ecclesiastes eccles eccl ecc ec qoh eclesiastes mangangaral ang_mangangaral
Song of Solomon|Awit ni Solomon||song_of_solomon song_of_songs songs_of_solomon song_of_sol canticles sos awit_ni_solomon awit_ni_salomon awit_ng_mga_awit
Isaiah|Isaias||isaiah isa is isaias
Jeremiah|Jeremias||jeremiah jer je jr jeremias
Lamentations|Panaghoy||lamentations lam panaghoy mga_panaghoy
Ezekiel|Ezekiel||ezekiel ezek eze ezk ezequiel
Daniel|Daniel||daniel dan da dn
Hosea|Oseas||hosea hos ho oseas
Joel|Joel||joel jl
Amos|Amos||amos am
Obadiah|Obadias||obadiah obad ob obadias
Jonah|Jonas||jonah jon jnh jonas
Micah|Mikas||micah mic mc mikas miqueas
Nahum|Nahum||nahum nah
Habakkuk|Habacuc||habakkuk hab hb habacuc
Zephaniah|Sofonias||zephaniah zeph zep zp sofonias
Haggai|Hagai||haggai hag hg hagai hageo
Zechariah|Zacarias||zechariah zech zec zc zacarias
Malachi|Malakias||malachi mal ml malakias malaquias
Matthew|Mateo||matthew matt mat mt mateo
Mark|Marcos||mark mrk mk mr marcos markos
Luke|Lucas||luke luk lk lucas lukas
John|Juan||john joh jhn jn juan
Acts|Mga Gawa||acts act ac mga_gawa gawa
Romans|Roma||romans rom ro rm roma
Corinthians|Corinto|1|corinthians cor co corinto korinto
Corinthians|Corinto|2|corinthians cor co corinto korinto
Galatians|Galacia||galatians gal ga galacia
Ephesians|Efeso||ephesians eph ephes efeso
Philippians|Filipos||philippians phil php filipos
Colossians|Colosas||colossians col colosas
Thessalonians|Tesalonica|1|thessalonians thess thes th tesalonica
Thessalonians|Tesalonica|2|thessalonians thess thes th tesalonica
Timothy|Timoteo|1|timothy tim ti tm timoteo
Timothy|Timoteo|2|timothy tim ti tm timoteo
Titus|Tito||titus tit tito
Philemon|Filemon||philemon philem phm phlm filemon
Hebrews|Hebreo||hebrews heb hebreo mga_hebreo
James|Santiago||james jas jm santiago
Peter|Pedro|1|peter pet pe pt pedro
Peter|Pedro|2|peter pet pe pt pedro
John|Juan|1|john joh jhn jn juan
John|Juan|2|john joh jhn jn juan
John|Juan|3|john joh jhn jn juan
Jude|Judas||jude jud jd judas
Revelation|Pahayag||revelation revelations rev re rv pahayag apocalipsis`;
const BOOKS=BK.split('\n').map(l=>{const [en,tl,n,al]=l.split('|');return {en,tl,n:+n||0,al:al.split(' ').map(a=>a.replace(/_/g,' '))}});
const VERS={bsb:{name:'BSB',long:'BSB · Berean Standard Bible',file:'bsb',tl:false},kjv:{name:'KJV',long:'KJV · King James Version',file:'kjv',tl:false},msb:{name:'MSB',long:'MSB · Majority Standard Bible',file:'msb',tl:false},web:{name:'WEB',long:'WEB · World English Bible',file:'web',tl:false},abtag:{name:'Ang Biblia 1905',file:'abtag1905',tl:true},asd:{name:'ASD',long:'ASD · Ang Salita ng Diyos',file:'asd',tl:true},ulb:{name:'ULB',long:'ULB · Tagalog Unlocked Literal Bible',file:'tglulb',tl:true}};
const BIB={};
function getBible(v){const f=VERS[v].file;return BIB[f]||(BIB[f]=fetch('/sermon-slides/bibles/'+f+'.json').then(r=>{if(!r.ok)throw new Error('http');return r.json()}).catch(e=>{delete BIB[f];throw e}))}
function parseRef(s){
  s=String(s||'').toLowerCase().replace(/[–—]/g,'-').replace(/\s+/g,' ').trim().replace(/^(unang|una|first|i)\s+/,'1 ').replace(/^(ikalawang|ikalawa|second|ii)\s+/,'2 ').replace(/^(ikatlong|ikatlo|third|iii)\s+/,'3 ').replace(/^(ang|mga)\s+(?=\D)/,m=>m);
  const m=/^([123])?\s*([a-zñ][a-zñ .\-]*?)\.?\s*(\d+)(?:\s*[:.]\s*(\d+)(?:\s*-\s*(?:(\d+)\s*:\s*)?(\d+))?)?$/.exec(s);if(!m)return null;
  const n=+(m[1]||0),name=m[2].trim().replace(/\.$/,'');
  let bi=-1;for(let i=0;i<BOOKS.length;i++){const b=BOOKS[i];if(b.n!==n&&!(n===0&&b.n===0))continue;if(b.al.includes(name)||b.en.toLowerCase()===name||b.tl.toLowerCase()===name){bi=i;break}}
  if(bi<0){/* a longer name that starts with what was typed */for(let i=0;i<BOOKS.length;i++){const b=BOOKS[i];if(b.n!==n)continue;if(name.length>=3&&(b.en.toLowerCase().startsWith(name)||b.tl.toLowerCase().startsWith(name))){bi=i;break}}}
  if(bi<0)return null;
  const ch=+m[3],v1=m[4]?+m[4]:0,ch2=m[5]?+m[5]:ch,v2=m[6]?+m[6]:v1;
  return {b:bi,ch,v1,ch2,v2};
}
function bookName(bi,tl){const b=BOOKS[bi];return (b.n?b.n+' ':'')+(tl?b.tl:b.en)}
async function bibleItem(refText,ver){
  const r=parseRef(refText);if(!r)throw new Error('ref');
  const bib=await getBible(ver);const book=bib[r.b];if(!book||!book[r.ch-1])throw new Error('ref');
  const vs=[];
  for(let c=r.ch;c<=r.ch2;c++){const chap=book[c-1];if(!chap)break;const a=c===r.ch?(r.v1||1):1,z=c===r.ch2?(r.v2||chap.length):chap.length;
    /* "\u0001" = this Bible prints the verse together with the one before it */
    for(let v=a;v<=Math.min(z,chap.length);v++){let k=v;if(chap[k-1]==='\u0001'){if(vs.length&&vs[vs.length-1].c===c)continue;while(k>1&&chap[k-1]==='\u0001')k--}if(chap[k-1]&&chap[k-1]!=='\u0001')vs.push({c,n:v,t:String(chap[k-1]).replace(/\s+/g,' ').trim()})}}
  if(!vs.length)throw new Error('ref');
  const tl=VERS[ver].tl,bn=bookName(r.b,tl);
  const refOf=a=>{const f=a[0],l=a[a.length-1];return bn+' '+f.c+':'+f.n+(l!==f?(l.c!==f.c?'–'+l.c+':'+l.n:'–'+l.n):'')+' ('+VERS[ver].name+')'};
  /* verses per slide: by length unless chosen */
  const groups=[];let g=[],words=0;const max=+P.vps||0;
  for(const v of vs){const w=v.t.split(' ').length;if(g.length&&(max?g.length>=max:words+w>48)){groups.push(g);g=[];words=0}g.push(v);words+=w}
  if(g.length)groups.push(g);
  const full=refOf(vs);
  const slides=groups.map(a=>({kind:'bible',verses:a.map(v=>({n:(a.some(x=>x.c!==a[0].c)||vs.some(x=>x.c!==vs[0].c)?v.c+':':'')+v.n,t:v.t})),ref:refOf(a),label:refOf(a).replace(/ \(.*$/,'')}));
  return {type:'bible',title:full,slides,ref:refText,ver};
}

/* ---------------- preview and live ---------------- */
let PV=null,LV=null;let MODE='show';let DIR=1;let NOTICE={on:false,text:P.notice||''};let STAGEMSG='';
function setPreview(it){if(!it)return;PV={item:it,slides:slidesFor(it),edit:false};drawPreview();markLists()}
function goLive(it,i){if(!it)return;if(!LOOPING)loopStop();const sl=slidesFor(it);LV={item:it,slides:sl,i:Math.max(0,Math.min(i||0,sl.length-1))};if(MODE==='logo'||MODE==='clear')setMode('show',true);
  {const s=sl[0];if(s&&s.kind==='countdown'){const u=s.until!=null?s.until:it.until,m=s.min||it.min||5;s.to=u?nextTime(u):now()+m*60000;/* a countdown inside a loop keeps counting to the same moment each time round */
    if(LOOP){const k=it.deck||'cd';if(LOOP.cd[k])s.to=LOOP.cd[k];else LOOP.cd[k]=s.to}}}
  sendState();drawLive();markLists();lead()}
/* make the slide on the TV smaller or bigger (− and + keys, or A− A+ above the Live slides); saved like Edit slides' A− A+ */
function liveSize(d){
  const sl=LV&&LV.slides[LV.i];
  if(!sl||sl.kind!=='lyrics'||LV.item.type!=='song'||!D.songs[LV.item.song]){toast(T('sizeOnlySongs'));return}
  const id=LV.item.song,c=P.cuts[id]||(P.cuts[id]={});c.s=c.s||{};const k=sl.pk+'#'+sl.part;
  const v=d===0?100:Math.max(50,Math.min(300,(c.s[k]||100)+d));
  if(d>0&&!growsAt(sl,v)){if(!Object.keys(c.s).length)delete c.s;if(!Object.keys(c).length)delete P.cuts[id];toast(T('bigMax'));return}
  if(v===100)delete c.s[k];else c.s[k]=v;
  if(!Object.keys(c.s).length)delete c.s;if(!Object.keys(c).length)delete P.cuts[id];
  cutsChanged(id);toast(T('sizeNow',v));drawLiveSize()}
function drawLiveSize(){const b=$('#lvSize');if(!b)return;const sl=LV&&LV.slides[LV.i];const on=!!(sl&&sl.kind==='lyrics'&&LV.item.type==='song');b.hidden=!on;if(on)$('#lvSzV').textContent=(sl.size||100)+'%'}
/* ---- loop: the slides change by themselves and start over (announcements before the service) ----
   One item loops on its own; lineup rows marked ⟳ (item.lp) loop together as one set. Stops on any manual change,
   or at the time set in the loop settings, then stays or shows the next lineup item. */
let LOOP=null,LOOPING=false;
const loopP=()=>({sec:8,until:'',then:'stay',...(P.loop||{})});
const loopRows=st=>st?lineupItems(st).map((x,k)=>({x,k})).filter(r=>r.x.deck&&r.x.lp):[];
function loopStart(fromLineup){
  const st=D.sets[curSetId()],rows=loopRows(st);let group=false;
  if(fromLineup&&rows.length)group=true;
  else if(LV&&LV.item.setId&&D.sets[LV.item.setId]){const r=lineupItems(D.sets[LV.item.setId])[LV.item.idx];group=!!(r&&r.lp)}
  if(!group&&!LV){toast(T('loopNone'),5000);return}
  loopStop(true);const o=loopP();let end=o.until?nextTime(o.until):0;if(end-now()>12*3600e3)end=0;
  LOOP={sec:Math.max(1,+o.sec||8),group,setId:group?(fromLineup?st.id:LV.item.setId):'',end,then:o.then,cd:{},t:0,te:0};
  if(group&&(fromLineup||!LV)){const r=loopRows(D.sets[LOOP.setId])[0];LOOPING=true;try{goLive(rowItem(D.sets[LOOP.setId],lineupItems(D.sets[LOOP.setId]),r.k),0)}finally{LOOPING=false}}
  LOOP.t=setTimeout(loopTick,LOOP.sec*1000);if(end)LOOP.te=setTimeout(loopEnd,Math.max(0,end-now()));
  toast(T('loopOn',LOOP.sec,end?o.until:''));drawLoop()}
function loopStop(quiet){if(!LOOP)return;clearTimeout(LOOP.t);clearTimeout(LOOP.te);LOOP=null;if(!quiet)toast(T('loopOff'));drawLoop()}
function loopTick(){if(!LOOP)return;if(!LV){loopStop(true);return}
  if(LOOP.end&&now()>=LOOP.end){loopEnd();return}
  LOOPING=true;try{
    const j=LV.i+1;
    if(j<LV.slides.length)liveTo(j);
    else if(LOOP.group){const st=D.sets[LOOP.setId],rows=loopRows(st);
      if(!rows.length){LOOPING=false;loopStop();return}
      const nx=rows.find(r=>r.k>LV.item.idx)||rows[0];
      if(rows.length===1&&LV.slides.length===1&&nx.k===LV.item.idx){}else goLive(rowItem(st,lineupItems(st),nx.k),0)}
    else if(LV.slides.length>1){DIR=1;liveTo(0)}
  }finally{LOOPING=false}
  if(LOOP)LOOP.t=setTimeout(loopTick,LOOP.sec*1000)}
function loopEnd(){if(!LOOP)return;const L=LOOP;loopStop(true);toast(T('loopOff'));
  if(L.then!=='next')return;let nx=null;
  if(L.group){const st=D.sets[L.setId],items=lineupItems(st),rows=loopRows(st);const last=rows.length?rows[rows.length-1].k:-1;if(last+1<items.length)nx=rowItem(st,items,last+1)}
  else nx=nextLineupItem();
  if(nx){goLive(nx,0);setPreview(nextLineupItem()||nx)}}
function drawLoop(){const b=$('#loopBtn');if(!b)return;b.setAttribute('aria-pressed',!!LOOP);b.textContent=LOOP?'⟳ '+LOOP.sec+'s':'⟳';b.title=T('loopT');$('#loopSet').title=T('loopSetT');
  const g=$('#loopGo');if(g){const n=loopRows(D.sets[curSetId()]).length;g.textContent=LOOP&&LOOP.group?T('loopStopB'):T('loopGo',n)}
  markLists()}
function loopDlg(){const o=loopP();
  openDlg(`<h2>⟳ ${T('loopH')}</h2><p class="hint">${T('loopHow')}</p><div class="g2"><label>${T('loopSec')}<select id="lpS">${[...new Set([3,5,8,10,15,20,30,60,+o.sec])].sort((a,b)=>a-b).map(n=>`<option${n===+o.sec?' selected':''}>${n}</option>`).join('')}</select></label>
    <label>${T('loopUntil')}<input id="lpU" type="time" value="${esc(o.until||'')}"></label></div>
    <label style="margin-top:8px">${T('loopThen')}<select id="lpT"><option value="stay">${T('loopStay')}</option><option value="next"${o.then==='next'?' selected':''}>${T('loopNext')}</option></select></label>
    <div class="row" style="justify-content:flex-end;margin-top:12px"><button class="btn" id="lpNo">${T('cancel')}</button><button class="btn gold" id="lpGo">${T('loopStart')}</button></div>`);
  const rd=()=>{P.loop={sec:+$('#lpS').value||8,until:$('#lpU').value,then:$('#lpT').value};saveP()};
  $('#dlgIn').onchange=rd;$('#lpNo').onclick=()=>{rd();closeDlg()};$('#lpGo').onclick=()=>{rd();closeDlg();loopStart(false)}}
function liveTo(i){if(!LV)return;if(!LOOPING)loopStop();const n=LV.slides.length;if(i<0||i>=n)return;DIR=i<LV.i?-1:1;LV.i=i;if(MODE==='clear'||MODE==='logo')setMode('show',true);sendState();drawLive();lead()}
function step(d){
  if(!LV){if(PV)goLive(PV.item,0);return}
  const j=LV.i+d;
  if(j>=LV.slides.length){const nx=nextLineupItem();if(nx){goLive(nx,0);setPreview(nextLineupItem()||nx)}return}
  if(j<0){const pv=prevLineupItem();if(pv){const sl=slidesFor(pv);DIR=-1;goLive(pv,sl.length-1);DIR=1}return}
  liveTo(j);
}
function lineupNeighbor(d){if(!LV||!LV.item||!LV.item.setId)return null;const st=D.sets[LV.item.setId];const items=lineupItems(st);const k=LV.item.idx+d;
  if(k<0||k>=items.length)return null;return rowItem(st,items,k)}
const nextLineupItem=()=>lineupNeighbor(1),prevLineupItem=()=>lineupNeighbor(-1);
function nextTime(hhmm){const [h,m]=hhmm.split(':').map(Number);const d=new Date();d.setHours(h,m,0,0);if(d.getTime()<now()-60000)d.setDate(d.getDate()+1);return d.getTime()}
/* Stop: nothing live any more; the TV keeps only its background, a video stops, phones stop following */
function stopLive(){loopStop(true);LV=null;MODE='show';$('#bBlack').setAttribute('aria-pressed',false);$('#bClear').setAttribute('aria-pressed',false);$('#bLogo').setAttribute('aria-pressed',false);
  if(P.follow)leadStop();drawLive();sendState();markLists()}
function setMode(m,quiet){MODE=MODE===m&&!quiet?'show':m;
  $('#bBlack').setAttribute('aria-pressed',MODE==='black');$('#bClear').setAttribute('aria-pressed',MODE==='clear');$('#bLogo').setAttribute('aria-pressed',MODE==='logo');
  if(!quiet)sendState()}

/* the TV state, sent to every screen window and drawn in the small live preview */
const ch=new BroadcastChannel('awitan-presenter');
let TVW=null,STW=null,TVSIZE={w:1920,h:1080};
function state(){
  const sl=LV?LV.slides[LV.i]:null;
  const S={mode:MODE,slide:sl?{...sl,stage:undefined}:{kind:'blank'},theme:P.theme,notice:NOTICE,logo:P.logo,name:P.name,dir:DIR,vol:P.vol,seq:now()};
  /* stage screen */
  const g={msg:STAGEMSG};
  if(LV){g.title=itemTitle(LV.item);
    if(LV.item.type==='song'){const s=D.songs[LV.item.song]||{};g.key=LV.item.setKey||s.key||'';
      if(LV.item.setId){const items=lineupItems(D.sets[LV.item.setId]);g.pos=(LV.item.idx+1)+'/'+items.length}}
    if(sl&&sl.stage){g.cur=sl.stage;g.label=sl.label}
    const nx=LV.slides[LV.i+1];
    if(nx){g.nextLabel=nx.kind==='image'?(LANG==='tl'?'Susunod':'Next'):(nx.label||(LANG==='tl'?'Susunod':'Next'));g.next=nx.kind==='image'?'Slide '+(LV.i+2)+'/'+LV.slides.length:(nx.lines||[]).join(' / ')||(nx.verses||[]).map(v=>v.t).join(' ').slice(0,140)||(nx.s?A.deckText(nx.s).slice(0,140):'')}
    else{const ni=nextLineupItem();if(ni){g.nextLabel=ni.type==='deck'?(LANG==='tl'?'Susunod':'Next'):(LANG==='tl'?'Susunod na kanta':'Next song');g.next=itemTitle(ni)+(ni.type==='song'&&(ni.setKey||(D.songs[ni.song]||{}).key)?' ('+(ni.setKey||D.songs[ni.song].key)+')':'')}}
  }
  S.stage=g;S.out=outState();return S;
}
/* the TV window gets the message first; this page's own copies are drawn right after, so they never hold up the TV */
let mirT=0;
function sendState(){const S=state();try{ch.postMessage({t:'state',S})}catch(e){}clearTimeout(mirT);mirT=setTimeout(()=>{drawMirror(S);outPush()},0)}
/* ---------------- livestream overlay (OBS, vMix…): only the words, low on the screen ---------------- */
function OL(){if(!P.outLook){const t=P.theme||{};P.outLook={font:t.font||'outfit',size:100,color:t.color||'#ffffff',bold:t.bold!==false,upper:!!t.upper,shadow:true,outline:false,align:'center',pos:'bottom',offset:5,band:P.outStyle==='plain'?'none':'box',bandOp:60,rows:'slide'}}return P.outLook}
function outSlide(sl){let o={kind:'blank'};if(!sl)return o;const L=OL();
  if(sl.kind==='lyrics'||sl.kind==='bible'||sl.kind==='text')o={...sl,stage:undefined,foot:''};else if(sl.kind==='deck'&&sl.s)o=deckToSlide(sl.s,{label:sl.label,fromDeck:true});
  if(o.kind==='lyrics'&&L.rows!=='slide'){const ls=(o.lines||[]).map(x=>String(x).trim()).filter(Boolean),n=+L.rows,h=Math.ceil(ls.length/2);
    o={...o,lines:n===1?[ls.join(' ')]:[ls.slice(0,h).join(' '),ls.slice(h).join(' ')].filter(Boolean),rows:n}}
  return o}
function outTheme(){const L=OL();return {...A.DEF_THEME,...L,label:false,trans:(P.theme||{}).trans||'fade',speed:(P.theme||{}).speed||'normal',bg:{type:'preset',v:'black'}}}
function outState(){const sl=LV?LV.slides[LV.i]:null;return {mode:'show',slide:MODE==='show'?outSlide(sl):{kind:'blank'},theme:outTheme(),notice:NOTICE}}
function outCode(){if(!SRC||SRC.local)return '';P.outCodes=P.outCodes||{};if(!P.outCodes[SRC.id]){const a='abcdefghijkmnpqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ23456789';let c='';for(const x of crypto.getRandomValues(new Uint8Array(16)))c+=a[x%a.length];P.outCodes[SRC.id]=c;saveP()}return P.outCodes[SRC.id]}
let lastOut='';
const outPush=debounce(async()=>{if(!P.outOn||!SRC||SRC.local)return;const o=outState(),k=SRC.id+JSON.stringify(o);if(k===lastOut)return;lastOut=k;
  try{await api('/api/t/'+SRC.id+'/out',{method:'POST',body:{code:outCode(),state:o}})}catch(e){lastOut=''}},150);
function outDlg(){
  const team=SRC&&!SRC.local,url=team?location.origin+'/presenter/screen/?out='+outCode():'';const L=OL();
  const g=LANG==='tl'?'/guides/awitan-livestream-worship/#obs':'/guides/en/awitan-livestream-worship/#obs';
  const opt=(k,list)=>list.map(([v,t])=>`<option value="${v}"${String(L[k])===String(v)?' selected':''}>${t}</option>`).join('');
  openDlg(`<h2>🎥 ${T('outT')}</h2><p style="margin-top:-2px">${T('outP')}</p><div class="look"><div>
    <h3 style="margin:6px 0 6px">${T('outA')}</h3>
    ${team?`<p style="margin:0 0 8px">${T('outAP')}</p><div class="row"><input id="outUrl" readonly value="${esc(url)}" style="flex:1"><button class="btn" id="outCopy">${T('phCopy')}</button></div>
    <label class="chk" style="margin-top:8px"><input type="checkbox" id="outOn" ${P.outOn?'checked':''}> ${T('outAOn')}</label><p class="hint">${T('outDelay')}</p>`:`<p class="hint">${T('outANeed')}</p>`}
    <h3 style="margin:14px 0 6px">${T('outB2')}</h3><p style="margin:0 0 8px">${T('outBP')}</p><p style="margin:0"><button class="btn" id="outWin">🟩 ${T('outOpen')}</button></p>
    <p class="hint" style="margin-top:12px">${T('outTip')} <a href="${g}" target="_blank" rel="noopener">${T('outGuide')} ↗</a></p>
  </div><div>
    <div class="sec-h" style="margin-top:0">${T('olT')}</div><p class="hint" style="margin-top:0">${T('olNote')}</p>
    <div class="g2"><label>${T('font')}<select data-o="font">${Object.keys(A.FONTS).map(f=>`<option value="${f}"${L.font===f?' selected':''} style="font-family:${A.FONTS[f]}">${({outfit:'Outfit',montserrat:'Montserrat',source:'Source Sans',nunito:'Nunito',oswald:'Oswald (narrow)',lora:'Lora (serif)',merri:'Merriweather (serif)',playfair:'Playfair (serif)'})[f]}</option>`).join('')}</select></label>
      <label>${T('size')} <span id="osz">${L.size}%</span><input type="range" data-o="size" min="40" max="180" step="5" value="${L.size}"></label></div>
    <div class="row" style="margin-top:8px"><label style="display:flex;align-items:center;gap:8px">${T('color')}<input type="color" data-o="color" value="${esc(L.color)}"></label>
      <label class="chk"><input type="checkbox" data-o="bold"${L.bold?' checked':''}>${T('boldT')}</label><label class="chk"><input type="checkbox" data-o="shadow"${L.shadow?' checked':''}>${T('shadow')}</label><label class="chk"><input type="checkbox" data-o="outline"${L.outline?' checked':''}>${T('outline')}</label><label class="chk"><input type="checkbox" data-o="upper"${L.upper?' checked':''}>${T('upper')}</label></div>
    <div class="g2"><label>${T('olRows')}<select data-o="rows">${opt('rows',[['slide',T('olAsTV')],['2',T('ol2')],['1',T('ol1')]])}</select></label>
      <label>${T('align')}<select data-o="align">${opt('align',[['center',T('center')],['left',T('left')]])}</select></label></div>
    <div class="g2"><label>${T('olPos')}<select data-o="pos">${opt('pos',[['bottom',T('olBottom')],['top',T('olTop')]])}</select></label>
      <label>${T('olOff')} <span id="ooff">${L.offset}%</span><input type="range" data-o="offset" min="0" max="30" step="1" value="${L.offset}"></label></div>
    <div class="g2"><label>${T('olBand')}<select data-o="band">${opt('band',[['full',T('olFull')],['box',T('olFit')],['none',T('olNone')]])}</select></label>
      <label>${T('olDark')} <span id="obo">${L.bandOp}%</span><input type="range" data-o="bandOp" min="0" max="100" step="5" value="${L.bandOp}"></label></div>
    <div class="mbox" style="margin-top:10px;background:linear-gradient(160deg,#6b7c8c,#2f3d4a 55%,#8a6a46)"><div id="outPv" style="position:absolute;left:0;top:0;width:1600px;height:900px;transform-origin:0 0"></div></div>
    <p class="hint">${T('olPv')}</p>
  </div></div>
  <div class="row" style="justify-content:flex-end;margin-top:12px"><button class="btn gold" id="outOk">${T('done')}</button></div>`,true);
  const pv=$('#outPv');const fitPv=()=>{pv.style.transform=`scale(${pv.parentElement.clientWidth/1600})`};
  const sample=()=>{const S=outState();if(S.slide.kind==='blank')S.slide=outSlide({kind:'lyrics',lines:['Amazing grace, how sweet the sound','That saved a wretch like me'],label:'Verse 1'});A.drawScreen(pv,S,{stream:true,mute:true})};
  fitPv();sample();
  $('#dlgIn').oninput=$('#dlgIn').onchange=e=>{const el=e.target;const k=el.dataset&&el.dataset.o;if(!k)return;
    L[k]=el.type==='checkbox'?el.checked:el.type==='range'?+el.value:el.value;
    if(k==='size')$('#osz').textContent=L.size+'%';if(k==='offset')$('#ooff').textContent=L.offset+'%';if(k==='bandOp')$('#obo').textContent=L.bandOp+'%';
    saveP();sendState();sample()};
  $('#outOk').onclick=closeDlg;
  $('#outWin').onclick=()=>{window.open('/presenter/screen/#stream','awitan-stream','popup,width=960,height=540')};
  if(team){$('#outCopy').onclick=async()=>{try{await navigator.clipboard.writeText(url)}catch(e){$('#outUrl').select();document.execCommand('copy')}toast(T('copied'))};
    $('#outOn').onchange=e=>{P.outOn=e.target.checked;saveP();$('#outBtn').setAttribute('aria-pressed',!!P.outOn);lastOut='';sendState()};
    if(!P.outOn){P.outOn=true;saveP();$('#outOn').checked=true;$('#outBtn').setAttribute('aria-pressed',true);lastOut='';sendState()}}
}
ch.onmessage=e=>{const m=e.data||{};
  if(m.t==='hello'){if(m.role==='tv'&&m.w){TVSIZE={w:m.w,h:m.h};sizeMirror()}sendState();if(m.role==='tv')$('#mstat').classList.add('on')}
  if(m.t==='key')onKey({key:m.key,preventDefault(){},target:document.body});
  if(m.t==='vstat')onVstat(m);
  if(m.t==='bye'&&m.role==='tv')setTimeout(()=>{if(!TVW||TVW.closed)$('#mstat').classList.remove('on')},500);
};
async function openScreen(role){
  const url='/presenter/screen/#'+role,name='awitan-'+role;
  let feat=role==='tv'?'popup,width=960,height=540':'popup,width=900,height=560';
  if(role==='tv'&&'getScreenDetails' in window){try{const sd=await window.getScreenDetails();const other=sd.screens.find(s=>s!==sd.currentScreen&&!s.isPrimary)||sd.screens.find(s=>s!==sd.currentScreen);
    if(other)feat=`popup,left=${other.availLeft},top=${other.availTop},width=${other.availWidth},height=${other.availHeight}`}catch(e){}}
  const w=window.open(url,name,feat);if(!w){toast(T('tvBlocked'),6000);return}
  if(role==='tv')TVW=w;else STW=w;try{w.focus()}catch(e){}
}

/* ---------------- phones follow the TV (Awitan's Lead) ---------------- */
const SIDS={};let lastLead='';
const lead=debounce(async()=>{
  if(!P.follow||!SRC||SRC.local||!LV||(LV.item.type!=='song'&&LV.item.type!=='deck')||!LV.item.setId)return;
  const sl=LV.slides[LV.i];if(!sl)return;const setId=LV.item.setId;
  /* sermon slides: phones show the sermon text and highlight the slide on the TV ("song" carries the slides' id) */
  const ref=LV.item.type==='deck'?LV.item.deck:LV.item.song,sec=LV.item.type==='deck'?LV.i:sl.sec;
  const key=setId+'|'+ref+'|'+LV.item.idx+'|'+sec;if(key===lastLead)return;
  try{if(!SIDS[setId])SIDS[setId]=(await api('/api/t/'+SRC.id+'/shares',{method:'POST',body:{kind:'set',ref:setId}})).sid;
    await api('/api/t/'+SRC.id+'/live',{method:'POST',body:{sid:SIDS[setId],state:{on:true,i:LV.item.idx,song:ref,sec}}});lastLead=key}catch(e){}
},350);
function leadStop(){if(!SRC||SRC.local)return;for(const sid of Object.values(SIDS))api('/api/t/'+SRC.id+'/live',{method:'POST',keepalive:true,body:{sid,state:{on:false,i:0,song:'',sec:-1}}}).catch(()=>{});lastLead=''}
/* the TV window stays open when this page reloads or closes, so the congregation never sees the laptop screen */
addEventListener('pagehide',()=>{if(P.follow)leadStop()});
addEventListener('pagehide',()=>{if(P.outOn&&SRC&&!SRC.local)api('/api/t/'+SRC.id+'/out',{method:'POST',keepalive:true,body:{code:outCode(),state:{mode:'show',slide:{kind:'blank'},theme:{pos:'bottom'}}}}).catch(()=>{})});

/* ---------------- drawing ---------------- */
let TAB=localStorage.getItem('presenter-tab')||'lineup';let QUERY='';
function drawSources(){
  const list=sources();const sel=$('#src');
  sel.innerHTML=list.map(t=>`<option value="${esc(t.id)}">${esc(t.name||'Team '+t.id.slice(0,4))}</option>`).join('')+`<option value="local">${esc(T('local'))}</option><option value="+">${esc(T('addTeam'))}</option>`;
  sel.value=SRC&&SRC.local?'local':(SRC?SRC.id:'local');
}
function drawLeft(soft,ch){
  $$('.tabs button').forEach(b=>b.setAttribute('aria-selected',b.dataset.tab===TAB));
  const box=$('#left');
  if(TAB==='lineup')return drawLineup(box,ch,soft);
  if(TAB==='songs'){if(soft&&$('#q',box)){drawSongList();return}return drawSongs(box)}
  if(soft)return;
  if(TAB==='bible')return drawBible(box);
  if(TAB==='more')return drawMore(box);
  if(TAB==='media')return drawMedia(box);
}
function drawLineup(box,ch,soft){
  const sets=sortedSets();const id=curSetId();
  if(!sets.length&&SRC&&!SRC.local&&!D.synced){box.innerHTML=`<div class="empty"><b>⏳</b>${T('loadingLib')}</div>`;return}
  if(!sets.length){box.innerHTML=`<div class="empty"><b>${T('noSets')}</b>${T('noSetsT')}<p><a class="btn sm" href="/songs/#/sets" target="_blank" rel="noopener">${T('openAwitan')} ↗</a></p></div>`;return}
  const st=D.sets[id];const items=lineupItems(st);const ed=canEditSets()&&!!st;
  const tools=i=>ed?`<span class="rowt"><button class="ib" data-up="${i}" title="${esc(T('moveUp'))}" aria-label="${esc(T('moveUp'))}"${i?'':' disabled'}>↑</button><button class="ib" data-dn="${i}" title="${esc(T('moveDown'))}" aria-label="${esc(T('moveDown'))}"${i<items.length-1?'':' disabled'}>↓</button>${items[i]&&items[i].deck?`<button class="ib" data-lp="${i}" aria-pressed="${!!items[i].lp}" title="${esc(T('loopRow'))}" aria-label="${esc(T('loopRow'))}">⟳</button><button class="ib" data-mv="${i}" title="${esc(T('mvRow'))}" aria-label="${esc(T('mvRow'))}">⇄</button>`:''}<button class="ib" data-rm="${i}" title="${esc(T('rmLine'))}" aria-label="${esc(T('rmLine'))}">✕</button></span>`:'';
  box.innerHTML=`<label>${T('pickSet')}<select id="setSel">${setOptions(sets,id)}</select></label>
    <ul class="list" id="lineup" style="margin-top:8px">${items.map((x,i)=>{if(x.deck){const d=getDeck(x.deck);
        return `<li data-i="${i}" tabindex="0" class="deck${ch&&ch.decks&&ch.decks.has(x.deck)?' flash':''}"${ed?' draggable="true"':''}>${ed?'<span class="hdl" aria-hidden="true">⋮⋮</span>':''}<span class="n">${i+1}</span><span class="t"><b>${deckIcon(d||{type:x.t})} ${esc((d&&d.title)||x.title||T('deck'))}</b><small>${esc(!d?T('deckGone'):d.type==='cd'?(d.until||T('cdMinN',d.min||5))+' · '+(d.label||''):d.type==='pic'?T('picItem'):d.type==='ann'?T('annSub',(d.slides||[]).length):T('deckSub',(d.slides||[]).length))}</small></span>${x.lp?`<span class="k" title="${esc(T('loopRow'))}">⟳</span>`:''}${tools(i)}<button class="btn sm go" data-go="${i}" title="${esc(T('goLive'))}"${d?'':' disabled'}>▶</button></li>`}
      const s=D.songs[x.song];const k=x.key||s.key||'';
      return `<li data-i="${i}" tabindex="0" class="${ch&&ch.songs.has(x.song)?'flash':''}"${ed?' draggable="true"':''}>${ed?'<span class="hdl" aria-hidden="true">⋮⋮</span>':''}<span class="n">${i+1}</span><span class="t"><b>${esc(s.title||'')}</b><small>${esc([s.artist,x.note].filter(Boolean).join(' · '))}</small></span>${k?`<span class="k">${esc(k)}</span>`:''}${tools(i)}<button class="btn sm go" data-go="${i}" title="${esc(T('goLive'))}">▶</button></li>`}).join('')}</ul>
    ${items.length?'':`<div class="empty">${T('noSongsT')}</div>`}`;
  {const n=loopRows(st).length;if(n){$('#lineup').insertAdjacentHTML('beforebegin',`<button class="btn sm" id="loopGo" style="margin-top:8px;width:100%">${LOOP&&LOOP.group?T('loopStopB'):T('loopGo',n)}</button>`);$('#loopGo').onclick=()=>{if(LOOP&&LOOP.group)loopStop();else loopStart(true)}}}
  if(ch&&ch.sets.has(id)&&soft&&!ch.own)toast(T('lineupChanged'));
  $('#setSel').onchange=e=>{pinSet(e.target.value);drawLeft()};
  const itemAt=i=>rowItem(st,items,i);
  $('#lineup').onclick=e=>{
    const up=e.target.closest('[data-up]'),dn=e.target.closest('[data-dn]'),rm=e.target.closest('[data-rm]'),mv=e.target.closest('[data-mv]');if(mv){moveRowTo(st,+mv.dataset.mv);return}
    const lp=e.target.closest('[data-lp]');if(lp){const x=items[+lp.dataset.lp];if(x){if(x.lp)delete x.lp;else x.lp=1;saveSet(st)}return}
    if(up){moveRow(st,+up.dataset.up,+up.dataset.up-1);return}if(dn){moveRow(st,+dn.dataset.dn,+dn.dataset.dn+1);return}if(rm){removeRow(st,+rm.dataset.rm);return}
    const g=e.target.closest('[data-go]');const li=e.target.closest('li');if(!li)return;const it=itemAt(+li.dataset.i);if(g){goLive(it,0);setPreview(it)}else setPreview(it)};
  /* drag to change the order (Alt + ↑/↓ on a row does the same) */
  if(ed){let from=null;const ul=$('#lineup');
    ul.ondragstart=e=>{const li=e.target.closest('li');if(!li)return;from=+li.dataset.i;li.classList.add('drag');e.dataTransfer.effectAllowed='move';try{e.dataTransfer.setData('text/plain',String(from))}catch(er){}};
    ul.ondragend=()=>{from=null;$$('#lineup li').forEach(l=>l.classList.remove('drag','dropa','dropb'))};
    ul.ondragover=e=>{if(from==null)return;e.preventDefault();e.stopPropagation();const li=e.target.closest('li');$$('#lineup li').forEach(l=>l.classList.remove('dropa','dropb'));if(!li)return;const r=li.getBoundingClientRect();li.classList.add(e.clientY<r.top+r.height/2?'dropa':'dropb')};
    ul.ondrop=e=>{if(from==null)return;e.preventDefault();e.stopPropagation();const li=e.target.closest('li');if(!li)return;let to=+li.dataset.i;const r=li.getBoundingClientRect();const after=e.clientY>=r.top+r.height/2;
      if(after&&to<from)to++;if(!after&&to>from)to--;const f=from;from=null;moveRow(st,f,to)}}
  $('#lineup').ondblclick=e=>{if(e.target.closest('.rowt'))return;const li=e.target.closest('li');if(li){const it=itemAt(+li.dataset.i);setPreview(it);goLive(it,0)}};
  $('#lineup').onkeydown=e=>{const li=e.target.closest('li');if(li&&ed&&e.altKey&&(e.key==='ArrowUp'||e.key==='ArrowDown')){e.preventDefault();e.stopPropagation();const i=+li.dataset.i;moveRow(st,i,i+(e.key==='ArrowUp'?-1:1));setTimeout(()=>{const n=$(`#lineup li[data-i="${i+(e.key==='ArrowUp'?-1:1)}"]`);if(n)n.focus()},50);return}
    if(li&&e.key==='Enter'){const it=itemAt(+li.dataset.i);setPreview(it);if(e.shiftKey)goLive(it,0)}};
  markLists();
}
function drawSongs(box){
  box.innerHTML=`<input id="q" type="search" placeholder="${esc(T('search'))}" value="${esc(QUERY)}" autocomplete="off"><ul class="list" id="songl" style="margin-top:8px"></ul>`;
  $('#q').oninput=e=>{QUERY=e.target.value;drawSongList()};drawSongList();
  $('#songl').onclick=e=>{const li=e.target.closest('li');if(!li)return;if(e.target.closest('[data-add]')){addSongToLineup(li.dataset.id);return}const it={type:'song',song:li.dataset.id};if(e.target.closest('[data-go]'))goLive(it,0);setPreview(it)};
  $('#songl').ondblclick=e=>{if(e.target.closest('[data-add]'))return;const li=e.target.closest('li');if(li){const it={type:'song',song:li.dataset.id};setPreview(it);goLive(it,0)}};
}
function drawSongList(){
  const q=QUERY.toLowerCase().trim();const words=q.split(/\s+/).filter(Boolean);
  const all=Object.values(D.songs).filter(s=>s&&!s.deleted&&s.id);
  const list=all.filter(s=>{if(!words.length)return true;const hay=(s.title+' '+(s.artist||'')+' '+(s.tags||'')+' '+(s.body||'').replace(/\[[^\]]*\]/g,'')).toLowerCase();return words.every(w=>hay.includes(w))})
    .sort((a,b)=>(a.title||'').localeCompare(b.title||'',undefined,{sensitivity:'base'})).slice(0,400);
  const ul=$('#songl');if(!ul)return;
  ul.innerHTML=list.length?list.map(s=>`<li data-id="${esc(s.id)}" tabindex="0"><span class="t"><b>${esc(s.title||'')}</b><small>${esc(s.artist||'')}</small></span>${s.key?`<span class="k">${esc(s.key)}</span>`:''}<button class="btn sm add" data-add="1" title="${esc(T('toLineup'))}" aria-label="${esc(T('toLineup'))}">＋ ${esc(T('lineup'))}</button><button class="btn sm go" data-go="1">▶</button></li>`).join(''):`<div class="empty"><b>${T('noSongs')}</b>${all.length?'':T('noSongsT')}</div>`;
  markLists();
}
function drawBible(box){
  box.innerHTML=`<form id="bf" class="card"><label>${T('ref')}<input id="bref" placeholder="${esc(T('refPh'))}" autocomplete="off" value="${esc(P.lastRef||'')}"></label>
    <div class="g2" style="margin-top:8px"><label>${T('version')}<select id="bver">${Object.entries(VERS).map(([k,v])=>`<option value="${k}"${k===P.ver?' selected':''}>${esc(v.long||v.name)}</option>`).join('')}</select></label>
    <label>${T('versesPer')}<select id="bvps">${[0,1,2,3,4].map(n=>`<option value="${n}"${n===+P.vps?' selected':''}>${n||T('auto')}</option>`).join('')}</select></label></div>
    <div class="row" style="margin-top:10px"><button class="btn gold">${T('showVerses')}</button><span class="soft" id="bmsg"></span></div></form>
    ${P.recent.length?`<div class="sec-h">${T('recent')}</div><ul class="list" id="brec">${P.recent.map((r,i)=>`<li data-i="${i}"><span class="t"><b>${esc(r.title)}</b></span><button class="btn sm go" data-go="1">▶</button></li>`).join('')}</ul>`:''}`;
  const run=async(ref,ver,live)=>{$('#bmsg').textContent=T('loadingBible');
    try{const it=await bibleItem(ref,ver);$('#bmsg').textContent='';P.lastRef=ref;P.ver=ver;P.recent=[{title:it.title,ref,ver},...P.recent.filter(r=>r.title!==it.title)].slice(0,12);saveP();setPreview(it);if(live)goLive(it,0);drawBible(box)}
    catch(e){$('#bmsg').textContent=e.message==='ref'?T('badRef'):T('bibleErr')}};
  $('#bf').onsubmit=e=>{e.preventDefault();P.vps=+$('#bvps').value;run($('#bref').value,$('#bver').value)};
  const rec=$('#brec');if(rec)rec.onclick=e=>{const li=e.target.closest('li');if(!li)return;const r=P.recent[+li.dataset.i];run(r.ref,r.ver,!!e.target.closest('[data-go]'))};
}
function textItem(x){const paras=String(x.body||'').replace(/\r/g,'').split(/\n\s*\n/).map(p=>p.split('\n').map(s=>s.trim())).filter(p=>p.some(Boolean));
  const slides=(paras.length?paras:[[]]).map((p,i)=>({kind:'text',title:i===0||!paras.length?x.title||'':x.title||'',lines:p,label:x.title||T('ann')}));
  return {type:'text',id:x.id,title:x.title||T('ann'),slides}}
let DQ='';
function drawMore(box){
  const ex=P.extras||[],team=canEditSets();
  const dks=new Map();Object.values(D.decks||{}).forEach(d=>{if(d&&!d.deleted&&d.id&&d.slides&&!isX(d))dks.set(d.id,{...d,team:true})});Object.values(localDecks()).forEach(d=>{if(d&&d.id&&d.slides&&!dks.has(d.id))dks.set(d.id,d)});
  /* every sermon of the team (and of this computer), newest first; a search box once there are several */
  const dl=[...dks.values()].sort((a,b)=>(b.updated||0)-(a.updated||0));
  /* announcements: the team's (shared, can go in the lineup) and older ones kept on this laptop */
  const anns=[...(team?teamAnns().map(d=>({...d,team:true})):[]),...ex.filter(x=>x.kind==='text')];
  const delB=k=>`<button class="ib" data-del="${k}" title="${esc(T('del'))}" aria-label="${esc(T('del'))}">🗑</button>`;
  box.innerHTML=`
  <div class="card"><h3>📖 ${T('decks')}</h3>${dl.length>4?`<input id="dq" type="search" placeholder="${esc(T('dq'))}" value="${esc(DQ)}" autocomplete="off" style="margin-bottom:6px">`:''}${dl.length?`<ul class="list" id="dkl" style="max-height:340px;overflow:auto"></ul>`:''}
    <p class="hint">${T('decksT')} <a href="/sermon-slides/" target="_blank" rel="noopener">${T('makeDeck')} ↗</a></p></div>
  <div class="card"><h3>📢 ${T('ann')}</h3>
    ${anns.length?`<ul class="list" id="annL">${anns.map(x=>`<li data-x="${esc(x.id)}"${x.team?' data-team="1"':''}><span class="t"><b>${esc(x.title||T('ann'))}</b><small>${esc((x.body||'').split('\n').find(l=>l.trim())||'')}</small></span><button class="ib" data-edit="1" title="${esc(T('edit'))}" aria-label="${esc(T('edit'))}">✎</button>${team?`<button class="ib" data-add="1" title="${esc(T('addLnT'))}" aria-label="${esc(T('addLnT'))}">＋</button>`:''}${delB('ann')}<button class="btn sm go" data-go="1">▶</button></li>`).join('')}</ul>`:''}
    <form id="annF"><input type="hidden" id="annId"><label>${T('annTitle')}<input id="annT" maxlength="80"></label><label style="margin-top:6px">${T('annBody')}<textarea id="annB" rows="3"></textarea></label>
    <div class="row" style="margin-top:8px"><button class="btn sm gold">${T('annAdd')}</button><button class="btn sm" type="button" id="annNew" hidden>${T('cancel')}</button></div></form>
    <p class="hint">${T(team?'annTeam':'annLocal')}</p></div>
  <div class="card"><h3>⏱ ${T('cd')}</h3><div class="g2"><label>${T('cdMin')}<input id="cdM" type="number" min="1" max="180" value="${+P.cdMin||5}"></label><label>${T('cdUntil')}<input id="cdU" type="time" value="${esc(P.cdUntil||'')}"></label></div>
    <label style="margin-top:6px">${T('cdLabel')}<input id="cdL" value="${esc(P.cdLabel||T('cdLabelDef'))}"></label><div class="row" style="margin-top:8px"><button class="btn sm gold" id="cdGo">▶ ${T('cdShow')}</button>${team?`<button class="btn sm" id="cdLn" title="${esc(T('addLnT'))}">${T('cdAdd')}</button>`:''}</div></div>
  <div class="card"><h3>📜 ${T('notice')}</h3><input id="ntx" placeholder="${esc(T('noticePh'))}" value="${esc(NOTICE.text||'')}"><div class="row" style="margin-top:8px"><button class="btn sm ${NOTICE.on?'red':'gold'}" id="ntGo">${NOTICE.on?T('noticeOff'):T('noticeOn')}</button></div></div>
  <div class="card"><ul class="list"><li data-blank="1"><span class="t"><b>${T('blank')}</b></span><button class="btn sm go" data-go="1">▶</button></li><li data-logo="1"><span class="t"><b>${T('logoS')}</b><small>L</small></span><button class="btn sm go" data-go="1">▶</button></li></ul></div>
  <div class="card"><h3>⚙️ ${T('setHelp')}</h3><ul class="list"><li><a class="t" href="/guides/${LANG==='tl'?'':'en/'}awitan-presenter-walkthroughs/" target="_blank" rel="noopener" style="color:inherit;text-decoration:none"><b>🧭 ${T('wtT')}</b><small>${T('wtS')}</small></a></li><li data-inst="1"><span class="t"><b>📲 ${T('instT')}</b><small>${T('instS')}</small></span><button class="btn sm" type="button" tabindex="-1" aria-hidden="true">›</button></li><li data-help="1"><span class="t"><b>❓ ${T('helpT')}</b><small>${T('helpS')}</small></span><button class="btn sm" type="button" tabindex="-1" aria-hidden="true">›</button></li></ul></div>`;
  const drawDl=()=>{const ul=$('#dkl',box);if(!ul)return;const q=DQ.trim().toLowerCase();
    const L=dl.filter(d=>!q||[d.title,d.spk,d.date].join(' ').toLowerCase().includes(q));
    ul.innerHTML=L.length?L.map(d=>{const n=d.team?setsUsing(d.id).length:0;return `<li data-deck="${esc(d.id)}"><span class="t"><b>${esc(d.title||T('deck'))}</b><small>${esc([d.spk,d.date?fmtDate(d.date):'',T('deckSub',d.slides.length),n?T('inSets',n):''].filter(Boolean).join(' · '))}</small></span>${team?`<button class="ib" data-add="1" title="${esc(T('addLnT'))}" aria-label="${esc(T('addLnT'))}">＋</button>`:''}${delB('deck')}<button class="btn sm go" data-go="1">▶</button></li>`}).join(''):`<li class="empty" style="cursor:default">${esc(T('noDq'))}</li>`};
  drawDl();if($('#dq',box))$('#dq',box).oninput=e=>{DQ=e.target.value;drawDl()};
  const cdRead=()=>{P.cdMin=+$('#cdM').value||5;P.cdUntil=$('#cdU').value;P.cdLabel=$('#cdL').value;saveP()};
  const annOf=li=>li.dataset.team?D.decks[li.dataset.x]:ex.find(y=>y.id===li.dataset.x);
  box.onclick=async e=>{
    if(e.target.closest('[data-inst]')){installApp();return}
    if(e.target.closest('[data-help]')){helpDlg();return}
    const li=e.target.closest('li[data-x]');
    if(li){const x=annOf(li);if(!x)return;
      if(e.target.closest('[data-edit]')){$('#annId').value=x.id;$('#annT').value=x.title||'';$('#annB').value=x.body||'';$('#annNew').hidden=false;$('#annT').focus();return}
      if(e.target.closest('[data-del]')){askDel(T('delAnn',x.title||T('ann')),li.dataset.team?[T('delAnnTeam'),setsUsing(x.id).length?T('usedIn',setsUsing(x.id).length):''].filter(Boolean).join(' '):'',()=>{
        if(li.dataset.team)dropDeck(x);else{P.extras=(P.extras||[]).filter(y=>y.id!==x.id);saveP()}toast(T('deleted'));drawMore(box)});return}
      if(e.target.closest('[data-add]')){pickLineup(T('pickTo'),'',st=>{let d=x;if(!li.dataset.team){d=annDeck(x);P.extras=(P.extras||[]).filter(y=>y.id!==x.id);saveP();saveDeck(d)}addDeckToLineup(d,st);drawMore(box)});return}
      const it=li.dataset.team?{type:'deck',deck:x.id,title:x.title,t:'ann'}:textItem(x);setPreview(it);if(e.target.closest('[data-go]'))goLive(it,0);return}
    const dk=e.target.closest('li[data-deck]');
    if(dk){const d=dks.get(dk.dataset.deck);
      if(e.target.closest('[data-add]')&&d){pickLineup(T('pickTo'),'',st=>{let t=D.decks[d.id];
          /* slides only on this computer go to the team first (without the background picture when too big) */
          if(!t||t.deleted){const c={...d};delete c.team;if(JSON.stringify(c).length>195000)c.bg='';if(JSON.stringify(c).length>195000){toast(T('deckBig'),7000);return}saveDeck(c);t=c}
          addDeckToLineup(t,st);drawMore(box)});return}
      if(e.target.closest('[data-del]')&&d){askDel(T('delDeck',d.title||T('deck')),T(d.team?'delDeckTeam':'delDeckLocal'),()=>{
          if(d.team&&D.decks[d.id])dropDeck(D.decks[d.id]);
          const L=localDecks();if(L[d.id]){delete L[d.id];try{localStorage.setItem('ss-decks',JSON.stringify(L))}catch(er){}}
          toast(T('deleted'));drawMore(box)});return}
      const it={type:'deck',deck:dk.dataset.deck};setPreview(it);if(e.target.closest('[data-go]'))goLive(it,0);return}
    if(e.target.closest('[data-blank]')){const it={type:'blank',title:T('blank'),slides:[{kind:'blank',label:''}]};setPreview(it);if(e.target.closest('[data-go]'))goLive(it,0);return}
    if(e.target.closest('[data-logo]')){setMode('logo');return}
    if(e.target.id==='cdGo'){cdRead();
      const it={type:'countdown',title:T('cd'),min:P.cdMin,until:P.cdUntil,slides:[{kind:'countdown',label:P.cdLabel,to:0}]};setPreview(it);goLive(it,0);return}
    if(e.target.id==='cdLn'){cdRead();pickLineup(T('pickTo'),'',st=>addCdToLineup(st));return}
    if(e.target.id==='ntGo'){NOTICE={on:!NOTICE.on,text:$('#ntx').value.trim()};if(!NOTICE.text)NOTICE.on=false;P.notice=NOTICE.text;saveP();sendState();drawMore(box);return}
    if(e.target.id==='annNew'){$('#annId').value='';$('#annT').value='';$('#annB').value='';e.target.hidden=true;return}
  };
  $('#annF').onsubmit=e=>{e.preventDefault();const id=$('#annId').value||uid();const x={id,kind:'text',title:$('#annT').value.trim(),body:$('#annB').value};if(!x.title&&!x.body.trim())return;
    let it;
    if(team){P.extras=(P.extras||[]).filter(y=>y.id!==id);saveP();const d=annDeck(x);saveDeck(d);it={type:'deck',deck:d.id,title:d.title,t:'ann'}}
    else{P.extras=[...(P.extras||[]).filter(y=>y.id!==id),x];saveP();it=textItem(x)}
    toast(T('saved'));drawMore(box);setPreview(it)};
  $('#ntx').onchange=e=>{NOTICE.text=e.target.value.trim();P.notice=NOTICE.text;saveP();if(NOTICE.on)sendState()};
}
/* delete with a question first */
function askDel(q,sub,yes){openDlg(`<h2>${esc(q)}</h2>${sub?`<p class="hint">${esc(sub)}</p>`:''}<div class="row" style="justify-content:flex-end"><button class="btn" id="dNo">${T('cancel')}</button><button class="btn red" id="dYes">${T('delBtn')}</button></div>`);
  $('#dNo').onclick=closeDlg;$('#dYes').onclick=()=>{closeDlg();yes()}}
/* a team deck (sermon slides or announcement) is gone for everyone, and its rows leave the lineups */
function dropDeck(d){for(const st of setsUsing(d.id)){st.items=(st.items||[]).filter(i=>!(i&&i.deck===d.id));saveSet(st)}saveDeck({...d,deleted:true})}
/* ---------------- media: PDF slides, photos, videos (kept on this laptop) ---------------- */
const fmtDur=x=>{x=Math.round(x||0);const m=Math.floor(x/60),s=x%60;return m+':'+String(s).padStart(2,'0')};
const fmtMB=b=>b>=1e9?(b/1e9).toFixed(1)+' GB':b>=1e6?Math.round(b/1e6)+' MB':Math.max(1,Math.round(b/1e3))+' KB';
const mediaItems=()=>(P.extras||[]).filter(x=>['deck','video','image'].includes(x.kind));
function mediaSlides(x){
  if(x.kind==='deck')return x.pages.map((m,i)=>({kind:'image',media:m,label:(i+1)+'/'+x.pages.length}));
  if(x.kind==='video')return [{kind:'video',media:x.media,thumb:x.thumb,dur:x.dur,loop:!!x.loop,label:x.name}];
  if(x.kind==='image')return [{kind:'image',media:x.media,label:x.name||''}];
  return [];
}
const mediaItem=x=>({type:'media',id:x.id,title:x.name||T('media'),slides:mediaSlides(x)});
let ADDING='';
let pdfp=null;
function pdfLib(){return pdfp||(pdfp=new Promise((ok,no)=>{if(window.pdfjsLib)return ok(window.pdfjsLib);const sc=document.createElement('script');sc.src='/sermon-slides/lib/pdf.min.js';
  sc.onload=()=>{window.pdfjsLib.GlobalWorkerOptions.workerSrc='/sermon-slides/lib/pdf.worker.min.js';ok(window.pdfjsLib)};sc.onerror=()=>{pdfp=null;no(new Error('pdfjs'))};document.head.appendChild(sc)}))}
const canvasBlob=(c,q)=>new Promise(ok=>c.toBlob(ok,'image/jpeg',q||0.9));
function setAdding(t){ADDING=t;const el=$('#mprog');if(el){el.textContent=t;el.hidden=!t}}
async function addPdf(f){
  const name=f.name.replace(/\.pdf$/i,'');
  try{const lib=await pdfLib();const doc=await lib.getDocument({data:await f.arrayBuffer()}).promise;const n=doc.numPages;const pages=[];let size=0;
    for(let i=1;i<=n;i++){setAdding(T('adding',name,i,n));
      const pg=await doc.getPage(i);const v1=pg.getViewport({scale:1});const sc=Math.min(4,Math.min(1920/v1.width,1080/v1.height));const vp=pg.getViewport({scale:sc});
      const c=document.createElement('canvas');c.width=Math.round(vp.width);c.height=Math.round(vp.height);const cx=c.getContext('2d');cx.fillStyle='#fff';cx.fillRect(0,0,c.width,c.height);
      await pg.render({canvasContext:cx,viewport:vp}).promise;const b=await canvasBlob(c,0.9);const mid='m'+uid();await A.idbPut('media',mid,b);pages.push(mid);size+=b.size;pg.cleanup&&pg.cleanup()}
    try{doc.destroy()}catch(e){}
    const x={id:uid(),kind:'deck',src:'pdf',name,pages,size,added:now()};P.extras.push(x);saveP();return x}
  catch(e){console.warn(e);toast(T('pdfErr'),6000);return null}
}
async function addPhotos(files){
  const pages=[];let size=0;for(const f of files){const mid='m'+uid();await A.idbPut('media',mid,f);pages.push(mid);size+=f.size}
  const name=files.length===1?files[0].name.replace(/\.[^.]+$/,''):T('photosN',files.length);
  const x={id:uid(),kind:'deck',src:'photos',name,pages,size,added:now()};P.extras.push(x);saveP();return x}
function videoInfo(f){return new Promise(ok=>{const v=document.createElement('video');const u=URL.createObjectURL(f);let done=false;
  const end=r=>{if(done)return;done=true;URL.revokeObjectURL(u);ok(r)};
  v.muted=true;v.preload='auto';v.src=u;
  v.onerror=()=>end(null);setTimeout(()=>end(null),15000);
  v.onloadeddata=()=>{if(!v.videoWidth){end(null);return}const dur=isFinite(v.duration)?v.duration:0;v.currentTime=Math.min(1,dur/3||0)};
  v.onseeked=async()=>{const c=document.createElement('canvas');const w=480;c.width=w;c.height=Math.round(w*v.videoHeight/v.videoWidth)||270;c.getContext('2d').drawImage(v,0,0,c.width,c.height);
    end({dur:isFinite(v.duration)?v.duration:0,thumb:await canvasBlob(c,0.8)})}})}
async function addVideo(f){
  const name=f.name.replace(/\.[^.]+$/,'');setAdding(T('addingV',name));
  const info=await videoInfo(f);if(!info){toast(T('vidErr'),9000);return null}
  const mid='m'+uid(),tid='m'+uid();await A.idbPut('media',mid,f);await A.idbPut('media',tid,info.thumb);
  const x={id:uid(),kind:'video',name,media:mid,thumb:tid,dur:info.dur,size:f.size,loop:false,added:now()};P.extras.push(x);saveP();return x}
const PPT=/\.(pptx?|ppsx?|potx?|key|odp)$/i;
async function addFiles(list){
  const files=[...list];if(!files.length)return;
  if(navigator.storage&&navigator.storage.persist)navigator.storage.persist().catch(()=>{});
  const ppt=files.filter(f=>PPT.test(f.name)),photos=files.filter(f=>/^image\//.test(f.type)),pdfs=files.filter(f=>f.type==='application/pdf'||/\.pdf$/i.test(f.name)),vids=files.filter(f=>/^video\//.test(f.type)||/\.(mp4|m4v|webm|mov)$/i.test(f.name));
  const other=files.filter(f=>!ppt.includes(f)&&!photos.includes(f)&&!pdfs.includes(f)&&!vids.includes(f));
  TAB='media';localStorage.setItem('presenter-tab',TAB);drawLeft();
  let last=null;
  for(const f of pdfs){const x=await addPdf(f);if(x){last=x;drawMedia($('#left'))}}
  if(photos.length){last=await addPhotos(photos)}
  for(const f of vids){const x=await addVideo(f);if(x)last=x}
  setAdding('');drawLeft();
  if(last){toast(T('added',last.name));setPreview(mediaItem(last))}
  if(other.length&&!ppt.length)toast(T('notSupported',other.map(f=>f.name).join(', ')),6000);
  if(ppt.length)pptDlg();
}
function pptDlg(){
  const rows=[['PowerPoint (Windows, Mac)','File › Save As › PDF'],['Google Slides','File › Download › PDF document'],['Canva','Share › Download › PDF Standard'],['Keynote (Mac)','File › Export To › PDF'],['LibreOffice Impress, WPS','File › Export as PDF'],['PowerPoint app (phone)','⋯ › Export › PDF']];
  openDlg(`<h2>${T('pptT')}</h2><p>${T('pptP')}</p><table class="keys"><tr><th style="text-align:left">${T('pptApp')}</th><th style="text-align:left">${T('pptHow')}</th></tr>${rows.map(r=>`<tr><td><b>${esc(r[0])}</b></td><td>${esc(r[1])}</td></tr>`).join('')}</table>
    <div class="row" style="justify-content:flex-end;margin-top:14px"><button class="btn" id="pptNo">${T('done')}</button><label class="btn gold">${T('pptPick')}<input type="file" id="pptIn" accept="application/pdf,.pdf" hidden></label></div>`);
  $('#pptNo').onclick=closeDlg;$('#pptIn').onchange=e=>{const f=[...e.target.files];closeDlg();addFiles(f)};
}
async function delMedia(x){
  const ids=x.kind==='deck'?x.pages:[x.media,x.thumb].filter(Boolean);
  P.extras=P.extras.filter(y=>y!==x);saveP();for(const id of ids)A.idbDel('media',id).catch(()=>{});
  if(PV&&PV.item.type==='media'&&PV.item.id===x.id){PV=null;drawPreview()}
}
function drawMedia(box){
  const items=mediaItems().slice().sort((a,b)=>(b.added||0)-(a.added||0));
  const icon=x=>x.kind==='video'?'🎬':x.src==='pdf'?'📄':'🖼';
  const meta=x=>x.kind==='video'?fmtDur(x.dur)+' · '+fmtMB(x.size||0):x.kind==='deck'?T('pagesN',x.pages.length)+' · '+fmtMB(x.size||0):'';
  box.innerHTML=`<div class="card" id="mdrop"><p class="hint" style="margin-top:0">${T('mediaP')}</p>
    <label class="btn gold" style="width:100%">＋ ${T('mediaAdd')}<input type="file" id="mIn" multiple accept="application/pdf,.pdf,image/*,video/*,.mp4,.m4v,.webm,.mov,.ppt,.pptx,.key,.odp" hidden></label>
    <p class="hint" style="margin:6px 0 0;text-align:center">${T('mediaDrop')}</p><p class="soft" id="mprog" ${ADDING?'':'hidden'} style="margin:6px 0 0">${esc(ADDING)}</p></div>
    <ul class="list" id="mlist">${items.map(x=>`<li data-m="${esc(x.id)}" tabindex="0"><span class="mthumb"><img data-src="${esc(x.kind==='deck'?x.pages[0]:x.kind==='video'?x.thumb:x.media)}" alt=""></span><span class="t"><b>${icon(x)} ${esc(x.name||'')}</b><small>${esc(meta(x))}</small></span>${isPic(x)&&canEditSets()?`<button class="ib" data-add="1" title="${esc(T('addLnT'))}" aria-label="${esc(T('addLnT'))}">＋</button>`:''}<button class="btn sm" data-del="${esc(x.id)}" aria-label="${esc(T('delBtn'))}" title="${esc(T('delBtn'))}">🗑</button><button class="btn sm go" data-go="1">▶</button></li>`).join('')}</ul>
    ${canEditSets()?`<p class="hint">${T('picT')}</p>`:''}<p class="hint" id="mstore"></p>`;
  fillImgs(box);
  const total=items.reduce((a,x)=>a+(x.size||0),0);
  const st=$('#mstore');st.textContent=T('storageUse',fmtMB(total),'');
  if(navigator.storage&&navigator.storage.estimate)navigator.storage.estimate().then(e=>{if(st.isConnected&&e.quota)st.textContent=T('storageUse',fmtMB(total),fmtMB(Math.max(0,e.quota-e.usage)))}).catch(()=>{});
  $('#mIn').onchange=e=>{const f=[...e.target.files];e.target.value='';addFiles(f)};
  $('#mlist').onclick=e=>{const li=e.target.closest('li');if(!li)return;const x=mediaItems().find(y=>y.id===li.dataset.m);if(!x)return;
    const d=e.target.closest('[data-del]');if(d){openDlg(`<h2>${esc(T('delQ',x.name||''))}</h2><div class="row" style="justify-content:flex-end"><button class="btn" id="dNo">${T('cancel')}</button><button class="btn red" id="dYes">${T('delBtn')}</button></div>`);
      $('#dNo').onclick=closeDlg;$('#dYes').onclick=async()=>{closeDlg();await delMedia(x);drawMedia(box)};return}
    if(e.target.closest('[data-add]')){pickLineup(T('pickTo'),'',st=>addPicToLineup(x,st));return}
    const it=mediaItem(x);setPreview(it);if(e.target.closest('[data-go]'))goLive(it,0)};
  $('#mlist').ondblclick=e=>{const li=e.target.closest('li');if(!li)return;const x=mediaItems().find(y=>y.id===li.dataset.m);if(x){const it=mediaItem(x);setPreview(it);goLive(it,0)}};
}
/* files dropped anywhere on the page */
document.addEventListener('dragover',e=>{if(e.dataTransfer&&[...e.dataTransfer.types].includes('Files')){e.preventDefault();e.dataTransfer.dropEffect='copy'}});
document.addEventListener('drop',e=>{if(e.dataTransfer&&e.dataTransfer.files&&e.dataTransfer.files.length){e.preventDefault();addFiles(e.dataTransfer.files)}});

/* ---------------- video controls ---------------- */
let VST={on:false,cur:0,dur:0,paused:true,t:0},blockedTold=false;
const liveVideo=()=>LV&&LV.slides[LV.i]&&LV.slides[LV.i].kind==='video'?LV.slides[LV.i]:null;
const mirrorVideo=()=>A.currentVideo($('#mirror'));
const tvOn=()=>now()-VST.t<1600;
function vidCmd(cmd,extra){try{ch.postMessage({t:'vid',cmd,...(extra||{})})}catch(e){}
  const mv=mirrorVideo();if(mv){if(cmd==='play')mv.play().catch(()=>{});else if(cmd==='pause')mv.pause();else if(cmd==='restart'){mv.currentTime=0;mv.play().catch(()=>{})}else if(cmd==='seek')mv.currentTime=extra.time;else if(cmd==='loop')mv.loop=!!extra.on}
  setTimeout(drawVbar,120)}
function vidState(){if(tvOn())return VST;const v=mirrorVideo();return v?{on:true,cur:v.currentTime,dur:isFinite(v.duration)?v.duration:0,paused:v.paused}:{on:false}}
function vidToggle(){const st=vidState();vidCmd(st.paused?'play':'pause')}
function onVstat(m){VST={...m,t:now()};
  const mv=mirrorVideo();if(mv&&m.on){if(Math.abs(mv.currentTime-m.cur)>0.8)mv.currentTime=m.cur;if(m.paused&&!mv.paused)mv.pause();if(!m.paused&&mv.paused)mv.play().catch(()=>{})}
  if(m.blocked&&!blockedTold){blockedTold=true;toast(T('soundBlocked'),8000)}if(!m.blocked)blockedTold=false;
  drawVbar()}
function drawVbar(){const bar=$('#vbar');if(!bar)return;const sl=liveVideo();bar.hidden=!sl;if(!sl)return;
  const st=vidState();const x=(P.extras||[]).find(y=>y.media===sl.media);
  $('#vPlay').textContent=st.paused?'▶':'⏸';$('#vPlay').title=st.paused?T('vPlay'):T('vPause');
  const seek=$('#vSeek');if(document.activeElement!==seek){seek.max=Math.max(1,st.dur||sl.dur||1);seek.value=st.cur||0}
  $('#vTime').textContent=fmtDur(st.cur)+' / '+fmtDur(st.dur||sl.dur);
  $('#vLoop').setAttribute('aria-pressed',!!(x&&x.loop));if(document.activeElement!==$('#vVol'))$('#vVol').value=Math.round((P.vol??1)*100)}
setInterval(()=>{if(liveVideo()&&!tvOn())drawVbar()},500);

function markLists(){
  const pv=PV&&PV.item,lv=LV&&LV.item;
  $$('#lineup li').forEach(li=>{const i=+li.dataset.i;li.classList.toggle('sel',!!(pv&&pv.setId&&pv.idx===i));li.classList.toggle('on',!!(lv&&lv.setId&&lv.idx===i&&lv.setId===curSetId()))});
  $$('#songl li').forEach(li=>{li.classList.toggle('sel',!!(pv&&pv.type==='song'&&pv.song===li.dataset.id));li.classList.toggle('on',!!(lv&&lv.type==='song'&&lv.song===li.dataset.id))});
}
function slideCard(s,i,o){
  const hk=o.hk&&o.hk[i]?`<span class="hk">${o.hk[i]}</span>`:'';
  let body='';
  if(THUMB_KINDS.includes(s.kind))body=simpleTV(s);
  else if(s.kind==='image')body=`<img data-src="${esc(s.media)}" alt="">`;
  else if(s.kind==='qr')body=`<img src="${esc(s.svg)}" alt="" style="max-height:80px;background:#fff;padding:4px;border-radius:6px"><div class="ft">${esc(s.url)}</div>`;
  else if(s.kind==='video')body=`${s.thumb?`<img data-src="${esc(s.thumb)}" alt="">`:''}<div class="ft">▶ ${esc(fmtDur(s.dur))}</div>`;
  else if(s.kind==='countdown')body='⏱ '+esc(s.label||'');
  else if(s.kind==='deck')body='<canvas class="dk"></canvas>';
  else body='<span class="soft">—</span>';
  return `<div class="sl${THUMB_KINDS.includes(s.kind)?' th':''}${s.chorus?' chorus':''}${s.size?' sized':''}${o.cur===i?' cur':''}${o.cur!=null&&o.cur+1===i?' nxt':''}" data-i="${i}">${s.kind!=='countdown'&&s.label?`<span class="lb">${esc(s.kind==='video'?'Video':s.label)}</span>`:''}${hk}${body}${s.foot?`<div class="ft">${esc(s.foot)}</div>`:''}</div>`;
}
function hotkeys(slides){const hk={};let n=0;slides.forEach((s,i)=>{if(s.kind==='lyrics'&&s.part===0&&n<9){hk[i]=++n}});return hk}
function fillImgs(root,slides){$$('img[data-src]',root).forEach(im=>A.mediaURL(im.dataset.src).then(u=>{if(u)im.src=u}));
  if(slides)$$('canvas.dk',root).forEach(cv=>{const sl=slides[+cv.closest('.sl').dataset.i];if(sl)A.drawDeck(cv,sl,480,270)})}
function cutsChanged(songId){saveP();
  if(PV&&PV.item.type==='song'&&PV.item.song===songId)PV.slides=slidesFor(PV.item);
  if(LV&&LV.item.type==='song'&&LV.item.song===songId){const old=LV.slides[LV.i]||{};LV.slides=slidesFor(LV.item);
    /* stay on the slide that now holds the first word that was on the TV */
    let j=LV.slides.findIndex(x=>x.sec===old.sec&&old.ws!=null&&old.ws>=x.ws&&old.ws<x.we);if(j<0)j=LV.slides.findIndex(x=>x.sec===old.sec);
    LV.i=Math.max(0,j<0?Math.min(LV.i,LV.slides.length-1):j);drawLive();sendState()}
  drawPreview()}
/* ---------------- Edit slides: one text box per song part ----------------
   Each line in the box is one line on the TV, an empty line starts a new slide. Typing over words fixes the song itself
   (editor and worship team links), with its chords kept; the line and slide layout stays on this laptop. */
const canFixWords=()=>!!(SRC&&!SRC.local&&(!SRC.role||SRC.role==='admin'||SRC.role==='team'));
function partText(pl){const {n,toks,L,S}=pl;let out='';
  L.forEach((l0,j)=>{const l1=j+1<L.length?L[j+1]:n;if(j>0)out+=S.includes(l0)?'\n\n':'\n';out+=toks.slice(l0,l1).map(t=>t.w).join(' ')});return out}
function readBox(v){/* -> {words, L, S} counted in words */
  const words=[],L=[],S=[];let gap=true;
  for(const raw of String(v).replace(/\r/g,'').split('\n')){const ws=raw.trim().split(/\s+/).filter(Boolean);
    if(!ws.length){gap=true;continue}
    L.push(words.length);if(gap||!S.length)S.push(words.length);gap=false;words.push(...ws)}
  return {words,L,S}}
/* one lyric line of the song text, with [chords]: change word k (del words) into ins, chords stay on their words */
function editRawLine(raw,k,del,ins){
  let vis='';const ch=[];const re=/\[([^\]]*)\]/g;let last=0,m;
  while((m=re.exec(raw))){vis+=raw.slice(last,m.index);ch.push({pos:vis.length,t:m[0]});last=re.lastIndex}vis+=raw.slice(last);
  const W=[...vis.matchAll(/\S+/g)].map(x=>({s:x.index,e:x.index+x[0].length}));
  if(k>W.length||k+del>W.length)return null;
  let text=ins.join(' '),a,b;
  if(del>0){a=W[k].s;b=W[k+del-1].e;
    if(!text){if(b<vis.length&&/\s/.test(vis[b]))while(b<vis.length&&/\s/.test(vis[b]))b++;else while(a>0&&/\s/.test(vis[a-1]))a--}}
  else if(k<W.length){a=b=W[k].s;text+=' '}
  else{const end=vis.replace(/\s+$/,'').length;a=b=end;text=(end?' ':'')+text}
  const d=text.length-(b-a);
  const ch2=ch.map(c=>({t:c.t,pos:c.pos<a?c.pos:c.pos>=b&&!(c.pos===a&&del>0)?c.pos+d:a+Math.min(c.pos-a,Math.max(0,text.length-1))}));
  const nv=vis.slice(0,a)+text+vis.slice(b);let out='',i=0;
  for(const c of ch2.sort((x,y)=>x.pos-y.pos)){out+=nv.slice(i,c.pos)+c.t;i=c.pos}return out+nv.slice(i)}
/* matching words of two lists (longest common run of words, in order): [[i,j],...] */
function wordPairs(a,b){const n=a.length,m=b.length;if(n*m>40000)return [];const d=Array.from({length:n+1},()=>new Uint16Array(m+1));
  for(let i=n-1;i>=0;i--)for(let j=m-1;j>=0;j--)d[i][j]=a[i]===b[j]?d[i+1][j+1]+1:Math.max(d[i+1][j],d[i][j+1]);
  const out=[];let i=0,j=0;while(i<n&&j<m){if(a[i]===b[j]){out.push([i,j]);i++;j++}else if(d[i+1][j]>=d[i][j+1])i++;else j++}return out}
/* the changes between two word lists, as [k, del, ins] counted in the old list */
function wordHunks(a,b){const pr=wordPairs(a,b).concat([[a.length,b.length]]);const h=[];let i=0,j=0;
  for(const [pi,pj] of pr){if(pi>i||pj>j)h.push([i,pi-i,b.slice(j,pj)]);i=pi+1;j=pj+1}return h}
/* put the part's new words back into the song text, line by line: each new word goes with the old words around it,
   chords stay on their words, and every line written the same way gets the same fix */
function fixWords(song,pl,nw){
  const old=pl.toks.map(t=>t.w),pr=wordPairs(old,nw);if(!pr.length&&old.length&&nw.length&&old.length*nw.length<=40000&&old.length>3)return false;
  const lineOf=new Array(nw.length);const mj=new Map(pr.map(([i,j])=>[j,i]));
  let cur=null;for(let j=0;j<nw.length;j++){if(mj.has(j)){cur=pl.src[mj.get(j)].x}lineOf[j]=cur}
  const first=pr.length?pl.src[pr[0][0]].x:(pl.src[0]&&pl.src[0].x);for(let j=0;j<nw.length&&!lineOf[j];j++)lineOf[j]=first;
  const xs=[...new Set(pl.src.map(z=>z.x))],ops=[];
  for(const x of xs){const ow=x.w.map(t=>t.w),nl=nw.filter((_,j)=>lineOf[j]===x);if(ow.join(' ')!==nl.join(' '))ops.push({t:x.t,ow,nl})}
  if(!ops.length)return true;
  let lines=String(song.body||'').replace(/\r\n?/g,'\n').split('\n');const plain=r=>r.replace(/\[[^\]]*\]/g,'').replace(/\s+/g,' ').trim();
  for(const op of ops){let hit=0;const hk=wordHunks(op.ow,op.nl).reverse();
    for(let i=0;i<lines.length;i++){if(/^\s*[{#]/.test(lines[i])||plain(lines[i])!==op.t)continue;
      if(!op.nl.length){lines[i]=null;hit++;continue}
      let r=lines[i];for(const [k,del,ins] of hk){r=editRawLine(r,k,del,ins);if(r==null)return false}lines[i]=r;hit++}
    if(!hit)return false;lines=lines.filter(l=>l!==null)}
  song.body=lines.join('\n');song.updated=now();PSONG[song.id]=song.updated;savePsong();persist();
  clearTimeout(syncT);fails=0;setTimeout(()=>pull().then(loop),400);return true}
function drawCuts(box){
  const it=PV.item,song=D.songs[it.song];if(!song){box.innerHTML='';return}
  const blocks=songBlocks(song,it.setKey||song.key),seen=new Set(),parts=[];
  blocks.forEach((b,bi)=>{const pl=partLayout(song,b,bi);if(!pl.n||seen.has(pl.pk))return;seen.add(pl.pk);pl.label=b.label||'—';parts.push(pl)});
  const sig=song.id+'|'+parts.map(p=>p.pk).join('|'),cut=()=>P.cuts[song.id]||{};
  const thumbs=pl=>{const sz=p=>(cut().s&&cut().s[pl.pk+'#'+p])||100;
    return pl.S.map((s0,p)=>{const so=PV.slides.find(z=>z.pk===pl.pk&&z.part===p);
      return `<div class="cutslide" data-p="${p}"><div class="cuth"><span>${esc(T('slideN',p+1))}</span><span class="cutsz"><button class="ib" data-sz="-10" data-p="${p}" title="A−">A−</button><b>${sz(p)}%</b><button class="ib" data-sz="10" data-p="${p}" title="A+">A+</button></span></div><div class="cutsm" data-pk="${esc(pl.pk)}" data-p="${p}">${so?simpleTV(so):''}</div></div>`}).join('')};
  /* same song and parts: keep the text boxes (and the caret), refresh the rest */
  if(box._cutSig===sig&&box.querySelector('.cuts')){
    for(const pl of parts){const el=box.querySelector(`.cutpart[data-pk="${CSS.escape(pl.pk)}"]`);if(!el)continue;
      const ta=el.querySelector('textarea'),txt=partText(pl);if(document.activeElement!==ta&&ta.value!==txt){ta.value=txt;fitTa(ta)}
      el.querySelector('.cutthumbs').innerHTML=thumbs(pl);const au=el.querySelector('[data-auto]');if(au)au.hidden=!pl.own}
    const rs=box.querySelector('#cutReset');if(rs)rs.hidden=!P.cuts[song.id];box.onclick=box._cutClick;exactEdited(box,song);return}
  box._cutSig=sig;const fix=canFixWords();
  const h=parts.map(pl=>`<div class="cutpart" data-pk="${esc(pl.pk)}"><div class="cutpt"><b>${esc(pl.label)}</b><button class="btn sm" data-auto="1"${pl.own?'':' hidden'}>↺ ${esc(T('autoCuts'))}</button></div>
    <div class="cutrow"><textarea class="cuttx" spellcheck="${fix?'true':'false'}" aria-label="${esc(pl.label)}">${esc(partText(pl))}</textarea><div class="cutthumbs">${thumbs(pl)}</div></div></div>`).join('');
  box.innerHTML=`<div class="cuts" style="grid-column:1/-1"><p class="hint">${esc(T('edHow'))}</p><p class="hint" style="margin-top:-4px">${fix?'✏️ '+esc(T('edFix')):'ⓘ '+esc(T('edFixNo'))}</p>${h}<div class="row" style="justify-content:flex-end;margin-top:10px"><button class="btn sm" id="cutReset"${P.cuts[song.id]?'':' hidden'}>↺ ${esc(T('resetCuts'))}</button><button class="btn sm gold" id="cutDone">${esc(T('cutsDone'))}</button></div></div>`;
  $$('textarea.cuttx',box).forEach(fitTa);
  const entry=pk=>{const c=P.cuts[song.id]||(P.cuts[song.id]={});c.p=c.p||{};c.s=c.s||{};if(c.b)delete c.b[pk];return c};
  const clearSizes=(c,pk)=>Object.keys(c.s||{}).filter(k=>k.startsWith(pk+'#')).forEach(k=>delete c.s[k]);
  const tidy=()=>{const c=P.cuts[song.id];if(!c)return;if(c.p)for(const k of Object.keys(c.p)){const e=c.p[k];if(!e.L&&!e.S)delete c.p[k]}
    if(c.b&&!Object.keys(c.b).length)delete c.b;if(c.s&&!Object.keys(c.s).length)delete c.s;if(c.p&&!Object.keys(c.p).length)delete c.p;if(!Object.keys(c).length)delete P.cuts[song.id]};
  const layoutOf=pk=>{const sg=D.songs[song.id];const bl=songBlocks(sg,it.setKey||sg.key);for(let bi=0;bi<bl.length;bi++){const pl=partLayout(sg,bl[bi],bi);if(pl.pk===pk)return pl}return null};
  const apply=ta=>{const pk=ta.closest('.cutpart').dataset.pk;let pl=layoutOf(pk);if(!pl)return;
    const nb=readBox(ta.value),ow=pl.toks.map(t=>t.w);
    if(nb.words.join(' ')!==ow.join(' ')){
      if(!canFixWords()){ta.classList.add('bad');toast(T('edFixNo'),6000);return}
      if(!nb.words.length||!fixWords(D.songs[song.id],pl,nb.words)){ta.classList.add('bad');toast(T('fixFail'),6000);return}
      pl=layoutOf(pk);if(!pl||pl.n!==nb.words.length){ta.classList.add('bad');return}
      toast(T('fixSaved'))}
    ta.classList.remove('bad');
    const auto=[0,...autoBreaks(nb.L.length).map(i=>nb.L[i])],same=(x,y)=>x.join()===y.join();
    const c=entry(pk),old=c.p[pk],oldS=old&&old.n===pl.n&&old.S?old.S:null;
    const L=same(nb.L,pl.orig)?null:nb.L.filter(i=>i>0),S=same(nb.S,auto)?null:nb.S.filter(i=>i>0);
    if(L||S)c.p[pk]={n:pl.n,L,S};else delete c.p[pk];
    if(!same(nb.S,pl.S))clearSizes(c,pk);
    /* the slide that changed gets the exact copy of the TV: the first line or slide break that moved */
    const fd=(x,y)=>{for(let i=0;i<Math.max(x.length,y.length);i++)if(x[i]!==y[i])return Math.min(x[i]??1e9,y[i]??1e9);return 1e9};
    let q=Math.min(fd(nb.L,pl.L),fd(nb.S,pl.S));if(q===1e9)q=wordAt(ta.value,ta.selectionStart);
    EDITED={song:song.id,pk,q:Math.min(q,pl.n-1)};
    tidy();cutsChanged(song.id)};
  let tmr=null;
  /* lines and slides: the TV follows within a moment; a changed word waits until typing stops (or you leave the box),
     so a half-typed word is never sent to the team */
  box.oninput=e=>{const ta=e.target.closest('textarea.cuttx');if(!ta)return;fitTa(ta);clearTimeout(tmr);
    const pl=layoutOf(ta.closest('.cutpart').dataset.pk),words=pl&&readBox(ta.value).words.join(' ')!==pl.toks.map(t=>t.w).join(' ');
    ta.classList.toggle('typing',!!words);tmr=setTimeout(()=>{tmr=null;ta.classList.remove('typing');apply(ta)},words?1600:350)};
  box._cutBlur=e=>{const ta=e.target.closest&&e.target.closest('textarea.cuttx');if(ta&&tmr){clearTimeout(tmr);tmr=null;ta.classList.remove('typing');apply(ta)}};
  if(!box._foOn){box._foOn=1;box.addEventListener('focusout',e=>{if(box._cutBlur)box._cutBlur(e)})}
  box.onclick=box._cutClick=e=>{const t=e.target.closest('button');if(!t)return;
    if(t.id==='cutDone'){const ta=box.querySelector('textarea:focus');if(ta){clearTimeout(tmr);apply(ta)}PV.edit=false;box._cutSig=null;drawPreview();return}
    if(t.id==='cutReset'){delete P.cuts[song.id];box._cutSig=null;cutsChanged(song.id);return}
    const pk=t.closest('.cutpart')?t.closest('.cutpart').dataset.pk:null;if(pk==null)return;
    if(t.dataset.auto){const c=P.cuts[song.id];if(c){if(c.p)delete c.p[pk];if(c.b)delete c.b[pk];clearSizes(c,pk);tidy()}const ta=t.closest('.cutpart').querySelector('textarea');ta.blur();cutsChanged(song.id);return}
    if(t.dataset.sz){const p=+t.dataset.p,d=+t.dataset.sz,c=P.cuts[song.id]||(P.cuts[song.id]={});c.s=c.s||{};const k=pk+'#'+p;const cur=c.s[k]||100;
      const v=Math.max(50,Math.min(300,cur+d));const sl=PV.slides.find(z=>z.pk===pk&&z.part===p);
      if(d>0&&sl&&!growsAt(sl,v)){toast(T('bigMax'));return}
      if(v===100)delete c.s[k];else c.s[k]=v;tidy();EDITED={song:song.id,pk,p};cutsChanged(song.id);return}
  };
  exactEdited(box,song);
}
function wordAt(v,pos){return readBox(String(v).slice(0,pos)).words.length}
function fitTa(ta){ta.style.height='auto';ta.style.height=(ta.scrollHeight+4)+'px'}
function exactEdited(box,song){const sl=PV.slides,w=EDITED;if(!w||w.song!==song.id)return;
  const ed=sl.find(z=>z.pk===w.pk&&(w.p!=null?z.part===w.p:w.q>=z.ws&&w.q<z.we));if(!ed)return;
  const c=$(`.cutsm[data-pk="${CSS.escape(ed.pk)}"][data-p="${ed.part}"]`,box);if(c)later(()=>{if(c.isConnected)exactTV(c,ed)})}
/* would this slide get bigger on the TV at size v? (A+ stops when the words cannot grow any more) */
function tvFont(sl,v){/* a fresh hidden screen each time: the TV drawing skips a screen it has already drawn */
  const el=document.createElement('div');const w=TVSIZE.w>200?TVSIZE.w:1920,h=TVSIZE.h>200?TVSIZE.h:1080;
  el.style.cssText=`position:fixed;left:-99999px;top:0;width:${w}px;height:${h}px;visibility:hidden;pointer-events:none`;document.body.appendChild(el);
  try{A.drawScreen(el,{mode:'show',slide:{...sl,stage:undefined,size:v===100?undefined:v},theme:{...P.theme,trans:'cut'},logo:P.logo,name:P.name},{mute:true});
    const all=el.querySelectorAll('.aw-txt'),tx=all[all.length-1];return tx?parseFloat(tx.style.fontSize)||0:0}finally{el.remove()}}
function growsAt(sl,v){const now_=tvFont(sl,sl.size||100),then=tvFont(sl,v);return then>now_+0.5}
/* a small copy of the TV for one slide (Preview, Live and the slide editor) */
const THUMB_W=640;
function thumbTheme(){const t={...P.theme,trans:'cut'};if(t.bg&&t.bg.type==='media'&&t.bg.video)t.bg={type:'preset',v:'night'};return t}
const THUMBS=new Map();/* drawings already made: the same slide in Preview and Live is drawn once */
function drawThumb(t,slide){const v=t.querySelector('.tvv');const ar=TVSIZE.w/TVSIZE.h>0.5&&TVSIZE.w/TVSIZE.h<4?TVSIZE.w/TVSIZE.h:16/9;
  t.style.aspectRatio=String(ar);v.style.width=THUMB_W+'px';v.style.height=Math.round(THUMB_W/ar)+'px';
  const sl={...slide,stage:undefined},th=thumbTheme();
  const key=JSON.stringify([sl.kind,sl.lines,sl.verses,sl.title,sl.ref,sl.size,sl.label,sl.foot,th,ar,P.name]);
  const hit=THUMBS.get(key);if(hit!=null){v.innerHTML=hit;return}
  A.drawScreen(v,{mode:'show',slide:sl,theme:th,logo:P.logo,name:P.name});
  THUMBS.set(key,v.innerHTML);if(THUMBS.size>400)THUMBS.delete(THUMBS.keys().next().value)}
/* all small TVs in a pane are the same width: measure one, size them all with one CSS value */
function tvAr(){const r=TVSIZE.w/TVSIZE.h;return r>0.5&&r<4?r:16/9}
let AR0=0;function setAr(){const ar=tvAr();if(ar===AR0)return;AR0=ar;for(const q of ['#pv','#lv']){const pane=document.querySelector(q);if(pane)pane.style.setProperty('--ar',String(ar))}}
function scaleThumbs(){setAr();const ar=TVSIZE.w/TVSIZE.h>0.5&&TVSIZE.w/TVSIZE.h<4?TVSIZE.w/TVSIZE.h:16/9;
  for(const q of ['#pv','#lv']){const pane=document.querySelector(q);if(!pane)continue;pane.style.setProperty('--ar',String(ar));const t=pane.querySelector('.tvt,.tvs');if(t&&t.clientWidth)pane.style.setProperty('--ts',String(t.clientWidth/THUMB_W))}}
const THUMB_KINDS=['lyrics','bible','text'];
/* the quick box: TV-shaped, the slide's own lines, no fitting — drawn instantly */
function simpleTV(s){let h='';
  if(s.kind==='lyrics')h=(s.lines||[]).map(esc).join('<br>');
  else if(s.kind==='bible')h=`<span class="vs">${(s.verses||[]).map(v=>esc(v.t)).join(' ')}</span><small>${esc(s.ref||'')}</small>`;
  else h=(s.title?`<b>${esc(s.title)}</b>`:'')+(s.lines||[]).map(x=>'<br>'+esc(x)).join('');
  const n=s.kind==='lyrics'?Math.max(1,(s.lines||[]).length):s.kind==='bible'?4:Math.max(1,(s.lines||[]).length+(s.title?1:0));
  const c=s.kind==='bible'?30:Math.max(8,...(s.kind==='lyrics'?s.lines||[]:[s.title||'',...(s.lines||[])]).map(x=>String(x).length));
  return `<div class="tvs${s.kind==='bible'?' bib':''}" style="--n:${n};--c:${c};--f:${(s.size||100)/100}"><div class="tx">${h}</div>${s.foot?`<div class="fo">${esc(s.foot)}</div>`:''}</div>`}
/* the exact copy: the same drawing as the real TV */
function exactTV(holder,s){if(!holder||!s||holder.querySelector('.tvt'))return;holder.querySelector('.tvs')?.remove();
  const t=document.createElement('div');t.className='tvt';t.innerHTML='<div class="tvv"></div>';holder.appendChild(t);
  if(!holder.closest('.cuts'))scaleThumbs();else{const w=t.clientWidth;if(w)t.querySelector('.tvv').style.transform=`scale(${w/THUMB_W})`}
  drawThumb(t,s)}
function simpleAgain(holder,s){const t=holder&&holder.querySelector('.tvt');if(!t||!s)return;t.insertAdjacentHTML('afterend',simpleTV(s));t.remove()}
const later=f=>window.requestIdleCallback?requestIdleCallback(f,{timeout:200}):setTimeout(f,30);
/* the live slide in the Live list is the exact copy; the one before goes back to a quick box */
function liveExact(box){const cur=LV&&LV.slides[LV.i];
  $$('.sl.th',box).forEach(el=>{const i=+el.dataset.i;if(i!==LV.i&&el.querySelector('.tvt'))simpleAgain(el,LV.slides[i])});
  const el=$('.sl.cur.th',box);if(el&&cur)later(()=>{if(el.isConnected&&el.classList.contains('cur'))exactTV(el,cur)})}
let EDITED=null;
if(window.ResizeObserver){let w0='';const ro=new ResizeObserver(()=>{const w=['#pv','#lv'].map(q=>(document.querySelector(q)||{}).clientWidth).join();if(w!==w0){w0=w;scaleThumbs()}});['#pv','#lv'].forEach(q=>{const el=document.querySelector(q);if(el)ro.observe(el)})}
function drawPreview(){
  const box=$('#pv');box.onclick=null;if(!(PV&&PV.edit)){box.oninput=null;box._cutBlur=null;box._cutSig=null}
  const ec=$('#editCuts');if(ec){const isSong=!!(PV&&PV.item&&PV.item.type==='song'&&D.songs[PV.item.song]);ec.hidden=!isSong;ec.setAttribute('aria-pressed',!!(PV&&PV.edit));ec.classList.toggle('on',!!(isSong&&P.cuts[PV.item.song]))}
  $('#app').classList.toggle('editing',!!(PV&&PV.edit&&PV.item&&PV.item.type==='song'&&D.songs[PV.item.song]));
  if(PV&&PV.edit&&PV.item&&PV.item.type==='song'){const it=PV.item,s=D.songs[it.song]||{};$('#pvTitle').innerHTML=esc(itemTitle(it))+`<small>✂ ${esc(T('editCuts'))}</small>`;$('#goLive').disabled=!PV.slides.length;drawCuts(box);return}
  if(!PV||!PV.item){box.innerHTML=`<div class="empty" style="grid-column:1/-1">${T('emptyPv')}</div>`;$('#pvTitle').textContent='';$('#goLive').disabled=true;return}
  const it=PV.item;let sub='';if(it.type==='deck'){const d=getDeck(it.deck);sub=!d?'':d.type==='ann'?T('annSub',(d.slides||[]).length):d.type==='cd'?T('cdItem'):d.type==='pic'?T('picItem'):[d.spk,T('deckSub',(d.slides||[]).length)].filter(Boolean).join(' · ')}if(it.type==='song'){const s=D.songs[it.song]||{};const k=it.setKey||s.key;sub=[s.artist,k?T('key')+' '+k:'',it.setId?'':T('notOnSet')].filter(Boolean).join(' · ')}
  $('#pvTitle').innerHTML=esc(itemTitle(it))+(sub?`<small>${esc(sub)}</small>`:'');$('#goLive').disabled=!PV.slides.length;
  box.innerHTML=PV.slides.map((s,i)=>slideCard(s,i,{})).join('')||`<div class="empty" style="grid-column:1/-1">${it.type==='deck'?esc(T('deckGone')):'—'}</div>`;fillImgs(box,PV.slides);setAr();
}
/* the shared install invite (/assets/install-card.js): in the empty Live pane on the laptop only, after a slide has been shown once, and never while something is live */
let ICARD=null;
const LAPTOP=!/Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent)&&!(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
function installCard(){if(!window.DunongInstall||!LAPTOP)return;
  if(LV&&!P.wentLive){P.wentLive=true;saveP()}
  if(!ICARD){ICARD=DunongInstall({box:$('#icard'),app:'Awitan Presenter',icon:'/presenter/awitan-presenter-icon-192.png',key:'presenter',inApp:false,lang:()=>LANG,when:()=>!!P.wentLive&&!LV,
    why:{tl:'May sarili itong window at icon, at bubukas kahit walang internet sa church.',en:'It gets its own window and icon, and opens even with no internet at church.'}})}
  else ICARD.draw()}
function drawLive(){ installCard();
  const box=$('#lv');
  if(!LV){drawLiveSize();box._slides=null;box.innerHTML=`<div class="empty" style="grid-column:1/-1">${T('emptyLv')}</div>`;$('#lvTitle').textContent='';$('#nextItem').hidden=true;return}
  const it=LV.item;let sub='';if(it.type==='song'){const s=D.songs[it.song]||{};const k=it.setKey||s.key;sub=[k?T('key')+' '+k:'',it.setId&&it.idx>=0?(it.idx+1)+'/'+lineupItems(D.sets[it.setId]).length:''].filter(Boolean).join(' · ')}
  $('#lvTitle').innerHTML=esc(itemTitle(it))+(sub?`<small>${esc(sub)}</small>`:'');
  if(box._slides===LV.slides&&box._ar===TVSIZE.w/TVSIZE.h){$$('.sl',box).forEach(el=>{const i=+el.dataset.i;el.classList.toggle('cur',i===LV.i);el.classList.toggle('nxt',i===LV.i+1)})}
  else{box.innerHTML=LV.slides.map((s,i)=>slideCard(s,i,{cur:LV.i,hk:hotkeys(LV.slides)})).join('');fillImgs(box,LV.slides);setAr();box._slides=LV.slides;box._ar=TVSIZE.w/TVSIZE.h}
  liveExact(box);
  const c=$('.sl.cur',box);if(c)c.scrollIntoView({block:'nearest',behavior:'smooth'});
  $('#nextItem').hidden=!nextLineupItem();drawLiveSize();
  drawVbar();
}
/* the small copy of the TV */
function sizeMirror(){const mb=$('#mbox');const ar=TVSIZE.w/TVSIZE.h;mb.style.aspectRatio=ar>0.5&&ar<4?String(ar):'16/9';
  const W=mb.clientWidth;const vw=Math.max(800,Math.min(2560,TVSIZE.w)),vh=vw/(ar>0.5&&ar<4?ar:16/9);
  const m=$('#mirror');m.style.width=vw+'px';m.style.height=vh+'px';m.style.transform=`scale(${W/vw})`;}
function drawMirror(S){sizeMirror();A.drawScreen($('#mirror'),S,{mute:true});const st=$('#mstat');
  const on=TVW&&!TVW.closed;st.textContent=on?(LANG==='tl'?'NASA TV':'ON TV'):(LANG==='tl'?'TV: SARADO':'TV: CLOSED');st.classList.toggle('on',!!on);$('#mbox').classList.toggle('onair',!!on)}
addEventListener('resize',debounce(()=>{sizeMirror();drawMirror(state())},150));
setInterval(()=>{const st=$('#mstat');const on=TVW&&!TVW.closed;if(st.classList.contains('on')!==!!on)drawMirror(state())},2000);

/* the top bar: long labels turn into icons (with a tooltip) only when they do not fit, in English or Tagalog;
   on a very narrow window it wraps, and the panes below take the space that is left */
function fitTop(){const top=$('.top');if(!top)return;const items=[...top.children].filter(e=>e.offsetParent!==null&&!e.classList.contains('sp'));
  const one=()=>{const c=items.map(e=>e.offsetTop+e.offsetHeight/2);return Math.max(...c)-Math.min(...c)<6&&top.scrollWidth<=top.clientWidth+1};
  for(let l=0;l<=3;l++){top.dataset.fit=l;if(one())break}
  const nb=$('#netbar');document.documentElement.style.setProperty('--toph',top.offsetHeight+(nb&&!nb.hidden?nb.offsetHeight:0)+'px')}
addEventListener('resize',debounce(fitTop,60));fitTop();
/* fonts arriving, the sync note changing, a longer library name: measure again (only when the bar's size really changes) */
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fitTop);addEventListener('load',fitTop);
if(window.ResizeObserver){let busy=false,lastW=0,lastH=0;new ResizeObserver(()=>{const t=$('.top');const w=t.scrollWidth,h=t.offsetHeight;if(busy||(w===lastW&&h===lastH))return;busy=true;requestAnimationFrame(()=>{fitTop();lastW=t.scrollWidth;lastH=t.offsetHeight;busy=false})}).observe($('.top'))}

/* ---------------- keys and clicker ---------------- */
function onKey(e){
  if(e.target&&e.target.closest&&e.target.closest('input,textarea,select'))return;if(!$('#dlg').hidden){if(e.key==='Escape')closeDlg();return}
  if(e.ctrlKey||e.metaKey||e.altKey)return;
  const k=e.key;
  if(k===' '&&liveVideo()){e.preventDefault();vidToggle()}
  else if(['ArrowRight','ArrowDown','PageDown',' '].includes(k)){e.preventDefault();step(1)}
  else if(['ArrowLeft','ArrowUp','PageUp'].includes(k)){e.preventDefault();step(-1)}
  else if(k==='Home'){e.preventDefault();if(LV)liveTo(0)}
  else if(k==='End'){e.preventDefault();if(LV)liveTo(LV.slides.length-1)}
  else if(k==='b'||k==='B'||k==='.'){setMode('black')}
  else if(k==='h'||k==='H'){setMode('clear')}
  else if(k==='l'||k==='L'){setMode('logo')}
  else if(k==='x'||k==='X'){stopLive()}
  else if(k==='-'||k==='_'){liveSize(-10)}
  else if(k==='='||k==='+'){liveSize(10)}
  else if(k==='0'){liveSize(0)}
  else if(k==='Escape'){if(MODE!=='show')setMode('show',true),sendState()}
  else if(k==='c'||k==='C'){if(!LV)return;const n=LV.slides.length;for(let d=1;d<=n;d++){const j=(LV.i+d)%n;const s=LV.slides[j];if(s.chorus&&s.part===0){liveTo(j);return}}}
  else if(/^[1-9]$/.test(k)){if(!LV)return;const hk=hotkeys(LV.slides);const j=Object.keys(hk).find(i=>hk[i]===+k);if(j!=null)liveTo(+j)}
  else return;
}
document.addEventListener('keydown',onKey);

/* ---------------- phones: the lineup link, QR code and follow ---------------- */
let qrp=null;
function qrLib(){return qrp||(qrp=new Promise((ok,no)=>{if(window.qrcode)return ok(window.qrcode);const sc=document.createElement('script');sc.src='/register/qrcode.js';sc.onload=()=>ok(window.qrcode);sc.onerror=()=>{qrp=null;no(new Error('qr'))};document.head.appendChild(sc)}))}
async function qrSvg(url){const qr=await qrLib();const q=qr(0,'M');q.addData(url);q.make();return q.createSvgTag({cellSize:8,margin:2,scalable:true})}
async function phonesLink(setId){if(!SIDS[setId])SIDS[setId]=(await api('/api/t/'+SRC.id+'/shares',{method:'POST',body:{kind:'set',ref:setId}})).sid;return location.origin+'/songs/live/#'+SIDS[setId]}
function setFollow(on){P.follow=!!on;saveP();$('#follow').checked=P.follow;$('#phonesBtn').setAttribute('aria-pressed',P.follow);if(P.follow){lastLead='';lead()}else leadStop()}
async function phonesDlg(){
  if(!SRC||SRC.local){openDlg(`<h2>📱 ${T('phT')}</h2><p>${T('phNoTeam')}</p><div class="row" style="justify-content:flex-end"><button class="btn gold" id="phOk">${T('done')}</button></div>`);$('#phOk').onclick=closeDlg;return}
  const id=curSetId(),st=D.sets[id];if(!st){toast(T('noLineup'),5000);return}
  openDlg(`<h2>📱 ${T('phT')}</h2><p class="soft" style="margin-top:-4px">${esc((st.name||T('lineup'))+(st.date?' · '+fmtDate(st.date):''))}</p><p id="phMsg">…</p>`);
  let url;try{url=await phonesLink(id)}catch(e){$('#phMsg').textContent=T('phErr');return}
  if($('#dlg').hidden)return;
  setFollow(true);
  const svg=await qrSvg(url).catch(()=>'');
  $('#dlgIn').innerHTML=`<h2>📱 ${T('phT')}</h2><p class="soft" style="margin-top:-4px">${esc((st.name||T('lineup'))+(st.date?' · '+fmtDate(st.date):''))}</p>
    <div class="phq"><div class="qrw">${svg}</div><div><p style="margin-top:0">${T('phP')}</p>
    <div class="row"><input id="phUrl" readonly value="${esc(url)}" style="flex:1"><button class="btn" id="phCopy">${T('phCopy')}</button>${navigator.share?`<button class="btn" id="phShare">${T('phShare')}</button>`:''}</div>
    <p style="margin:12px 0"><button class="btn gold" id="phTV">📺 ${T('phTV')}</button></p>
    <label class="chk"><input type="checkbox" id="phFol" checked> ${T('phFollow')}</label><p class="hint">${T('phWhat')}</p></div></div>
    <div class="row" style="justify-content:flex-end"><button class="btn" id="phOk">${T('done')}</button></div>`;
  $('#phOk').onclick=closeDlg;
  $('#phUrl').onclick=e=>e.target.select();
  $('#phCopy').onclick=async()=>{try{await navigator.clipboard.writeText(url)}catch(e){$('#phUrl').select();document.execCommand('copy')}toast(T('copied'))};
  if($('#phShare'))$('#phShare').onclick=()=>navigator.share({title:st.name||'Awitan',url}).catch(()=>{});
  $('#phFol').onchange=e=>setFollow(e.target.checked);
  $('#phTV').onclick=()=>{const it={type:'qr',title:T('phTVt'),slides:[{kind:'qr',svg:'data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg),title:T('phTVt'),sub:T('phTVs'),url:url.replace(/^https?:\/\//,''),label:'QR'}]};
    closeDlg();setPreview(it);goLive(it,0)};
}

/* ---------------- dialogs ---------------- */
function openDlg(html,wide){$('#dlgIn').className='dlg-in'+(wide?' wide':'');$('#dlgIn').innerHTML=html;$('#dlg').hidden=false;const f=$('#dlgIn input,#dlgIn button');if(f)f.focus()}
function closeDlg(){$('#dlg').hidden=true;$('#dlgIn').innerHTML='';$('#dlgIn').onclick=null;$('#dlgIn').oninput=null;$('#dlgIn').onchange=null}
$('#dlg').addEventListener('click',e=>{if(e.target.id==='dlg')closeDlg()});
let toastT=0;function toast(m,ms=3200){const t=$('#toast');t.textContent=m;t.hidden=false;clearTimeout(toastT);toastT=setTimeout(()=>t.hidden=true,ms)}
function toastAct(m,label,f){const t=$('#toast');t.innerHTML=esc(m)+' <button class="btn sm" id="tAct" style="margin-left:8px">'+esc(label)+'</button>';t.hidden=false;$('#tAct').onclick=()=>{t.hidden=true;f()};clearTimeout(toastT);toastT=setTimeout(()=>t.hidden=true,7000)}

function joinDlg(){
  openDlg(`<h2>${T('joinT')}</h2><p class="hint">${T('joinP')}</p><form id="jf" class="row"><input id="jl" placeholder="https://agapay.dunong.org/songs/#join=…" style="flex:1"><button class="btn gold">${T('joinBtn')}</button></form><p class="soft" id="jm"></p>`);
  $('#jf').onsubmit=e=>{e.preventDefault();const m=/join=([A-Za-z0-9]+)\.([A-Za-z0-9]+)/.exec($('#jl').value);if(!m){$('#jm').textContent=T('badLink');return}addTeam(m[1],m[2]);closeDlg()};
}
async function addTeam(id,key){const ex=TEAMS.find(t=>t.id===id);if(ex)ex.key=key;else TEAMS.push({id,key,name:''});saveTeams();P.src=id;saveP();await switchSource()}
async function switchSource(){clearTimeout(syncT);await loadData();PV=null;drawSources();drawLeft();drawPreview();setSync('busy');await pull();setSync(syncState||'ok');drawLeft();loop()}

function lookDlg(){
  const t=P.theme;const media=P.media||[];
  const bgBtn=(type,v,label,style)=>{const on=t.bg.type===type&&(type==='media'?t.bg.id===v:t.bg.v===v);return `<button type="button" data-bg="${type}" data-v="${esc(v)}" aria-pressed="${on}" style="${style}">${label||''}${type==='media'?`<span class="x" data-delbg="${esc(v)}">✕</span>`:''}</button>`};
  openDlg(`<h2>${T('lookT')}</h2><div class="look"><div>
    <div class="g2"><label>${T('font')}<select data-k="font">${Object.keys(A.FONTS).map(f=>`<option value="${f}"${t.font===f?' selected':''} style="font-family:${A.FONTS[f]}">${({outfit:'Outfit',montserrat:'Montserrat',source:'Source Sans',nunito:'Nunito',oswald:'Oswald (narrow)',lora:'Lora (serif)',merri:'Merriweather (serif)',playfair:'Playfair (serif)'})[f]}</option>`).join('')}</select></label>
    <label>${T('size')} <span id="szv">${t.size}%</span><input type="range" data-k="size" min="50" max="150" step="5" value="${t.size}"></label></div>
    <div class="row" style="margin-top:8px"><label style="display:flex;align-items:center;gap:8px">${T('color')}<input type="color" data-k="color" value="${esc(t.color)}"></label>
      <label class="chk"><input type="checkbox" data-k="bold"${t.bold?' checked':''}>${T('boldT')}</label><label class="chk"><input type="checkbox" data-k="shadow"${t.shadow?' checked':''}>${T('shadow')}</label><label class="chk"><input type="checkbox" data-k="outline"${t.outline?' checked':''}>${T('outline')}</label><label class="chk"><input type="checkbox" data-k="upper"${t.upper?' checked':''}>${T('upper')}</label></div>
    <div class="g2"><label>${T('align')}<select data-k="align"><option value="center"${t.align==='center'?' selected':''}>${T('center')}</option><option value="left"${t.align==='left'?' selected':''}>${T('left')}</option></select></label>
      <label>${T('pos')}<select data-k="pos">${['middle','top','bottom'].map(p=>`<option value="${p}"${t.pos===p?' selected':''}>${T(p)}</option>`).join('')}</select></label></div>
    <div class="sec-h">${T('bgT')}</div>
    <div class="bgs">${Object.entries(A.BGS).map(([k,v])=>bgBtn('preset',k,k==='green'?'Green':'',`background:${v}`)).join('')}${media.map(m=>bgBtn('media',m.id,m.video?'▶ video':'','')).join('')}</div>
    <div class="row"><label class="btn sm">${T('bgAdd')}<input type="file" id="bgIn" accept="image/*,video/mp4,video/webm" hidden></label><label style="display:flex;align-items:center;gap:8px">${T('bgColor')}<input type="color" id="bgC" value="${t.bg.type==='color'?esc(t.bg.v):'#000000'}"></label></div>
    <label style="margin-top:8px">${T('dim')} <span id="dmv">${t.dim}%</span><input type="range" data-k="dim" min="0" max="80" step="5" value="${t.dim}"></label>
    <div class="sec-h">Slides</div>
    <label>${T('linesPer')}<select id="lpp">${[2,3,4,5,6,8,0].map(n=>`<option value="${n}"${+P.lines===n?' selected':''}>${n||T('whole')}</option>`).join('')}</select></label>
    <label class="chk"><input type="checkbox" id="sinfo"${P.songInfo?' checked':''}>${T('songInfo')}</label>
    <label class="chk"><input type="checkbox" data-k="label"${t.label?' checked':''}>${T('labelT')}</label>
    <div class="g2"><label>${T('trans')}<select data-k="trans">${[['fade','tFade'],['cut','tCut'],['slide','tSlide']].map(([v,k])=>`<option value="${v}"${t.trans===v?' selected':''}>${T(k)}</option>`).join('')}</select></label>
    <label>${T('speed')}<select data-k="speed">${[['quick','sQuick'],['normal','sNormal'],['slow','sSlow']].map(([v,k])=>`<option value="${v}"${t.speed===v?' selected':''}>${T(k)}</option>`).join('')}</select></label></div>
    <label>📖 ${T('deckLook')}<select id="dlook"><option value="own"${P.deckLook!=='match'?' selected':''}>${T('deckOwn')}</option><option value="match"${P.deckLook==='match'?' selected':''}>${T('deckMatch')}</option></select></label>
    <p class="hint" style="margin-top:2px">${T('deckLookT')}</p>
    <div class="sec-h">${T('logoT')}</div>
    <div class="row"><label class="btn sm">${T('logoUp')}<input type="file" id="logoIn" accept="image/*" hidden></label>${P.logo?`<button class="btn sm" type="button" id="logoRm">${T('logoRm')}</button>`:''}</div>
    <label style="margin-top:6px">${T('church')}<input id="cname" value="${esc(P.name||'')}" maxlength="80"></label>
  </div><div><div class="mbox" style="position:sticky;top:0"><div id="lookPv" style="position:absolute;left:0;top:0;width:1600px;height:900px;transform-origin:0 0"></div></div><p class="hint">${LANG==='tl'?'Nagbabago agad ang TV habang inaayos mo ito.':'The TV changes right away while you adjust this.'}</p></div></div>
    <div class="row" style="justify-content:flex-end;margin-top:12px"><button class="btn gold" id="lookOk">${T('done')}</button></div>`,true);
  const pv=$('#lookPv');const fitPv=()=>{pv.style.transform=`scale(${pv.parentElement.clientWidth/1600})`};
  const sample=()=>{const S=state();if(!LV||S.slide.kind==='blank')S.slide={kind:'lyrics',lines:['Amazing grace, how sweet the sound','That saved a wretch like me'],label:'Verse 1',foot:P.songInfo?'Amazing Grace · John Newton':''};if(S.mode==='black')S.mode='show';A.drawScreen(pv,S)};
  fitPv();sample();
  const apply=()=>{saveP();if(LV)LV.slides=slidesFor(LV.item);if(PV)PV.slides=slidesFor(PV.item);drawLive();drawPreview();sendState();sample()};
  const box=$('#dlgIn');
  box.oninput=e=>{const k=e.target.dataset.k;if(!k)return;P.theme[k]=e.target.type==='checkbox'?e.target.checked:e.target.type==='range'?+e.target.value:e.target.value;
    if(k==='size')$('#szv').textContent=e.target.value+'%';if(k==='dim')$('#dmv').textContent=e.target.value+'%';apply()};
  box.onchange=async e=>{const id=e.target.id;
    if(id==='lpp'){P.lines=+e.target.value;apply()}
    if(id==='dlook'){P.deckLook=e.target.value;apply()}
    if(id==='sinfo'){P.songInfo=e.target.checked;apply()}
    if(id==='cname'){P.name=e.target.value.trim();apply()}
    if(id==='bgC'){P.theme.bg={type:'color',v:e.target.value};apply();lookDlg()}
    if(id==='bgIn'){const f=e.target.files[0];if(!f)return;const mid='m'+uid();await A.idbPut('media',mid,f);const video=/^video/.test(f.type);P.media=[...(P.media||[]),{id:mid,video}];P.theme.bg={type:'media',id:mid,video};apply();lookDlg()}
    if(id==='logoIn'){const f=e.target.files[0];if(!f)return;const mid='m'+uid();await A.idbPut('media',mid,f);if(P.logo)A.idbDel('media',P.logo).catch(()=>{});P.logo=mid;apply();lookDlg()}
  };
  box.onclick=async e=>{
    const d=e.target.closest('[data-delbg]');if(d){e.stopPropagation();const id=d.dataset.delbg;P.media=(P.media||[]).filter(m=>m.id!==id);A.idbDel('media',id).catch(()=>{});if(P.theme.bg.id===id)P.theme.bg={type:'preset',v:'night'};apply();lookDlg();return}
    const b=e.target.closest('[data-bg]');if(b){const type=b.dataset.bg,v=b.dataset.v;P.theme.bg=type==='media'?{type,id:v,video:!!(P.media.find(m=>m.id===v)||{}).video}:{type,v};
      if(v==='white'&&P.theme.color==='#ffffff'){P.theme.color='#111111';P.theme.shadow=false}else if(type!=='media'&&v!=='white'&&P.theme.color==='#111111'){P.theme.color='#ffffff';P.theme.shadow=true}
      apply();lookDlg();return}
    if(e.target.id==='logoRm'){A.idbDel('media',P.logo).catch(()=>{});P.logo='';apply();lookDlg();return}
    if(e.target.id==='lookOk')closeDlg();
  };
  /* show the bg thumbnails of uploaded pictures */
  $$('#dlgIn [data-bg=media]').forEach(b=>{const m=(P.media||[]).find(x=>x.id===b.dataset.v);if(m&&!m.video)A.mediaURL(m.id).then(u=>{if(u)b.style.backgroundImage=`url(${u})`});else b.style.background='#333'});
}
/* ---------------- install on home screen ----------------
   Like Tinda: the browser's own Install prompt when it offers one, else the steps for this computer or phone. */
let INSTEV=null;
addEventListener('beforeinstallprompt',e=>{e.preventDefault();INSTEV=e});
addEventListener('appinstalled',()=>{INSTEV=null;toast(T('instDone'),5000)});
const isInstalled=()=>matchMedia('(display-mode: standalone)').matches||navigator.standalone===true;
async function installApp(){
  if(INSTEV&&!isInstalled()){const ev=INSTEV;INSTEV=null;ev.prompt();try{const c=await ev.userChoice;if(c&&c.outcome==='accepted')toast(T('instDone'),5000)}catch(e){}return}
  installDlg()}
function installDlg(){
  const ua=navigator.userAgent||'',ios=/iPad|iPhone|iPod/.test(ua)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1),mob=ios||/Android|Mobile/i.test(ua);
  const inApp=/FBAN|FBAV|FB_IAB|FBIOS|Messenger|Instagram|Line\/|MicroMessenger|TikTok|musical_ly|Bytedance/i.test(ua);
  const and=`<p><b>Android:</b> ${T('instAnd')}</p>`,io=`<p><b>iPhone / iPad:</b> ${T('instIos')}</p>`,pc=`<p><b>${T('instPcL')}:</b> ${T('instPc')}</p>`;
  const body=isInstalled()?`<p>${T('instHave')}</p>`:inApp?`<p>${T('instInApp')}</p>`
    :(ios?io+and+pc:mob?and+io+pc:pc+and+io)+`<p class="hint">${T('instAfter')}</p><p class="hint">${T('instIosNote')}</p><p class="hint">${T('instNone')}</p>`;
  openDlg(`<h2>📲 ${T('instT')}</h2>${body}<p><a href="${LANG==='tl'?'/guides/install-apps/':'/guides/en/install-apps/'}" target="_blank" rel="noopener">${T('instHelp')}</a></p><div class="row" style="justify-content:flex-end"><button class="btn gold" id="iOk">${T('done')}</button></div>`);
  $('#iOk').onclick=closeDlg}
function helpDlg(first){
  const en=LANG!=='tl';
  openDlg(`<h2>${T('helpT')}</h2>
  <p class="wtbox"><a href="/guides/${LANG==='tl'?'':'en/'}awitan-presenter-walkthroughs/" target="_blank" rel="noopener">🧭 ${T('wtL')} ›</a></p>
  <ol class="steps">
  ${en?`<li><b>Connect the TV.</b> Plug in the HDMI cable. On Windows press <kbd>⊞ Win</kbd> + <kbd>P</kbd> and choose <b>Extend</b>. On a Mac: System Settings › Displays, and do not mirror.</li>
  <li><b>Choose the song library</b> at the top left. A team library made in Awitan on this laptop shows up by itself. On another laptop, choose "Add a team library" and paste the team link from Awitan.</li>
  <li><b>Click "Open TV screen".</b> Chrome and Edge can put it on the TV for you (allow "window management" when asked). Otherwise drag the window to the TV. Click it once to fill the screen.</li>
  <li><b>Click a song</b> in the lineup to see its slides in the middle. <b>Click a slide</b> to show it on the TV. Then use the arrow keys or a clicker. At the last slide, Next goes to the next song.</li>
  <li><b>While the service goes on</b>, the worship team can fix lyrics or change the lineup in Awitan. The changes come in here within a few seconds, even on the slide that is on the TV.</li>`
  :`<li><b>Ikabit ang TV.</b> Isaksak ang HDMI cable. Sa Windows, pindutin ang <kbd>⊞ Win</kbd> + <kbd>P</kbd> at piliin ang <b>Extend</b>. Sa Mac: System Settings › Displays, at huwag i-mirror.</li>
  <li><b>Piliin ang song library</b> sa kaliwang itaas. Kusang lalabas ang team library na ginawa sa Awitan sa laptop na ito. Sa ibang laptop, piliin ang "Magdagdag ng team library" at i-paste ang team link mula sa Awitan.</li>
  <li><b>I-click ang "Buksan ang TV screen".</b> Kaya itong ilagay ng Chrome at Edge diretso sa TV (i-allow ang "window management" kapag tinanong). Kung hindi, i-drag ang window sa TV. I-click ito nang isang beses para mapuno ang screen.</li>
  <li><b>I-click ang kanta</b> sa lineup para makita ang slides sa gitna. <b>I-click ang slide</b> para ilabas sa TV. Pagkatapos, gamitin ang arrow keys o clicker. Sa huling slide, ang Susunod ay pupunta sa susunod na kanta.</li>
  <li><b>Habang nagse-service</b>, puwedeng ayusin ng worship team ang lyrics o palitan ang lineup sa Awitan. Papasok dito ang changes sa loob ng ilang segundo, kahit sa slide na nasa TV.</li>`}
  </ol>
  <h3>${T('keysT')}</h3>
  <table class="keys"><tr><td><kbd>→</kbd> <kbd>Space</kbd> <kbd>PgDn</kbd></td><td>${en?'Next slide (then the next song)':'Susunod na slide (tapos susunod na kanta)'}</td></tr>
  <tr><td><kbd>←</kbd> <kbd>PgUp</kbd></td><td>${en?'Back':'Bumalik'}</td></tr>
  <tr><td><kbd>C</kbd></td><td>${en?'Go to the chorus':'Pumunta sa chorus'}</td></tr>
  <tr><td><kbd>Space</kbd></td><td>${en?'On a video: play or pause':'Sa video: i-play o i-pause'}</td></tr>
  <tr><td><kbd>1</kbd>…<kbd>9</kbd></td><td>${en?'Go to a part of the song (the small number on each slide)':'Pumunta sa bahagi ng kanta (ang maliit na number sa slide)'}</td></tr>
  <tr><td><kbd>−</kbd> <kbd>+</kbd> <kbd>0</kbd></td><td>${en?'Make the slide on the TV smaller, bigger, or normal size (songs). Saved for that slide.':'Paliitin, palakihin, o ibalik sa normal ang slide sa TV (kanta). Naka-save para sa slide na iyon.'}</td></tr>
  <tr><td>⟳</td><td>${en?'Loop: above the Live slides. The slides change by themselves and start over; lineup rows marked ⟳ loop together.':'Loop: nasa itaas ng Live slides. Kusang nagpapalit ang slides at umuulit; magkakasamang umiikot ang lineup rows na may ⟳.'}</td></tr>
  <tr><td><kbd>B</kbd> <kbd>.</kbd></td><td>${en?'Black screen (press again to show)':'Black screen (pindutin ulit para ipakita)'}</td></tr>
  <tr><td><kbd>H</kbd></td><td>${en?'Hide the words, keep the background':'Itago ang lyrics, iwan ang background'}</td></tr>
  <tr><td><kbd>L</kbd></td><td>${en?'Logo screen':'Logo screen'}</td></tr>
  <tr><td><kbd>Esc</kbd></td><td>${en?'Back to the lyrics':'Balik sa lyrics'}</td></tr></table>
  <p class="hint">${en?'The keys also work when the TV window is the one in front. To get the mouse back from a full-screen TV window, press Esc.':'Gumagana rin ang keys kahit ang TV window ang nasa harap. Para makuha ulit ang mouse mula sa full-screen na TV window, pindutin ang Esc.'}</p>
  <p><a href="/">‹ Dunong Agapay</a> · <a href="/songs/" target="_blank" rel="noopener">Awitan ↗</a> · <a href="/sunday-test/" target="_blank" rel="noopener">✅ ${en?'Sunday test (30 seconds before the service)':'Sunday test (30 segundo bago ang service)'} ↗</a> · <a href="/guides/${en?'en/':''}church-tv-lyrics/" target="_blank" rel="noopener">${en?'Setup guide':'Gabay sa setup'} ↗</a> · <a href="/guides/${en?'en/':''}awitan-presenter/" target="_blank" rel="noopener">${en?'Using it with Awitan':'Kasama ang Awitan'} ↗</a> · <a href="/songs/terms/" target="_blank" rel="noopener">Terms of Use ↗</a></p>
  <p class="hint">📦 Worship Service Suite · Version 1.1.1 · <a href="/guides/${en?'en/':''}awitan-presenter-faq/" target="_blank" rel="noopener">FAQ ↗</a> · <a href="https://www.youtube.com/playlist?list=PLQXrX4fT-Wyk" target="_blank" rel="noopener">▶ ${en?'Video guides':'Video guides'} ↗</a> · <a href="/guides/${en?'en/':''}whats-new/" target="_blank" rel="noopener">${en?'What’s new':'Ano ang bago'} ↗</a> · <a href="https://www.facebook.com/share/193kXb8V5a/" target="_blank" rel="noopener">${en?'Report a problem':'Mag-report ng problema'} ↗</a> · <a href="mailto:dunong.org@gmail.com?subject=Worship%20Service%20Suite%20feedback">dunong.org@gmail.com</a> · <a href="#" data-ag-reload>🔄 ${en?'Reload the app':'I-reload ang app'}</a></p>
  <div class="row" style="justify-content:flex-end"><button class="btn" id="hInst">📲 ${T('instT')}</button><button class="btn gold" id="hOk">${T('setupDone')}</button></div>`,true);
  $('#hOk').onclick=()=>{P.helpSeen=true;saveP();closeDlg()};
  $('#hInst').onclick=()=>{P.helpSeen=true;saveP();closeDlg();installApp()};
}

/* ---------------- light, dark or follow the computer ---------------- */
const THEMES=['auto','light','dark'];
function applyTheme(){const t=localStorage.getItem('presenter-theme')||'auto';const r=document.documentElement;if(t==='auto')delete r.dataset.theme;else r.dataset.theme=t;
  const b=$('#themeBtn');if(b){b.textContent=t==='light'?'☀️':t==='dark'?'🌙':'🌓';const lab={en:{auto:'Theme: same as this computer',light:'Theme: light',dark:'Theme: dark'},tl:{auto:'Itsura: sumusunod sa computer',light:'Itsura: maliwanag',dark:'Itsura: madilim'}}[LANG==='tl'?'tl':'en'][t];b.title=lab;b.setAttribute('aria-label',lab)}
  const dark=t==='dark'||t==='auto'&&!matchMedia('(prefers-color-scheme: light)').matches;const m=document.querySelector('meta[name=theme-color]');if(m)m.content=dark?'#1a160d':'#e3c786'}
matchMedia('(prefers-color-scheme: light)').addEventListener('change',applyTheme);

/* ---------------- words on the page ---------------- */
function applyLang(){
  document.documentElement.lang=LANG==='tl'?'fil':'en';
  $$('[data-t]').forEach(e=>{e.textContent=T(e.dataset.t)});$$('[data-tp]').forEach(e=>e.placeholder=T(e.dataset.tp));
  $$('.lang button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.lang===LANG));
  $$('.top .btn').forEach(b=>{const sp=b.querySelector('[data-t]');if(sp){b.setAttribute('aria-label',sp.textContent);if(b.id!=='phonesBtn')b.title=sp.textContent}});const stp=$('#bStop');if(stp)stp.title=T('stopT');$('#szDn').title=T('szS');$('#szUp').title=T('szB');if(typeof fitTop==='function')setTimeout(fitTop,0);
  $$('[data-ab]').forEach(e=>e.hidden=e.dataset.ab!==LANG);
  $('#phonesBtn').title=T('followTip');const hm=$('.home');if(hm)hm.title=LANG==='tl'?'Bumalik sa Dunong Agapay: lahat ng libreng church tools':'Back to Dunong Agapay: all the free church tools';applyTheme();
}

/* ---------------- wiring ---------------- */
$$('.tabs button').forEach(b=>b.onclick=()=>{TAB=b.dataset.tab;localStorage.setItem('presenter-tab',TAB);drawLeft()});
$('#src').onchange=async e=>{const v=e.target.value;if(v==='+'){drawSources();joinDlg();return}if(P.follow)leadStop();P.src=v;saveP();await switchSource()};
$('#sync').onclick=()=>{fails=0;pull()};
$('#goLive').onclick=()=>{if(PV)goLive(PV.item,0)};
$('#pv').addEventListener('click',e=>{if(PV&&PV.edit)return;const s=e.target.closest('.sl');if(s&&PV)goLive(PV.item,+s.dataset.i)});
$('#editCuts').onclick=()=>{if(!PV)return;PV.edit=!PV.edit;drawPreview()};
$('#lv').onclick=e=>{const s=e.target.closest('.sl');if(s)liveTo(+s.dataset.i)};
$('#prev').onclick=()=>step(-1);$('#next').onclick=()=>step(1);
$('#nextItem').onclick=()=>{const n=nextLineupItem();if(n){goLive(n,0);setPreview(nextLineupItem()||n)}};
$('#vPlay').onclick=vidToggle;$('#vRestart').onclick=()=>vidCmd('restart');
$('#vSeek').onchange=e=>vidCmd('seek',{time:+e.target.value});
$('#vLoop').onclick=()=>{const sl=liveVideo();if(!sl)return;const x=(P.extras||[]).find(y=>y.media===sl.media);if(!x)return;x.loop=!x.loop;sl.loop=x.loop;saveP();vidCmd('loop',{on:x.loop})};
$('#vVol').oninput=e=>{P.vol=+e.target.value/100;saveP();sendState()};
$('#bStop').onclick=stopLive;
$('#bBlack').onclick=()=>setMode('black');$('#bClear').onclick=()=>setMode('clear');$('#bLogo').onclick=()=>setMode('logo');
$('#loopBtn').onclick=()=>{if(LOOP)loopStop();else loopStart(false)};$('#loopSet').onclick=loopDlg;drawLoop();$('#szDn').onclick=()=>liveSize(-10);$('#szUp').onclick=()=>liveSize(10);$('#outBtn').onclick=outDlg;$('#outBtn').setAttribute('aria-pressed',!!P.outOn);$('#openTV').onclick=()=>openScreen('tv');$('#phonesBtn').onclick=phonesDlg;$('#openStage').onclick=()=>openScreen('stage');
$('#lookBtn').onclick=lookDlg;
$('#themeBtn').onclick=()=>{const t=localStorage.getItem('presenter-theme')||'auto';const n=THEMES[(THEMES.indexOf(t)+1)%3];localStorage.setItem('presenter-theme',n);applyTheme();toast($('#themeBtn').title,1800)};$('#helpBtn').onclick=()=>helpDlg();
$('#stageForm').onsubmit=e=>{e.preventDefault();STAGEMSG=$('#stageMsg').value.trim();sendState()};
$('#stageClr').onclick=()=>{STAGEMSG='';$('#stageMsg').value='';sendState()};
$('#follow').checked=!!P.follow;$('#phonesBtn').setAttribute('aria-pressed',!!P.follow);
$('#follow').onchange=e=>{P.follow=e.target.checked;saveP();if(P.follow){if(!SRC||SRC.local)toast(T('phonesNeed'),5000);else{toast(T('phonesOn'),4000);lastLead='';lead()}}else leadStop()};
$$('.lang button').forEach(b=>b.onclick=()=>{LANG=b.dataset.lang;localStorage.setItem('presenter-lang',LANG);localStorage.setItem('agapay-lang',LANG);window.AgapayLang&&AgapayLang.show(LANG);applyLang();drawSources();drawLeft();drawPreview();drawLive();setSync(syncState||'ok');sendState()});

(async function start(){
  applyLang();
  /* a team link opened here: /presenter/#join=TEAM.KEY */
  const m=/join=([A-Za-z0-9]+)\.([A-Za-z0-9]+)/.exec(location.hash);
  if(m){const ex=TEAMS.find(t=>t.id===m[1]);if(ex)ex.key=m[2];else TEAMS.push({id:m[1],key:m[2],name:''});saveTeams();P.src=m[1];saveP();history.replaceState(null,'',location.pathname)}
  const t=/team=([A-Za-z0-9]+)/.exec(location.hash);if(t&&sources().some(x=>x.id===t[1])){P.src=t[1];saveP()}
  if(/^#local/.test(location.hash)){P.src='local';saveP()}
  const s=/set=([A-Za-z0-9]+)/.exec(location.search+location.hash);const dk0=/deck=([A-Za-z0-9_-]+)/.exec(location.search+location.hash);
  await loadData();drawSources();drawLeft();drawPreview();drawLive();sizeMirror();sendState();setSync(D.synced?'ok':'busy');
  await pull();
  if(s&&D.sets[s[1]])pinSet(s[1]);
  if(location.hash||location.search)history.replaceState(null,'',location.pathname);
  drawLeft();loop();
  if(dk0&&getDeck(dk0[1]))setPreview({type:'deck',deck:dk0[1]});
  else if(!P.helpSeen)helpDlg(true);
})();
})();

/* "Reload the app": fetch fresh files (for a stuck old version). Songs, lineups and settings stay on the device. */
document.addEventListener('click',e=>{const a=e.target&&e.target.closest&&e.target.closest('[data-ag-reload]');if(!a)return;e.preventDefault();
  (async()=>{try{const rs=await navigator.serviceWorker.getRegistrations();await Promise.all(rs.map(r=>r.unregister()))}catch(_){}
    try{const ks=await caches.keys();await Promise.all(ks.filter(k=>!/bibles|ocr/.test(k)).map(k=>caches.delete(k)))}catch(_){}
    const u=new URL(location.href);u.searchParams.set('fresh',Date.now());location.replace(u.href)})()});
