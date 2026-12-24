/* Awitan: Lyrics & Chords team app (Dunong Agapay). Made by Dunong (https://dunong.org).
   Free to use and share. Keep the visible "Made by Dunong" credit and do not sell it. */
'use strict';
const C=window.Chords;
const API=(window.SONGS_API||'https://songs-api.dunong.org').replace(/\/$/,'');
const SITE='https://agapay.dunong.org';
const SHEET_COPY='https://docs.google.com/spreadsheets/d/1c9IJnN5PZqyGj4ItRh-EGFCEdD6FMvKO36VbggCahpg/copy';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=C.esc;
const uid=(n=10)=>{const a='abcdefghijkmnopqrstuvwxyz23456789';let s='';const b=crypto.getRandomValues(new Uint8Array(n));for(const x of b)s+=a[x%a.length];return s};
const now=()=>Date.now();
const debounce=(f,ms)=>{let t;return(...a)=>{clearTimeout(t);t=setTimeout(()=>f(...a),ms)}};

/* ---------------- language ---------------- */
const TX={
en:{instM:'📲 Install on home screen',instT:'Install on home screen',instS:'Opens like an app, even offline',instAnd:'In Chrome, tap ⋮ at the top right, then “Add to home screen” › “Install”. In Samsung Internet: ☰ › “Add page to” › “Home screen”.',instIos:'In Safari, tap Share ⬆ (on iOS 26 it may be inside the ⋯ menu), then “Add to Home Screen” › “Add”.',instPcL:'Computer',instPc:'In Chrome, click the install icon at the right end of the address bar, or ⋮ › “Cast, save, and share” › “Install page as app”. In Edge: ⋯ › “Apps” › “Install this site as an app”.',instAfter:a=>'After that, '+a+' opens from its own icon and keeps working without internet.',instIosNote:'On iPhone and iPad the installed app keeps its own storage, separate from Safari. Open it from the icon and join your team again with the team link.',instNone:'No Install option? The app may already be installed: look for its icon. Private or incognito tabs cannot install.',instInApp:'You are inside Messenger or Facebook, where apps cannot be installed. Tap ⋮ or ⋯, choose “Open in browser” (Chrome or Safari), then try again.',instHave:a=>a+' is already installed, and this is the app.',instDone:'Installed. Find the icon on your home screen or app list.',instHelp:'Install help and fixes ›',archT:'Archives',archP:'Lineups dated before yesterday. They still open, play and copy as usual. Change the date to bring one back to Lineups.',archNone:'No archived lineups.',archSee:n=>'See '+n+' older lineups in Archives',noCurSets:'No upcoming lineups. Older ones are in Archives.',syncModeL:'Syncing on this device',syncAuto:'Automatic (changes go out and come in within seconds)',sync15:'Every 15 minutes (or Update now)',syncModeP:'Every 15 minutes uses far fewer requests on your team server. Your changes reach the team at the next sync or when you tap Update now. Lead and Follow the leader stay instant.',sync15On:'Syncing every 15 minutes. Tap Update now to send your changes sooner.',syncAutoOn:'Syncing automatically.',syncPend:n=>n+(n===1?' change':' changes')+' waiting · tap to send',sheetT:'Library as a spreadsheet',packsT:'Song packs',packsP:'Sets of free songs with chords that we add from time to time. Add a whole pack in one tap. Songs you already have are not added twice.',packNew:'New',packAddN:n=>n+' not in your songs yet',packAll:'All in your songs',packUpdN:n=>n+' updated in the pack',packAddB:n=>'Add '+n+' songs',packUpdB:n=>'Update '+n,packSee:'See songs',packHide:'Hide songs',packUpdQ:n=>'Update '+n+' songs to the newest version in the pack? Changes you made to those songs will be replaced.',packUpdDone:n=>'✓ Updated '+n+' songs.',fsNo:'This browser cannot go full screen. On iPhone or iPad: tap Share › Add to Home Screen, then open Awitan from the Home Screen icon. It opens with no address bar.',fsExit:'Exit full screen',fsHint:'Full screen. It stays until you exit: tap the screen, then ⛶.',fsOn:'Full screen',pickT:'Save chosen songs as a file',pickP:'Only some songs: a lineup, a tag or songs you tick.',pickP2:'Tick songs, or add a whole lineup or tag at once. The file (.json) can be opened later with From files, here or in another church\'s Awitan. Songs already there are not added twice.',pickSet:'+ Songs of a lineup…',pickTag:'+ Songs with a tag…',pickN:n=>n+' chosen',pickName:'File name',pickDef:'My songs',pickSave:'Save file',pickDone:n=>'Saved '+n+' songs as a file. Open it later with From files to add them back.',annBtn:'Announce',annT:'Announce this lineup',annP:'Let the team know there is a new lineup. Check the message, then send it in Messenger, Viber or email.',annNew:'New lineup ready? Let the team know in Messenger or email.',annLater:'Not now',annSongs:'Songs',annCrew:'Who is serving',annLink:'Link to open the lineup',annMsgr:'Messenger, Viber…',annMsgrDesk:'Copied. Paste it in Messenger.',annEmail:'Email',annCopy:'Copy',annDone:w=>'Announced '+w,annHead:'📣 New lineup',annFor:g=>'for '+g,annBy:n=>'Made by '+n,annOpen:'Open the lineup:',annSubj:(n,d)=>'New lineup: '+n+(d?' ('+d+')':''),annNoLink:'Could not make the link (no internet?). The message is ready without it.',annSermon:'Sermon',annAnn:'Announcement',fPick:'Songs for the new team',fNone:'Start without them',fOpt:n=>'Follow the songs of '+n+' (kept updated)',fPickP:'Following: the new team gets all the songs of that team and gets their changes. It has its own lineups and links. Its own songs and changes never go back to that team.',fFrom:n=>'From '+n+' · updates when they change it',fOwn:n=>'Our copy · from '+n,fOwnS:'Our copy',fUpd:(n,w)=>'Updated from '+n+' · '+w,fOwnQ:n=>'This song comes from '+n+' and updates when they change it. Make it your own copy so you can change it? Your copy will not get their updates anymore. Their song stays as it is.',fT:n=>'Songs from '+n,fP:n=>'This team follows the songs of '+n+'. New songs and changes come in by themselves. Songs you change become your own copy. Songs you add stay here only.',fChecked:w=>'Last checked '+w,fNow:'Check now',fStop:'Stop following',fStopQ:n=>'Stop getting songs from '+n+'? The songs you have now stay, as your own copies.',fGone:n=>'The song book link of '+n+' was changed. An editor of '+n+' can open this team on their phone to reconnect it.',fNet:'Could not reach the other team\'s songs. Trying again later.',fStart:'Follow the songs of another team',fStartP:'Only for an editor of both teams.',repeatSong:'Repeat this song',privL:'Private lineup',privP:'Only you see it in Lineups. To show it to others, tap Announce (team members who open the link see it in their Awitan) or Send to group (anyone gets a view-only page of this lineup only).',privB:'Private',privNot:'This is a private lineup. Ask the person who made it to send you its link.',repeated:'Added again right below. Move it with ↑ ↓ or drag it.',inLineupAt:n=>'already '+n+' · tick to add again',barsHint:'Tap the screen to show or hide the options.',barsBtn:'Show or hide the options',crewT:'Who is serving',crewNoneS:'no one scheduled yet',crewNone:'No one is scheduled on this date in Takda. Change the lineup date, or add this date in Takda.',crewEmpty:'No names yet for this date.',crewFrom:'From the schedule in',crewCopy:'Copy who is serving',crewEdit:'Edit in Takda',fullBtn:'Full schedule',fullT:'Full schedule',fullBack:'Lineups',fullComing:'Coming dates',fullPast:'Past dates',fullMine:'Only mine',fullNone:'No dates here.',fullOpen:'Open the lineup',fullCopy:'Copy for Messenger',fullNoSched:'No schedule from Takda yet.',calBtn:'Add to my calendar',calP:n=>'Your serving dates as '+n+' show in your calendar app and update by themselves when the schedule changes.',calGoogle:'Google Calendar',calApple:'iPhone, iPad or Mac (Apple Calendar)',calCopy:'Copy the calendar link (Outlook and others)',calDl:'Download once (.ics file, does not update)',calNote:'Each date has a reminder 3 days before in Apple Calendar and Outlook. Google Calendar uses its own reminder settings. Calendar apps check for changes every few hours.',calLocal:'This device has no Team, so the calendar cannot update by itself. Download your dates as a file and open it to add them to your calendar.',calErr:'Could not make the calendar link. Check the internet, or download your dates once.',crewSvc:'Service:',crewAll:'All',crewUpd:(w,b)=>'Updated '+w+(b?' by '+b:''),mineT:'My schedule',mineNext:(d,r)=>'next: '+d+' ('+r+')',mineWho:'Are you on the worship schedule? Pick your name to see your dates.',minePick:'Pick your name',mineNot:'I am not on the schedule',mineNone:'No coming dates for you yet.',mineWeek:'This week',crewYou:r=>'You: '+r,mineChange:'Not you? Change',mineMore:n=>'and '+n+' more in Takda',
songs:'Songs',sets:'Lineups',imp:'From files',team:'Our team',search:'Search songs, artists, lyrics',newSong:'New song',allKeys:'All keys',allArtists:'All artists',allTags:'All tags',
 sortTitle:'Title A–Z',azL:'Jump to a letter',sortArtist:'Artist',sortKey:'Key',sortNew:'Recently edited',noSongs:'No songs yet. Add one, or import PDFs or ChordPro files.',noMatch:'No songs match.',
 count:n=>n+' song'+(n===1?'':'s'),back:'Back',edit:'Edit',transpose:'Key',capo:'Capo',size:'Text size',cols:'Columns',auto:'Auto',chords:'Chords',lyricsOnly:'Lyrics only',nums:'Numbers (1 4 5)',
 scroll:'Auto-scroll',full:'Full screen',addToSet:'Add to lineup',copyLyrics:'Copy lyrics',copyChart:'Copy chord chart',exportCho:'Download ChordPro',print:'Print or save as PDF',dup:'Duplicate',del:'Delete',
 chart:'Chart',pdf:'PDF',sounds:'sounds in',shapes:'chord shapes in',saveKey:'Make this the song key',
 title:'Title',artist:'Artist',key:'Key',tempo:'Tempo (BPM)',time:'Time',tags:'Tags',tagsP:'e.g. fast, communion, Tagalog',ccli:'CCLI song number',notes:'Notes',
 body:'Lyrics and chords',bodyH:'Write the chords on the line above the words, each chord right over the syllable where it is played. Write part names on their own line: Verse 1, Chorus, Bridge. You can paste a song with chords above the words as it is.',
 preview:'Preview',save:'Save',saveNext:'Save and next',skipOne:'Skip this song',saveAll:n=>'Save all '+n,cancelAll:'Cancel all',cancelAllQ:n=>'Stop importing? The '+n+' songs not yet saved will be left out.',savedN:n=>n+' songs saved',cancel:'Cancel',section:'Section',insChord:'Chord',fixChords:'Place chords from the line above',transpAll:'Change the key of the chords',
 attach:'Attach a PDF',replacePdf:'Replace PDF',removePdf:'Remove PDF',newSet:'New lineup',noSets:'No lineups yet. Make one for this Sunday or your next cell group.',
 deckItem:'Sermon slides',deckSub:n=>n+' slides from Pangaral',itemOf:(i,n)=>i+' of '+n,deckWait:'These sermon slides are still on their way to this phone. Check the internet; they show up here by themselves.',deckMsgr:'SERMON',setName:'Lineup name',date:'Date',addSongs:'Add songs',play:'Start worship',share:'Send to group',copyText:'Copy as text for Messenger',moveUp:'Move up',moveDown:'Move down',remove:'Remove',
 pick:'Choose songs',done:'Done',songOf:(i,n)=>'Song '+i+' of '+n,prev:'Previous',next:'Next',fit:'Fit to screen',
 impT:'Add songs from files',impP:'PDF chord charts, ChordPro files (.cho, .chopro, .pro) from SongBook Pro, OnSong or other apps, text files, or a backup from this app. The lyrics and chords are read for you and placed in the editor so you can check them.',
 choose:'Choose files',drop:'or drop files here',pasteT:'Paste a song',pasteP:'Copy a song from a website, Word or Messenger (chords above the lyrics are fine) and paste it here.',readPaste:'Read pasted song',
 perPage:'One file has many songs (split by page, heading, or song number like “125. Title”)',reading:'Reading…',impOf:(i,n,f)=>'Imported song '+i+' of '+n+' · '+f,noText:'No text was found in this PDF (it may be a scan). It was saved as a PDF-only song you can still open and show.',
 wtL:'🧭 Step-by-step walkthroughs',wtPres:'🧭 Walkthrough: connect Awitan to the church TV, step by step',wtHub:'🧭 Awitan walkthroughs: step by step for your role',wtCoord:'🧭 Walkthrough: set up your team songbook, step by step',wtStudy:'🧭 Walkthrough: make, send and lead a lineup',wtMusic:'🧭 Walkthrough for singers and musicians, step by step',wtGroup:'🧭 Walkthrough for cell group leaders, step by step',wtDoneP:'New to Awitan? Follow it with pictures of every screen:',teamGuide:'How Team works: setup, lineups, livestream (guide)',faqL:'FAQ',vidL:'▶ Video guides',teamT:'Team library',teamP:'A team link keeps one shared song library for your worship team. Everyone who opens the link on their phone, tablet or laptop sees the same songs and lineups, and every change shows up for the others. No sign-up, no password.',
 makeTeam:'Start our team library',teamName:'Team name',teamNameP:'e.g. Zion Worship Team',copyMine:'Copy the songs and lineups on this device into the team',
 secWorship:'Worship team',secGroups:'Small groups',secGroup1:'Small group',allSec:'All',lineupFor:'Lineup for',
lockedSongs:'Songs are locked on this link. Your worship leader can add or change songs.',lockedSet:'This lineup belongs to another group or team. You can look at it, but not change it.',notAllowed:'Some changes were not allowed on this link and were put back.',
roleAdmin:'Editor link (for leaders)',nameReq:'Add your name first. Changes to team songs and lineups are shared only with a name.',nameHeldN:n=>n+(n===1?' change is':' changes are')+' saved on this phone but not shared yet. Add your name to share them with the team.',nameHeld:'Not shared yet: add your name on the Team tab to share your changes with the team.',nameT:'Your name on changes',nameP:'When you add or change a song or lineup, the team sees "Last changed by" with this name. It stays on this phone. Use the name your team knows you by.',nameEx:'e.g. Marc (keys)',later:'Later',nameSaved:n=>'Saved. Your changes will show "'+n+'".',madeBy:(n,r,w)=>'Made by '+n+' ('+r+')'+(w?' · '+w:''),madeByLink:(n,r,w)=>'Made with the '+r+(w?' · '+w:''),byShort:n=>'by '+n,byShortLink:r=>'made with the '+r,lastBy:(n,r,w)=>'Last changed by '+n+' ('+r+') · '+w,lastByLink:(n,r,w)=>'Last changed with the '+r+' · '+w,delBy:n=>'deleted by '+n,rsAdmin:'editor link',rsTeam:'worship team link',rsGroup:g=>g+' small group link',roleTeam:'Worship team link',roleGroup:'Small group link',
editorWarn:'The editor link can change everything: songs, all lineups, team settings and links. Keep it with the leaders who manage Awitan. Give singers and musicians the worship team link, and small group leaders their group link.',
teamLinkP:'For singers and musicians: can add and change songs and worship team lineups, but not team settings or links.',
groupLinkP:'For a small group’s song leader: makes lineups for this group only. Songs are locked, and only this group’s lineups are shown.',
roleTeamNote:'You joined with the worship team link. You can change songs and worship team lineups. Team settings and links are managed with the editor link.',
roleGroupNote:g=>'You joined with the small group link of '+g+'. You can make lineups for your group. Songs are locked.',
linksT:'Team links',linksP:'Give each person the link with only the power they need. Each link can be renewed or turned off by itself.',
makeLinkBtn:'Make the link',renewLink:'New link',renewQ:'Make a new link? The old one stops working, so send the new one.',offKeyQ:'Turn off this link? People who use it lose access.',
addGroup:'Add small group',groupName:'Small group name',groupNameP:'e.g. Cell Group Tondo (Friday)',noGroups:'No small groups yet. Add one for each cell group or Bible study.',
delGroup:'Delete group',delGroupQ:g=>'Delete the group “'+g+'”? Its link stops working, and its lineups move to the worship team.',
keysOld:'The team server needs the latest update for these links. In Cloudflare, paste the new worker.js (see tools/songs-api/README.md).',cardBtn:'Save the editor link (card)',cardT:'Save your editor link now',cardP:'This link controls your whole team: songs, lineups and every other link. Awitan has no accounts, so if it is lost it cannot be recovered. Save the card (a picture with the link and a QR code), print it or keep it in the church files, and do not post it publicly.',
cardSaved:t=>'Editor link card saved '+t+'.',cardNot:'You have not saved the editor link yet. If it is lost, it cannot be recovered.',cardSkipQ:'You have not saved the editor link. If it is lost, no one can recover it. Continue anyway?',
cardTitle:'Awitan editor link',cardKeep:'Keep this safe. Whoever has this link can change or delete all of the team’s songs and links. Do not post it publicly.',cardLost:'If this link is lost, it cannot be recovered. Keep this card with the church records.',cardHow:'To open the team on a new phone or computer, scan the QR code or open the link.',cardDate:'Saved',
wzInvT:'Invite your singers and musicians',wzInvP:'Send them the worship team link. They can add and change songs and worship team lineups, but not team settings or links.',wzInvBtn:'Send the worship team link',countSets:n=>n+' lineup'+(n===1?'':'s'),perShow:'Show',perAll:'All',pgPrev:'Previous',pgNext:'Next',pgOf:(a,b,n)=>a+'–'+b+' of '+n,shareMsgAdmin:t=>'🔐 '+t+' · Awitan EDITOR link. For the leaders who manage Awitan only: it can change everything. Keep it private.',
shareMsgTeam:t=>'🎸 '+t+' · Awitan WORSHIP TEAM link. For singers and musicians: songs, chords and worship team lineups. Please don’t share it outside the team.',
shareMsgGroup:(t,g)=>'🏠 '+t+' · Awitan SMALL GROUP link for '+g+'. For the song leader of '+g+': makes this group’s lineups. Songs are locked.',
joinedAs:(t,r)=>'You joined '+t+' with the '+r+'.',restoreAll:n=>'Restore all ('+n+')',restoredN:n=>n+' restored.',
emptyLib:'Empty the library',emptyLibP:'Moves every song to Recently deleted. The team, its links and its members stay. You can restore them for 30 days.',emptyAlsoSets:'Also delete all lineups',emptyQ:n=>'Move all '+n+' songs to Recently deleted?',emptied:n=>n+' moved to Recently deleted.',
delTeam:'Delete this team',delTeamP:'Deletes the team from the server: all songs, lineups, PDFs and every link (editor, worship team and small groups). This cannot be undone.',
delTeamQ1:t=>'Delete the team “'+t+'” for everyone? All its songs, lineups and links will be gone, and this cannot be undone.',
delTeamQ2:t=>'Last check. To delete “'+t+'” forever, type DELETE below.',delTeamType:'Type DELETE',delTeamBtn:'Delete forever',delTeamDone:t=>'The team “'+t+'” was deleted.',
dangerT:'Remove or delete',leaveP:'Removes the team from this phone or computer only. The team and its songs stay for everyone else, and the link still works.',toolsBtn:'Tools',playHow:'Start worship as…',playSing:'Singers',playSingP:'Big, simple lyrics. Chords can be turned on.',playBand:'Musicians',playBandP:'Every tool: key, capo, 1 4 5, chord diagrams, columns and more.',newTeamOpt:'＋ Add another team…',newTeamP:'Making a team for another church? Type its name below and leave “Copy the songs…” unticked for an empty library. It gets its own songs and its own links. Switch between your teams from the menu at the top.',join:'Join a team',joinP:'Paste the team link someone sent you.',teamHave:'Does your church already have a team in Awitan (made on another phone or computer)? Do not make a new one. Ask for the team link, or copy it from the Team tab on that device, then open it here or paste it under “Join a team”.',teamMine:'Already on this device:',teamOpen:'Open',makeQ:'Make a new, separate team library? If your church already has a team, tap Cancel and open its team link instead.',joinBtn:'Join',yourTeam:'Your team link',tvBtn:'TV',tvTip:'Show this lineup on the church TV with Awitan Presenter',presT:'Lyrics on the church TV',presP:'Open Awitan Presenter on the laptop connected to the TV. It shows this team\'s lineups on the TV and gets every change you save here within a few seconds. Send the media volunteer this link. It carries the worship team link, so it can show and fix lineups but cannot change the team or its links:',presOpen:'Open Presenter',teamWarn:'Anyone with this link can add, change and delete songs. Share it only with your singers and musicians.',
 copy:'Copy',copied:'Copied',shareBtn:'Share',qr:'QR code',bookT:'Song book link (read-only)',bookP:'All your songs, lyrics only by default, for the whole church. Nobody can change anything with it.',
 makeLink:'Make the link',setLinks:'Lineup links',noLinks:'No lineup links yet. Open a lineup and tap Share link.',revoke:'Stop this link',revokeQ:'Stop this link? People who have it will not see the songs anymore.',
 rekey:'Make a new team link',rekeyQ:'Make a new team link? The old link will stop working, so send the new one to your team.',leave:'Remove this team from this device',leaveQ:'Remove this team from this device? The songs stay with the team; open the team link again to get them back.',
 syncNow:'Update now',synced:t=>'Up to date '+t,syncing:'Syncing…',offline:'Offline. Changes are saved on this device and will sync later.',syncErr:'Could not reach the team server. Changes are saved on this device.',
 serverOff:'Team links are not turned on yet. Your songs are saved on this device. You can still share a lineup with a one-time link.',
 badLink:'This team link is not valid anymore. Ask your worship leader for the new link.',
 local:'My songs (this device)',ws:'Song library',
 liveT:'Send this lineup to your group',liveP:'Send this link in your group chat. Members open it on their phones and scroll the lyrics during worship. No app, no sign-up.',
 liveLive:'This link stays the same. When you change the lineup or a song, everyone sees the change.',
 liveOnce:'This link holds the songs as they are now. If you change the lineup, send a new link.',makeOnce:'Make a one-time link',orTeam:'For a link that updates by itself, make a team link first.',
 openLive:'Open the link',settings:'Settings',backup:'Save a copy (backup)',guide:'How to use',
 bkT:'Save a copy (backup)',bkP:'Download all songs and lineups in one file. Keep it in Google Drive or send it to yourself in Messenger. Restore it on any device.',
 bkDl:'Download backup',bkPdf:'Include PDFs (bigger file)',bkRestore:'Restore from a backup file',bkCho:'Download all as ChordPro (.zip)',
 restoreQ:(n,m)=>'This backup has '+n+' songs and '+m+' lineups. Add them to this library? Songs with the same ID are replaced only if the backup copy is newer.',restored:n=>n+' items restored.',
 theme:'Theme',light:'Light',dark:'Dark',sys:'Same as device',font:'Font',chordColor:'Chord color',lang:'Language',
 delQ:t=>'Delete “'+t+'”?',delSetQ:t=>'Delete the lineup “'+t+'”?',saved:'Saved',noKey:'No key',untitled:'Untitled song',
 welcomeT:'Welcome to Awitan',welcomeP:'Your songs are saved on this device. To share one library with your worship team, make a team link. To send a lineup to your cell group, open a lineup and tap Share link.',
 welcomeGot:'Got it',samples:'Awitan comes with 65 classic public domain hymns with chords, ready to use. Delete any you don\'t need.',
 install:'Install as app',offlineOk:'Works without internet after the first visit.',pdfOnly:'PDF only',openPdf:'Open PDF',pdfLoading:'Opening PDF…',pdfMissing:'This PDF is not on this device yet. Connect to the internet to download it from the team.',
 tooBig:'This PDF is bigger than 6 MB, so it was kept on this device only.',made:'Made by Dunong',speed:'Speed',
 sec:{verse:'Verse',chorus:'Chorus',pre:'Pre-chorus',bridge:'Bridge',intro:'Intro',outro:'Outro',tag:'Tag',inst:'Instrumental'},
 flow:'Order (optional)',flowP:'e.g. V1 C V2 C B C C',flowH:'Tap a section to add it. Leave empty to show the song as written. Cx2 repeats a section.',repeats:'Repeats as names',diag:'Diagrams',guitar:'Guitar',uke:'Ukulele',piano:'Piano',
 lead:'Lead group',leadOn:'You are leading. Members with the lineup link follow your song and section. Tap a section name to show it to them.',leadOff:'Stopped leading.',leadNeed:'Leading needs a team link.',
 follow:'Follow the leader',following:'Following the worship leader',stopFollow:'Stop following',noLeader:'The leader is not leading right now.',
 gdocT:'Import from Google Docs or Google Sheets',gdocP:'Tap Share and choose “Anyone with the link”, then paste the link here. Or download it (Word .docx, or Excel .xlsx / .csv for a sheet) and import that file.',gdocBtn:'Import',
 ocrLoad:'Getting the text reader ready (first time only, about 4.5 MB)…',ocrRun:p=>'Reading the picture… '+p+'%',ocrNote:'Read from a picture. Check the chords and words, since some may be read wrong.',
 shareSong:'Share this song',shareSongT:'Share this song',shareSongP:'Send this link to another church, a musician or your group. They can view the song and add it to their own Awitan.',
 addLink:'Add these songs to my Awitan',addT:'Add shared songs',addP:n=>n+' song'+(n===1?'':'s')+' to add. Choose the ones you want in this library.',addSet:'Also make the lineup',addBtn:'Add songs',haveIt:'already in your songs',pickAll:'Select all',pickNone:'Select none',shareCh:'Share our songs with another church',shareChP:'Download a file with all your songs (no lineups, no team link). Send it to the other church by Messenger or email. They open Awitan › From files and choose the file, then pick which songs to add. Only share songs your church has the right to share.',shareChBtn:'Download songs for another church (.json)',shareChX:'Download as Excel (.xlsx)',shareFrom:t=>'From '+t,sharedBy:t=>'Shared by '+t,
 terms:'Terms of Use',termsAgree:'By using Awitan, your church agrees to the',termsResp:'You decide what songs to add and share, and your church is responsible for having the right to use them.',
 report:'Report a problem',reportT:'Report a problem with this song',reportP:'Tell us what is wrong. Copyright owners can ask for a song or link to be taken down.',rReason:'Reason',rCopy:'I own the copyright and want it removed',rWrong:'Wrong lyrics or chords',rOther:'Something else',rDetails:'Details',rContact:'Your email or phone (optional, so we can reply)',rSend:'Send report',rSent:'Thank you. Your report was sent.',
 reportsT:'Reports',noReports:'No reports.',rmLib:'Remove from library',offLink:'Turn off this link',rDone:'Done',openIt:'Open',
 styleAbove:'Chords above the words',styleBr:'Chords in [brackets]',bodyHB:'Put each chord inside [ ] just before the syllable: [G]Amazing [C]grace. Write part names on their own line: Verse 1, Chorus, Bridge.',
 mode:'Mode',simple:'Simple',full2:'Full',simpleD:'Only the buttons most people need. Best for pastors and cell group leaders.',fullD:'Every tool: capo, columns, chord diagrams, song order, auto-scroll and more. For musicians.',moreTools:'More tools',lessTools:'Fewer tools',moreDetails:'More details (capo, tempo, tags, song order, CCLI)',moreWays:'More ways to add songs (Google Docs, Google Sheets, backup)',setupGuide:'Setup guide',switchFull:'Switch to Full mode',switchSimple:'Switch to Simple mode',
 wzSkip:'Skip setup',wzNext:'Next',wzBack:'Back',wzStart:'Start using Awitan',
 wz0T:'Welcome to Awitan',wz0P:'Lyrics and chords for your worship team and cell group. Free, no sign-up, works even without internet. Choose your language.',
 wz1T:'How will you use Awitan?',wzRoleTeam:'I lead worship or play in the worship team',wzRoleGroup:'I lead a cell group or Bible study',wzRoleMember:'I got a link from my church',wzRoleSolo:'Just for me, or just trying it',
 wzMemT:'Open the link you received',wzMemP:'Members do not need to set anything up. Just tap the link your worship leader sent in your group chat. If you have it copied, paste it here.',wzMemBtn:'Open the link',
 wz2T:'Simple or Full?',wz2P:'You can change this anytime in the menu (⋯).',
 wz3T:'Keep your songs safe and shared',wz3P:'A team library keeps your church\'s songs online, so they are never lost with a phone, and everyone in your team sees the same songs. It works offline too, and updates when there is internet.',wzName:'Church or group name',wzNameP:'e.g. Zion Church Worship Team',wzMake:'Start our team library',wzHave:'I already have a team link',wzLater:'Not now (songs stay on this phone only)',wzLaterNote:'You can start a team library later in Team.',
 wz4T:'Save your editor link',wz4P:'Send this link only to your singers and musicians. When they open it, they get the same songs on their phones.',wzSend:'Send via Messenger or other apps',
 wz5T:'You are ready!',wzTipGroup:'Make a lineup for your next cell group, then tap “Send to group” and send the link in your group chat.',wzTipTeam:'Add your songs: tap “+ New song”, or bring in PDFs, Word files or screenshots from “From files”.',wzTipFree:'Free hymns are in “Free songs”. Add them to your songs with one tap.',wzTipIos:'On iPhone or iPad: tap Share, then “Add to Home Screen”, so Awitan opens like an app and keeps your songs.',wzTipAndroid:'Tip: in Chrome, tap ⋮ then “Add to Home screen” so Awitan opens like an app.',
 trashT:'Recently deleted',trashP:'Songs and lineups you delete stay here for 30 days. Restore them with one tap. In a team, deleted songs come back for everyone.',trashNone:'Nothing was deleted in the last 30 days.',emptyTrash:'Empty Recently deleted',emptyTrashQ:n=>'Delete these '+n+' item'+(n===1?'':'s')+' for good? Their PDFs are removed from the team server too. This cannot be undone.',emptiedTrash:n=>n+' deleted for good.',restore:'Restore',restoredOne:t=>'Restored: '+t,daysLeft:n=>n+' day'+(n===1?'':'s')+' left',setlistW:'Lineup',
 bkXlsx:'Download as Excel / Google Sheets (.xlsx): songs and lineups',bkFiles:'Choose a backup file (.json, .xlsx or .csv)',restoreSets:n=>'Also restore '+n+' lineup'+(n===1?'':'s'),
 remindT:'Back up your songs',remindP:n=>'This library has '+n+' songs and has not been backed up in a while. Download a backup and keep it in Google Drive or Messenger.',remindLater:'Later',
 sheetGet:'Get the Google Sheet',sheetP:'Your own copy of the Awitan Library in Google Sheets, with a tab for your church\'s songs. It fills in new library songs by itself.',libCsv:'Download as spreadsheet',
 sheetsT:'Spreadsheet (Google Sheets, Excel)',sheetsP:n=>'Found '+n+' song'+(n===1?'':'s')+' in the sheet.',sheetsUpd:n=>n+' of them are already in this library. Update them from the sheet',bkCsv:'Download as spreadsheet (.csv) for Google Sheets or Excel',noRows:'No songs were found. The sheet needs a "Title" column.',
 teamTab:'Team',libUpP:'Curator: publish a whole Awitan song file (.json) to the Free songs library at once.',libUpB:'Upload a file to the library',libUpBad:'That file has no songs Awitan can read.',libUpN:n=>n+' songs in this file',libUpFile:'As written in the file',libUpProg:(a,b)=>'Publishing '+a+' of '+b+'…',libUpDone:n=>'✓ Published '+n+' songs.',libUpFail:n=>n+' could not be published. Try the file again.',lib:'Free songs',libT:'Free Songs (Awitan Library)',libP:'Free songs you can add to your own library: public domain hymns, and songs shared with the writer\'s permission. Copyrighted songs are listed with their details only.',libStats:(n,l,a)=>n+' song'+(n===1?'':'s')+' · '+l+' with lyrics · '+a+' artist'+(a===1?'':'s'),libLoad:'Loading the library…',libOff:'Could not reach the library. Showing the copy saved on this device.',libNone:'The library is not available yet.',
 allLangs:'All languages',withLy:'With lyrics only',addMine:'Add to my songs',added:'In my songs',updMine:'Update my copy',updAvail:'Updated',openMine:'Open my copy',addAll:'Add all songs with lyrics',addAllQ:n=>'Add '+n+' songs to this library?',addedN:n=>n+' songs added.',haveAll:'You already have all these songs. Nothing was added twice.',
 rPd:'Public domain',rOwn:'Church\'s own song',rPerm:'Shared with permission',rDet:'Details only',detNote:'The lyrics are not included because this song is copyrighted. Add the lyrics in your own library, covered by your church\'s license (for example CCLI).',
 publish:'Publish to the Awitan Library',unpublish:'Remove from the Awitan Library',pubT:'Publish to the Awitan Library',pubP:'Anyone can see and download songs in the library. Only publish lyrics you are allowed to share.',rights:'Rights',lang2:'Language',credit:'Credit line (optional)',creditP:'e.g. Words and music by Juan dela Cruz. Used with permission.',pubOk:'I confirm these lyrics may be shared publicly.',published:'Published to the library.',unpublished:'Removed from the library.',teamId:'Team ID',
 shotT:'Screenshot or photo',shotP:'Choose a screenshot or a clear photo of a song with chords. You can also paste a screenshot into the box below.',many:'One file has many songs (one per page, or each song starts with a heading)'},
tl:{instM:'📲 Ilagay sa home screen',instT:'Ilagay sa home screen',instS:'Bubukas na parang app, kahit offline',instAnd:'Sa Chrome, pindutin ang ⋮ sa kanang itaas, tapos “Add to home screen” › “Install”. Sa Samsung Internet: ☰ › “Add page to” › “Home screen”.',instIos:'Sa Safari, pindutin ang Share ⬆ (sa iOS 26, puwedeng nasa ⋯ menu ito), tapos “Add to Home Screen” › “Add”.',instPcL:'Computer',instPc:'Sa Chrome, i-click ang install icon sa dulo ng address bar, o ⋮ › “Cast, save, and share” › “Install page as app”. Sa Edge: ⋯ › “Apps” › “Install this site as an app”.',instAfter:a=>'Pagkatapos, bubukas ang '+a+' mula sa sarili nitong icon at gagana kahit walang internet.',instIosNote:'Sa iPhone at iPad, may sariling storage ang naka-install na app, hiwalay sa Safari. Buksan ito mula sa icon at sumali ulit sa team gamit ang team link.',instNone:'Walang Install? Baka naka-install na ito: hanapin ang icon. Hindi rin makaka-install sa private o incognito tab.',instInApp:'Nasa loob ka ng Messenger o Facebook, kaya hindi ito ma-install dito. Pindutin ang ⋮ o ⋯, piliin ang “Open in browser” (Chrome o Safari), tapos subukan ulit.',instHave:a=>'Naka-install na ang '+a+', at ito na ang app.',instDone:'Na-install na. Hanapin ang icon sa home screen o listahan ng apps.',instHelp:'Tulong sa pag-install ›',archT:'Archives',archP:'Lineups na may petsang bago pa kahapon. Nabubuksan, napapatugtog at nako-copy pa rin ang mga ito. Palitan ang petsa para ibalik sa Lineups.',archNone:'Walang naka-archive na lineup.',archSee:n=>'Tingnan ang '+n+' lumang lineups sa Archives',noCurSets:'Walang paparating na lineup. Nasa Archives ang mga luma.',syncModeL:'Pag-sync sa device na ito',syncAuto:'Automatic (ilang segundo lang bago maipadala at matanggap ang changes)',sync15:'Bawat 15 minuto (o I-update ngayon)',syncModeP:'Mas kaunti ang requests sa team server kapag bawat 15 minuto. Makakarating ang changes mo sa team sa susunod na sync o kapag pinindot ang I-update ngayon. Instant pa rin ang Lead at Follow the leader.',sync15On:'Nagsi-sync bawat 15 minuto. Pindutin ang I-update ngayon para maipadala agad ang changes mo.',syncAutoOn:'Automatic ang pag-sync.',syncPend:n=>n+' change ang naghihintay · i-tap para ipadala',sheetT:'Library bilang spreadsheet',packsT:'Song packs',packsP:'Sets ng libreng songs na may chords na idinadagdag namin paminsan-minsan. Idagdag ang buong pack sa isang tap. Hindi madodoble ang songs na nasa iyo na.',packNew:'Bago',packAddN:n=>n+' ang wala pa sa songs mo',packAll:'Nasa songs mo na lahat',packUpdN:n=>n+' ang may update sa pack',packAddB:n=>'Idagdag ang '+n+' songs',packUpdB:n=>'I-update ang '+n,packSee:'Tingnan ang songs',packHide:'Itago ang songs',packUpdQ:n=>'I-update ang '+n+' songs sa pinakabagong bersyon sa pack? Mapapalitan ang mga binago mo sa songs na iyon.',packUpdDone:n=>'✓ Na-update ang '+n+' songs.',fsNo:'Hindi kaya ng browser na ito ang full screen. Sa iPhone o iPad: i-tap ang Share › Add to Home Screen, tapos buksan ang Awitan mula sa icon sa Home Screen. Bubukas ito nang walang address bar.',fsExit:'Lumabas sa full screen',fsHint:'Full screen na. Mananatili ito hanggang lumabas ka: i-tap ang screen, tapos ⛶.',fsOn:'Full screen',pickT:'I-save ang piniling songs bilang file',pickP:'Ilang songs lang: isang lineup, isang tag o mga tina-tick mo.',pickP2:'I-tick ang songs, o idagdag nang sabay ang buong lineup o tag. Mabubuksan ang file (.json) sa Mula sa file, dito o sa Awitan ng ibang church. Hindi madodoble ang songs na naroon na.',pickSet:'+ Songs ng isang lineup…',pickTag:'+ Songs na may tag…',pickN:n=>n+' ang napili',pickName:'Pangalan ng file',pickDef:'Mga songs ko',pickSave:'I-save ang file',pickDone:n=>'Na-save ang '+n+' songs bilang file. Buksan ito sa Mula sa file para maibalik.',annBtn:'I-announce',annT:'I-announce ang lineup',annP:'Ipaalam sa team na may bagong lineup. Tingnan ang message, tapos i-send sa Messenger, Viber o email.',annNew:'Handa na ang bagong lineup? Ipaalam sa team sa Messenger o email.',annLater:'Mamaya na',annSongs:'Songs',annCrew:'Sino ang maglilingkod',annLink:'Link para buksan ang lineup',annMsgr:'Messenger, Viber…',annMsgrDesk:'Na-copy na. I-paste sa Messenger.',annEmail:'Email',annCopy:'Copy',annDone:w=>'Na-announce '+w,annHead:'📣 Bagong lineup',annFor:g=>'para sa '+g,annBy:n=>'Ginawa ni '+n,annOpen:'Buksan ang lineup:',annSubj:(n,d)=>'Bagong lineup: '+n+(d?' ('+d+')':''),annNoLink:'Hindi nagawa ang link (walang internet?). Handa na ang message kahit wala nito.',annSermon:'Sermon',annAnn:'Announcement',fPick:'Songs ng bagong team',fNone:'Magsimula nang wala',fOpt:n=>'Sundan ang songs ng '+n+' (laging updated)',fPickP:'Pagsunod: makukuha ng bagong team ang lahat ng songs ng team na iyan at ang mga pagbabago nila. May sarili itong lineups at links. Ang sarili nitong songs at changes ay hindi babalik sa team na iyan.',fFrom:n=>'Galing sa '+n+' · nag-a-update kapag binago nila',fOwn:n=>'Sariling kopya · galing sa '+n,fOwnS:'Sariling kopya',fUpd:(n,w)=>'Na-update mula sa '+n+' · '+w,fOwnQ:n=>'Galing ang song na ito sa '+n+' at nag-a-update kapag binago nila. Gawin itong sariling kopya para mabago mo? Hindi na nito makukuha ang updates nila. Hindi magbabago ang song nila.',fT:n=>'Songs mula sa '+n,fP:n=>'Sinusundan ng team na ito ang songs ng '+n+'. Kusang pumapasok ang bagong songs at changes. Ang song na babaguhin ninyo ay magiging sariling kopya. Ang songs na idadagdag ninyo ay dito lang.',fChecked:w=>'Huling tiningnan '+w,fNow:'Tingnan ngayon',fStop:'Itigil ang pagsunod',fStopQ:n=>'Itigil ang pagkuha ng songs mula sa '+n+'? Mananatili ang songs na nasa inyo na, bilang sariling kopya.',fGone:n=>'Napalitan ang song book link ng '+n+'. Puwedeng buksan ng editor ng '+n+' ang team na ito sa phone niya para maikonekta ulit.',fNet:'Hindi maabot ang songs ng kabilang team. Susubukan ulit mamaya.',fStart:'Sundan ang songs ng ibang team',fStartP:'Para lang sa editor ng dalawang team.',repeatSong:'Ulitin ang song',privL:'Pribadong lineup',privP:'Ikaw lang ang makakakita nito sa Lineups. Para maipakita sa iba, i-tap ang I-announce (makikita ito sa Awitan ng team members na magbubukas ng link) o Ipadala sa grupo (view-only page ng lineup na ito lang ang makikita ng kahit sino).',privB:'Pribado',privNot:'Pribadong lineup ito. Hingin ang link sa gumawa nito.',repeated:'Naidagdag ulit sa ibaba nito. Ilipat gamit ang ↑ ↓ o i-drag.',inLineupAt:n=>'nasa '+n+' na · i-tick para idagdag ulit',barsHint:'I-tap ang screen para ipakita o itago ang options.',barsBtn:'Ipakita o itago ang options',crewT:'Sino ang maglilingkod',crewNoneS:'wala pang naka-schedule',crewNone:'Walang naka-schedule sa petsang ito sa Takda. Palitan ang petsa ng lineup, o idagdag ang petsang ito sa Takda.',crewEmpty:'Wala pang pangalan sa petsang ito.',crewFrom:'Mula sa schedule sa',crewCopy:'Kopyahin kung sino ang maglilingkod',crewEdit:'Baguhin sa Takda',fullBtn:'Buong schedule',fullT:'Buong schedule',fullBack:'Lineups',fullComing:'Darating na petsa',fullPast:'Nakaraang petsa',fullMine:'Akin lang',fullNone:'Walang petsa rito.',fullOpen:'Buksan ang lineup',fullCopy:'Kopyahin para sa Messenger',fullNoSched:'Wala pang schedule mula sa Takda.',calBtn:'Idagdag sa calendar ko',calP:n=>'Lalabas sa calendar app mo ang mga petsa ng paglilingkod mo bilang '+n+', at kusang mag-a-update kapag nagbago ang schedule.',calGoogle:'Google Calendar',calApple:'iPhone, iPad o Mac (Apple Calendar)',calCopy:'Kopyahin ang calendar link (Outlook at iba pa)',calDl:'I-download nang isang beses (.ics file, hindi mag-a-update)',calNote:'May paalala 3 araw bago ang bawat petsa sa Apple Calendar at Outlook. Sariling reminder settings ang gamit ng Google Calendar. Ilang oras bago makita ng calendar apps ang mga pagbabago.',calLocal:'Walang Team ang device na ito, kaya hindi kusang mag-a-update ang calendar. I-download ang mga petsa mo bilang file at buksan ito para maidagdag sa calendar mo.',calErr:'Hindi nagawa ang calendar link. Tingnan ang internet, o i-download nang isang beses ang mga petsa mo.',crewSvc:'Service:',crewAll:'Lahat',crewUpd:(w,b)=>'Na-update '+w+(b?' ni '+b:''),mineT:'Schedule ko',mineNext:(d,r)=>'susunod: '+d+' ('+r+')',mineWho:'Kasama ka ba sa worship schedule? Piliin ang pangalan mo para makita ang mga petsa mo.',minePick:'Piliin ang pangalan mo',mineNot:'Wala ako sa schedule',mineNone:'Wala ka pang darating na petsa.',mineWeek:'Ngayong linggo',crewYou:r=>'Ikaw: '+r,mineChange:'Hindi ikaw? Palitan',mineMore:n=>'at '+n+' pa sa Takda',songs:'Songs',sets:'Lineups',imp:'Mula sa file',team:'Team namin',search:'Hanapin ang song, artist, lyrics',newSong:'Bagong song',allKeys:'Lahat ng key',allArtists:'Lahat ng artist',allTags:'Lahat ng tag',
 sortTitle:'Title A–Z',azL:'Pumunta sa letra',sortArtist:'Artist',sortKey:'Key',sortNew:'Huling binago',noSongs:'Wala pang song. Magdagdag, o mag-import ng PDF o ChordPro files.',noMatch:'Walang tugmang song.',
 count:n=>n+' song'+(n===1?'':'s'),back:'Bumalik',edit:'I-edit',transpose:'Key',capo:'Capo',size:'Laki ng letra',cols:'Columns',auto:'Auto',chords:'Chords',lyricsOnly:'Lyrics lang',nums:'Numbers (1 4 5)',
 scroll:'Auto-scroll',full:'Full screen',addToSet:'Idagdag sa lineup',copyLyrics:'Kopyahin ang lyrics',copyChart:'Kopyahin ang chord chart',exportCho:'I-download bilang ChordPro',print:'I-print o i-save bilang PDF',dup:'Gumawa ng kopya',del:'Burahin',
 chart:'Chart',pdf:'PDF',sounds:'tunog sa',shapes:'chord shapes sa',saveKey:'Gawin itong key ng song',
 title:'Title',artist:'Artist',key:'Key',tempo:'Tempo (BPM)',time:'Time',tags:'Tags',tagsP:'hal. fast, communion, Tagalog',ccli:'CCLI song number',notes:'Notes',
 body:'Lyrics at chords',bodyH:'Isulat ang chords sa linya sa itaas ng mga salita, ang bawat chord ay nasa tapat mismo ng pantig kung saan ito tinutugtog. Isulat ang pangalan ng bahagi sa sariling linya: Verse 1, Chorus, Bridge. Puwedeng i-paste nang diretso ang song na nasa itaas ng mga salita ang chords.',
 preview:'Preview',save:'I-save',saveNext:'I-save at susunod',skipOne:'Laktawan ang song na ito',saveAll:n=>'I-save lahat ('+n+')',cancelAll:'Kanselahin lahat',cancelAllQ:n=>'Ihinto ang pag-import? Hindi isasama ang '+n+' song na hindi pa na-save.',savedN:n=>'Na-save ang '+n+' song',cancel:'Kanselahin',section:'Section',insChord:'Chord',fixChords:'Ilipat ang chords mula sa linya sa itaas',transpAll:'Palitan ang key ng chords',
 attach:'Mag-attach ng PDF',replacePdf:'Palitan ang PDF',removePdf:'Alisin ang PDF',newSet:'Bagong lineup',noSets:'Wala pang lineup. Gumawa para sa Linggo o sa susunod na cell group.',
 deckItem:'Sermon slides',deckSub:n=>n+' slides mula sa Pangaral',itemOf:(i,n)=>i+' sa '+n,deckWait:'Papunta pa sa phone na ito ang sermon slides. Tingnan ang internet; kusa itong lalabas dito.',deckMsgr:'SERMON',setName:'Pangalan ng lineup',date:'Petsa',addSongs:'Magdagdag ng songs',play:'Simulan ang worship',share:'Ipadala sa grupo',copyText:'Kopyahin bilang text para sa Messenger',moveUp:'Itaas',moveDown:'Ibaba',remove:'Alisin',
 pick:'Pumili ng songs',done:'Tapos na',songOf:(i,n)=>'Song '+i+' sa '+n,prev:'Nakaraan',next:'Susunod',fit:'Ipagkasya sa screen',
 impT:'Magdagdag ng songs mula sa file',impP:'PDF chord charts, ChordPro files (.cho, .chopro, .pro) mula sa SongBook Pro, OnSong o ibang app, text files, o backup mula sa app na ito. Kusang babasahin ang lyrics at chords at ilalagay sa editor para ma-check mo.',
 choose:'Pumili ng files',drop:'o i-drop ang files dito',pasteT:'Mag-paste ng song',pasteP:'Kopyahin ang song mula sa website, Word o Messenger (puwede ang chords sa itaas ng lyrics) at i-paste dito.',readPaste:'Basahin ang na-paste na song',
 perPage:'Maraming song sa isang file (hatiin bawat page, heading, o song number gaya ng “125. Title”)',reading:'Binabasa…',impOf:(i,n,f)=>'Na-import na song '+i+' sa '+n+' · '+f,noText:'Walang text sa PDF na ito (baka scan ito). Na-save ito bilang PDF-only song na puwede pa ring buksan at ipakita.',
 wtL:'🧭 Hakbang-hakbang na walkthroughs',wtPres:'🧭 Walkthrough: ikonekta ang Awitan sa TV ng church, hakbang-hakbang',wtHub:'🧭 Awitan walkthroughs: hakbang-hakbang para sa tungkulin mo',wtCoord:'🧭 Walkthrough: i-setup ang songbook ng team, hakbang-hakbang',wtStudy:'🧭 Walkthrough: gumawa, magpadala at mag-lead ng lineup',wtMusic:'🧭 Walkthrough para sa singers at musicians, hakbang-hakbang',wtGroup:'🧭 Walkthrough para sa cell group leaders, hakbang-hakbang',wtDoneP:'Bago sa Awitan? Sundan ito, may picture ng bawat screen:',teamGuide:'Paano gumagana ang Team: setup, lineups, livestream (gabay)',faqL:'Mga tanong (FAQ)',vidL:'▶ Video guides',teamT:'Team library',teamP:'Sa team link, iisa ang song library ng buong worship team. Lahat ng magbubukas ng link sa phone, tablet o laptop ay makakakita ng parehong songs at lineups, at makikita ng iba ang bawat pagbabago. Walang sign-up, walang password.',
 makeTeam:'Simulan ang team library namin',teamName:'Pangalan ng team',teamNameP:'hal. Zion Worship Team',copyMine:'Kopyahin sa team ang songs at lineups na nasa device na ito',
 secWorship:'Worship team',secGroups:'Small groups',secGroup1:'Small group',allSec:'Lahat',lineupFor:'Lineup para sa',
lockedSongs:'Naka-lock ang songs sa link na ito. Ang worship leader ang makakapagdagdag o makakapagbago ng songs.',lockedSet:'Lineup ito ng ibang grupo o team. Puwede mo itong tingnan, pero hindi baguhin.',notAllowed:'May changes na hindi pinapayagan sa link na ito, kaya ibinalik ang dati.',
roleAdmin:'Editor link (para sa leaders)',nameReq:'Ilagay muna ang pangalan mo. Naibabahagi lang ang changes sa team songs at lineups kapag may pangalan.',nameHeldN:n=>n+' change ang naka-save sa phone na ito pero hindi pa naibabahagi. Ilagay ang pangalan mo para maibahagi sa team.',nameHeld:'Hindi pa naibabahagi: ilagay ang pangalan mo sa Team tab para maibahagi ang changes mo sa team.',nameT:'Pangalan mo sa changes',nameP:'Kapag nagdagdag o nagbago ka ng song o lineup, makikita ng team ang "Huling binago ni" kasama ang pangalang ito. Nasa phone na ito lang ito naka-save. Gamitin ang pangalang kilala ng team mo.',nameEx:'hal. Marc (keys)',later:'Mamaya na',nameSaved:n=>'Na-save. Lalabas ang "'+n+'" sa changes mo.',madeBy:(n,r,w)=>'Ginawa ni '+n+' ('+r+')'+(w?' · '+w:''),madeByLink:(n,r,w)=>'Ginawa gamit ang '+r+(w?' · '+w:''),byShort:n=>'ni '+n,byShortLink:r=>'ginawa gamit ang '+r,lastBy:(n,r,w)=>'Huling binago ni '+n+' ('+r+') · '+w,lastByLink:(n,r,w)=>'Huling binago gamit ang '+r+' · '+w,delBy:n=>'binura ni '+n,rsAdmin:'editor link',rsTeam:'worship team link',rsGroup:g=>'small group link ng '+g,roleTeam:'Worship team link',roleGroup:'Small group link',
editorWarn:'Kaya ng editor link na baguhin ang lahat: songs, lahat ng lineups, team settings at links. Sa leaders na nag-aasikaso ng Awitan lang ito ibigay. Ibigay sa singers at musicians ang worship team link, at sa small group leaders ang link ng grupo nila.',
teamLinkP:'Para sa singers at musicians: puwedeng magdagdag at magbago ng songs at worship team lineups, pero hindi ng team settings o links.',
groupLinkP:'Para sa song leader ng small group: gumagawa ng lineups para sa grupong ito lang. Naka-lock ang songs, at lineups lang ng grupong ito ang makikita.',
roleTeamNote:'Sumali ka gamit ang worship team link. Puwede kang magbago ng songs at worship team lineups. Ang team settings at links ay inaasikaso gamit ang editor link.',
roleGroupNote:g=>'Sumali ka gamit ang small group link ng '+g+'. Puwede kang gumawa ng lineups para sa grupo ninyo. Naka-lock ang songs.',
linksT:'Team links',linksP:'Ibigay sa bawat tao ang link na may kakayahang kailangan lang niya. Puwedeng palitan o i-off ang bawat link nang hiwalay.',
makeLinkBtn:'Gawin ang link',renewLink:'Bagong link',renewQ:'Gagawa ng bagong link? Hindi na gagana ang luma, kaya ipadala ang bago.',offKeyQ:'I-off ang link na ito? Mawawalan ng access ang gumagamit nito.',
addGroup:'Magdagdag ng small group',groupName:'Pangalan ng small group',groupNameP:'hal. Cell Group Tondo (Biyernes)',noGroups:'Wala pang small group. Magdagdag ng isa para sa bawat cell group o Bible study.',
delGroup:'Burahin ang grupo',delGroupQ:g=>'Burahin ang grupong “'+g+'”? Hindi na gagana ang link nito, at mapupunta sa worship team ang lineups nito.',
keysOld:'Kailangan ng pinakabagong update ng team server para sa links na ito. Sa Cloudflare, i-paste ang bagong worker.js (tingnan ang tools/songs-api/README.md).',cardBtn:'I-save ang editor link (card)',cardT:'I-save na ang editor link',cardP:'Kontrolado ng link na ito ang buong team: songs, lineups at lahat ng ibang link. Walang account ang Awitan, kaya kapag nawala ito, hindi na ito maibabalik. I-save ang card (larawan na may link at QR code), i-print o itago sa files ng church, at huwag i-post sa public.',
cardSaved:t=>'Na-save ang editor link card '+t+'.',cardNot:'Hindi mo pa nase-save ang editor link. Kapag nawala ito, hindi na ito maibabalik.',cardSkipQ:'Hindi mo pa nase-save ang editor link. Kapag nawala ito, walang makakabawi nito. Ituloy pa rin?',
cardTitle:'Awitan editor link',cardKeep:'Itago ito nang maingat. Kahit sino ang may hawak ng link na ito ay puwedeng magbago o magbura ng lahat ng songs at links ng team. Huwag itong i-post sa public.',cardLost:'Kapag nawala ang link na ito, hindi na ito maibabalik. Itago ang card na ito kasama ng records ng church.',cardHow:'Para buksan ang team sa bagong phone o computer, i-scan ang QR code o buksan ang link.',cardDate:'Na-save',
wzInvT:'Imbitahan ang singers at musicians',wzInvP:'Ipadala sa kanila ang worship team link. Puwede silang magdagdag at magbago ng songs at worship team lineups, pero hindi ng team settings o links.',wzInvBtn:'Ipadala ang worship team link',countSets:n=>n+' lineup'+(n===1?'':'s'),perShow:'Ipakita',perAll:'Lahat',pgPrev:'Nakaraan',pgNext:'Susunod',pgOf:(a,b,n)=>a+'–'+b+' sa '+n,shareMsgAdmin:t=>'🔐 '+t+' · Awitan EDITOR link. Para lang sa leaders na nag-aasikaso ng Awitan: kaya nitong baguhin ang lahat. Huwag ipamigay.',
shareMsgTeam:t=>'🎸 '+t+' · Awitan WORSHIP TEAM link. Para sa singers at musicians: songs, chords at worship team lineups. Pakiusap, huwag i-share sa labas ng team.',
shareMsgGroup:(t,g)=>'🏠 '+t+' · Awitan SMALL GROUP link ng '+g+'. Para sa song leader ng '+g+': gumagawa ng lineups ng grupong ito. Naka-lock ang songs.',
joinedAs:(t,r)=>'Sumali ka sa '+t+' gamit ang '+r+'.',restoreAll:n=>'Ibalik lahat ('+n+')',restoredN:n=>'Naibalik ang '+n+'.',
emptyLib:'Burahin ang laman ng library',emptyLibP:'Ililipat ang lahat ng songs sa Recently deleted. Mananatili ang team, ang links at ang members. Puwedeng ibalik sa loob ng 30 araw.',emptyAlsoSets:'Burahin din ang lahat ng lineups',emptyQ:n=>'Ilipat ang lahat ng '+n+' song sa Recently deleted?',emptied:n=>'Nailipat ang '+n+' sa Recently deleted.',
delTeam:'Burahin ang team na ito',delTeamP:'Buburahin ang team sa server: lahat ng songs, lineups, PDFs at lahat ng link (editor, worship team at small groups). Hindi na ito maibabalik.',
delTeamQ1:t=>'Burahin ang team na “'+t+'” para sa lahat? Mawawala ang lahat ng songs, lineups at links nito, at hindi na ito maibabalik.',
delTeamQ2:t=>'Huling tanong. Para burahin nang tuluyan ang “'+t+'”, i-type ang DELETE sa ibaba.',delTeamType:'I-type ang DELETE',delTeamBtn:'Burahin nang tuluyan',delTeamDone:t=>'Nabura na ang team na “'+t+'”.',
dangerT:'Alisin o burahin',leaveP:'Aalisin ang team sa phone o computer na ito lang. Mananatili ang team at ang songs nito para sa iba, at gagana pa rin ang link.',toolsBtn:'Tools',playHow:'Simulan ang worship bilang…',playSing:'Singers',playSingP:'Malaki at simpleng lyrics. Puwedeng ipakita ang chords.',playBand:'Musicians',playBandP:'Lahat ng tools: key, capo, 1 4 5, chord diagrams, columns at iba pa.',newTeamOpt:'＋ Magdagdag ng ibang team…',newTeamP:'Gagawa ng team para sa ibang church? I-type ang pangalan nito sa ibaba at huwag i-check ang “Copy the songs…” para walang laman ang library. May sarili itong songs at sariling links. Lumipat sa pagitan ng mga team mo gamit ang menu sa itaas.',join:'Sumali sa team',joinP:'I-paste ang team link na ipinadala sa iyo.',teamHave:'May team na ba ang church ninyo sa Awitan (ginawa sa ibang phone o computer)? Huwag nang gumawa ng bago. Hingin ang team link, o kopyahin ito sa Team tab ng device na iyon, tapos buksan dito o i-paste sa “Sumali sa team”.',teamMine:'Nasa device na ito:',teamOpen:'Buksan',makeQ:'Gagawa ng bago at hiwalay na team library? Kung may team na ang church ninyo, i-tap ang Cancel at buksan na lang ang team link nito.',joinBtn:'Sumali',yourTeam:'Ang team link ninyo',tvBtn:'TV',tvTip:'Ipakita ang lineup na ito sa TV ng church gamit ang Awitan Presenter',presT:'Lyrics sa TV ng church',presP:'Buksan ang Awitan Presenter sa laptop na nakakabit sa TV. Ipinapakita nito sa TV ang lineups ng team at natatanggap ang bawat change na sine-save mo rito sa loob ng ilang segundo. Ipadala sa media volunteer ang link na ito. Worship team link ang dala nito, kaya kaya nitong ipakita at ayusin ang lineups pero hindi nito mababago ang team o ang links nito:',presOpen:'Buksan ang Presenter',teamWarn:'Sinumang may link na ito ay puwedeng magdagdag, magbago at magbura ng songs. Sa singers at musicians lang ito ibigay.',
 copy:'Kopyahin',copied:'Nakopya na',shareBtn:'I-share',qr:'QR code',bookT:'Song book link (basa lang)',bookP:'Lahat ng songs ninyo, lyrics lang sa simula, para sa buong church. Walang makakapagbago ng kahit ano gamit ito.',
 makeLink:'Gawin ang link',setLinks:'Lineup links',noLinks:'Wala pang lineup link. Magbukas ng lineup at i-tap ang I-share ang link.',revoke:'Itigil ang link',revokeQ:'Itigil ang link na ito? Hindi na makikita ng may hawak nito ang songs.',
 rekey:'Gumawa ng bagong team link',rekeyQ:'Gumawa ng bagong team link? Hindi na gagana ang luma, kaya ipadala ang bago sa team.',leave:'Alisin ang team sa device na ito',leaveQ:'Alisin ang team sa device na ito? Nasa team pa rin ang songs; buksan ulit ang team link para makuha ulit sila.',
 syncNow:'I-update ngayon',synced:t=>'Updated '+t,syncing:'Nagsi-sync…',offline:'Walang internet. Naka-save sa device ang changes at magsi-sync mamaya.',syncErr:'Hindi maabot ang team server. Naka-save sa device ang changes.',
 serverOff:'Hindi pa bukas ang team links. Naka-save ang songs mo sa device na ito. Puwede ka pa ring mag-share ng lineup gamit ang one-time link.',
 badLink:'Hindi na valid ang team link na ito. Hingin sa worship leader ang bagong link.',
 local:'Songs ko (device na ito)',ws:'Song library',
 liveT:'Ipadala ang lineup sa grupo',liveP:'Ipadala ang link na ito sa group chat. Bubuksan ito ng members sa phone at isi-scroll ang lyrics habang nagwo-worship. Walang app, walang sign-up.',
 liveLive:'Hindi nagbabago ang link na ito. Kapag binago mo ang lineup o isang song, makikita ito ng lahat.',
 liveOnce:'Nasa link na ito ang songs kung ano sila ngayon. Kapag binago mo ang lineup, magpadala ng bagong link.',makeOnce:'Gumawa ng one-time link',orTeam:'Para sa link na kusang nag-a-update, gumawa muna ng team link.',
 openLive:'Buksan ang link',settings:'Settings',backup:'Mag-save ng kopya (backup)',guide:'Paano gamitin',
 bkT:'Mag-save ng kopya (backup)',bkP:'I-download ang lahat ng songs at lineups sa iisang file. Itago sa Google Drive o ipadala sa sarili sa Messenger. I-restore ito sa kahit anong device.',
 bkDl:'I-download ang backup',bkPdf:'Isama ang PDFs (mas malaking file)',bkRestore:'Mag-restore mula sa backup file',bkCho:'I-download lahat bilang ChordPro (.zip)',
 restoreQ:(n,m)=>'May '+n+' songs at '+m+' lineups ang backup na ito. Idagdag sa library na ito? Papalitan lang ang song na may parehong ID kung mas bago ang nasa backup.',restored:n=>n+' na-restore.',
 theme:'Theme',light:'Maliwanag',dark:'Madilim',sys:'Kapareho ng device',font:'Font',chordColor:'Kulay ng chords',lang:'Wika',
 delQ:t=>'Burahin ang “'+t+'”?',delSetQ:t=>'Burahin ang lineup na “'+t+'”?',saved:'Na-save na',noKey:'Walang key',untitled:'Walang title',
 welcomeT:'Welcome sa Awitan',welcomeP:'Naka-save ang songs mo sa device na ito. Para iisa ang library ng worship team, gumawa ng team link. Para ipadala ang lineup sa cell group, magbukas ng lineup at i-tap ang I-share ang link.',
 welcomeGot:'Sige',samples:'May kasamang 65 classic public domain hymns na may chords, handa nang gamitin. Burahin lang ang hindi kailangan.',
 install:'I-install bilang app',offlineOk:'Gumagana kahit walang internet pagkatapos ng unang bukas.',pdfOnly:'PDF lang',openPdf:'Buksan ang PDF',pdfLoading:'Binubuksan ang PDF…',pdfMissing:'Wala pa sa device na ito ang PDF. Mag-internet para ma-download ito mula sa team.',
 tooBig:'Lampas 6 MB ang PDF na ito, kaya sa device na ito lang ito naka-save.',made:'Made by Dunong',speed:'Bilis',
 sec:{verse:'Verse',chorus:'Chorus',pre:'Pre-chorus',bridge:'Bridge',intro:'Intro',outro:'Outro',tag:'Tag',inst:'Instrumental'},
 flow:'Ayos ng song (optional)',flowP:'hal. V1 C V2 C B C C',flowH:'I-tap ang section para idagdag. Iwanang blangko para ipakita ang song kung paano ito isinulat. Inuulit ng Cx2 ang section.',repeats:'Pangalan lang ng inuulit',diag:'Diagrams',guitar:'Gitara',uke:'Ukulele',piano:'Piano',
 lead:'I-lead ang grupo',leadOn:'Ikaw ang nagli-lead. Susunod sa song at section mo ang members na may lineup link. I-tap ang pangalan ng section para ipakita ito sa kanila.',leadOff:'Tumigil na sa pag-lead.',leadNeed:'Kailangan ng team link para mag-lead.',
 follow:'Sundan ang leader',following:'Sinusundan ang worship leader',stopFollow:'Huwag nang sundan',noLeader:'Hindi nagli-lead ang leader ngayon.',
 gdocT:'Mag-import mula sa Google Docs o Google Sheets',gdocP:'I-tap ang Share at piliin ang “Anyone with the link”, tapos i-paste dito ang link. O i-download ito (Word .docx, o Excel .xlsx / .csv para sa sheet) at i-import ang file.',gdocBtn:'I-import',
 ocrLoad:'Inihahanda ang pambasa ng text (sa unang beses lang, mga 4.5 MB)…',ocrRun:p=>'Binabasa ang larawan… '+p+'%',ocrNote:'Binasa mula sa larawan. I-check ang chords at mga salita, dahil may ilang puwedeng mali ang basa.',
 shareSong:'I-share ang song',shareSongT:'I-share ang song na ito',shareSongP:'Ipadala ang link na ito sa ibang church, musician o grupo. Makikita nila ang song at puwede nila itong idagdag sa sarili nilang Awitan.',
 addLink:'Idagdag ang songs na ito sa Awitan ko',addT:'Magdagdag ng shared songs',addP:n=>'May '+n+' song'+(n===1?'':'s')+' na puwedeng idagdag. Piliin ang gusto mo sa library na ito.',addSet:'Gawin ding lineup',addBtn:'Idagdag ang songs',haveIt:'nasa songs mo na',pickAll:'Piliin lahat',pickNone:'Alisin lahat',shareCh:'I-share ang songs namin sa ibang church',shareChP:'Mag-download ng file na may lahat ng songs ninyo (walang lineups at walang team link). Ipadala ito sa ibang church sa Messenger o email. Bubuksan nila ang Awitan › From files at pipiliin ang file, tapos pipiliin nila kung aling songs ang idadagdag. I-share lang ang songs na may karapatan ang church ninyo na i-share.',shareChBtn:'I-download ang songs para sa ibang church (.json)',shareChX:'I-download bilang Excel (.xlsx)',shareFrom:t=>'Mula sa '+t,sharedBy:t=>'Ibinahagi ng '+t,
 terms:'Terms of Use',termsAgree:'Sa paggamit ng Awitan, sumasang-ayon ang church ninyo sa',termsResp:'Kayo ang magpapasya kung anong songs ang idadagdag at ishe-share, at responsibilidad ng church ninyo na may karapatan kayong gamitin ang mga ito.',
 report:'Mag-report ng problema',reportT:'Mag-report ng problema sa song na ito',reportP:'Sabihin sa amin kung ano ang mali. Puwedeng ipatanggal ng copyright owner ang song o link.',rReason:'Dahilan',rCopy:'Ako ang may copyright at gusto kong ipatanggal ito',rWrong:'Mali ang lyrics o chords',rOther:'Iba pa',rDetails:'Detalye',rContact:'Email o phone mo (optional, para makasagot kami)',rSend:'Ipadala ang report',rSent:'Salamat. Naipadala na ang report mo.',
 reportsT:'Reports',noReports:'Walang report.',rmLib:'Alisin sa library',offLink:'Patayin ang link na ito',rDone:'Tapos na',openIt:'Buksan',
 styleAbove:'Chords sa itaas ng mga salita',styleBr:'Chords sa loob ng [ ]',bodyHB:'Ilagay ang bawat chord sa loob ng [ ] bago ang pantig: [G]Amazing [C]grace. Isulat ang pangalan ng bahagi sa sariling linya: Verse 1, Chorus, Bridge.',
 mode:'Mode',simple:'Simple',full2:'Full',simpleD:'Ang buttons lang na kailangan ng karamihan. Para sa pastors at cell group leaders.',fullD:'Lahat ng tools: capo, columns, chord diagrams, ayos ng song, auto-scroll at iba pa. Para sa musicians.',moreTools:'Iba pang tools',lessTools:'Mas kaunting tools',moreDetails:'Iba pang detalye (capo, tempo, tags, ayos ng song, CCLI)',moreWays:'Iba pang paraan (Google Docs, Google Sheets, backup)',setupGuide:'Setup guide',switchFull:'Lumipat sa Full mode',switchSimple:'Lumipat sa Simple mode',
 wzSkip:'Laktawan',wzNext:'Susunod',wzBack:'Bumalik',wzStart:'Simulang gamitin ang Awitan',
 wz0T:'Welcome sa Awitan',wz0P:'Lyrics at chords para sa worship team at cell group ninyo. Libre, walang sign-up, gumagana kahit walang internet. Piliin ang wika.',
 wz1T:'Paano mo gagamitin ang Awitan?',wzRoleTeam:'Nagli-lead ako ng worship o tumutugtog sa worship team',wzRoleGroup:'Nagli-lead ako ng cell group o Bible study',wzRoleMember:'May link na ipinadala sa akin ang church',wzRoleSolo:'Para sa akin lang, o susubukan ko lang',
 wzMemT:'Buksan ang link na natanggap mo',wzMemP:'Walang kailangang i-setup ang members. I-tap lang ang link na ipinadala ng worship leader sa group chat. Kung nakopya mo ito, i-paste dito.',wzMemBtn:'Buksan ang link',
 wz2T:'Simple o Full?',wz2P:'Puwede itong palitan anumang oras sa menu (⋯).',
 wz3T:'Panatilihing ligtas at sama-sama ang songs',wz3P:'Sa team library, naka-save online ang songs ng church ninyo, kaya hindi mawawala kahit mawala ang phone, at pare-pareho ang songs ng buong team. Gumagana rin ito kahit walang internet, at nag-a-update kapag may internet.',wzName:'Pangalan ng church o grupo',wzNameP:'hal. Zion Church Worship Team',wzMake:'Simulan ang team library namin',wzHave:'May team link na ako',wzLater:'Mamaya na (sa phone na ito lang ang songs)',wzLaterNote:'Puwedeng simulan ang team library mamaya sa Team.',
 wz4T:'I-save ang editor link',wz4P:'Sa singers at musicians lang ipadala ang link na ito. Kapag binuksan nila ito, pareho na ang songs sa phones nila.',wzSend:'Ipadala sa Messenger o ibang app',
 wz5T:'Handa ka na!',wzTipGroup:'Gumawa ng lineup para sa susunod na cell group, tapos i-tap ang “Ipadala sa grupo” at ipadala ang link sa group chat.',wzTipTeam:'Idagdag ang songs: i-tap ang “+ Bagong song”, o mag-import ng PDF, Word o screenshot mula sa “Mula sa file”.',wzTipFree:'Nasa “Libreng songs” ang libreng hymns. Idagdag sila sa songs mo sa isang tap.',wzTipIos:'Sa iPhone o iPad: i-tap ang Share, tapos “Add to Home Screen”, para bumukas ang Awitan na parang app at hindi mawala ang songs.',wzTipAndroid:'Tip: sa Chrome, i-tap ang ⋮ tapos “Add to Home screen” para bumukas ang Awitan na parang app.',
 trashT:'Kamakailang binura',trashP:'Nandito ang songs at lineups na binura mo sa loob ng 30 araw. I-restore sila sa isang tap. Sa team, babalik ang song para sa lahat.',trashNone:'Walang binura sa nakaraang 30 araw.',emptyTrash:'Burahin lahat nang tuluyan',emptyTrashQ:n=>'Buburahin nang tuluyan ang '+n+' item dito? Mabubura rin sa team server ang PDFs nila. Hindi na ito maibabalik.',emptiedTrash:n=>'Nabura nang tuluyan ang '+n+'.',restore:'I-restore',restoredOne:t=>'Na-restore: '+t,daysLeft:n=>n+' araw na lang',setlistW:'Lineup',
 bkXlsx:'I-download bilang Excel / Google Sheets (.xlsx): songs at lineups',bkFiles:'Pumili ng backup file (.json, .xlsx o .csv)',restoreSets:n=>'I-restore din ang '+n+' lineup'+(n===1?'':'s'),
 remindT:'Mag-backup ng songs',remindP:n=>'May '+n+' songs ang library na ito at matagal nang hindi naba-backup. Mag-download ng backup at itago sa Google Drive o Messenger.',remindLater:'Mamaya na',
 sheetGet:'Kunin ang Google Sheet',sheetP:'Sariling kopya mo ng Awitan Library sa Google Sheets, may tab para sa songs ng church ninyo. Kusa itong nadadagdagan ng bagong library songs.',libCsv:'I-download bilang spreadsheet',
 sheetsT:'Spreadsheet (Google Sheets, Excel)',sheetsP:n=>'May '+n+' song'+(n===1?'':'s')+' sa sheet.',sheetsUpd:n=>n+' sa mga ito ay nasa library na. I-update sila mula sa sheet',bkCsv:'I-download bilang spreadsheet (.csv) para sa Google Sheets o Excel',noRows:'Walang nakitang song. Kailangan ng sheet ang column na "Title".',
 teamTab:'Team',libUpP:'Curator: i-publish ang buong Awitan song file (.json) sa Libreng songs library nang sabay-sabay.',libUpB:'I-upload ang file sa library',libUpBad:'Walang songs na mababasa ng Awitan sa file na iyan.',libUpN:n=>n+' songs sa file na ito',libUpFile:'Ayon sa nakasulat sa file',libUpProg:(a,b)=>'Pina-publish ang '+a+' sa '+b+'…',libUpDone:n=>'✓ Na-publish ang '+n+' songs.',libUpFail:n=>n+' ang hindi na-publish. Subukan ulit ang file.',lib:'Libreng songs',libT:'Libreng Songs (Awitan Library)',libP:'Libreng songs na puwedeng idagdag sa sarili mong library: public domain hymns, at songs na ibinahagi nang may pahintulot ng sumulat. Details lang ang nakalista para sa copyrighted songs.',libStats:(n,l,a)=>n+' song'+(n===1?'':'s')+' · '+l+' may lyrics · '+a+' artist'+(a===1?'':'s'),libLoad:'Kinukuha ang library…',libOff:'Hindi maabot ang library. Ang kopyang naka-save sa device na ito ang ipinapakita.',libNone:'Hindi pa bukas ang library.',
 allLangs:'Lahat ng wika',withLy:'May lyrics lang',addMine:'Idagdag sa songs ko',added:'Nasa songs ko',updMine:'I-update ang kopya ko',updAvail:'May update',openMine:'Buksan ang kopya ko',addAll:'Idagdag lahat ng songs na may lyrics',addAllQ:n=>'Idagdag ang '+n+' songs sa library na ito?',addedN:n=>n+' songs ang naidagdag.',haveAll:'Nasa Awitan mo na ang lahat ng songs na ito. Walang nadobleng song.',
 rPd:'Public domain',rOwn:'Sariling song ng church',rPerm:'May pahintulot',rDet:'Details lang',detNote:'Wala ang lyrics dahil copyrighted ang song na ito. Idagdag ang lyrics sa sarili ninyong library, sakop ng license ng church ninyo (halimbawa CCLI).',
 publish:'I-publish sa Awitan Library',unpublish:'Alisin sa Awitan Library',pubT:'I-publish sa Awitan Library',pubP:'Makikita at mada-download ng kahit sino ang songs sa library. Lyrics lang na puwedeng ibahagi ang i-publish.',rights:'Karapatan',lang2:'Wika',credit:'Credit line (optional)',creditP:'hal. Words and music by Juan dela Cruz. Used with permission.',pubOk:'Kinukumpirma kong puwedeng ibahagi sa publiko ang lyrics na ito.',published:'Na-publish sa library.',unpublished:'Inalis sa library.',teamId:'Team ID',
 shotT:'Screenshot o litrato',shotP:'Pumili ng screenshot o malinaw na litrato ng song na may chords. Puwede ring i-paste ang screenshot sa kahon sa ibaba.',many:'Maraming song sa isang file (isa bawat page, o nagsisimula ang bawat song sa heading)'}};
let LANG='en';try{LANG=localStorage.getItem('agapay-lang')||localStorage.getItem('songs-lang')||'tl';if(LANG!=='en')LANG='tl'}catch(e){}
const T=(k,...a)=>{const v=(TX[LANG][k]!==undefined?TX[LANG][k]:TX.en[k]);return typeof v==='function'?v(...a):v};



/* ---------------- recently deleted ---------------- */
function viewTrash(v){
  const L=trashed().sort((a,b)=>b[1].deletedAt-a[1].deletedAt);
  v.innerHTML=`<div class="songtop"><a class="btn ghost sm" href="#/songs">‹ ${T('songs')}</a></div><h2 class="vh">🗑 ${T('trashT')}</h2><p class="lead">${T('trashP')}</p>
  ${L.length?`<p class="row">${L.length>1?`<button class="btn ghost sm" data-all="1">↺ ${T('restoreAll',L.length)}</button>`:''}<button class="btn ghost sm danger" data-empty="1">🗑 ${T('emptyTrash')}</button></p>`:''}
  <ul class="list">${L.length?L.map(([k,x])=>{const left=Math.max(1,Math.ceil((x.deletedAt+TRASH_DAYS*864e5-now())/864e5));
    return `<li class="trow"><span class="t">${k==='set'?'📋 ':''}${esc(k==='set'?(x.name||T('setName')):(x.title||T('untitled')))}<small>${esc(k==='set'?T('setlistW')+' · '+(x.items||[]).length:x.artist||'')} · ${T('daysLeft',left)}${wsMeta().team&&x.byr?' · '+esc(T('delBy',x.by||byRole(x))):''}</small></span><button class="btn sm" data-k="${k}" data-id="${esc(x.id)}">${T('restore')}</button></li>`}).join(''):`<li class="empty">${T('trashNone')}</li>`}</ul>`;
  v.onclick=async e=>{
    if(e.target.closest('[data-empty]')){const M=L.filter(([k,x])=>k==='song'?canSongs():canSet(x));
      if(!M.length){toast(T('lockedSongs'),5000);return}
      if(!await ask(T('emptyTrashQ',M.length)))return;
      const fids=[];for(const [k,x] of M){x.purged=true;touch(k,x.id);if(k==='song'&&x.file)fids.push(x.file)}
      for(const fid of new Set(fids))dropFile(fid);
      await persistNow();toast(T('emptiedTrash',M.length),4000);render();scheduleSync();return}
    if(e.target.closest('[data-all]')){let n=0;for(const [k,x] of L){if(k==='song'?!canSongs():!canSet(x))continue;restoreItem(k,x.id);n++}
      persist();toast(T('restoredN',n));render();return}
    const b=e.target.closest('[data-k]');if(!b)return;const k=b.dataset.k,id=b.dataset.id;const x=(k==='song'?D.songs:D.sets)[id];
    if(k==='song'?lockedSongs():!canSet(x)&&(toast(T('lockedSet'),5000),1))return;
    restoreItem(k,id);if(k==='set')(x.items||[]).forEach(it=>{const sg=D.songs[it.song];if(sg&&sg.deleted)restoreItem('song',it.song)});
    toast(T('restoredOne',x.title||x.name||''));render()};
}
/* ---------------- Excel backup (songs and setlists) ---------------- */
async function exportXlsx(opt){
  opt=opt||{};/* share: songs only for another church, without song IDs (they become new songs there) and without lineups */
  await loadScript('/sermon-slides/lib/jszip.min.js');
  const X=v=>String(v==null?'':v).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g,'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  const colL=i=>{let s='';i++;while(i){const m=(i-1)%26;s=String.fromCharCode(65+m)+s;i=Math.floor((i-1)/26)}return s};
  const sheet=(rows,widths,wrapCol)=>`<?xml version="1.0" encoding="UTF-8" standalone="yes"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews><cols>${widths.map((w,i)=>`<col min="${i+1}" max="${i+1}" width="${w}" customWidth="1"/>`).join('')}</cols><sheetData>${rows.map((r,ri)=>`<row r="${ri+1}">${r.map((v,ci)=>{const ref=colL(ci)+(ri+1);const st=ri===0?' s="1"':ci===wrapCol?' s="2"':'';
      return typeof v==='number'?`<c r="${ref}"${st}><v>${v}</v></c>`:`<c r="${ref}" t="inlineStr"${st}><is><t xml:space="preserve">${X(v)}</t></is></c>`}).join('')}</row>`).join('')}</sheetData></worksheet>`;
  const songs=live(D.songs).sort(songSort);
  const songRows=[SCOLS,...songs.map(s=>[opt.share?'':s.id,s.title,s.artist,s.key,s.capo||'',s.tempo,s.time,s.tags,s.lang||'',s.ccli,s.flow||'','',C.toChordsAbove(s.body||''),s.notes,new Date(s.updated||now()).toISOString().slice(0,10)])];
  const setRows=[['Lineup','Date','Position','Song ID','Song name','Key','Note','Lineup ID']];
  if(!opt.share)for(const st of liveSets().sort((a,b)=>(b.date||'').localeCompare(a.date||'')))(st.items||[]).forEach((it,i)=>{const sg=D.songs[it.song];if(!sg||sg.deleted)return;setRows.push([st.name||'',st.date||'',i+1,it.song,sg.title,it.key||sg.key||'',it.note||'',st.id])});
  const z=new JSZip();
  z.file('[Content_Types].xml','<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/worksheets/sheet2.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/></Types>');
  z.file('_rels/.rels','<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>');
  z.file('xl/workbook.xml','<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="Songs" sheetId="1" r:id="rId1"/><sheet name="Lineups" sheetId="2" r:id="rId2"/></sheets></workbook>');
  z.file('xl/_rels/workbook.xml.rels','<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet2.xml"/><Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>');
  z.file('xl/styles.xml','<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><fonts count="3"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font><font><sz val="10"/><name val="Courier New"/></font></fonts><fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FFE3C786"/></patternFill></fill></fills><borders count="1"><border/></borders><cellStyleXfs count="1"><xf/></cellStyleXfs><cellXfs count="3"><xf/><xf fontId="1" fillId="2" applyFont="1" applyFill="1"/><xf fontId="2" applyFont="1" applyAlignment="1"><alignment wrapText="1" vertical="top"/></xf></cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>');
  z.file('xl/worksheets/sheet1.xml',sheet(songRows,[12,30,24,7,6,8,7,20,11,11,18,20,75,30,12],12));
  z.file('xl/worksheets/sheet2.xml',sheet(setRows,[26,12,9,12,30,7,24,12],-1));
  const blob=await z.generateAsync({type:'blob',mimeType:'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'});
  if(opt.share){const w=wsMeta();download('Awitan songs'+(w.team&&w.name?' - '+fileSafe(w.name):'')+'.xlsx',blob);return}
  download(fileSafe(wsName(wsMeta()))+' backup '+new Date().toISOString().slice(0,10)+'.xlsx',blob);
  D.lastBackup=now();persist();
}
/* ---------------- Awitan Library (public songs) ---------------- */
let CURATOR={};
async function checkCurator(){const w=wsMeta();if(!w.team||CURATOR[CUR]!=null)return;try{const r=await api('/api/t/'+w.team.id+'/lib');CURATOR[CUR]=!!r.curator;if(r.curator&&(route[0]==='song'||route[0]==='library'))render()}catch(e){}}
const RLBL=r=>({pd:T('rPd'),own:T('rOwn'),permission:T('rPerm'),details:T('rDet')}[r]||r);
let LIB=null,LF={q:'',key:'',artist:'',lang:'',ly:false};
try{LIB=JSON.parse(localStorage.getItem('songs-libcache')||'null')}catch(e){}
function mineFor(libId){return live(D.songs).find(s=>s.libId===libId)}
/* the public domain hymns that come with Awitan: songs/hymns.json, kept for offline use; shown in Free songs even without the server */
let HYMNS=null;
async function loadHymns(){if(HYMNS)return HYMNS;try{const r=await fetch('/songs/hymns.json');HYMNS=(await r.json()).songs||[]}catch(e){HYMNS=[]}return HYMNS}
const libAll=()=>{const m=new Map();(HYMNS||[]).forEach(x=>m.set(x.id,x));((LIB&&LIB.songs)||[]).forEach(x=>m.set(x.id,{...(m.get(x.id)||{}),...x}));return [...m.values()]};
async function seedHymns(){const H=await loadHymns();if(!H.length||CUR!=='local')return;
  const byT=new Map(live(D.songs).map(x=>[String(x.title).toLowerCase(),x]));let n=0;
  H.forEach(h=>{const ex=byT.get(h.title.toLowerCase());if(ex){if(!ex.libId){ex.libId=h.id;ex.libUpdated=h.updated;touch('song',ex.id)}}else{addFromLib(h,true);n++}});
  persist();if(route[0]==='songs'||route[0]==='library')render()}
async function loadLib(){const r=await fetch(API+'/api/lib');if(!r.ok)throw new Error('HTTP '+r.status);LIB=await r.json();try{localStorage.setItem('songs-libcache',JSON.stringify(LIB))}catch(e){}return LIB}
function viewLibrary(v){
  const seen=P.packSeen||0;
  const drawPacks=()=>{const el=$('#packs');if(el&&route[0]==='library')el.innerHTML=packsHTML(seen)};
  if(!v._pt){v._pt=1;v.addEventListener('toggle',e=>{if(e.target.matches&&e.target.matches('details.packs'))PACKSALL=e.target.open},true)}
  loadPacks(true).then(async L=>{await Promise.all(L.map(p=>packSongs(p.id).catch(()=>null)));drawPacks();
    if(L.length){P.packSeen=Math.max(...L.map(p=>p.added||0));saveP();packDot()}});
  const draw=()=>{
    if(!LIB&&!HYMNS){v.innerHTML=`<h2 class="vh">${T('libT')}</h2><p class="lead">${T('libP')}</p><p class="soft" id="lst">${T('libLoad')}</p>`;return}
    const S=libAll();
    const keys=[...new Set(S.map(s=>s.key).filter(Boolean))].sort(),arts=[...new Set(S.map(s=>s.artist).filter(Boolean))].sort(),langs=[...new Set(S.map(s=>s.lang).filter(Boolean))].sort();
    v.innerHTML=`<h2 class="vh">📚 ${T('libT')}</h2><p class="lead">${T('libP')}</p>
    <p class="libstats"><b>${T('libStats',S.length,S.filter(x=>x.lyrics||x.body).length,new Set(S.map(x=>x.artist).filter(Boolean)).size)}</b></p>
    <div id="packs">${packsHTML(seen)}</div>
    <details class="packs sheetd"><summary><span>📗 ${T('sheetT')}</span></summary><div class="packsin"><p class="soft small">${T('sheetP')}</p><div class="row"><a class="btn sm" href="${SHEET_COPY}" target="_blank" rel="noopener">${T('sheetGet')}</a><a class="btn sm ghost" href="${API}/api/lib.csv" download>${T('libCsv')} (.csv)</a></div></div></details>
    ${CURATOR[CUR]?`<div class="card"><p>📤 ${T('libUpP')}</p><button class="btn" data-act="libup">${T('libUpB')}</button></div>`:''}
    <div class="bar wrap"><input id="lq" type="search" placeholder="${esc(T('search'))}" value="${esc(LF.q)}" aria-label="${esc(T('search'))}"><button class="btn ghost" data-act="addall"${S.some(x=>x.lyrics||x.body)?'':' disabled'}>+ ${T('addAll')}</button></div>
    <div class="filters">
      <select id="lk2" aria-label="${T('key')}"><option value="">${T('allKeys')}</option>${keys.map(k=>`<option${k===LF.key?' selected':''}>${esc(k)}</option>`).join('')}</select>
      <select id="la" aria-label="${T('artist')}"><option value="">${T('allArtists')}</option>${arts.map(k=>`<option${k===LF.artist?' selected':''}>${esc(k)}</option>`).join('')}</select>
      ${langs.length?`<select id="ll" aria-label="${T('lang2')}"><option value="">${T('allLangs')}</option>${langs.map(k=>`<option${k===LF.lang?' selected':''}>${esc(k)}</option>`).join('')}</select>`:''}
      <label class="chk inl"><input type="checkbox" id="lly"${LF.ly?' checked':''}> ${T('withLy')}</label><span class="soft" id="lcnt"></span>
    </div><ul class="list" id="ll2"></ul><p class="soft" id="lst"></p>`;
    const list=()=>{const q=LF.q.toLowerCase().trim();
      let L=S.filter(s=>(!LF.key||s.key===LF.key)&&(!LF.artist||s.artist===LF.artist)&&(!LF.lang||s.lang===LF.lang)&&(!LF.ly||s.lyrics||s.body)&&(!q||(s.title+' '+s.artist+' '+s.tags).toLowerCase().includes(q))).sort(songSort);
      $('#lcnt').textContent=T('count',L.length);
      $('#ll2').innerHTML=L.length?L.map(s=>{const m=mineFor(s.id);const st=m?(s.updated>(m.libUpdated||0)?`<span class="lb up">${T('updAvail')}</span>`:`<span class="lb ok">✓</span>`):'';
        return `<li><a href="#/lib/${esc(s.id)}"><span class="t">${esc(s.title)}</span><span class="a">${esc(s.artist||'')}${s.lyrics||s.body?'':' · '+T('rDet')}</span><span class="pdfb">${st||esc(s.lang||'')}</span><span class="k">${esc(s.key||'')}</span></a></li>`}).join(''):`<li class="empty">${S.length?T('noMatch'):T('libNone')}</li>`};
    list();
    $('#lq').oninput=e=>{LF.q=e.target.value;list()};$('#lk2').onchange=e=>{LF.key=e.target.value;list()};$('#la').onchange=e=>{LF.artist=e.target.value;list()};
    if($('#ll'))$('#ll').onchange=e=>{LF.lang=e.target.value;list()};$('#lly').onchange=e=>{LF.ly=e.target.checked;list()};
  };
  draw();
  loadHymns().then(()=>{if(route[0]==='library')draw()});
  loadLib().then(()=>{if(route[0]==='library')draw()}).catch(()=>{const el=$('#lst');if(el&&!(HYMNS&&HYMNS.length))el.textContent=LIB?T('libOff'):T('libNone')});
  checkCurator();
  v.onclick=async e=>{
    const pk=e.target.closest('[data-pk]');if(pk){const id=pk.closest('[data-pack]').dataset.pack,L=PACKSONGS[id];if(!L)return;const st=packState(L);
      if(pk.dataset.pk==='see'){PACKOPEN[id]=!PACKOPEN[id];drawPacks();return}
      if(pk.dataset.pk==='add'){if(st.add.length>5&&!await ask(T('addAllQ',st.add.length)))return;st.add.forEach(x=>addFromLib(x,true));persist();scheduleSync();toast(T('addedN',st.add.length));drawPacks();draw();return}
      if(pk.dataset.pk==='upd'){if(!await ask(T('packUpdQ',st.upd.length)))return;st.upd.forEach(x=>addFromLib(x,true));persist();scheduleSync();toast(T('packUpdDone',st.upd.length));drawPacks();draw();return}}
    if(e.target.closest('[data-act=libup]')){libUpload(()=>{LIB=null;loadLib().then(()=>{if(route[0]==='library')draw()}).catch(()=>{})});return}
    const b=e.target.closest('[data-act=addall]');if(!b)return;
    try{await loadHymns();let srv=[];try{const r=await fetch(API+'/api/lib/all');if(r.ok)srv=(await r.json()).songs||[]}catch(e){}
      const m=new Map();HYMNS.forEach(x=>m.set(x.id,x));srv.forEach(x=>m.set(x.id,x));const todo=[...m.values()].filter(x=>!mineFor(x.id)&&(x.body||x.rights==='details'));
      if(!todo.length){toast(T('addedN',0));return}if(!await ask(T('addAllQ',todo.length)))return;
      todo.forEach(x=>addFromLib(x,true));persist();scheduleSync();toast(T('addedN',todo.length));draw()}catch(err){toast(T('libOff'))}};
}
/* curator only: publish a whole Awitan file (.json) to the Free songs library at once */
function libUpload(done){
  const inp=document.createElement('input');inp.type='file';inp.accept='.json,application/json';
  inp.onchange=async()=>{const f=inp.files[0];if(!f)return;let j;try{j=JSON.parse(await f.text())}catch(e){toast(T('libUpBad'),5000);return}
    let L=Array.isArray(j.songs)?j.songs:(j.songs&&typeof j.songs==='object')?Object.values(j.songs):(j.data&&j.data.songs)?Object.values(j.data.songs):[];
    L=L.filter(x=>x&&!x.deleted&&String(x.title||'').trim());if(!L.length){toast(T('libUpBad'),5000);return}
    const slug=t=>String(t).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,34);
    modal(`<h2>📤 ${T('libUpB')}</h2><p><b>${T('libUpN',L.length)}</b> · ${esc(f.name)}</p>
      <ul class="list" style="max-height:30vh;overflow:auto">${L.map(x=>`<li><span class="t">${esc(x.title)}</span><span class="a">${esc(x.artist||'')}</span></li>`).join('')}</ul>
      <label>${T('rights')}<select id="ur"><option value="file">${T('libUpFile')}</option>${['pd','own','permission','details'].map(r=>`<option value="${r}">${RLBL(r)}</option>`).join('')}</select></label>
      <label>${T('lang2')}<select id="ul"><option value="file">${T('libUpFile')}</option>${['English','Tagalog','Taglish','Cebuano','Ilocano','Other'].map(l=>`<option>${l}</option>`).join('')}</select></label>
      <label class="chk" id="uokl"><input type="checkbox" id="uok"> ${T('pubOk')}</label><p class="soft" id="ust"></p>
      <div class="row end"><button class="btn ghost" data-a="no">${T('cancel')}</button><button class="btn" data-a="yes">${T('publish')}</button></div>`);
    let busy=false;
    $('#dlg-in').onclick=async e=>{const a=e.target.closest('[data-a]');if(!a||busy)return;if(a.dataset.a==='no'){closeModal();return}
      if(!$('#uok').checked){$('#uokl').classList.add('need');return}
      busy=true;a.disabled=true;const R=$('#ur').value,Lg=$('#ul').value,w=wsMeta();let ok=0,bad=[];
      for(const x of L){const rights=R==='file'?(['pd','own','permission','details'].includes(x.rights)?x.rights:'details'):R;
        const lid=String(x.libId||x.lid||('lib-'+slug(x.title)+(x.artist?'-'+slug(x.artist).slice(0,12):''))).replace(/[^A-Za-z0-9_-]/g,'').slice(0,40);
        try{await api('/api/t/'+w.team.id+'/lib',{method:'POST',body:{song:{...x,id:lid},rights,lang:Lg==='file'?(x.lang||''):Lg,credit:x.credit||''}});ok++}catch(err){bad.push(x.title)}
        $('#ust').textContent=T('libUpProg',ok+bad.length,L.length)}
      closeModal();toast(T('libUpDone',ok)+(bad.length?' '+T('libUpFail',bad.length):''),7000);done&&done()};
  };inp.click();
}
/* ---------- song packs: sets of songs we add from time to time (songs/packs/, built by tools/packs/build_packs.py) ---------- */
let PACKS=null,PACKSONGS={},PACKOPEN={},PACKSALL=false;
async function loadPacks(force){if(PACKS&&!force)return PACKS;try{const r=await fetch('/songs/packs/index.json',{cache:'no-cache'});PACKS=(await r.json()).packs||[]}catch(e){PACKS=PACKS||[]}packDot();return PACKS}
async function packSongs(id){if(PACKSONGS[id])return PACKSONGS[id];const r=await fetch('/songs/packs/'+encodeURIComponent(id)+'.json',{cache:'no-cache'});if(!r.ok)throw new Error('HTTP '+r.status);return PACKSONGS[id]=(await r.json()).songs||[]}
const packKey=x=>((x.title||'')+'|'+(x.artist||'')).toLowerCase().replace(/[^\p{L}\p{N}|]+/gu,'');
/* where each pack song stands in this library: new to it, already here, or here with a newer version in the pack */
function packState(L){const byT=new Map(live(D.songs).map(x=>[packKey(x),x]));const add=[],upd=[],have=[];
  L.forEach(x=>{const m=mineFor(x.id)||byT.get(packKey(x));if(!m)add.push(x);else if(m.libId===x.id&&x.updated>(m.libUpdated||0))upd.push(x);else have.push(x)});return {add,upd,have}}
const packNew=p=>(p.added||0)>(P.packSeen||0);
function packDot(){const t=$('.tabs a[data-tab=library]');if(t)t.classList.toggle('dot',!!(PACKS&&PACKS.some(packNew)))}
function packsHTML(seen){if(!PACKS||!PACKS.length)return'';
  const nNew=PACKS.filter(p=>(p.added||0)>(seen||0)).length;
  return `<details class="packs"${PACKSALL?' open':''}><summary><span>📦 ${T('packsT')}</span><span class="soft small">${PACKS.length}</span>${nNew?`<span class="lb up">${T('packNew')}</span>`:''}</summary><div class="packsin"><p class="soft small">${T('packsP')}</p>${PACKS.map(p=>{const L=PACKSONGS[p.id],st=L&&packState(L);
    const tl=LANG==='tl',title=tl&&p.title_tl||p.title,desc=tl&&p.desc_tl||p.desc,isNew=(p.added||0)>(seen||0);
    return `<div class="card pack" data-pack="${esc(p.id)}"><div class="row"><b>${esc(title)}</b>${isNew?` <span class="lb up">${T('packNew')}</span>`:''}<div class="sp"></div><span class="soft small">${T('count',p.count)}</span></div>
      <p class="soft small">${esc(desc||'')}</p>
      ${!st?`<p class="soft small">${T('libLoad')}</p>`:`<p class="small">${st.add.length?esc(T('packAddN',st.add.length)):st.upd.length?'':'✓ '+esc(T('packAll'))}${st.upd.length?(st.add.length?' · ':'')+esc(T('packUpdN',st.upd.length)):''}</p>
      <div class="row">${canSongs()?(st.add.length?`<button class="btn sm" data-pk="add">+ ${T('packAddB',st.add.length)}</button>`:'')+(st.upd.length?`<button class="btn sm ghost" data-pk="upd">↻ ${T('packUpdB',st.upd.length)}</button>`:''):(st.add.length||st.upd.length?`<span class="soft small">🔒 ${T('lockedSongs')}</span>`:'')}
        <button class="btn sm ghost" data-pk="see">${PACKOPEN[p.id]?T('packHide'):T('packSee')}</button></div>
      ${PACKOPEN[p.id]?`<ul class="list packl">${L.map(x=>{const m=mineFor(x.id);const have=m||st.have.includes(x)||st.upd.includes(x);return `<li><a href="#/lib/${esc(x.id)}"><span class="t">${esc(x.title)}</span><span class="a">${esc(x.artist||'')}</span><span class="pdfb">${have?'<span class="lb ok">✓</span>':''}</span><span class="k">${esc(x.key||'')}</span></a></li>`}).join('')}</ul>`:''}`}
    </div>`}).join('')}</div></details>`}
function addFromLib(x,quiet){
  if(lockedSongs())return null;
  const ex=mineFor(x.id);const id=ex?ex.id:uid();
  const song={...(ex||{}),id,title:x.title||'',artist:x.artist||'',key:x.key||'',capo:+x.capo||0,tempo:x.tempo||'',time:x.time||'',tags:x.tags||'',ccli:x.ccli||'',flow:x.flow||'',
    body:x.rights==='details'?(ex&&ex.body||''):(x.body||''),notes:[x.rights==='details'?'':(x.notes||''),x.credit||''].filter(Boolean).join('\n'),file:ex&&ex.file||'',libId:x.id,libUpdated:x.updated,created:ex?ex.created:now()};
  D.songs[id]=song;touch('song',id);if(!quiet)toast('✓ '+song.title);return id;
}
async function viewLibSong(v,lid){
  v.innerHTML=`<div class="songtop"><a class="btn ghost sm" href="#/library">‹ ${T('libT')}</a></div><p class="soft">${T('libLoad')}</p>`;
  let x=(await loadHymns()).find(h=>h.id===lid);
  if(!x&&PACKS)for(const p of PACKS){const L=PACKSONGS[p.id]||await packSongs(p.id).catch(()=>[]);x=L.find(h=>h.id===lid);if(x)break}
  if(!x)try{const r=await fetch(API+'/api/lib/'+encodeURIComponent(lid));if(!r.ok)throw 0;x=await r.json()}catch(e){v.innerHTML=`<div class="songtop"><a class="btn ghost sm" href="#/library">‹ ${T('libT')}</a></div><p class="soft">${T('libOff')}</p>`;return}
  if(route[0]!=='lib'||route[1]!==lid)return;
  const draw=()=>{const m=mineFor(x.id);
    v.innerHTML=`<div class="songtop"><a class="btn ghost sm" href="#/library">‹ ${T('libT')}</a><div class="sp"></div>
      ${m?`<a class="btn ghost sm" href="#/song/${m.id}">${T('openMine')}</a>${x.updated>(m.libUpdated||0)?`<button class="btn sm" data-act="add">${T('updMine')}</button>`:`<span class="lb ok">✓ ${T('added')}</span>`}`:`<button class="btn sm" data-act="add">+ ${T('addMine')}</button>`}</div>
      <p class="rights"><span class="lb">${esc(RLBL(x.rights))}</span>${x.lang?` <span class="lb">${esc(x.lang)}</span>`:''}${x.ccli?` <span class="soft">CCLI ${esc(x.ccli)}</span>`:''}</p>
      ${x.credit?`<p class="soft">${esc(x.credit)}</p>`:''}
      <article class="song ${colsClass()}" id="song">${sheetHTML({...x,body:x.body||''},0,+x.capo||0)}${x.rights==='details'?`<p class="warn">${T('detNote')}</p>`:''}</article>
      <p><button class="btn ghost sm" data-act="report">⚑ ${T('report')}</button></p>`};
  draw();
  v.onclick=e=>{if(e.target.closest('[data-act=add]')){addFromLib(x);draw()}if(e.target.closest('[data-act=report]'))reportDialog('lib',x.id)};
}
function publishDialog(id){
  const s=D.songs[id];const w=wsMeta();
  modal(`<h2>📚 ${T('pubT')}</h2><p>${T('pubP')}</p><p><b>${esc(s.title)}</b>${s.artist?' · '+esc(s.artist):''}</p>
    <label>${T('rights')}<select id="pr">${['pd','own','permission','details'].map(r=>`<option value="${r}">${RLBL(r)}</option>`).join('')}</select></label>
    <label>${T('lang2')}<select id="pl2">${['English','Tagalog','Taglish','Cebuano','Ilocano','Other'].map(l=>`<option>${l}</option>`).join('')}</select></label>
    <label>${T('credit')}<input id="pc" placeholder="${esc(T('creditP'))}" maxlength="300"></label>
    <label class="chk" id="pokl"><input type="checkbox" id="pok"> ${T('pubOk')}</label>
    <p class="soft" id="pnote"></p><p class="soft small">${T('termsResp')} <a href="/songs/terms/" target="_blank">${T('terms')}</a></p>
    <div class="row end"><button class="btn ghost" data-a="no">${T('cancel')}</button><button class="btn" data-a="yes">${T('publish')}</button></div>`);
  const upd=()=>{const det=$('#pr').value==='details';$('#pokl').hidden=det;$('#pnote').textContent=det?T('detNote'):''};$('#pr').onchange=upd;upd();
  $('#dlg-in').onclick=async e=>{const a=e.target.closest('[data-a]');if(!a)return;if(a.dataset.a==='no'){closeModal();return}
    const rights=$('#pr').value;if(rights!=='details'&&!$('#pok').checked){$('#pokl').classList.add('need');return}
    try{const lid=s.libId||s.id;await api('/api/t/'+w.team.id+'/lib',{method:'POST',body:{song:{...s,id:lid},rights,lang:$('#pl2').value,credit:$('#pc').value}});
      s.libId=lid;s.libPub=true;touch('song',id);closeModal();toast(T('published'));LIB=null;render()}catch(err){toast(err.message,6000)}};
}

/* ---------------- first-time setup guide ---------------- */
function setupWizard(){
  let step=0,role='team',made=null;const box=document.createElement('div');box.className='wz';box.setAttribute('role','dialog');box.setAttribute('aria-modal','true');document.body.appendChild(box);
  document.body.classList.add('wzon');
  const ios=/iPhone|iPad|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1),standalone=matchMedia('(display-mode: standalone)').matches||navigator.standalone;
  const finish=()=>{P.setupDone=1;P.welcome=false;saveP();box.remove();document.body.classList.remove('wzon');try{navigator.storage&&navigator.storage.persist&&navigator.storage.persist()}catch(e){}
    renderHeader();go(role==='group'?'#/sets':'#/songs');render()};
  const steps=['lang','role','mode','team','invite','done'];
  const dots=()=>`<div class="wzdots">${[0,1,2,3,4].map(i=>`<span${i<=Math.min(step,4)?' class="on"':''}></span>`).join('')}</div>`;
  const nav=(next=true,back=true)=>`<div class="wznav">${back&&step>0?`<button class="btn ghost" data-w="back">‹ ${T('wzBack')}</button>`:'<span></span>'}${next?`<button class="btn" data-w="next">${T('wzNext')} ›</button>`:''}</div>`;
  const draw=()=>{const k=steps[step];let h='';
    if(k==='lang')h=`<div class="wzlogo"><svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#2b2414"/><path d="M12 22.5V9l11-2.5v13" fill="none" stroke="#e3c786" stroke-width="2.4" stroke-linejoin="round"/><circle cx="9.5" cy="22.5" r="3" fill="#e3c786"/><circle cx="20.5" cy="20" r="3" fill="#e3c786"/></svg></div>
      <h1>${T('wz0T')}</h1><p>${T('wz0P')}</p><div class="wzopts two"><button class="wzopt${LANG==='tl'?' sel':''}" data-lang="tl"><b>Tagalog</b></button><button class="wzopt${LANG==='en'?' sel':''}" data-lang="en"><b>English</b></button></div>${nav(true,false)}`;
    if(k==='role')h=`${dots()}<h1>${T('wz1T')}</h1><div class="wzopts">${[['team','🎸',T('wzRoleTeam')],['group','🙏',T('wzRoleGroup')],['member','📱',T('wzRoleMember')],['solo','🎵',T('wzRoleSolo')]].map(([r,ic,t])=>`<button class="wzopt${role===r?' sel':''}" data-role="${r}"><span class="ic">${ic}</span><b>${esc(t)}</b></button>`).join('')}</div>${nav()}`;
    if(k==='member')h=`${dots()}<h1>${T('wzMemT')}</h1><p>${T('wzMemP')}</p><input id="wzl" type="url" placeholder="https://agapay.dunong.org/songs/…"><div class="wznav"><button class="btn ghost" data-w="back">‹ ${T('wzBack')}</button><button class="btn" data-w="openlink">${T('wzMemBtn')}</button></div><p><button class="lnk" data-w="finish">${T('wzSkip')}</button></p>`;
    if(k==='mode')h=`${dots()}<h1>${T('wz2T')}</h1><div class="wzopts">${[['simple',T('simple'),T('simpleD')],['full',T('full2'),T('fullD')]].map(([m,t,d])=>`<button class="wzopt${P.mode===m?' sel':''}" data-mode="${m}"><b>${t}${m==='simple'?' ✓':''}</b><span>${d}</span></button>`).join('')}</div><p class="soft">${T('wz2P')}</p>${nav()}`;
    if(k==='team')h=`${dots()}<h1>${T('wz3T')}</h1><p>${T('wz3P')}</p>
      <label>${T('wzName')}<input id="wzn" maxlength="80" placeholder="${esc(T('wzNameP'))}"></label>
      <p><button class="btn wide" data-w="make">${T('wzMake')}</button></p><p id="wzst" class="soft" aria-live="polite"></p>
      <details class="moredet"><summary>${T('wzHave')}</summary><div class="linkbox"><input id="wzj" placeholder="${SITE}/songs/#join=…"><button class="btn ghost" data-w="join">${T('joinBtn')}</button></div></details>
      <div class="wznav"><button class="btn ghost" data-w="back">‹ ${T('wzBack')}</button><button class="lnk" data-w="later">${T('wzLater')}</button></div>`;
    if(k==='invite'){const w0=wsMeta();h=`${dots()}<h1>🔐 ${T('wz4T')}</h1><p>${T('cardP')}</p>
      <p><button class="btn wide" data-w="card">💾 ${T('cardBtn')}</button></p>${w0.cardSaved?`<p class="soft">✓ ${T('cardSaved','')}</p>`:''}
      <h2 class="wzsub">${T('wzInvT')}</h2><p>${T('wzInvP')}</p><p><button class="btn ghost wide" data-w="send">📤 ${T('wzInvBtn')}</button></p>${nav(true,false)}`}
    if(k==='done'){const tips=[role==='group'?T('wzTipGroup'):T('wzTipTeam'),T('wzTipFree')];if(!standalone)tips.push(ios?T('wzTipIos'):T('wzTipAndroid'));if(!made&&!wsMeta().team)tips.push(T('wzLaterNote'));
      h=`<div class="wzlogo big">🎉</div><h1>${T('wz5T')}</h1><ul class="wztips">${tips.map(t=>`<li>${esc(t)}</li>`).join('')}</ul><p class="soft">${T('wtDoneP')}</p>${(k=>wtBox(k,k?{coord:'wtCoord',music:'wtMusic',group:'wtGroup'}[k]:'wtHub'))(role==='team'?'coord':role==='group'?'group':role==='member'?'music':'')}<p><button class="btn wide" data-w="finish">${T('wzStart')}</button></p>`}
    box.innerHTML=`<div class="wzcard">${k!=='done'?`<button class="wzskip lnk" data-w="finish">${T('wzSkip')}</button>`:''}${h}</div>`;
    const f=$('input',box);if(f&&k!=='invite')setTimeout(()=>f.focus(),60);
  };
  box.onclick=async e=>{const b=e.target.closest('button');if(!b)return;
    if(b.dataset.lang){setLang(b.dataset.lang);draw();return}
    if(b.dataset.role){role=b.dataset.role;draw();return}
    if(b.dataset.mode){P.mode=b.dataset.mode;saveP();draw();return}
    const w=b.dataset.w;
    if(w==='finish')return finish();
    if(w==='back'){step=steps[step]==='member'?1:Math.max(0,step-1);if(steps[step]==='invite')step--;draw();return}
    if(w==='next'&&steps[step]==='invite'&&!wsMeta().cardSaved&&!await ask(T('cardSkipQ')))return;
    if(w==='next'){if(steps[step]==='role'&&role==='member'){steps.splice(2,0,'member');step=2;draw();steps.splice(2,1);return}
      step++;if(steps[step]==='team'&&wsMeta().team)step+=2;if(steps[step]==='invite'&&!made)step++;draw();return}
    if(w==='openlink'){const u=($('#wzl')||{}).value||'';const m=/join=([A-Za-z0-9]+\.[A-Za-z0-9]+)/.exec(u);
      if(m){finish();joinFromHash(m[1]);return}if(/\/songs\/live\//.test(u)){location.href=u.replace(/^https?:\/\/[^/]+/,'');return}toast(T('badLink'));return}
    if(w==='later'){step=steps.indexOf('done');draw();return}
    if(w==='join'){const m=/join=([A-Za-z0-9]+\.[A-Za-z0-9]+)/.exec($('#wzj').value);if(!m){toast(T('badLink'));return}await joinFromHash(m[1]);step=steps.indexOf('done');draw();return}
    if(w==='make'){const name=$('#wzn').value.trim();if(!name){$('#wzn').focus();return}$('#wzst').textContent='…';b.disabled=true;
      try{const r=await api('/api/teams',{method:'POST',body:{name},noAuth:true});await persistNow();
        const copy=JSON.parse(JSON.stringify(D));const nw={id:'t-'+r.id,name:r.name,team:{id:r.id,key:r.key}};WSL.push(nw);CUR=nw.id;saveWSL();
        D={songs:{},sets:{},files:{},groups:{},decks:{},scheds:{},meta:{},cursor:0,dirty:{},synced:0,_ws:nw.id};
        for(const k2 of ['songs','sets','files'])for(const [id,x] of Object.entries(copy[k2])){if(x.deleted)continue;D[k2][id]={...x,updated:now()};if(k2==='files')D[k2][id].up=false;D.dirty[(k2==='songs'?'song':k2==='sets'?'set':'file')+':'+id]=1}
        await persistNow();made=nw;sync();step=steps.indexOf('invite');draw()}
      catch(err){b.disabled=false;$('#wzst').textContent=/fetch|network|Failed/i.test(err.message)?T('serverOff'):err.message}return}
    if(w==='copy'){copyText(teamLink(wsMeta()));return}
    if(w==='card'){await saveEditorCard();draw();return}
    /* singers and musicians get the worship team link, not the editor link */
    if(w==='send'){const w0=wsMeta();let link='';
      try{const ks=(await api('/api/t/'+w0.team.id+'/keys')).keys||[];let k=ks.find(x=>x.role==='team');
        if(!k)k=await api('/api/t/'+w0.team.id+'/keys',{method:'POST',body:{role:'team',grp:''}});link=linkFor(w0.team.id,k.key,'team')}
      catch(e){toast(T('keysOld'),6000);return}
      shareLink(link,(w0.name||'Awitan')+' · '+T('roleTeam'),T('shareMsgTeam',w0.name||'Awitan'));return}
  };
  draw();
}
/* ---------------- settings ---------------- */
const PKEY='songs-prefs';
let P={chordStyle:'above',mode:'simple',size:20,cols:'auto',chords:true,nums:false,compact:false,diag:false,inst:'guitar',theme:'sys',font:'sans',chordColor:'#b5501b',welcome:true,speed:30,fit:false,sort:'title'};
try{Object.assign(P,JSON.parse(localStorage.getItem(PKEY)||'{}'))}catch(e){}
const saveP=()=>{try{localStorage.setItem(PKEY,JSON.stringify(P))}catch(e){}};
/* lyrics fonts (all kept on this website, so they also work offline) */
const FONTS=[['sans','Outfit (default)'],['rounded','Nunito (rounded, friendly)'],['clean','Source Sans (clean, very easy to read)'],['modern','Montserrat (modern, bold)'],['serif','Lora (classic serif)'],['book','Merriweather (hymnbook serif)'],['narrow','Oswald (narrow, fits more words)'],['mono','Monospace (chord-sheet style)']];
const FONTCSS={sans:"Outfit,system-ui,sans-serif",rounded:"Nunito,Outfit,sans-serif",clean:"'Source Sans 3',Outfit,sans-serif",modern:"Montserrat,Outfit,sans-serif",serif:"Lora,Georgia,serif",book:"Merriweather,Lora,serif",narrow:"Oswald,'Arial Narrow',sans-serif",mono:"ui-monospace,Menlo,Consolas,monospace"};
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
/* one person can hold two links of the same team (worship team + their small group): each is its own library, named by its role */
const wsName=w=>{if(w.id==='local')return T('local');const n=w.name||'Team';
  if(!w.team||WSL.filter(x=>x.team&&x.team.id===w.team.id).length<2)return n;
  const r=w.team.role||'admin';return n+' · '+(r==='group'?(w.team.grpName||T('roleGroup')):r==='team'?T('secWorship'):T('roleAdmin').replace(/\s*\(.*\)/,''))};
async function loadWS(){
  if(D&&D._ws)await idb.put('data',D._ws,D).catch(()=>{});
  const id=CUR;
  const nd=await idb.get('data',id).catch(()=>null)||{songs:{},sets:{},files:{},groups:{},decks:{},scheds:{},cursor:0,dirty:{},synced:0,deckPull:1,schedPull:1};
  nd._ws=id;D=nd;
  for(const k of ['songs','sets','files','groups','decks','scheds','dirty','meta'])D[k]=D[k]||{};
  /* worker schedules from Takda are new: get the team's items once more so ones already sent show up */
  if(!D.schedPull){D.schedPull=1;if(id!=='local')D.cursor=0}
  /* sermon slides used to be skipped here: get the team's items once more so the ones already sent show up */
  if(!D.deckPull){D.deckPull=1;if(id!=='local')D.cursor=0}
  if(CUR==='local'&&!localStorage.getItem('songs-seeded')){seed();localStorage.setItem('songs-seeded','1');persist();setTimeout(seedHymns,0)}
}
const persist=debounce(()=>{if(D)idb.put('data',D._ws,D).catch(e=>console.warn(e))},300);
function persistNow(){return D?idb.put('data',D._ws,D):Promise.resolve()}
const collOf=kind=>kind==='team'?D.meta:kind==='song'?D.songs:kind==='set'?D.sets:kind==='grp'?D.groups:kind==='file'?D.files:kind==='deck'?D.decks:kind==='sched'?D.scheds:null;
/* sermon slides kept for reading on the phone: no background picture, and only what the reading view needs */
const slimDeck=d=>d?{id:d.id,type:d.type||'',title:d.title||'',spk:d.spk||'',date:d.date||'',slides:d.slides||[],deleted:d.deleted}:d;
/* lineup rows that are not songs: sermon slides from Pangaral, or an announcement, countdown or picture from the Presenter */
const dIcon=(d,it)=>{const t=(d&&d.type)||(it&&it.t)||'';return t==='ann'?'📢':t==='cd'?'⏱':t==='pic'?'🖼':'📖'};
/* ---------- who may change what: editor link (admin), worship team link (team), small group link (group) ---------- */
const WTK={coord:'team-coordinator',study:'bible-study-leader',music:'musician',group:'cell-group-leader'};
const wtURL=k=>`/guides/${LANG==='tl'?'':'en/'}awitan-walkthrough${k?'-'+WTK[k]:'s'}/`;
const wtBox=(k,lab)=>`<p class="wtbox"><a href="${wtURL(k)}" target="_blank" rel="noopener">${T(lab||'wtHub')} ›</a></p>`;
const ROLE=()=>{const w=wsMeta();return w&&w.team&&w.team.role||'admin'};
const MYGRP=()=>{const w=wsMeta();return w&&w.team&&w.team.grp||''};
const canSongs=()=>ROLE()!=='group';
const canAdmin=()=>ROLE()==='admin';
const canSet=S=>{const r=ROLE(),g=(S&&S.grp)||'';return r==='admin'||(r==='team'&&!g)||(r==='group'&&g===MYGRP())};
const grpName=g=>g?((D.groups[g]&&!D.groups[g].deleted&&D.groups[g].name)||T('secGroup1')):T('secWorship');
function lockedSongs(){if(canSongs())return false;toast(T('lockedSongs'),5000);return true}
function touch(kind,id){const coll=collOf(kind);if(coll[id]){coll[id].updated=now();stampBy(kind,coll[id])}D.dirty[kind+':'+id]=1;persist();scheduleSync()}
function removeItem(kind,id){const coll=collOf(kind);if(coll[id]){const t=now();coll[id]=kind==='file'?{id,deleted:true,updated:t}:{...coll[id],deleted:true,deletedAt:t,updated:t};stampBy(kind,coll[id]);delete coll[id].up}D.dirty[kind+':'+id]=1;persist();scheduleSync()}
function restoreItem(kind,id){const coll=kind==='song'?D.songs:D.sets;const x=coll[id];if(!x)return;delete x.deleted;delete x.deletedAt;delete x.purged;touch(kind,id)}
/* PDFs: is this PDF still used by a song (not deleted, or in Recently deleted), or by a song in a lineup? */
function fileUsed(fid,exceptSong){if(!fid)return false;
  for(const s of Object.values(D.songs)){if(!s||s.id===exceptSong||s.file!==fid)continue;if(!s.deleted||(!s.purged&&s.deletedAt&&now()-s.deletedAt<TRASH_DAYS*864e5))return true}
  for(const st of live(D.sets))for(const it of st.items||[]){const s=D.songs[it.song];if(s&&s.id!==exceptSong&&s.file===fid)return true}
  return false}
/* remove a PDF no song uses: from this device, and from the team server after the next sync (so the song change gets there first) */
function dropFile(fid,exceptSong){if(!fid||fileUsed(fid,exceptSong))return;removeItem('file',fid);idb.del('blobs',fid).catch(()=>{});
  if(wsMeta().team){D.dropQ=[...new Set([...(D.dropQ||[]),fid])];persist()}}
async function dropFiles(){const w=wsMeta();if(!w.team||!D.dropQ||!D.dropQ.length||ROLE()==='group')return;
  for(const fid of D.dropQ.slice()){
    /* a "still in use" answer or an error: leave it, the weekly clean-up on the server checks it again */
    await api('/api/t/'+w.team.id+'/f/'+fid+'/0',{method:'DELETE'}).catch(()=>{});
    D.dropQ=D.dropQ.filter(x=>x!==fid)}
  persist()}
const TRASH_DAYS=30;
/* "last changed by": each phone signs its changes to team songs and lineups with a name and the kind of link it used */
function stampBy(kind,x){if(kind!=='song'&&kind!=='set')return;const w=wsMeta();if(!w||!w.team)return;
  x.by=(P.myName||'').slice(0,40);x.byr=ROLE();if(kind==='set'&&x.cbyd&&x.cbyd===P.dev&&!x.cby&&P.myName)x.cby=P.myName.slice(0,40);if(ROLE()==='group')x.byg=MYGRP();else delete x.byg;
  /* a name is required: without one, the change stays on this phone (held) and is shared with the team once a name is added */
  if(!P.myName){D.hold=D.hold||{};D.hold[kind+':'+x.id]=1;setTimeout(()=>{if(!$('#dlg').open&&!P.myName)askName(true)},400)}}
/* held changes go out once there is a name: stamp the name on them, then sync */
function releaseHold(){if(!P.myName||!D||!D.hold)return;const n=P.myName.slice(0,40);
  for(const k of Object.keys(D.hold)){const [kind,id]=k.split(':');const it=(collOf(kind)||{})[id];
    if(it){it.by=n;if(kind==='set'&&it.cbyd===P.dev&&!it.cby)it.cby=n;D.dirty[k]=1}}
  delete D.hold;persist()}
const heldN=()=>D&&D.hold?Object.keys(D.hold).length:0;
/* who made a lineup: stamped once when it is made (or copied), kept through later edits */
/* private lineups: synced with the team, but shown only on the maker's devices and to team members who opened its link */
function seeSet(S){return !S||!S.priv||!wsMeta().team||S.cbyd===P.dev||!!(P.privSeen&&P.privSeen[S.id])}
function liveSets(){return live(D.sets).filter(seeSet)}
function devId(){if(!P.dev){P.dev=Math.random().toString(36).slice(2,10);saveP()}return P.dev}
function mkBy(){const w=wsMeta();if(!w||!w.team)return {};const o={cby:(P.myName||'').slice(0,40),cbyr:ROLE(),cbyd:devId(),cat:now()};if(ROLE()==='group')o.cbyg=MYGRP();return o}
function madeBy(S){const w=wsMeta();if(!w||!w.team||!S||!S.cbyr)return'';const r=S.cbyr==='group'?T('rsGroup',grpName(S.cbyg||'')):S.cbyr==='team'?T('rsTeam'):T('rsAdmin');
  return `<p class="byline madeby">👤 ${esc(T(S.cby?'madeBy':'madeByLink',S.cby,r,S.cat?byWhen(S.cat):''))}</p>`}
function byRole(x){return x.byr==='group'?T('rsGroup',grpName(x.byg||'')):x.byr==='team'?T('rsTeam'):T('rsAdmin')}
function byWhen(t){const d=new Date(t),td=new Date();const same=d.toDateString()===td.toDateString();
  return same?d.toLocaleTimeString(LANG==='tl'?'fil-PH':undefined,{hour:'numeric',minute:'2-digit'}):d.toLocaleString(LANG==='tl'?'fil-PH':undefined,{weekday:'short',month:'short',day:'numeric',hour:'numeric',minute:'2-digit'})}
function byLine(x){const w=wsMeta();if(x&&x.fid&&!x.own&&w&&w.team)return `<p class="byline">⤵ ${esc(T('fUpd',x.from||'',byWhen(x.updated)))}</p>`;if(!w||!w.team||!x||!x.byr)return'';return `<p class="byline">✎ ${esc(T(x.by?'lastBy':'lastByLink',x.by,byRole(x),byWhen(x.updated)))}</p>`}
function askName(req){P.nameAsked=1;saveP();const held=heldN();
  modal(`<h3>👋 ${T('nameT')}</h3><p class="soft">${T('nameP')}</p>${req||held?`<p class="impnote">🔒 ${T(held?'nameHeldN':'nameReq',held)}</p>`:''}<form id="nmf"><input name="n" maxlength="40" required autocomplete="name" placeholder="${esc(T('nameEx'))}" value="${esc(P.myName||'')}"><div class="row end">${req||held?'':`<button type="button" class="btn ghost" data-a="skip">${T('later')}</button>`}<button class="btn">${T('save')}</button></div></form>`,
    {onOpen:d=>{const f=$('#nmf',d);setTimeout(()=>f.n.focus(),50);f.onsubmit=e=>{e.preventDefault();if(!f.n.value.trim())return;setMyName(f.n.value);closeModal()};const sk=$('[data-a=skip]',d);if(sk)sk.onclick=()=>closeModal();
      if(req||held)d.addEventListener('close',()=>{if(!P.myName&&heldN())toast(T('nameHeld'),7000)},{once:true})}})}
function setMyName(n){P.myName=(n||'').trim().slice(0,40);P.nameAsked=1;saveP();if(P.myName&&heldN()){releaseHold();scheduleSync(100)}if(P.myName&&D&&P.dev)live(D.sets).forEach(x=>{if(x.cbyd===P.dev&&!x.cby){x.cby=P.myName;touch('set',x.id)}});if($('#myn'))$('#myn').value=P.myName;if(P.myName)toast(T('nameSaved',P.myName))}
/* ---------- following another team's songs ----------
   A team made by an editor of another team can follow that team's songs: they come in as the team's own songs ("From Main Church")
   and stay updated. Changing one makes it "Our copy" (no more updates). The other team's library is never changed.
   Kept in the team item "src" (kind "team", editor only): {sid: the other team's song book link, team, tname} (not "name": a team item with a name renames the team). */
const srcOf=()=>{const x=D&&D.meta&&D.meta.src;return x&&!x.deleted&&x.sid?x:null};
const FSKIP=['title','artist','key','capo','flow','body'];
let followBusy=false,followAt={};
async function followSync(force){
  const w=wsMeta(),src=srcOf();if(!w||!w.team||!src||!canSongs()||followBusy||!navigator.onLine)return;
  if(!force&&now()-(followAt[CUR]||0)<5*60000)return;followAt[CUR]=now();followBusy=true;const D0=D;
  try{
    let r=await fetch(API+'/api/s/'+encodeURIComponent(src.sid),{cache:'no-store'});
    if(r.status===404){/* the song book link was renewed: an editor of the other team can reconnect it */
      const ow=WSL.find(x=>x.team&&x.team.id===src.team&&(x.team.role||'admin')==='admin');
      if(ow){try{const n=await api('/api/t/'+src.team+'/shares',{method:'POST',body:{kind:'book'},ws:ow});if(D!==D0)return;src.sid=n.sid;touch('team','src');r=await fetch(API+'/api/s/'+n.sid,{cache:'no-store'})}catch(e){}}
      if(r.status===404){D.followErr='gone';persist();return}}
    if(!r.ok)throw new Error('HTTP '+r.status);
    const j=await r.json();if(D!==D0)return;
    const name=j.team||src.tname||'',seen=new Set();let n=0;
    for(const x of j.songs||[]){const id=('f-'+x.id).slice(0,40);seen.add(id);const ex=D.songs[id];
      if(ex&&(ex.deleted||ex.own))continue;
      const nx={...(ex||{id,created:now(),tempo:'',time:'',tags:'',lang:'',notes:'',ccli:'',file:''}),fid:x.id,from:name};
      FSKIP.forEach(k=>nx[k]=x[k]!=null?x[k]:'');nx.capo=+nx.capo||0;
      if(ex&&FSKIP.every(k=>String(ex[k]??'')===String(nx[k]??''))&&ex.from===name)continue;
      nx.updated=now();D.songs[id]=nx;D.dirty['song:'+id]=1;n++}
    /* gone from the other team: removed here too, unless one of this team's lineups uses it */
    const used=new Set();live(D.sets).forEach(t=>(t.items||[]).forEach(i=>i.song&&used.add(i.song)));
    for(const x of live(D.songs))if(x.fid&&!x.own&&!seen.has(x.id)&&!used.has(x.id)){const t=now();D.songs[x.id]={...x,deleted:true,deletedAt:t,updated:t};D.dirty['song:'+x.id]=1;n++}
    if(src.tname!==name&&name&&(w.team.role||'admin')==='admin'){src.tname=name;touch('team','src')}
    D.followAt=now();delete D.followErr;persist();
    if(n){scheduleSync(300);rerenderSoft()}
  }catch(e){D.followErr='net';persist()}
  finally{followBusy=false;if($('#flst'))$('#flst').innerHTML=followStatus()}
}
function followStatus(){const src=srcOf();if(!src)return'';
  return D.followErr==='gone'?'⚠️ '+esc(T('fGone',src.tname)):D.followErr==='net'&&!D.followAt?'⚠️ '+esc(T('fNet')):D.followAt?esc(T('fChecked',byWhen(D.followAt))):''}
function followCard(){const w=wsMeta(),src=srcOf(),adm=(w.team.role||'admin')==='admin';
  if(src)return `<section class="card" id="fcard"><h3>⤵ ${esc(T('fT',src.tname))}</h3><p class="soft">${esc(T('fP',src.tname))}</p><p class="soft small" id="flst">${followStatus()}</p>
    ${canSongs()?`<div class="row"><button class="btn sm ghost" data-f="now">${T('fNow')}</button>${adm?`<button class="btn sm ghost danger" data-f="stop">${T('fStop')}</button>`:''}</div>`:''}</section>`;
  const others=adm?WSL.filter(x=>x.team&&x.team.id!==w.team.id&&(x.team.role||'admin')==='admin'):[];
  if(!others.length)return'';
  return `<section class="card" id="fcard"><h3>⤵ ${T('fStart')}</h3><p class="soft small">${T('fPickP')} ${T('fStartP')}</p>
    <div class="row"><select id="fsel">${others.map(x=>`<option value="${esc(x.id)}">${esc(T('fOpt',wsName(x)))}</option>`).join('')}</select><button class="btn sm" data-f="start">${T('fStart')}</button></div></section>`}
function fromTag(x){if(!x||!x.fid)return'';return `<p class="soft small fromtag">${x.own?'✎ '+esc(T('fOwn',x.from||'')):'⤵ '+esc(T('fFrom',x.from||''))}</p>`}
/* changing a followed song: ask first, then it becomes this team's own copy and stops updating */
async function ensureOwn(id){const x=D.songs[id];if(!x||!x.fid||x.own)return true;
  if(!await ask(T('fOwnQ',x.from||'')))return false;x.own=1;touch('song',id);return true}
async function startFollow(srcWs,name){
  const n=await api('/api/t/'+srcWs.team.id+'/shares',{method:'POST',body:{kind:'book'},ws:srcWs});
  D.meta.src={id:'src',sid:n.sid,team:srcWs.team.id,tname:name||wsName(srcWs)};touch('team','src')}
const trashed=()=>[...Object.values(D.songs).map(x=>['song',x]),...Object.values(D.sets).map(x=>['set',x])].filter(([k,x])=>x&&x.deleted&&!x.purged&&x.deletedAt&&now()-x.deletedAt<TRASH_DAYS*864e5&&(x.title||x.name||(x.items&&x.items.length)));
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
  const sid=uid();D.sets[sid]={id:sid,name:'Sample lineup',date:nextSunday(),items:Object.keys(D.songs).map(k=>({song:k,key:'',note:''})),updated:now()};D.dirty['set:'+sid]=1;
}

/* ---------------- sync with the team server ---------------- */
let syncing=false,syncState='',syncTimer=null,lastErr='';
/* Sync: "auto" (default) = changes go out right away and teammates' changes come in within seconds while Awitan is on screen;
   "15" = only every 15 minutes, when the app opens after 15 minutes, or with Update now (fewer requests to the team server) */
const SLOW=()=>P.syncMode==='15',SLOWMS=15*60000;
function scheduleSync(ms=600){const w=wsMeta();if(!w||!w.team)return;
  if(SLOW()&&!scheduleSync.force){if(D&&Object.keys(D.dirty||{}).length)setSync('pend');return}
  clearTimeout(syncTimer);syncTimer=setTimeout(sync,ms)}
function syncNow(){scheduleSync.force=1;try{scheduleSync(50)}finally{scheduleSync.force=0}}
async function api(path,opt={}){
  const w=opt.ws||wsMeta();const h={'Content-Type':'application/json'};if(w&&w.team&&!opt.noAuth)h.Authorization='Bearer '+w.team.key;
  const r=await fetch(API+path,{method:opt.method||'GET',headers:opt.raw?{Authorization:h.Authorization}:h,body:opt.raw||(opt.body?JSON.stringify(opt.body):undefined)});
  if(r.status===401){const e=new Error('badkey');e.code=401;throw e}
  if(!r.ok){let m='HTTP '+r.status;try{m=(await r.json()).error||m}catch(e){}throw new Error(m)}
  return opt.bin?r.arrayBuffer():r.json();
}
let syncFails=0;
async function sync(){
  const w=wsMeta();if(!w||!w.team||syncing||!D||D._ws!==CUR)return;
  if(!navigator.onLine){setSync('offline');return}
  releaseHold();
  syncing=true;setSync('syncing');const D0=D;
  try{
    let more=true,guard=0;const tried=new Set(Object.keys(D.hold||{}));
    while(more&&guard++<100){
      const keys=Object.keys(D.dirty).filter(k=>!tried.has(k)).slice(0,40);keys.forEach(k=>tried.add(k));const sent={};
      const changes=keys.map(k=>{const [kind,id]=k.split(':');const coll=collOf(kind);if(!coll)return null;const it=coll[id];if(!it)return null;sent[k]=it.updated;
        const data={...it};delete data.up;if(it.deleted)return{kind,id,deleted:true,data:kind==='file'?null:data,updated:it.updated};return{kind,id,data,updated:it.updated}}).filter(Boolean);
      const r=await api('/api/t/'+w.team.id+'/sync',{method:'POST',body:{since:D.cursor||0,changes}});
      for(const k of keys){const [kind,id]=k.split(':');const coll=collOf(kind);if(!coll||!coll[id]||coll[id].updated===sent[k])delete D.dirty[k]}
      if(D!==D0)return;
      let changed=false;
      /* the link's role (editor, worship team, small group) */
      if(r.role&&(w.team.role!==r.role||(w.team.grp||'')!==(r.grp||''))){if(JUSTJOINED===w.id){JUSTJOINED=null;w._joinMsg=1}w.team.role=r.role;w.team.grp=r.grp||'';saveWSL();changed=true;renderHeader()}
      /* changes this link may not make: put back what the server has */
      for(const x of r.rejected||[]){const coll=collOf(x.kind);if(!coll)continue;delete D.dirty[x.kind+':'+x.id];
        if(x.gone)delete coll[x.id];else coll[x.id]=x.deleted?{...(x.data||{}),id:x.id,deleted:true,deletedAt:(x.data&&x.data.deletedAt)||x.updated,updated:x.updated}:{...x.data,updated:x.updated};changed=true}
      if((r.rejected||[]).length)toast(T('notAllowed'),5000);
      for(const it of r.items){
        const coll=collOf(it.kind);if(!coll)continue;
        const loc=coll[it.id];
        if(loc&&loc.updated>it.updated)continue;
        if(loc&&loc.updated===it.updated&&!!loc.deleted===!!it.deleted)continue;
        if(it.deleted)coll[it.id]={...(it.data||{}),id:it.id,deleted:true,deletedAt:(it.data&&it.data.deletedAt)||it.updated,updated:it.updated};
        else if(it.kind==='deck')coll[it.id]={...slimDeck(it.data||{}),id:it.id,updated:it.updated};
        else{const keep=loc&&loc.up;coll[it.id]={...it.data,updated:it.updated};if(it.kind==='file'){coll[it.id].up=true}if(keep)coll[it.id].up=true}
        delete D.dirty[it.kind+':'+it.id];changed=true;
      }
      D.cursor=r.cursor;if(r.name&&r.name!==w.name){w.name=r.name;saveWSL();renderHeader()}
      {const g=w.team.role==='group'&&D.groups[w.team.grp];if(g&&g.name&&g.name!==w.team.grpName){w.team.grpName=g.name;saveWSL();renderHeader()}}
      /* first sync after opening a team link: say which link it was */
      if(w._joinMsg){delete w._joinMsg;const rr=w.team.role,g=D.groups[w.team.grp];setTimeout(()=>toast(T('joinedAs',r.name||w.name||'Awitan',rr==='group'?T('roleGroup')+(g&&g.name?' · '+g.name:''):rr==='team'?T('roleTeam'):T('roleAdmin')),6000),300)}
      more=r.more||Object.keys(D.dirty).some(k=>!tried.has(k));
      if(changed)rerenderSoft();
    }
    if(D!==D0)return;
    await uploadFiles();
    await dropFiles();
    D.synced=now();persist();setSync('ok');lastErr='';syncFails=0;
    setTimeout(()=>followSync(),50);
  }catch(e){
    if(e.code===401){setSync('bad');}
    else{lastErr=e.message;setSync(navigator.onLine?'err':'offline');
      /* try again soon (8 s, then 16 s … up to a minute) instead of waiting for the once-a-minute sync */
      syncFails=Math.min(8,(syncFails||0)+1);if(document.visibilityState==='visible')scheduleSync(Math.min(60000,8000*syncFails))}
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
  const map={pend:['busy',T('syncPend',Object.keys(D.dirty||{}).length)],ok:['ok',T('synced',timeAgo(D.synced))],syncing:['busy',T('syncing')],offline:['off',T('offline')],err:['err',T('syncErr')],bad:['err',T('badLink')]};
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
async function shareLink(url,title,text){if(navigator.share){try{await navigator.share(text?{title,text,url}:{title,url});return}catch(e){if(e.name==='AbortError')return}}copyText(text?text+'\n'+url:url)}
function download(name,data,type){const b=data instanceof Blob?data:new Blob([data],{type:type||'application/octet-stream'});const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1500)}
const fileSafe=s=>(s||'song').replace(/[^\p{L}\p{N} ._-]+/gu,'').trim().slice(0,60)||'song';
function loadScript(src){return new Promise((ok,no)=>{if($(`script[src="${src}"]`))return ok();const s=document.createElement('script');s.src=src;s.onload=ok;s.onerror=no;document.head.appendChild(s)})}
const keyOpts=(sel,blank)=>(blank?`<option value="">${esc(blank)}</option>`:'')+[...C.KEYS,...C.MKEYS].map(k=>`<option${k===sel?' selected':''}>${k}</option>`).join('');
const songSort=(a,b)=>(a.title||'').localeCompare(b.title||'',undefined,{sensitivity:'base',ignorePunctuation:true});
/* first letter of a title for the A-Z strip: skips quotes and other marks ('Tis -> T), accents off; numbers and the rest go under # */
const AZ='#ABCDEFGHIJKLMNOPQRSTUVWXYZ';
function azOf(t){const m=String(t||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').match(/[A-Za-z0-9]/);const c=m?m[0].toUpperCase():'#';return c>='A'&&c<='Z'?c:'#'}

/* ---------------- routing ---------------- */
let route=[];
function go(h){if(location.hash!==h)location.hash=h;else render()}
window.addEventListener('hashchange',()=>{stopScroll();closeModal();render()});
/* ⋯ menus open toward whichever side has room, so they never run off the edge of a phone screen */
document.addEventListener('toggle',e=>{const d=e.target;if(!(d instanceof HTMLDetailsElement)||!d.classList.contains('menu')||!d.open)return;
  const m=d.querySelector('.mnu');if(!m)return;m.style.left='';m.style.right='';m.style.maxWidth='';
  const vw=document.documentElement.clientWidth,r=m.getBoundingClientRect();
  if(r.left<8){const sr=d.getBoundingClientRect();m.style.right='auto';m.style.left=Math.max(8-sr.left,0)+'px';}
  const r2=m.getBoundingClientRect();if(r2.right>vw-8){m.style.left='auto';m.style.right=Math.min(0,(d.getBoundingClientRect().right)-(vw-8))+'px'}
  m.style.maxWidth=(vw-16)+'px'},true);
/* a tab (Songs, Lineups, Free songs, From files, Team) always opens at the top, even if the last one was scrolled down */
document.addEventListener('click',e=>{const t=e.target.closest('.tabs a');if(!t)return;
  const go=()=>window.scrollTo({top:0,left:0,behavior:'instant'});
  if(t.getAttribute('href')===location.hash){e.preventDefault();window.scrollTo({top:0,behavior:'smooth'})}else setTimeout(()=>{if(Date.now()-SCRBACK>400)go()},0)});
function parseHash(){
  const h=location.hash.slice(1);
  if(h.startsWith('join=')){joinFromHash(h.slice(5));return null}
  if(h.startsWith('add=')){addFromLink(h.slice(4));return null}
  if(h.startsWith('open=')){openFromLink(h.slice(5));return null}
  if(h.startsWith('report=')){const ref=h.slice(7).replace(/[^A-Za-z0-9]/g,'');history.replaceState(null,'',location.pathname+'#/songs');setTimeout(()=>reportDialog('share',ref),50);return parseHash()}
  return h.replace(/^\//,'').replace(/\?.*$/,'').split('/').map(decodeURIComponent);
}
let JUSTJOINED=null;
async function joinFromHash(code){
  history.replaceState(null,'',location.pathname+'#/songs');
  const mm=/^([A-Za-z0-9]+)\.([A-Za-z0-9]+)/.exec(code||'');/* anything after the key ("/worship-team") is only a label */
  const id=mm&&mm[1],key=mm&&mm[2];if(!id||!key){render();return}
  const same=WSL.filter(x=>x.team&&x.team.id===id);
  let w=same.find(x=>x.team.key===key);
  if(!w&&same.length){
    /* another link of a team this device already has: a renewed link replaces the old one; a link with a different role
       (for example a small group link on a worship team member's phone) becomes its own library, so neither loses its power */
    const who=async k=>{try{const r=await fetch(API+'/api/t/'+id+'/sync',{method:'POST',headers:{'Content-Type':'application/json',Authorization:'Bearer '+k},body:JSON.stringify({since:9e15,changes:[]})});
      if(r.status===401)return null;const j=await r.json();return {role:j.role||'admin',grp:j.grp||''}}catch(e){return undefined}};
    const nw=await who(key);
    if(nw===null){toast(T('badLink'));render();return}
    for(const x of same){if(!nw)break;const old=await who(x.team.key);
      if(old===null||(old&&old.role===nw.role&&old.grp===nw.grp)){x.team.key=key;x.team.role=nw.role;x.team.grp=nw.grp;w=x;break}}
    if(!w){w={id:'t-'+id+'-'+key.slice(0,6),name:same[0].name||'',team:{id,key,...(nw||{})}};WSL.push(w)}
  }
  if(!w){w={id:'t-'+id,name:'',team:{id,key}};WSL.push(w)}
  JUSTJOINED=w.id;CUR=w.id;saveWSL();await loadWS();renderHeader();render();sync();
}
/* a lineup link from Announce, opened on a phone that already joined the team: open it in the person's own Awitan,
   with their own link's access (editor, worship team or small group). Several links of one team: the one with the most access
   that can see the lineup. Not found (for example hidden from small groups): the read-only live page. */
async function openFromLink(arg){
  const [tid,setId,sid]=arg.split('.').map(x=>String(x||'').replace(/[^A-Za-z0-9_-]/g,''));
  const rank={admin:0,team:1,group:2},cands=WSL.filter(w=>w.team&&w.team.id===tid).sort((a,b)=>(rank[a.team.role||'admin']??3)-(rank[b.team.role||'admin']??3));
  const live=()=>location.replace('/songs/live/#'+sid);
  if(!cands.length||!setId){if(sid)live();else{history.replaceState(null,'','#/sets');render()}return}
  for(const w of cands){CUR=w.id;saveWSL();await loadWS();
    let S=D.sets[setId];if(!S||S.deleted){try{await sync()}catch(e){}S=D.sets[setId]}
    if(S&&!S.deleted){if(S.priv){P.privSeen=P.privSeen||{};P.privSeen[setId]=1;saveP()}history.replaceState(null,'','#/set/'+setId);renderHeader();route=[];render();sync();return}}
  if(sid)live();else{history.replaceState(null,'','#/sets');renderHeader();render()}
}
/* lists remember where you were: open a song (or lineup, or free song) and come back, and the list is at the same spot */
/* worship view: the options bar is hidden until the screen is tapped (or ☰ at the bottom) */
let PBARS=false;
function togglePBars(on){PBARS=on==null?!PBARS:on;document.body.classList.toggle('pbars',PBARS&&route[0]==='play')}
document.addEventListener('click',e=>{if(route[0]!=='play')return;const t=e.target;if(!t.closest)return;
  if(!t.closest('#song')){if(PBARS&&!t.closest('.pbar,.ptop,.pnav,#dlg'))togglePBars(false);return}
  if(t.closest('a,button,select,input,label,[data-act],[data-sec],.lbl'))return;
  if(LEAD&&t.closest('.song.deck .sheet .sec'))return;
  if(String(window.getSelection&&getSelection()||'').length)return;
  togglePBars()});
const LISTOF={song:'songs',edit:'songs',set:'sets',play:'sets',lib:'library'},SCR={};let SCRBACK=0;
try{history.scrollRestoration='manual'}catch(e){}
/* Start worship keeps the phone screen on (Screen Wake Lock), so it does not dim or lock in the middle of a song.
   The browser lets go of the lock when Awitan is hidden, so it is asked for again when Awitan is back on screen,
   and on the next tap for browsers that only allow it after a tap. Older browsers without it simply skip this. */
let WL=null,wantWL=false,wlBusy=false;
async function keepAwake(on){wantWL=on;
  try{if(on){if(WL||wlBusy||!('wakeLock' in navigator)||document.visibilityState!=='visible')return;wlBusy=true;
      const w=await navigator.wakeLock.request('screen');wlBusy=false;if(!wantWL){w.release().catch(()=>{});return}
      WL=w;w.addEventListener('release',()=>{if(WL===w)WL=null})}
    else if(WL){const w=WL;WL=null;await w.release()}}
  catch(e){wlBusy=false}}
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible'&&wantWL)keepAwake(true)});
document.addEventListener('pointerdown',()=>{if(wantWL&&!WL)keepAwake(true)},true);
function render(){
  const r=parseHash();if(!r)return;
  const pa=(route&&route[0])||'songs',na=r[0]||'songs',moved=!route||pa!==na||route[1]!==r[1]||route[2]!==r[2];
  if(moved&&route&&['songs','sets','library'].includes(pa))SCR[pa]=window.scrollY;
  if(moved&&na==='sets')MINEOPEN=false;
  if(moved&&na==='sets'&&!['set','play'].includes(pa))ARCH=false;
  if(na!=='play'||(moved&&pa==='play'))PBARS=false;
  document.body.classList.toggle('playing',na==='play');
  if(na!=='play'&&pa==='play'&&fsEl()&&fsEl()===document.documentElement)try{(document.exitFullscreen||document.webkitExitFullscreen).call(document)}catch(e){}document.body.classList.toggle('pbars',na==='play'&&PBARS);
  route=r;renderView(r);keepAwake(r[0]==='play');
  if((na==='set'||na==='play')&&!P.sawSet){P.sawSet=1;saveP()}
  installCard();
  if(fsEl())$$('[data-act=full]').forEach(b=>{b.classList.add('on');b.title=T('fsExit')});
  if(na==='play'&&!P.barsHint){P.barsHint=1;saveP();setTimeout(()=>toast(T('barsHint'),6000),600)}
  if(moved){const back=LISTOF[pa]===na&&SCR[na]>0;SCRBACK=back?Date.now():0;
    if(back){const y=SCR[na];window.scrollTo(0,y);requestAnimationFrame(()=>window.scrollTo(0,y))}
    else window.scrollTo(0,0)}
}
function renderView(r){
  const v=$('#v');const [a,b,c]=r;
  document.body.dataset.view=a||'songs';
  $$('.tabs a').forEach(t=>t.setAttribute('aria-current',t.dataset.tab===(['song','edit'].includes(a)?'songs':a==='set'||a==='play'||a==='crew'?'sets':a==='lib'?'library':a||'songs')?'page':'false'));
  if(a==='song'&&D.songs[b]&&!D.songs[b].deleted)return viewSong(v,b);
  if(a==='edit'){if(!canSongs()){toast(T('lockedSongs'),5000);location.replace(b&&b!=='new'&&b!=='draft'?'#/song/'+b:'#/songs');return}
    {const x=D.songs[b];if(x&&x.fid&&!x.own){location.replace('#/song/'+b);setTimeout(async()=>{if(await ensureOwn(b))go('#/edit/'+b)},50);return}}
    return viewEdit(v,b)}
  if(a==='sets')return viewSets(v);
  if(a==='crew')return viewCrew(v);
  if(a==='set'&&D.sets[b]&&!D.sets[b].deleted)return viewSet(v,b);
  if(a==='play'&&D.sets[b])return viewPlay(v,b,+c||0);
  if(a==='import'){if(!canSongs()){v.innerHTML=`<h2 class="vh">${T('imp')}</h2><p class="impnote">🔒 ${T('lockedSongs')}</p>`;return}return viewImport(v)}
  if(a==='library')return viewLibrary(v);
  if(a==='trash')return viewTrash(v);
  if(a==='lib'&&b)return viewLibSong(v,b);
  if(a==='team')return viewTeam(v);
  return viewSongs(v);
}
function rerenderSoft(){const a=route[0];if(['songs','sets','set','song','team',''].includes(a||'')&&!$('#v .editing'))render()}

/* ---------------- header ---------------- */
function renderHeader(){
  const sel=$('#ws');sel.innerHTML=WSL.map(w=>`<option value="${esc(w.id)}"${w.id===CUR?' selected':''}>${esc(wsName(w))}</option>`).join('')+`<option value="__new">${esc(T('newTeamOpt'))}</option>`;
  $$('[data-t]').forEach(e=>{const t=T(e.dataset.t);if(t&&t!==e.dataset.t)e.textContent=t});
  {const it=$('.tabs a[data-tab=import]');if(it)it.hidden=!canSongs()}
  {const fq=$('a[data-t=faqL]');if(fq)fq.href=LANG==='tl'?'/guides/awitan-faq/':'/guides/en/awitan-faq/'}{const wq=$('a[data-t=wtL]');if(wq)wq.href=wtURL('')}
  const mb=$('[data-g=mode]');if(mb)mb.textContent=simple()?T('switchFull'):T('switchSimple');
  const lb=$('[data-g=langt]');if(lb)lb.textContent=LANG==='tl'?'🌐 English':'🌐 Tagalog';
  $$('[data-tp]').forEach(e=>e.placeholder=T(e.dataset.tp));
  $$('.lang button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.lang===LANG));
  document.documentElement.lang=LANG==='tl'?'fil':'en';
  $$('[data-ab]').forEach(e=>e.hidden=e.dataset.ab!==LANG);
  setSync(syncState||'ok');
}

/* ---------------- songs list ---------------- */
let F={q:'',key:'',artist:'',tag:''};
/* long lists: show 10, 20, 50 or all, with Previous / Next */
let SPAGE=0,LPAGE=0;
const PER_OPTS=[10,20,50,0];
const perOf=k=>{const n=P[k];return n===undefined?20:+n};
const perSelect=(id,k)=>`<label class="persel">${T('perShow')} <select id="${id}">${PER_OPTS.map(n=>`<option value="${n}"${perOf(k)===n?' selected':''}>${n?n:T('perAll')}</option>`).join('')}</select></label>`;
function pageSlice(L,k,page){const per=perOf(k);if(!per||L.length<=per)return {items:L,page:0,pages:1};
  const pages=Math.ceil(L.length/per);page=Math.max(0,Math.min(page,pages-1));return {items:L.slice(page*per,page*per+per),page,pages,from:page*per+1,to:Math.min(L.length,page*per+per),total:L.length}}
const pagerHTML=r=>r.pages<=1?'':`<nav class="pager" aria-label="Pages"><button class="btn ghost sm" data-pg="-1"${r.page?'':' disabled'}>‹ ${T('pgPrev')}</button><span class="soft">${T('pgOf',r.from,r.to,r.total)}</span><button class="btn ghost sm" data-pg="1"${r.page<r.pages-1?'':' disabled'}>${T('pgNext')} ›</button></nav>`;
function viewSongs(v){
  const songs=live(D.songs);
  const artists=[...new Set(songs.map(s=>s.artist).filter(Boolean))].sort();
  const tags=[...new Set(songs.flatMap(s=>(s.tags||'').split(',').map(t=>t.trim()).filter(Boolean)))].sort();
  const keys=[...new Set(songs.map(s=>s.key).filter(Boolean))].sort();
  v.innerHTML=`
  ${P.welcome?`<section class="welcome"><h2>${T('welcomeT')}</h2><p>${T('welcomeP')}</p>${CUR==='local'?`<p class="soft">${T('samples')}</p>`:''}<div class="row"><button class="btn sm" data-act="welcome">${T('welcomeGot')}</button><a class="btn sm ghost" href="/guides/lyrics-and-chords-app/">${T('guide')}</a></div></section>`:''}
  <div class="bar">
    <input id="q" type="search" placeholder="${esc(T('search'))}" value="${esc(F.q)}" aria-label="${esc(T('search'))}">
    ${canSongs()?`<a class="btn" href="#/edit/new">+ ${T('newSong')}</a>`:''}
  </div>
  <div class="filters">
    <select id="fk" aria-label="${T('key')}"><option value="">${T('allKeys')}</option>${keys.map(k=>`<option${k===F.key?' selected':''}>${esc(k)}</option>`).join('')}</select>
    <select id="fa" aria-label="${T('artist')}"><option value="">${T('allArtists')}</option>${artists.map(k=>`<option${k===F.artist?' selected':''}>${esc(k)}</option>`).join('')}</select>
    ${tags.length?`<select id="ft" aria-label="${T('tags')}"><option value="">${T('allTags')}</option>${tags.map(k=>`<option${k===F.tag?' selected':''}>${esc(k)}</option>`).join('')}</select>`:''}
    <select id="fs" aria-label="Sort">${[['title','sortTitle'],['artist','sortArtist'],['key','sortKey'],['new','sortNew']].map(([k,l])=>`<option value="${k}"${P.sort===k?' selected':''}>${T(l)}</option>`).join('')}</select>
    ${perSelect('fper','per')}<span class="soft" id="cnt"></span>
  </div>
  <div class="azwrap"><ul class="list" id="sl"></ul><nav class="az" id="az" aria-label="${esc(T('azL'))}" hidden></nav></div><div id="pgs"></div>
  <p class="trashlink">${(n=>n?`<a href="#/trash">🗑 ${T('trashT')} (${n})</a>`:'')(trashed().length)}</p>`;
  const nS=songs.length;const lastB=D.lastBackup||0,snooze=D.backupSnooze||0;
  if(nS>=5&&now()-lastB>30*864e5&&now()>snooze&&now()-Math.min(...songs.map(x=>x.created||now()))>3*864e5){
    v.insertAdjacentHTML('afterbegin',`<section class="welcome remind"><h2>💾 ${T('remindT')}</h2><p>${T('remindP',nS)}</p><div class="row"><button class="btn sm" data-g="backup">${T('bkDl')}</button><button class="btn sm ghost" data-act="snooze">${T('remindLater')}</button></div></section>`);
    $('[data-act=snooze]',v).onclick=()=>{D.backupSnooze=now()+7*864e5;persist();render()}}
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
    const r=pageSlice(L,'per',SPAGE);SPAGE=r.page;$('#pgs').innerHTML=pagerHTML(r);
    $('#sl').innerHTML=L.length?r.items.map(s=>`<li><a href="#/song/${s.id}"><span class="t">${esc(s.title||T('untitled'))}</span><span class="a">${esc(s.artist||'')}${s.fid?`<small class="fromb">${s.own?'✎ '+esc(T('fOwnS')):'⤵ '+esc(s.from||'')}</small>`:''}</span>${s.file?`<span class="pdfb" title="PDF">PDF</span>`:''}<span class="k">${esc(s.key||'')}</span></a></li>`).join('')
      :`<li class="empty">${songs.length?T('noMatch'):T('noSongs')}</li>`;
    /* A-Z strip at the right: only when the list is in title order, not searching, and long enough to need it */
    const az=$('#az'),on=!q&&(!P.sort||P.sort==='title')&&L.length>=15;az.hidden=!on;AZL=on?L:null;
    if(on){const has=new Set(L.map(x=>azOf(x.title)));az.innerHTML=[...AZ].map(c=>`<button type="button" data-az="${c}"${has.has(c)?'':' class="no"'} aria-label="${c}">${c}</button>`).join('');stickyTop()}
  };
  let AZL=null,azLast='';
  const azGo=c=>{if(!AZL||!c||c===azLast)return;azLast=c;
    /* a letter with no songs goes to the next letter that has some */
    let i=-1;for(let k=AZ.indexOf(c);k<AZ.length&&i<0;k++)i=AZL.findIndex(x=>azOf(x.title)===AZ[k]);if(i<0)return;
    const per=perOf('per'),pg=per?Math.floor(i/per):0;if(pg!==SPAGE){SPAGE=pg;draw()}
    const li=$('#sl').children[per?i-pg*per:i];if(!li)return;
    const top=parseInt(getComputedStyle($('#az')).top)||10;
    window.scrollTo(0,Math.max(0,li.getBoundingClientRect().top+window.scrollY-top));
    $$('#sl li.azhit').forEach(x=>x.classList.remove('azhit'));li.classList.add('azhit');
    $$('#az button').forEach(b=>b.classList.toggle('cur',b.dataset.az===c))};
  /* tap a letter, or slide a finger down the strip like a phone's contacts list */
  const azAt=e=>{const el=document.elementFromPoint(e.clientX,e.clientY),b=el&&el.closest&&el.closest('[data-az]');if(b)azGo(b.dataset.az)};
  $('#az').addEventListener('pointerdown',e=>{azLast='';azAt(e);try{$('#az').setPointerCapture(e.pointerId)}catch(err){}});
  $('#az').addEventListener('pointermove',e=>{if(e.buttons||e.pointerType==='touch')azAt(e)});
  $('#az').addEventListener('click',e=>{const b=e.target.closest('[data-az]');if(b){azLast='';azGo(b.dataset.az)}});
  draw();
  $('#q').addEventListener('input',e=>{F.q=e.target.value;SPAGE=0;draw()});
  $('#fk').onchange=e=>{F.key=e.target.value;SPAGE=0;draw()};$('#fa').onchange=e=>{F.artist=e.target.value;SPAGE=0;draw()};
  if($('#ft'))$('#ft').onchange=e=>{F.tag=e.target.value;SPAGE=0;draw()};
  $('#fper').onchange=e=>{P.per=+e.target.value;saveP();SPAGE=0;draw()};
  $('#pgs').onclick=e=>{const b=e.target.closest('[data-pg]');if(!b)return;SPAGE+=+b.dataset.pg;draw();$('#q').scrollIntoView({block:'nearest'});window.scrollTo({top:0})};
  $('#fs').onchange=e=>{P.sort=e.target.value;saveP();SPAGE=0;draw()};
}

/* ---------------- song view ---------------- */
let VP={};try{VP=JSON.parse(localStorage.getItem('songs-vp')||'{}')}catch(e){}
const saveVP=()=>{try{localStorage.setItem('songs-vp',JSON.stringify(VP))}catch(e){}};
function viewOpts(s,st,capo){const k=s.key||'';const target=k?C.transposeKey(k,st):'';return{st,capo,flats:target?C.useFlats(C.transposeKey(target,-capo)):undefined,chords:P.chords,nums:P.nums,key:target}}
function sheetHTML(s,st,capo,opts={}){
  const o=viewOpts(s,st,capo);const k=o.key;
  const meta=[k?`<span><b>${T('key')}</b> ${esc(k)}${capo?` · ${T('capo')} ${capo} (${T('shapes')} ${esc(C.transposeKey(k,-capo))})`:''}</span>`:'',s.tempo?`<span>${esc(s.tempo)} BPM</span>`:'',s.time?`<span>${esc(s.time)}</span>`:''].filter(Boolean).join('');
  const body=C.arrange(s.body||'',s.flow||'',{compact:!!P.compact&&!opts.full});
  const html=C.render(body,o);let flowBar='';
  if(!opts.noMeta){const tmp=document.createElement('div');tmp.innerHTML=html;const chips=[];
    $$('.sec',tmp).forEach((el,i)=>{const l=$('.lbl',el);if(l){const t=l.textContent.replace('↺','').trim();chips.push(`<button type="button" data-sec="${i}"${el.classList.contains('rep')?' class="rp"':''} title="${esc(t)}">${esc(C.abbr(C.secKey(t))||t)}</button>`)}});
    if(chips.length>1)flowBar=`<nav class="flowbar" aria-label="Sections">${chips.join('')}</nav>`}
  let dg='';
  if(P.diag&&P.chords&&window.ChordDiagrams){const names=[...new Set(C.chordsIn(body).map(c=>C.transposeChord(c,(st||0)-(capo||0),o.flats)))];
    dg=`<div class="diags" aria-label="${T('diag')}">${names.map(n=>ChordDiagrams.svg(n,P.inst)).join('')}</div>`}
  return `<header class="sh-h"><h1>${esc(s.title||T('untitled'))}</h1>${s.artist?`<p class="by">${esc(s.artist)}</p>`:''}${!opts.noMeta&&meta?`<p class="meta">${meta}</p>`:''}${flowBar}</header>${dg}
  <div class="sheet" style="--fs:${P.size}px">${html}${s.notes&&!opts.noMeta?`<p class="notes">${esc(s.notes).replace(/\n/g,'<br>')}</p>`:''}</div>`;
}
function colsClass(){return P.cols==='auto'?'cauto':'c'+P.cols}
let TOOLSOPEN=false;
const above=()=>P.chordStyle!=='brackets'||simple();
const simple=()=>P.mode==='simple';
function toolsHTML(s,st,capo,full){
  const k=s.key?C.transposeKey(s.key,st):(st?(st>0?'+':'')+st:'0');
  if(simple()&&!TOOLSOPEN&&!full)return `<div class="tools" role="toolbar">
    <div class="grp" aria-label="${T('transpose')}"><span class="glbl">${T('key')}</span><button class="ib" data-act="tr" data-d="-1" aria-label="${T('transpose')} −1">♭</button><span class="kv">${esc(k)}</span><button class="ib" data-act="tr" data-d="1" aria-label="${T('transpose')} +1">♯</button></div>
    <div class="grp" aria-label="${T('size')}"><button class="ib" data-act="sz" data-d="-2" aria-label="A−">A−</button><button class="ib" data-act="sz" data-d="2" aria-label="A+">A+</button></div>
    <button class="tg" data-act="chords" aria-pressed="${P.chords}">${T('chords')}</button>
    <button class="ib" data-act="full" aria-label="${T('full')}" title="${T('full')}">⛶</button>
    <button class="tg ghostt" data-act="moretools">⋯ ${T('moreTools')}</button></div>`;
  return `<div class="tools" role="toolbar">
    <div class="grp" aria-label="${T('transpose')}"><button class="ib" data-act="tr" data-d="-1" aria-label="${T('transpose')} −1">♭</button><span class="kv" title="${T('key')}">${esc(k)}</span><button class="ib" data-act="tr" data-d="1" aria-label="${T('transpose')} +1">♯</button></div>
    <label class="grp sm">${T('capo')} <select data-act="capo">${[0,1,2,3,4,5,6,7].map(n=>`<option${n===capo?' selected':''}>${n}</option>`).join('')}</select></label>
    <div class="grp" aria-label="${T('size')}"><button class="ib" data-act="sz" data-d="-2" aria-label="A−">A−</button><button class="ib" data-act="sz" data-d="2" aria-label="A+">A+</button></div>
    <label class="grp sm">${T('cols')} <select data-act="cols">${['auto','1','2','3'].map(n=>`<option value="${n}"${P.cols===n?' selected':''}>${n==='auto'?T('auto'):n}</option>`).join('')}</select></label>
    <button class="tg" data-act="chords" aria-pressed="${P.chords}">${T('chords')}</button>
    <button class="tg" data-act="nums" aria-pressed="${P.nums}">1 4 5</button>
    <button class="tg" data-act="diag" aria-pressed="${P.diag}">${T('diag')}</button>${P.diag?`<select data-act="inst" aria-label="${T('diag')}">${['guitar','uke','piano'].map(n=>`<option value="${n}"${P.inst===n?' selected':''}>${T(n)}</option>`).join('')}</select>`:''}
    <button class="tg" data-act="compact" aria-pressed="${P.compact}" title="${T('repeats')}">↺ ${T('repeats')}</button>
    <button class="tg" data-act="scroll" aria-pressed="false">▶ ${T('scroll')}</button>
    <button class="ib" data-act="full" aria-label="${T('full')}" title="${T('full')}">⛶</button>
    ${simple()&&!full?`<button class="tg ghostt" data-act="moretools">${T('lessTools')}</button>`:''}
  </div>`;
}
function viewSong(v,id){
  const s=D.songs[id];const vp=VP[id]||{};let st=vp.st||0,capo=vp.capo!=null?vp.capo:(+s.capo||0);
  let tab=!s.body&&s.file?'pdf':'chart';
  const draw=()=>{
    v.innerHTML=`<div class="songtop"><a class="btn ghost sm" href="#/songs">‹ ${T('back')}</a><div class="sp"></div>
      ${s.file?`<div class="seg"><button class="tg" data-act="tab" data-t2="chart" aria-pressed="${tab==='chart'}">${T('chart')}</button><button class="tg" data-act="tab" data-t2="pdf" aria-pressed="${tab==='pdf'}">${T('pdf')}</button></div>`:''}
      ${canSongs()?`<a class="btn sm" href="#/edit/${id}">${T('edit')}</a>`:''}
      <details class="menu"><summary class="btn ghost sm" aria-label="More">⋯</summary><div class="mnu">
        <button data-act="addset">${T('addToSet')}</button><button data-act="sharesong">🔗 ${T('shareSong')}</button>
        ${st?`<button data-act="savekey">${T('saveKey')}</button>`:''}
        <button data-act="copyly">${T('copyLyrics')}</button>${simple()?'':`<button data-act="copych">${T('copyChart')}</button>`}
        ${simple()?'':`<button data-act="cho">${T('exportCho')}</button>`}<button data-act="print">${T('print')}</button>
        ${simple()||!canSongs()?'':`<button data-act="dup">${T('dup')}</button>`}${CURATOR[CUR]?`<button data-act="pub">📚 ${T('publish')}</button>${s.libPub?`<button data-act="unpub">${T('unpublish')}</button>`:''}`:''}${canSongs()?`<button data-act="del" class="danger">${T('del')}</button>`:''}</div></details></div>
      ${tab==='chart'?toolsHTML(s,st,capo)+`${fromTag(s)}<article class="song ${colsClass()}" id="song">${sheetHTML(s,st,capo)}</article>`+byLine(s):`<div id="pdfv" class="pdfv"><p class="soft">${T('pdfLoading')}</p></div>`}`;
    if(tab==='pdf')showPdf($('#pdfv'),s.file);
  };
  draw();
  v.onclick=async e=>{
    const b=e.target.closest('[data-act]');if(!b)return;const a=b.dataset.act;
    if(a==='tr'){st=((st+ +b.dataset.d)%12+12)%12;if(st>6)st-=12;VP[id]={...VP[id],st};saveVP();draw()}
    else if(a==='sz'){P.size=Math.max(12,Math.min(44,P.size+ +b.dataset.d));saveP();draw()}
    else if(a==='moretools'){TOOLSOPEN=!TOOLSOPEN;draw()}
    else if(a==='chords'){P.chords=!P.chords;saveP();draw()}
    else if(a==='nums'){P.nums=!P.nums;saveP();draw()}
    else if(a==='diag'){P.diag=!P.diag;if(P.diag)P.chords=true;saveP();draw()}/* diagrams need the chords shown */
    else if(a==='compact'){P.compact=!P.compact;saveP();draw()}
    else if(a==='tab'){tab=b.dataset.t2;draw()}
    else if(a==='scroll'){toggleScroll(b)}
    else if(a==='full'){fullScreen($('#song')||v)}
    else if(a==='addset'){closeMenus();pickSet(id)}
    else if(a==='savekey'){closeMenus();if(!(await ensureOwn(id)))return;s.key=C.transposeKey(s.key,st);s.body=transposeBody(s.body,st,C.useFlats(s.key));st=0;VP[id]={...VP[id],st:0};saveVP();touch('song',id);toast(T('saved'));draw()}
    else if(a==='copyly'){closeMenus();copyText(s.title+'\n\n'+C.lyricsText(C.arrange(s.body,s.flow||'')))}
    else if(a==='copych'){closeMenus();copyText(s.title+(s.key?' ('+C.transposeKey(s.key,st)+')':'')+'\n\n'+C.chordSheetText(C.arrange(s.body,s.flow||'',{compact:P.compact}),viewOpts(s,st,capo)))}
    else if(a==='cho'){closeMenus();download(fileSafe(s.title)+'.cho',toChoFile(s),'text/plain')}
    else if(a==='print'){closeMenus();window.print()}
    else if(a==='dup'){closeMenus();const n=uid();D.songs[n]={...s,id:n,title:s.title+' (2)',created:now()};touch('song',n);go('#/edit/'+n)}
    else if(a==='sharesong'){closeMenus();shareSong(id)}
    else if(a==='pub'){closeMenus();publishDialog(id)}
    else if(a==='unpub'){closeMenus();if(await ask(T('unpublish')+'?')){try{await api('/api/t/'+wsMeta().team.id+'/lib/'+(s.libId||s.id),{method:'DELETE'});s.libPub=false;touch('song',id);toast(T('unpublished'));draw()}catch(e){toast(e.message,5000)}}}
    else if(a==='del'){closeMenus();if(await ask(T('delQ',s.title))){removeItem('song',id);go('#/songs')}}
  };
  v.onchange=e=>{const a=e.target.dataset.act;if(a==='inst'){P.inst=e.target.value;saveP();draw()}if(a==='capo'){capo=+e.target.value;VP[id]={...VP[id],capo};saveVP();draw()}if(a==='cols'){P.cols=e.target.value;saveP();draw()}};
}
document.addEventListener('click',e=>{
  const sb=e.target.closest('.flowbar [data-sec]');
  if(sb){const secs=$$('#song .sheet .sec');const el=secs[+sb.dataset.sec];if(el){stickyTop();el.scrollIntoView({behavior:'smooth',block:'start'});el.classList.add('flash');setTimeout(()=>el.classList.remove('flash'),1200)}
    if(LEAD&&route[0]==='play')leadSend(+sb.dataset.sec);return}
  const lb=e.target.closest('#song .sheet .sec>.lbl');
  if(lb&&LEAD&&route[0]==='play'){const secs=$$('#song .sheet .sec');leadSend(secs.indexOf(lb.parentElement));return}
  const ch=e.target.closest('#song .sheet .ch, .diags svg');
  if(ch&&window.ChordDiagrams){const name=ch.tagName==='svg'||ch.closest('svg')?(ch.closest('svg').getAttribute('aria-label')||'').replace(/ (guitar|ukulele|piano)$/,''):ch.textContent.trim();
    if(!C.isChord(name))return;
    modal(`<h2>${esc(name)}</h2><div class="dgbig">${['guitar','uke','piano'].map(n=>`<figure>${ChordDiagrams.svg(name,n)}<figcaption>${T(n)}</figcaption></figure>`).join('')}</div><div class="row end"><button class="btn" data-a="ok">${T('done')}</button></div>`);
    $('#dlg [data-a=ok]').onclick=closeModal}
});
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
/* full screen: in the worship view the whole page goes full screen (so the bottom bar and options still work), the screen keeps its
   turn (where the device allows) and stays put until the person exits. iPhone has no full screen for web pages: Home Screen app instead. */
const fsEl=()=>document.fullscreenElement||document.webkitFullscreenElement;
function fullScreen(el){
  if(fsEl()){(document.exitFullscreen||document.webkitExitFullscreen).call(document);return}
  const t=route[0]==='play'?document.documentElement:el,req=t.requestFullscreen||t.webkitRequestFullscreen;
  if(!req){if(!matchMedia('(display-mode: standalone)').matches)toast(T('fsNo'),8000);return}
  try{const r=req.call(t,{navigationUI:'hide'});if(r&&r.catch)r.catch(()=>toast(T('fsNo'),8000))}catch(e){}
}
function onFsChange(){const on=!!fsEl()&&route[0]==='play';document.body.classList.toggle('fsmode',on);document.documentElement.classList.toggle('fsmode',on);
  if(on){try{screen.orientation.lock(screen.orientation.type).catch(()=>{})}catch(e){}}
  $$('[data-act=full]').forEach(b=>{b.classList.toggle('on',!!fsEl());b.title=b.ariaLabel=fsEl()?T('fsExit'):T('fsOn')});
  if(on&&!P.fsHint){P.fsHint=1;saveP();toast(T('fsHint'),6000)}
  if(route[0]==='play'&&P.fit)setTimeout(fitSong,250)}
document.addEventListener('fullscreenchange',onFsChange);document.addEventListener('webkitfullscreenchange',onFsChange);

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
  let ocred=false;
  for(let i=1;i<=doc.numPages;i++){const pg=await doc.getPage(i);const tc=await pg.getTextContent();
    let items=tc.items.filter(x=>x.str&&x.str.trim());
    if(!items.length&&i<=20){/* a scanned page: read the picture */
      const vp=pg.getViewport({scale:2.2});const cv=document.createElement('canvas');cv.width=vp.width;cv.height=vp.height;
      await pg.render({canvasContext:cv.getContext('2d'),viewport:vp}).promise;items=await ocrCanvas(prepCanvas(cv,cv.width,cv.height));ocred=true}
    pages.push(items)}
  const res=C.pdfToSongs(pages,{perPage,force:perPage});
  return (res.length?res:[{}]).map(r=>({...r,_ocr:ocred}));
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
    ${draft?`<div class="impnote">${esc(T('impOf',draft._i,draft._n,draft._name))}${draft._ocr?`<br><span class="soft">${T('ocrNote')}</span>`:''}
      ${IMPQ.length>1?`<div class="row impbtns"><button class="btn ghost sm" type="button" data-act="skip">${T('skipOne')}</button><button class="btn sm" type="submit" data-all="1">${T('saveAll',IMPQ.length)}</button><button class="btn ghost sm" type="button" data-act="cancelall">✕ ${T('cancelAll')}</button></div>`:''}</div>`:''}
    <div class="songtop">${draft&&IMPQ.length>1?'':`<a class="btn ghost sm" href="${isNew?'#/songs':'#/song/'+id}" data-act="cancel">‹ ${T('cancel')}</a>`}<div class="sp"></div>
      ${draft&&IMPQ.length>1?`<button class="btn sm" type="submit" data-next="1">${T('saveNext')}</button>`:''}<button class="btn sm" type="submit">${T('save')}</button></div>
    <div class="eg">
      <label class="f2">${T('title')}<input name="title" value="${esc(s.title)}" required></label>
      <label class="f2">${T('artist')}<input name="artist" value="${esc(s.artist)}" list="artists"></label>
      <label>${T('key')}<select name="key">${keyOpts(s.key,T('noKey'))}${s.key&&![...C.KEYS,...C.MKEYS].includes(s.key)?`<option selected>${esc(s.key)}</option>`:''}</select></label>
      ${simple()?`<details class="f4 moredet"${s.capo||s.tempo||s.time||s.tags||s.ccli||s.flow?' open':''}><summary>${T('moreDetails')}</summary><div class="eg">`:''}
      <label>${T('capo')}<input name="capo" type="number" min="0" max="11" value="${+s.capo||0}"></label>
      <label>${T('tempo')}<input name="tempo" inputmode="numeric" value="${esc(s.tempo||'')}"></label>
      <label>${T('time')}<input name="time" value="${esc(s.time||'')}" placeholder="4/4"></label>
      <label class="f2">${T('tags')}<input name="tags" value="${esc(s.tags||'')}" placeholder="${esc(T('tagsP'))}"></label>
      <label>${T('ccli')}<input name="ccli" value="${esc(s.ccli||'')}"></label>
      <label class="f4">${T('flow')}<input name="flow" value="${esc(s.flow||'')}" placeholder="${esc(T('flowP'))}" autocapitalize="characters"></label>
      <div class="f4 flowchips" id="fchips"></div>
      ${simple()?'</div></details>':''}
    </div>
    <datalist id="artists">${[...new Set(live(D.songs).map(x=>x.artist).filter(Boolean))].map(a=>`<option value="${esc(a)}">`).join('')}</datalist>
    <div class="ed">
      <div class="edl">
        <div class="lblrow"><b>${T('body')}</b></div>
        <div class="etools">
          <select id="secins" aria-label="${T('section')}"><option value="">+ ${T('section')}</option>${Object.values(T('sec')).map(x=>`<option>${x}</option>`).join('')}</select>
          <select id="chins" aria-label="${T('insChord')}"${simple()?' hidden':''}></select>
          ${simple()?'':`<select id="cstyle" aria-label="${T('styleAbove')}"><option value="above"${above()?' selected':''}>${T('styleAbove')}</option><option value="brackets"${above()?'':' selected'}>${T('styleBr')}</option></select>`}
          <button type="button" class="btn sm ghost" data-act="fix"${above()?' hidden':''}>${T('fixChords')}</button>
          <span class="grp sm"${simple()?' hidden':''}>${T('transpAll')} <button type="button" class="ib" data-act="tb" data-d="-1">−</button><button type="button" class="ib" data-act="tb" data-d="1">+</button></span>
        </div>
        <textarea name="body" id="body" spellcheck="false" rows="20" wrap="off" autocapitalize="off" autocomplete="off">${esc(above()?C.toChordsAbove(s.body||''):(s.body||''))}</textarea>
        <p class="hint" id="bhint">${above()?T('bodyH'):T('bodyHB')}</p>
        <label>${T('notes')}<textarea name="notes" rows="3">${esc(s.notes||'')}</textarea></label>
        <div class="pdfrow" id="pdfrow"></div>
      </div>
      <div class="edr"><div class="lblrow"><b>${T('preview')}</b></div><article class="song c1" id="pv"></article></div>
    </div>
    ${isNew?'':`<p><button type="button" class="btn ghost sm danger" data-act="del">${T('del')}</button></p>`}
  </form>`;
  const f=$('#ef'),body=$('#body');
  const toCP=()=>above()?C.toChordPro(body.value):body.value;
  const cur=()=>({...s,title:f.title.value,artist:f.artist.value,key:f.key.value,capo:+f.capo.value||0,tempo:f.tempo.value,time:f.time.value,body:toCP(),notes:f.notes.value});
  const prev=()=>{if(!document.body.contains(f))return;const c=cur();c.flow=f.flow.value;$('#pv').innerHTML=sheetHTML(c,0,0,{noMeta:true});
    const L=C.sectionList(toCP());$('#fchips').innerHTML=L.length>1?`<span class="hint">${T('flowH')}</span> `+L.map(x=>`<button type="button" class="tg" data-addsec="${esc(C.abbr(x.key))}" title="${esc(x.label)}">${esc(C.abbr(x.key))}</button>`).join(' '):''};
  const chordOpts=()=>{if(!document.body.contains(f))return;const cp=toCP();const k=f.key.value||C.guessKey(cp)||'C';const minor=C.isMinorKey(k);const r=C.keyRoot(k);
    const deg=minor?[[0,'m'],[2,'dim'],[3,''],[5,'m'],[7,'m'],[7,''],[8,''],[10,'']]:[[0,''],[2,'m'],[4,'m'],[5,''],[7,''],[9,'m'],[11,'dim'],[0,'/E']];
    const fl=C.useFlats(k);const used=C.chordsIn(cp);
    const list=[...new Set([...deg.map(([n,q])=>q==='/E'?C.transposeChord(r+'/'+C.transposeChord(r,4,fl),0,fl):C.transposeChord(r,n,fl)+q),...used])];
    $('#chins').innerHTML=`<option value="">+ ${T('insChord')}</option>`+list.map(c=>`<option>${esc(c)}</option>`).join('')};
  const pdfRow=()=>{const has=(s.file&&!removePdf)||pendingFile;const nm=pendingFile?pendingFile.name:(s.file&&D.files[s.file]?D.files[s.file].name:'');
    $('#pdfrow').innerHTML=`<label class="btn sm ghost">${has?T('replacePdf'):T('attach')}<input type="file" accept="application/pdf,.pdf" hidden id="pdfin"></label>${has?` <span class="soft">📄 ${esc(nm)}</span> <button type="button" class="btn sm ghost" data-act="rmpdf">${T('removePdf')}</button>`:''}`;
    $('#pdfin').onchange=e=>{const x=e.target.files[0];if(x){pendingFile=x;removePdf=false;pdfRow()}}};
  const ins=t=>{const a=body.selectionStart,b=body.selectionEnd;body.setRangeText(t,a,b,'end');body.focus();prev()};
  prev();chordOpts();pdfRow();
  body.addEventListener('input',debounce(()=>{prev();chordOpts()},250));
  f.addEventListener('input',e=>{if(e.target!==body)prev()});
  body.addEventListener('paste',e=>{const t=(e.clipboardData||window.clipboardData).getData('text');if(!t)return;
    if(above()){/* chords already above the words: paste as it is; [bracket] chords are moved above */ if(/\[[A-G][^\]\s]{0,9}\]/.test(t)&&!t.split('\n').some(C.isChordLine)){e.preventDefault();ins(C.toChordsAbove(t))}return}
    if(!t.split('\n').some(C.isChordLine))return;e.preventDefault();ins(C.toChordPro(t));toast(T('fixChords')+' ✓')});
  if($('#cstyle'))$('#cstyle').onchange=e=>{const cp=toCP();P.chordStyle=e.target.value;saveP();body.value=above()?C.toChordsAbove(cp):cp;$('#bhint').textContent=above()?T('bodyH'):T('bodyHB');f.querySelector('[data-act=fix]').hidden=above();prev()};
  $('#secins').onchange=e=>{if(!e.target.value)return;const a=body.selectionStart;const pre=body.value.slice(0,a);ins((pre&&!pre.endsWith('\n\n')?(pre.endsWith('\n')?'\n':'\n\n'):'')+e.target.value+':\n');e.target.value=''};
  $('#chins').onchange=e=>{if(!e.target.value)return;ins(above()?e.target.value+' ':'['+e.target.value+']');e.target.value=''};
  f.addEventListener('click',async e=>{const ad=e.target.closest('[data-addsec]');if(ad){f.flow.value=(f.flow.value.trim()+' '+ad.dataset.addsec).trim();prev();return}
    const b=e.target.closest('[data-act]');if(!b)return;const a=b.dataset.act;
    if(a==='fix'){body.value=C.toChordPro(body.value);prev();chordOpts()}
    if(a==='tb'){const d=+b.dataset.d;const nk=f.key.value?C.transposeKey(f.key.value,d):'';if(nk){if(![...f.key.options].some(o=>o.value===nk))f.key.add(new Option(nk,nk));f.key.value=nk}{const t=transposeBody(toCP(),d,nk?C.useFlats(nk):d<0);body.value=above()?C.toChordsAbove(t):t}prev();chordOpts()}
    if(a==='rmpdf'){pendingFile=null;removePdf=true;pdfRow()}
    if((a==='cancel'||a==='skip')&&draft){e.preventDefault();IMPQ.shift();go(IMPQ.length?'#/edit/draft?'+now():'#/import')}
    if(a==='cancelall'&&draft){if(IMPQ.length<2||await ask(T('cancelAllQ',IMPQ.length))){IMPQ=[];go('#/import')}}
    if(a==='del'){if(await ask(T('delQ',s.title))){removeItem('song',id);go('#/songs')}}});
  f.addEventListener('submit',async e=>{e.preventDefault();const next=e.submitter&&e.submitter.dataset.next;const all=e.submitter&&e.submitter.dataset.all;
    const c=cur();c.tags=f.tags.value;c.ccli=f.ccli.value;c.flow=f.flow.value.trim();if(!c.title.trim())c.title=T('untitled');
    delete c._file;delete c._i;delete c._n;delete c._name;delete c._ocr;delete c.page;delete c.num;
    if(removePdf&&s.file){dropFile(s.file,c.id);c.file=''}
    if(pendingFile){if(s.file&&!removePdf)dropFile(s.file,c.id);c.file=await keepPdf(pendingFile)}
    if(isNew)c.created=now();
    D.songs[c.id]=c;touch('song',c.id);
    if(draft&&all){const rest=IMPQ.slice(1);IMPQ=[];for(const d of rest)await saveDraftAsIs(d);await persistNow();toast(T('savedN',rest.length+1));go('#/songs');return}
    await persistNow();toast(T('saved'));
    if(draft){IMPQ.shift();if(IMPQ.length){go('#/edit/draft?'+now());return}}
    go('#/song/'+c.id)});
}

async function keepPdf(file){const fid=uid(12);await idb.put('blobs',fid,file);D.files[fid]={id:fid,name:file.name,size:file.size,type:'application/pdf',updated:now()};
  if(file.size>6e6){D.files[fid].local=true;toast(T('tooBig'),4000)}touch('file',fid);return fid}
/* "Save all": keep the rest of the import queue without opening each one */
async function saveDraftAsIs(d){
  const c={id:uid(),title:(d.title||'').trim()||T('untitled'),artist:d.artist||'',key:d.key||'',capo:+d.capo||0,tempo:d.tempo||'',time:d.time||'',tags:d.tags||'',ccli:d.ccli||'',notes:d.notes||'',body:d.body||'',flow:d.flow||'',file:'',created:now()};
  if(d._file)c.file=await keepPdf(d._file);
  D.songs[c.id]=c;touch('song',c.id);
}

/* ---------------- setlists ---------------- */
let SETF=null;/* which lineup section is shown: null = all, '' = worship team, or a small group id */
try{const x=localStorage.getItem('songs-setf');if(x!=null)SETF=x==='*'?null:x}catch(e){}
let PG=null;
/* Archives: lineups dated before yesterday move out of the main list (still open, play and copy as usual) */
let ARCH=false;
const archCut=()=>{const d=new Date();d.setDate(d.getDate()-1);return ymd(d)};
const isArch=s=>!!s.date&&s.date<archCut();
function viewSets(v){
  const cut=archCut(),every=liveSets(),nArch=every.filter(isArch).length;if(!nArch)ARCH=false;
  /* latest date on top, in Lineups and in Archives */
  const all=every.filter(s=>ARCH===isArch(s)).sort((a,b)=>(b.date||'').localeCompare(a.date||'')||b.updated-a.updated);
  const groups=live(D.groups).sort((a,b)=>(a.name||'').localeCompare(b.name||''));
  const role=ROLE(),team=!!wsMeta().team;
  /* sections: Worship team, then each small group (a small group link only ever gets its own group's lineups) */
  const showSec=team&&role!=='group'&&(groups.length||all.some(s=>s.grp));
  if(SETF!=null&&SETF!==''&&!groups.some(g=>g.id===SETF))SETF=null;
  const sets=showSec&&SETF!=null?all.filter(s=>(s.grp||'')===SETF):all;
  const row=s=>`<li><a href="#/set/${s.id}"><span class="t">${esc(s.name||T('setName'))}${showSec&&SETF==null?` <small class="secb">${esc(grpName(s.grp||''))}</small>`:''}${s.priv?` <small class="secb">👤 ${T('privB')}</small>`:''}${canSet(s)?'':' 🔒'}</span><span class="a">${s.date?esc(fmtDate(s.date)):''}${team&&s.cbyr?' · '+esc(s.cby?T('byShort',s.cby):T('byShortLink',s.cbyr==='group'?T('rsGroup',grpName(s.cbyg||'')):s.cbyr==='team'?T('rsTeam'):T('rsAdmin'))):''}</span><span class="k">${(s.items||[]).length}</span></a></li>`;
  const chip=(val,label)=>`<button class="tg" data-sec="${val==null?'*':esc(val)}" aria-pressed="${SETF===val}">${esc(label)}</button>`;
  v.innerHTML=(ARCH?`<div class="bar"><button class="btn ghost sm" data-act="arch0">‹ ${T('sets')}</button><h2 class="vh">🗄 ${T('archT')}${role==='group'?' · '+esc(grpName(MYGRP())):''}</h2></div><p class="soft small">${T('archP')}</p>`
  :`<div class="bar"><h2 class="vh">${T('sets')}${role==='group'?' · '+esc(grpName(MYGRP())):''}</h2><button class="btn" data-act="new">+ ${T('newSet')}</button></div>
  ${crewEntry()}${mineHTML()}`)+`
  ${showSec?`<div class="row secrow">${chip(null,T('allSec'))}${chip('',T('secWorship'))}${groups.map(g=>chip(g.id,g.name||T('secGroup1'))).join('')}</div>`:''}
  ${sets.length>10?`<div class="filters">${perSelect('lper','perSets')}<span class="soft">${T('countSets',sets.length)}</span></div>`:''}
  <p class="trashlink">${!ARCH&&nArch?`<a href="#/sets" data-act="arch1">🗄 ${T('archT')} (${nArch})</a> `:''}${(n=>n&&!ARCH?`<a href="#/trash">🗑 ${T('trashT')} (${n})</a>`:'')(trashed().filter(x=>x[0]==='set').length)}</p>
  <ul class="list sets">${sets.length?(PG=pageSlice(sets,'perSets',LPAGE),LPAGE=PG.page,PG.items).map(row).join(''):`<li class="empty">${ARCH?T('archNone'):nArch?T('noCurSets'):T('noSets')}</li>`}</ul>${sets.length?pagerHTML(PG):''}
  ${!ARCH&&nArch&&sets.length>4?`<p class="trashlink"><a href="#/sets" data-act="arch1">🗄 ${T('archSee',nArch)}</a></p>`:''}`;
  if(!ARCH)v.insertAdjacentHTML('beforeend',role==='group'?wtBox('group','wtGroup'):wtBox('study','wtStudy'));
  if($('#lper'))$('#lper').onchange=e=>{P.perSets=+e.target.value;saveP();LPAGE=0;viewSets(v)};
  if($('details.mine'))$('details.mine').ontoggle=e=>{MINEOPEN=e.target.open};
  if($('#crewme'))$('#crewme').onchange=e=>{const x=e.target.value;if(!x)return;setCrewMe(x==='-'?'':x);viewSets(v)};
  v.onclick=e=>{const pb=e.target.closest('[data-pg]');if(pb){LPAGE+=+pb.dataset.pg;viewSets(v);window.scrollTo({top:0});return}
    const ab=e.target.closest('[data-act=arch1],[data-act=arch0]');if(ab){e.preventDefault();ARCH=ab.dataset.act==='arch1';LPAGE=0;viewSets(v);window.scrollTo({top:0});return}
    const c=e.target.closest('[data-sec]');if(c){SETF=c.dataset.sec==='*'?null:c.dataset.sec;LPAGE=0;try{localStorage.setItem('songs-setf',c.dataset.sec)}catch(err){}viewSets(v);return}
    if(e.target.closest('[data-act=new]')){
      /* a new lineup goes to the section being looked at, the small group of a small group link, or the worship team */
      let grp=role==='group'?MYGRP():role==='admin'&&SETF?SETF:'';
      const id=uid();D.sets[id]={id,name:'',date:nextSunday(),items:[],grp,updated:now(),...mkBy()};touch('set',id);go('#/set/'+id)}
    if(e.target.closest('[data-act=crewcal]'))calDlg()};
}
function fmtDate(d){try{return new Date(d+'T00:00').toLocaleDateString(LANG==='tl'?'fil-PH':'en-PH',{weekday:'short',month:'short',day:'numeric',year:'numeric'})}catch(e){return d}}
function ymd(d){return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')}
function nextSunday(){const d=new Date();d.setDate(d.getDate()+((7-d.getDay())%7));return ymd(d)}
function setKey(item){const s=D.songs[item.song];return item.key||(s&&s.key)||''}
function viewSet(v,id){
  const S=D.sets[id];
  if(S&&!seeSet(S)){toast(T('privNot'),6000);go('#/sets');return}
  const ro=!canSet(S);/* another section's lineup: look, but do not change */
  const groups=live(D.groups).sort((a,b)=>(a.name||'').localeCompare(b.name||''));
  const draw=()=>{
    /* sermon decks sent from Pangaral stay in the lineup between the songs */
    const items=(S.items||[]).filter(i=>i.deck||D.songs[i.song]&&!D.songs[i.song].deleted);
    v.innerHTML=`<div class="songtop"><a class="btn ghost sm" href="#/sets">‹ ${T('sets')}</a><div class="sp"></div>
      <button class="btn ghost sm" data-act="tv" title="${esc(T('tvTip'))}"${items.length?'':' disabled'}>📺 ${T('tvBtn')}</button>      <button class="btn sm" data-act="play"${items.length?'':' disabled'}>▶ ${T('play')}</button>
      <details class="menu"><summary class="btn ghost sm" aria-label="More">⋯</summary><div class="mnu">
        <button data-act="text">${T('copyText')}</button>${ro?'':`<button data-act="dup">${T('dup')}</button><button data-act="del" class="danger">${T('del')}</button>`}</div></details></div>
    ${ro?`<p class="impnote">🔒 ${T('lockedSet')}</p>`:''}${madeBy(S)}
    <div class="eg set-h"><label class="f2">${T('setName')}<input id="sn" value="${esc(S.name||'')}" placeholder="${LANG==='tl'?'hal. Sunday Service, Cell Group Biyernes':'e.g. Sunday Service, Friday Cell Group'}"${ro?' readonly':''}></label><label>${T('date')}<input id="sd" type="date" value="${esc(S.date||'')}"${ro?' readonly':''}></label>
      ${wsMeta().team&&canAdmin()&&groups.length?`<label>${T('lineupFor')}<select id="sg"><option value="">${esc(T('secWorship'))}</option>${groups.map(g=>`<option value="${esc(g.id)}"${S.grp===g.id?' selected':''}>${esc(g.name||T('secGroup1'))}</option>`).join('')}</select></label>`:wsMeta().team&&(S.grp||groups.length)?`<p class="soft small">${T('lineupFor')}: ${esc(grpName(S.grp||''))}</p>`:''}</div>
    ${wsMeta().team&&!ro&&ROLE()!=='group'&&(!S.cbyd||S.cbyd===P.dev)?`<label class="privrow" style="display:block;margin:.5em 0;line-height:1.4"><input type="checkbox" id="spriv" style="width:1.2em;height:1.2em;display:inline-block;vertical-align:middle;margin:0 .35em 0 0"${S.priv?' checked':''}> 👤 <b>${T('privL')}</b><span class="soft small"> · ${T('privP')}</span></label>`:S.priv?`<p class="soft small">👤 ${T('privL')}</p>`:''}
    ${annCard(S)}<div class="row sharerow"><button class="btn" data-act="ann">📣 ${T('annBtn')}</button><button class="btn ghost" data-act="share">🔗 ${T('share')}</button><button class="btn ghost" data-act="text">${T('copyText')}</button>${crewFor(S.date,S).list.length?`<button class="btn ghost" data-act="crewtext">🎤 ${T('crewCopy')}</button>`:''}</div>
    ${crewHTML(S.date,S,ro)}
    <ol class="setl" id="setl">${items.map((it,i)=>{const s=it.deck?null:D.songs[it.song];return `<li data-i="${i}" draggable="true"${it.deck?' class="deck"':''}><span class="h" aria-hidden="true">⋮⋮</span><span class="n">${i+1}</span>
      ${it.deck?`<a class="t" href="#/play/${id}/${i}">${dIcon(D.decks[it.deck],it)} ${esc((D.decks[it.deck]&&D.decks[it.deck].title)||it.title||T('deckItem'))}<small>${esc((t=>t==='ann'?(it.n||0)+' slide'+((it.n||0)===1?'':'s')+' · announcement':t==='cd'?'Countdown':t==='pic'?'Picture':T('deckSub',it.n||0))((D.decks[it.deck]&&D.decks[it.deck].type)||it.t))}</small></a>`:`<a class="t" href="#/play/${id}/${i}">${esc(s.title)}<small>${esc(s.artist||'')}</small></a>`}
      ${ro?(it.deck?'':`<span class="k">${esc(setKey(it))}</span>`):`${it.deck?'':`<select data-act="ik" data-i="${i}" aria-label="${T('key')}">${keyOpts(setKey(it),'—')}</select>`}
      <button class="ib" data-act="up" data-i="${i}" aria-label="${T('moveUp')}"${i?'':' disabled'}>↑</button><button class="ib" data-act="dn" data-i="${i}" aria-label="${T('moveDown')}"${i<items.length-1?'':' disabled'}>↓</button>${it.deck?'':`<button class="ib" data-act="rep" data-i="${i}" aria-label="${esc(T('repeatSong'))}" title="${esc(T('repeatSong'))}">⧉</button>`}<button class="ib" data-act="rm" data-i="${i}" aria-label="${T('remove')}">✕</button>`}</li>`}).join('')}</ol>
    ${ro?'':`<button class="btn ghost" data-act="add">+ ${T('addSongs')}</button>`}${byLine(S)}`;
    if(!ro)S.items=items;
    if($('#sg'))$('#sg').onchange=e=>{S.grp=e.target.value;touch('set',id)};
    if($('#spriv'))$('#spriv').onchange=e=>{if(e.target.checked){S.priv=1;S.cbyd=S.cbyd||devId()}else delete S.priv;touch('set',id);draw()};
    $('#sn').oninput=debounce(e=>{S.name=e.target.value;touch('set',id)},500);
    $('#sd').onchange=e=>{S.date=e.target.value;touch('set',id);draw()};
    if($('#crew'))$('#crew').ontoggle=()=>{P.crewOpen=$('#crew').open;saveP()};
    /* drag to reorder (desktop); arrows work everywhere */
    let from=null;
    $$('#setl li').forEach(li=>{li.ondragstart=()=>{from=+li.dataset.i;li.classList.add('drag')};li.ondragend=()=>li.classList.remove('drag');
      li.ondragover=e=>e.preventDefault();li.ondrop=e=>{e.preventDefault();if(ro)return;const to=+li.dataset.i;if(from==null||from===to)return;const [m]=S.items.splice(from,1);S.items.splice(to,0,m);touch('set',id);draw()}});
  };
  draw();
  v.onclick=async e=>{const b=e.target.closest('[data-act]');if(!b)return;const a=b.dataset.act,i=+b.dataset.i;
    if(ro&&['up','dn','rm','add','dup','del'].includes(a))return;
    if(a==='up'&&i>0){[S.items[i-1],S.items[i]]=[S.items[i],S.items[i-1]];touch('set',id);draw()}
    if(a==='dn'&&i<S.items.length-1){[S.items[i+1],S.items[i]]=[S.items[i],S.items[i+1]];touch('set',id);draw()}
    if(a==='rm'){S.items.splice(i,1);touch('set',id);draw()}
    if(a==='rep'){S.items.splice(i+1,0,{...S.items[i]});touch('set',id);draw();toast(T('repeated'),4000)}
    if(a==='add')pickSongs(id,draw);
    if(a==='play'){modal(`<h2>▶ ${T('playHow')}</h2><div class="playpick">
        <button class="pp${P.playMode!=='band'?' on':''}" data-pm="sing"><b>🎤 ${T('playSing')}</b><span>${T('playSingP')}</span></button>
        <button class="pp${P.playMode==='band'?' on':''}" data-pm="band"><b>🎸 ${T('playBand')}</b><span>${T('playBandP')}</span></button></div>
        <div class="row end"><button class="btn ghost" data-a="no">${T('cancel')}</button></div>`);
      $('#dlg-in').onclick=e2=>{const pm=e2.target.closest('[data-pm]');if(pm){P.playMode=pm.dataset.pm;saveP();closeModal();go('#/play/'+id+'/0');return}if(e2.target.closest('[data-a=no]'))closeModal()};return}
    if(a==='tv'){const w=wsMeta();window.open('/presenter/?set='+encodeURIComponent(id)+(w.team?'#team='+w.team.id:'#local'),'awitan-presenter');return}
    if(a==='share')shareSet(id);
    if(a==='ann'){annDialog(id,draw);return}
    if(a==='annlater'){P.annSkip=P.annSkip||{};P.annSkip[id]=1;saveP();draw();return}
    if(a==='text'){closeMenus();copyText(setText(S))}
    if(a==='crewtext'){copyText((S.name||'Lineup')+(S.date?' · '+fmtDate(S.date):'')+'\n\n'+crewText(S.date,S))}
    if(a==='crewsvc'){if(ro)return;S.svc=b.dataset.k==='-'?'':b.dataset.k;touch('set',S.id);draw();return}
    if(a==='dup'){closeMenus();const n=uid();D.sets[n]={...JSON.parse(JSON.stringify(S)),id:n,name:(S.name||'')+' (2)',grp:ROLE()==='group'?MYGRP():(S.grp||'')};['cby','cbyr','cbyg','cbyd','cat'].forEach(k=>delete D.sets[n][k]);Object.assign(D.sets[n],mkBy());touch('set',n);go('#/set/'+n)}
    if(a==='del'){closeMenus();if(await ask(T('delSetQ',S.name||T('setName')))){removeItem('set',id);go('#/sets')}}};
  v.onchange=e=>{if(ro)return;if(e.target.dataset.act==='ik'){const i=+e.target.dataset.i;const s=D.songs[S.items[i].song];const val=e.target.value;S.items[i].key=val&&val!==(s.key||'')?val:'';touch('set',id)}};
}
/* ---------- who serves on this lineup's date: from Takda (agapay.dunong.org/scheduler) ----------
   A team library shows what Takda sent to the team (D.scheds). "On this device" reads Takda's own saved schedules. */
function takdaLocal(){const out=[];try{
  const books=JSON.parse(localStorage.getItem('takda-books')||'null')||[{id:'main',name:''}];
  for(const b of books){const d=JSON.parse(localStorage.getItem(b.id==='main'?'freesched-v1':'takda-b-'+b.id)||'null');if(!d||!Array.isArray(d.scheds))continue;
    out.push({name:b.name||'Worship team',title:(d.set&&d.set.title)||'',scheds:d.scheds.map(s=>({name:s.name,cols:s.cols.map(c=>c.name),rows:s.rows.map(r=>({d:r.date,t:r.time||'',l:r.label||'',x:r.text?1:0,c:r.text?[]:s.cols.map(c=>((r.cells||{})[c.id]||[]).slice(0,c.n).filter(e=>e&&e.n).map(e=>e.n))}))}))})}}catch(e){}return out}
const nrm=s=>String(s||'').trim().replace(/\s+/g,' ').toLowerCase();
const crewSrc=()=>wsMeta().team?live(D.scheds||{}):takdaLocal();
function crewNames(){const m=new Map();for(const b of crewSrc())for(const s of b.scheds||[])for(const r of s.rows||[])for(const a of r.c||[])for(const n of a)if(n&&!m.has(nrm(n)))m.set(nrm(n),n);return[...m.values()].sort((a,b)=>a.localeCompare(b))}
/* "This is me": the name this person picked on this device (shared with Takda's My schedules), or their Awitan name when it is on the schedule */
function crewMe(){if(P.crewMe==='-')return '';const names=crewNames(),has=n=>n?names.find(x=>nrm(x)===nrm(n))||'':'';let tk='';try{tk=localStorage.getItem('freesched-me')||''}catch(e){}
  return has(P.crewMe)||(!P.crewMe&&(has(P.myName)||has(tk)))||''}
function setCrewMe(n){P.crewMe=n||'-';saveP();if(n)try{localStorage.setItem('freesched-me',n)}catch(e){}}
function myCrew(me){const out=[],from=ymd(new Date());if(!me)return out;const k=nrm(me);
  for(const b of crewSrc())for(const s of b.scheds||[])for(const r of s.rows||[]){if(r.x||!r.d||r.d<from)continue;const roles=(s.cols||[]).filter((c,i)=>(r.c&&r.c[i]||[]).some(n=>nrm(n)===k));if(roles.length)out.push({d:r.d,t:r.t||'',l:r.l||'',svc:s.name||'',book:b.name||'',roles})}
  return out.sort((a,b)=>a.d.localeCompare(b.d)||a.t.localeCompare(b.t))}
/* ---------- the whole worship team schedule (view only) ---------- */
function crewEntry(){return crewSrc().some(b=>(b.scheds||[]).some(s=>(s.rows||[]).length))?`<p class="row" style="margin:4px 0 10px"><a class="btn" href="#/crew">📅 ${esc(T('fullBtn'))}</a></p>`:''}
let CREWV={past:false,mine:false},MINEOPEN=false; /* My schedule: closed each time Lineups is opened, kept as the person leaves it while there */
function crewBlocks(){const today=ymd(new Date()),me=nrm(crewMe()),out=[];
  crewSrc().forEach(b=>(b.scheds||[]).forEach(s=>{
    let rows=(s.rows||[]).filter(r=>r.d&&(CREWV.past?r.d<today:r.d>=today));
    if(CREWV.mine&&me)rows=rows.filter(r=>!r.x&&(r.c||[]).some(a=>(a||[]).some(n=>nrm(n)===me)));
    rows.sort((x,y)=>CREWV.past?(y.d.localeCompare(x.d)||y.t.localeCompare(x.t)):(x.d.localeCompare(y.d)||x.t.localeCompare(y.t)));
    out.push({book:b.name||'',title:b.title||'',at:b.at||0,by:b.by||'',svc:s.name||'',cols:s.cols||[],rows})}));
  return out}
function crewTextAll(){return crewBlocks().filter(k=>k.rows.length).map(k=>'📅 '+[k.book,k.svc].filter(Boolean).join(' · ').toUpperCase()+'\n'+k.rows.map(r=>'\n'+fmtDate(r.d)+(r.t?' · '+r.t:'')+(r.l&&!r.x?' · '+r.l:'')+'\n'+(r.x?r.l:k.cols.map((c,i)=>(r.c&&r.c[i]||[]).length?c+': '+r.c[i].join(', '):'').filter(Boolean).join('\n'))).join('\n')).join('\n\n')}
function viewCrew(v){
  const me=nrm(crewMe()),blocks=crewBlocks(),many=new Set(blocks.map(k=>k.book)).size>1,sets=liveSets();
  const nm=n=>me&&nrm(n)===me?`<mark class="me">${esc(n)}</mark>`:esc(n);
  const chip=(k,on,l)=>`<button class="tg" data-cv="${k}" aria-pressed="${on}">${esc(l)}</button>`;
  let h=`<p class="soft small" style="margin:0 0 4px"><a href="#/sets">‹ ${esc(T('fullBack'))}</a></p><h2 class="vh">📅 ${esc(T('fullT'))}</h2>
    <div class="row secrow" role="group">${chip('coming',!CREWV.past,T('fullComing'))}${chip('past',CREWV.past,T('fullPast'))}${me?chip('mine',CREWV.mine,'⭐ '+T('fullMine')):''}</div>`;
  if(!blocks.length)h+=`<p class="soft">${esc(T('fullNoSched'))}</p>`;
  blocks.forEach(k=>{
    h+=`<section class="fullsec"><h3>${esc([many?k.book:'',k.svc].filter(Boolean).join(' · ')||T('crewT'))}</h3>${k.title?`<p class="soft small" style="margin:-4px 0 8px">${esc(k.title)}</p>`:''}`;
    if(!k.rows.length){h+=`<p class="soft">${esc(T('fullNone'))}</p></section>`;return}
    h+='<div class="fullgrid">'+k.rows.map(r=>{const st=sets.find(x=>x.date===r.d&&(!x.grp||ROLE()==='group'));
      const mineHere=me&&!r.x&&(r.c||[]).some(a=>(a||[]).some(n=>nrm(n)===me));
      return `<article class="fullday${mineHere?' minec':''}"><div class="fd"><b>${esc(fmtDate(r.d))}</b>${r.t?` · ${esc(r.t)}`:''}${r.l&&!r.x?`<br><span class="soft small">${esc(r.l)}</span>`:''}</div>`+
        (r.x?`<p class="fev">${esc(r.l)}</p>`:`<dl>${k.cols.map((c,i)=>(r.c&&r.c[i]||[]).length?`<dt>${esc(c)}</dt><dd>${r.c[i].map(nm).join(', ')}</dd>`:'').join('')}</dl>`)+
        (st?`<p class="small" style="margin:6px 0 0"><a href="#/set/${st.id}">${esc(T('fullOpen'))} ›</a></p>`:'')+`</article>`}).join('')+'</div>';
    if(k.at)h+=`<p class="soft small">${esc(T('crewUpd',new Date(k.at).toLocaleString(LANG==='tl'?'fil-PH':'en-PH',{month:'short',day:'numeric',hour:'numeric',minute:'2-digit'}),k.by))}</p>`;
    h+='</section>'});
  if(blocks.some(k=>k.rows.length))h+=`<p class="row"><button class="btn" data-cv="copy">📋 ${esc(T('fullCopy'))}</button></p>`;
  v.innerHTML=h;
  v.onclick=e=>{const b=e.target.closest('[data-cv]');if(!b)return;const k=b.dataset.cv;
    if(k==='copy'){copyText(crewTextAll());return}
    if(k==='coming')CREWV.past=false;if(k==='past')CREWV.past=true;if(k==='mine')CREWV.mine=!CREWV.mine;viewCrew(v)}}
function mineHTML(){
  if(!crewSrc().length)return '';const names=crewNames();if(!names.length)return '';const me=crewMe();
  const pick=`<select id="crewme" aria-label="${esc(T('minePick'))}"><option value="">${esc(T('minePick'))}…</option>${names.map(n=>`<option${n===me?' selected':''}>${esc(n)}</option>`).join('')}<option value="-">${esc(T('mineNot'))}</option></select>`;
  if(!me)return P.crewMe==='-'?'':`<div class="crew mine"><p style="margin:2px 0 8px">🎤 ${esc(T('mineWho'))}</p>${pick}</div>`;
  const list=myCrew(me),wk=ymd(new Date(Date.now()+6*864e5)),sets=liveSets(),many=new Set(list.map(x=>x.book)).size>1;
  const li=x=>{const cand=sets.filter(s=>s.date===x.d&&(!s.grp||ROLE()==='group'));const st=cand.find(s=>crewFor(x.d,s).pick===svcKey(x))||cand.find(s=>!crewFor(x.d,s).pick)||cand[0];const lbl=`<b>${esc(fmtDate(x.d))}</b>${x.d<=wk?` <span class="wk">${esc(T('mineWeek'))}</span>`:''}<br><span class="soft">${esc([many?x.book:'',x.svc,x.t,x.l].filter(Boolean).join(' · '))}</span> — ${x.roles.map(esc).join(', ')}`;
    return `<li>${st?`<a href="#/set/${st.id}">${lbl}</a>`:lbl}</li>`};
  const nx=list[0];
  return `<details class="crew mine"${MINEOPEN?' open':''}><summary>⭐ ${esc(T('mineT'))} · ${esc(me)}${nx?` <span class="soft small">· ${esc(T('mineNext',fmtDate(nx.d),nx.roles.join(', ')))}</span>`:''}</summary>${list.length?`<ul class="minel">${list.slice(0,6).map(li).join('')}</ul>${list.length>6?`<p class="soft small">${esc(T('mineMore',list.length-6))}</p>`:''}`:`<p class="soft">${esc(T('mineNone'))}</p>`}<p class="row" style="margin:8px 0"><button class="btn" data-act="crewcal">📅 ${esc(T('calBtn'))}</button></p><p class="soft small">${esc(T('mineChange'))} ${pick}</p></details>`}
/* ---------- my serving dates in a calendar app ---------- */
function icsLocal(me){const pad=n=>String(n).padStart(2,'0'),e=x=>String(x||'').replace(/\\/g,'\\\\').replace(/;/g,'\\;').replace(/,/g,'\\,').replace(/\n/g,'\\n');
  const L=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Dunong Agapay//Takda//EN','X-WR-CALNAME:'+e(me)];
  myCrew(me).forEach((x,i)=>{const d=x.d.replace(/-/g,''),m=String(x.t).match(/(\d{1,2})(?::(\d{2}))?\s*([ap])/i);L.push('BEGIN:VEVENT','UID:'+d+'-'+i+'-'+nrm(x.svc).replace(/\W/g,'')+'@agapay.dunong.org','DTSTAMP:'+new Date().toISOString().replace(/[-:]/g,'').replace(/\.\d+/,''));
    if(m){let h=+m[1]%12+(/p/i.test(m[3])?12:0);const mi=+(m[2]||0);L.push('DTSTART:'+d+'T'+pad(h)+pad(mi)+'00','DTEND:'+d+'T'+pad(Math.min(23,h+2))+pad(h+2>23?59:mi)+'00')}
    else{const n=new Date(x.d+'T00:00');n.setDate(n.getDate()+1);L.push('DTSTART;VALUE=DATE:'+d,'DTEND;VALUE=DATE:'+ymd(n).replace(/-/g,''))}
    L.push('SUMMARY:'+e(x.roles.join(', ')+' · '+[x.svc,x.l].filter(Boolean).join(' · ')),'BEGIN:VALARM','ACTION:DISPLAY','DESCRIPTION:'+e(x.roles.join(', ')),'TRIGGER:-P3D','END:VALARM','END:VEVENT')});
  L.push('END:VCALENDAR');return L.join('\r\n')+'\r\n'}
function calDownload(me){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([icsLocal(me)],{type:'text/calendar'}));a.download=(me.replace(/[^\w .-]+/g,'')||'schedule')+'.ics';document.body.appendChild(a);a.click();a.remove()}
async function calDlg(){const me=crewMe();if(!me)return;const w=wsMeta();
  const dl=`<button class="btn ghost" data-a="dl">⬇ ${esc(T('calDl'))}</button>`;
  if(!w.team){modal(`<h3>📅 ${esc(T('calBtn'))}</h3><p class="soft">${esc(T('calLocal'))}</p><div class="row">${dl}<button class="btn" data-a="no">${esc(T('done'))}</button></div>`);
    $('#dlg-in').onclick=e=>{const a=e.target.closest('[data-a]');if(!a)return;if(a.dataset.a==='dl')calDownload(me);closeModal()};return}
  modal(`<h3>📅 ${esc(T('calBtn'))}</h3><p class="soft">⏳</p>`);
  let tok;try{tok=(await api('/api/t/'+w.team.id+'/cal',{method:'POST',body:{name:me}})).tok}catch(e){modal(`<h3>📅 ${esc(T('calBtn'))}</h3><p>${esc(T('calErr'))}</p><div class="row">${dl}<button class="btn" data-a="no">${esc(T('done'))}</button></div>`);
    $('#dlg-in').onclick=e=>{const a=e.target.closest('[data-a]');if(!a)return;if(a.dataset.a==='dl')calDownload(me);closeModal()};return}
  const https=API+'/api/cal/'+tok+'.ics',webcal=https.replace(/^https?:/,'webcal:');
  modal(`<h3>📅 ${esc(T('calBtn'))}</h3><p class="soft">${esc(T('calP',me))}</p>
    <div class="row" style="flex-direction:column;align-items:stretch;gap:8px">
      <a class="btn pri" target="_blank" rel="noopener" href="https://calendar.google.com/calendar/render?cid=${encodeURIComponent(webcal)}">${esc(T('calGoogle'))}</a>
      <a class="btn" href="${esc(webcal)}">${esc(T('calApple'))}</a>
      <button class="btn ghost" data-a="copy">🔗 ${esc(T('calCopy'))}</button>${dl}</div>
    <p class="soft small">${esc(T('calNote'))}</p><div class="row"><button class="btn" data-a="no">${esc(T('done'))}</button></div>`);
  $('#dlg-in').onclick=e=>{const a=e.target.closest('[data-a]');if(!a)return;if(a.dataset.a==='copy'){copyText(https);return}if(a.dataset.a==='dl')calDownload(me);closeModal()}}
/* one lineup = one service: the lineup keeps the service it is for (S.svc). With none picked, a service whose name is in the
   lineup's name is used (e.g. "Youth Service" → Youth); otherwise every service of that date is shown */
const svcKey=x=>x.svc+'|'+x.time;
function crewFor(date,S){if(!date)return{any:false,list:[],all:[]};const src=crewSrc();const all=[];
  for(const b of src)for(const s of b.scheds||[])for(const r of s.rows||[])if(r.d===date)all.push({bid:b.id||'',book:b.name||'',at:b.at||0,by:b.by||'',svc:s.name||'',time:r.t||'',label:r.l||'',text:!!r.x,roles:(s.cols||[]).map((c,i)=>({role:c,names:(r.c&&r.c[i])||[]})).filter(x=>x.names.length)});
  let list=all,pick='';const keys=[...new Set(all.map(svcKey))];
  if(S&&keys.length>1){
    if(S.svc&&keys.includes(S.svc)){pick=S.svc;list=all.filter(x=>svcKey(x)===pick)}
    else if(!S.svc){const nmS=nrm(S.name);const hit=nmS?keys.filter(k=>{const n=nrm(k.split('|')[0]);return n&&nmS.includes(n)}):[];if(hit.length===1){pick=hit[0];list=all.filter(x=>svcKey(x)===pick)}}}
  return{any:src.length>0,list,all,keys,pick}}
function crewHTML(date,S,ro){const c=crewFor(date,S);if(!c.any)return '';
  const many=new Set(c.list.map(x=>x.book)).size>1,me=nrm(crewMe()),nm=n=>me&&nrm(n)===me?`<mark class="me">${esc(n)}</mark>`:esc(n);
  const mine=me?[...new Set(c.list.flatMap(x=>x.roles.filter(r=>r.names.some(n=>nrm(n)===me)).map(r=>r.role)))]:[];
  const body=c.list.length?c.list.map(x=>`<div class="crew1"><b>${esc([many?x.book:'',x.svc,x.time,x.text?'':x.label].filter(Boolean).join(' · '))}</b>${x.text?`<p class="soft">${esc(x.label)}</p>`:x.roles.length?`<dl>${x.roles.map(r=>`<dt>${esc(r.role)}</dt><dd>${r.names.map(nm).join(', ')}</dd>`).join('')}</dl>`:`<p class="soft">${T('crewEmpty')}</p>`}</div>`).join(''):`<p class="soft">${T('crewNone')}</p>`;
  const lab=k=>{const x=c.all.find(y=>svcKey(y)===k);return [x.svc,x.time].filter(Boolean).join(' · ')||T('crewT')};
  const chips=S&&c.keys.length>1?`<div class="row crewsvc" role="group" aria-label="${esc(T('crewSvc'))}"><span class="soft small">${esc(T('crewSvc'))}</span><button class="tg" data-act="crewsvc" data-k="-" aria-pressed="${!c.pick}"${ro?' disabled':''}>${esc(T('crewAll'))}</button>${c.keys.map(k=>`<button class="tg" data-act="crewsvc" data-k="${esc(k)}" aria-pressed="${c.pick===k}"${ro?' disabled':''}>${esc(lab(k))}</button>`).join('')}</div>`:'';
  const upd=(c.list.find(x=>x.at)||c.all.find(x=>x.at)||{});
  return `<details class="crew" id="crew"${P.crewOpen===false?'':' open'}><summary>🎤 ${T('crewT')}${c.list.length?'':' · '+T('crewNoneS')}${mine.length?` · <span class="wk">⭐ ${esc(T('crewYou',mine.join(', ')))}</span>`:''}</summary>${chips}${body}${upd.at?`<p class="soft small">${esc(T('crewUpd',new Date(upd.at).toLocaleString(LANG==='tl'?'fil-PH':'en-PH',{month:'short',day:'numeric',hour:'numeric',minute:'2-digit'}),upd.by))}</p>`:''}${crewEdit(c)}</details>`}
/* editors get a straight link to change this schedule in Takda; everyone else sees where it comes from */
function crewEdit(c){const w=wsMeta(),bid=(c.list.find(x=>x.bid)||{}).bid;
  if(w.team&&ROLE()==='admin'&&bid)return `<p class="small"><a class="btn" href="/scheduler/#team=${encodeURIComponent(w.team.id)}&b=${encodeURIComponent(bid)}">✎ ${T('crewEdit')}</a></p>`;
  return `<p class="soft small">${T('crewFrom')} <a href="/scheduler/">Takda</a></p>`}
function crewText(date,S){const c=crewFor(date,S);if(!c.list.length)return '';
  return '🎤 '+T('crewT')+'\n'+c.list.map(x=>[x.svc,x.time].filter(Boolean).join(' · ')+'\n'+(x.text?x.label:x.roles.map(r=>'• '+r.role+': '+r.names.join(', ')).join('\n'))).join('\n\n')}
/* ---------- announce a new lineup in Messenger, Viber or email: event, date, who made it, songs, who is serving ---------- */
function annCard(S){
  if(S.ann)return `<p class="soft small annd">📣 ${esc(T('annDone',byWhen(S.ann)))}</p>`;
  const mine=S.cbyd?S.cbyd===P.dev:!wsMeta().team&&now()-(S.created||S.updated||0)<3*864e5;
  if(!mine||(P.annSkip||{})[S.id])return '';
  return `<section class="welcome remind annnew"><p>📣 ${T('annNew')}</p><div class="row"><button class="btn sm" data-act="ann">${T('annBtn')}</button><button class="btn sm ghost" data-act="annlater">${T('annLater')}</button></div></section>`}
function annText(S,o,link){
  const d=S.date?fmtDate(S.date):'',c=crewFor(S.date,S),named=c.list.filter(x=>x.text||x.roles.length);
  const time=[...new Set(c.list.map(x=>x.time).filter(Boolean))].join(' / ');
  const g=S.grp&&(D.groups[S.grp]||{}).name;
  const who=S.cby||(S.cbyr?(S.cbyr==='group'?T('rsGroup',grpName(S.cbyg||'')):S.cbyr==='team'?T('rsTeam'):T('rsAdmin')):(P.myName||''));
  const L=[T('annHead')+': '+(S.name||'Lineup')+(g?' ('+T('annFor',g)+')':'')];
  if(d)L.push('📅 '+d+(time?' · '+time:''));
  const w=wsMeta();if(w&&w.team&&w.name)L.push('⛪ '+w.name);
  if(who)L.push('👤 '+T('annBy',who));
  if(o.songs){const it=playItems(S);if(it.length){L.push('','🎵 '+T('annSongs'));it.forEach((x,i)=>{if(x.deck){const dk=D.decks[x.deck]||{};const t=dk.type||x.t;if(t==='cd'||t==='pic')return;L.push((i+1)+'. '+(t==='ann'?T('annAnn'):T('annSermon'))+': '+(dk.title||x.title||''));return}
    const s=D.songs[x.song],k=setKey(x);L.push((i+1)+'. '+s.title+(k?' ('+k+')':''))})}}
  if(o.crew&&named.length){L.push('','🎤 '+T('annCrew'));named.forEach(x=>{const h=[c.keys&&c.keys.length>1||named.length>1?x.svc:'',named.length>1?x.time:''].filter(Boolean).join(' · ');if(h)L.push(h);
    if(x.text)L.push(x.label);else x.roles.forEach(r=>L.push('• '+r.role+': '+r.names.join(', ')))})}
  if(o.link&&link)L.push('',T('annOpen')+' '+link);
  return L.join('\n')}
async function annLinkFor(S){const w=wsMeta();
  if(w.team){try{const r=await api('/api/t/'+w.team.id+'/shares',{method:'POST',body:{kind:'set',ref:S.id}});sync();return SITE+'/songs/live/?s='+r.sid+'&t='+w.team.id+'&l='+S.id}catch(e){return ''}}
  try{return SITE+'/songs/live/#d='+await b64url(JSON.stringify(setPayload(S)))}catch(e){return ''}}
function annDialog(id,after){
  const S=D.sets[id];if(!S)return;
  const hasCrew=crewFor(S.date,S).list.some(x=>x.text||x.roles.length);
  const o={songs:P.annSongs!==false,crew:hasCrew&&P.annCrew!==false,link:P.annLink!==false};let link=null,edited=false;
  modal(`<h2>📣 ${T('annT')}</h2><p class="soft">${T('annP')}</p>
    <div class="row annopts"><label class="chk"><input type="checkbox" data-o="songs"${o.songs?' checked':''}> ${T('annSongs')}</label>${hasCrew?`<label class="chk"><input type="checkbox" data-o="crew"${o.crew?' checked':''}> ${T('annCrew')}</label>`:''}<label class="chk"><input type="checkbox" data-o="link"${o.link?' checked':''}> ${T('annLink')}</label></div>
    <textarea id="annx" rows="12" style="width:100%;font:inherit;font-size:.95rem"></textarea><p class="soft small" id="annst"></p>
    <div class="row"><button class="btn" data-a="msgr">💬 ${T('annMsgr')}</button><button class="btn ghost" data-a="mail">✉️ ${T('annEmail')}</button><button class="btn ghost" data-a="copy">${T('annCopy')}</button><div class="sp"></div><button class="btn ghost" data-a="no">${T('cancel')}</button></div>`);
  const ta=$('#annx'),fill=()=>{if(!edited)ta.value=annText(S,o,link)};fill();
  ta.oninput=()=>{edited=true};
  const needLink=async()=>{if(!o.link||link!==null)return;$('#annst').textContent='…';link=await annLinkFor(S);$('#annst').textContent=link?'':T('annNoLink');fill()};needLink();
  $('#dlg-in').onchange=e=>{const k=e.target.dataset.o;if(!k)return;o[k]=e.target.checked;P['ann'+k[0].toUpperCase()+k.slice(1)]=o[k];saveP();edited=false;fill();needLink()};
  const done=()=>{S.ann=now();touch('set',id);closeModal();after&&after()};
  $('#dlg-in').onclick=async e=>{const a=e.target.closest('[data-a]');if(!a)return;const txt=ta.value,subj=T('annSubj',S.name||'Lineup',S.date?fmtDate(S.date):'');
    if(a.dataset.a==='no'){closeModal();return}
    if(a.dataset.a==='copy'){copyText(txt);done();return}
    if(a.dataset.a==='mail'){location.href='mailto:?subject='+encodeURIComponent(subj)+'&body='+encodeURIComponent(txt);done();return}
    if(a.dataset.a==='msgr'){if(navigator.share&&matchMedia('(pointer:coarse)').matches){try{await navigator.share({title:subj,text:txt});done()}catch(err){if(err.name!=='AbortError'){copyText(txt);done()}}return}
      try{await navigator.clipboard.writeText(txt)}catch(err){copyText(txt)}toast(T('annMsgrDesk'),5000);window.open('https://www.messenger.com/','_blank','noopener');done()}};
}
function setText(S){
  /* a countdown or a picture from the Presenter has no words to send */
  const items=playItems(S).filter(it=>!it.deck||!['cd','pic'].includes((D.decks[it.deck]&&D.decks[it.deck].type)||it.t));
  return [(S.name||'Lineup')+(S.date?' · '+fmtDate(S.date):''),'',...items.map((it,i)=>{if(it.deck){const d=D.decks[it.deck];return (i+1)+'. '+((d&&d.type||it.t)==='ann'?'ANNOUNCEMENT':T('deckMsgr'))+': '+((d&&d.title)||it.title||'').toUpperCase()+(d?'\n\n'+C.deckPlain(d):'')}const s=D.songs[it.song];return (i+1)+'. '+s.title.toUpperCase()+'\n\n'+C.lyricsText(s.body)}).join('\n\n— — —\n\n').split('\n')].join('\n')+'\n\n'+(LANG==='tl'?'Ginawa gamit ang':'Made with')+' '+SITE+'/songs/';
}
function pickSongs(setId,after){
  const S=D.sets[setId];const chosen=new Set();
  const songs=live(D.songs).sort(songSort);
  modal(`<h2>${T('pick')}</h2><input type="search" id="pq" placeholder="${esc(T('search'))}"><ul class="pick" id="pl"></ul><div class="row end"><button class="btn" data-a="ok">${T('done')}</button></div>`,{wide:true});
  const at={};(S.items||[]).filter(i=>i.deck||D.songs[i.song]&&!D.songs[i.song].deleted).forEach((x,i)=>{if(x.song)(at[x.song]=at[x.song]||[]).push('#'+(i+1))});
  const draw=q=>{q=(q||'').toLowerCase();$('#pl').innerHTML=songs.filter(s=>!q||(s.title+' '+s.artist).toLowerCase().includes(q)).map(s=>`<li><label><input type="checkbox" value="${s.id}"${chosen.has(s.id)?' checked':''}> <span>${esc(s.title)}</span> <small>${esc(s.artist||'')}</small>${at[s.id]?` <small class="secb">${esc(T('inLineupAt',at[s.id].join(', ')))}</small>`:''} <b>${esc(s.key||'')}</b></label></li>`).join('')};
  draw();$('#pq').oninput=e=>draw(e.target.value);setTimeout(()=>$('#pq').focus(),50);
  $('#pl').onchange=e=>{if(e.target.checked)chosen.add(e.target.value);else chosen.delete(e.target.value)};
  $('#dlg [data-a=ok]').onclick=()=>{for(const sid of chosen)S.items.push({song:sid,key:'',note:''});if(chosen.size)touch('set',setId);closeModal();after()};
}
function pickSet(songId){
  const sets=liveSets().filter(canSet).sort((a,b)=>(b.date||'').localeCompare(a.date||''));
  modal(`<h2>${T('addToSet')}</h2><ul class="pick">${sets.map(s=>`<li><button class="lnk" data-s="${s.id}">${esc(s.name||T('setName'))} <small>${esc(s.date?fmtDate(s.date):'')}</small></button></li>`).join('')}<li><button class="lnk" data-s="new">+ ${T('newSet')}</button></li></ul>`);
  $('#dlg-in').onclick=e=>{const b=e.target.closest('[data-s]');if(!b)return;let id=b.dataset.s;
    if(id==='new'){id=uid();D.sets[id]={id,name:'',date:nextSunday(),items:[],grp:ROLE()==='group'?MYGRP():'',updated:now(),...mkBy()}}
    D.sets[id].items.push({song:songId,key:'',note:''});touch('set',id);closeModal();toast('✓ '+(D.sets[id].name||T('setName')))};
}

/* ---------------- play a setlist ---------------- */
/* what is played from a lineup: its songs and the sermon slides between them */
function playItems(S){return (S&&S.items||[]).filter(x=>x&&(x.deck||D.songs[x.song]&&!D.songs[x.song].deleted))}
const itemName=it=>it.deck?dIcon(D.decks[it.deck],it)+' '+((D.decks[it.deck]&&D.decks[it.deck].title)||it.title||T('deckItem')):D.songs[it.song].title;
function viewDeck(v,id,i,items){
  const it=items[i],d=D.decks[it.deck];const dl=d&&!d.deleted&&d.slides&&d.slides.length?d:null;
  v.innerHTML=`<div class="play" id="play">
    <div class="ptop"><a class="btn ghost sm" href="#/set/${id}">✕</a><span class="pi">${T('itemOf',i+1,items.length)}</span><div class="sp"></div>
      <button class="ib" data-act="sz" data-d="-2">A−</button><button class="ib" data-act="sz" data-d="2">A+</button>
      ${wsMeta().team?`<button class="tg" data-act="follow" aria-pressed="${!!(FOLLOW&&FOLLOW.set===id)}">${T('follow')}</button>`:''}
      <button class="ib" data-act="full">⛶</button></div>
    <article class="song deck" id="song"><h1>${dIcon(dl,it)} ${esc((dl&&dl.title)||it.title||T('deckItem'))}</h1>${dl&&(dl.spk||dl.date)?`<p class="soft">${esc([dl.spk,dl.date].filter(Boolean).join(' · '))}</p>`:''}
      ${dl?`<div class="sheet">${C.deckHTML(dl)}</div>`:`<p class="impnote">${T('deckWait')}</p>`}</article>
    <nav class="pnav">${i>0?`<a class="btn ghost" href="#/play/${id}/${i-1}">‹ ${esc(itemName(items[i-1]))}</a>`:'<span></span>'}<button class="pmid" data-act="bars" aria-label="${esc(T('barsBtn'))}" title="${esc(T('barsBtn'))}">☰ <small>${i+1}/${items.length}</small></button>${i<items.length-1?`<a class="btn" href="#/play/${id}/${i+1}">${esc(itemName(items[i+1]))} ›</a>`:'<span></span>'}</nav></div>`;
  v.onclick=e=>{const sc=e.target.closest('#song .sheet .sec');if(sc&&LEAD&&LEAD.set===id){leadSend($$('#song .sheet .sec').indexOf(sc));return}
    const b=e.target.closest('[data-act]');if(!b)return;const a=b.dataset.act;
    if(a==='bars'){togglePBars();return}
    if(a==='sz'){P.size=Math.max(12,Math.min(44,P.size+ +b.dataset.d));P.fit=false;saveP();render()}
    if(a==='follow'){if(FOLLOW&&FOLLOW.set===id)followStop();else followStart(id)}
    if(a==='full')fullScreen($('#play'))};
  if(LEAD&&LEAD.set===id&&LEAD.song!==it.deck){LEAD.i=i;LEAD.song=it.deck;leadSend(-1)}
  if(LEAD&&LEAD.set!==id)leadStop();
  if(FOLLOW&&FOLLOW.set===id&&FOLLOW.sec>=0){const el=$$('#song .sheet .sec')[FOLLOW.sec];if(el)el.classList.add('cur')}
  let sx=null,sy=0;const el=$('#song');
  el.addEventListener('touchstart',e=>{sx=e.touches[0].clientX;sy=e.touches[0].clientY},{passive:true});
  el.addEventListener('touchend',e=>{if(sx==null)return;const dx=e.changedTouches[0].clientX-sx,dy=e.changedTouches[0].clientY-sy;sx=null;
    if(Math.abs(dx)>80&&Math.abs(dx)>Math.abs(dy)*2){go('#/play/'+id+'/'+(dx<0?i+1:i-1))}},{passive:true});
}
function viewPlay(v,id,i){
  const S=D.sets[id];const items=playItems(S);
  if(!items.length){go('#/set/'+id);return}
  i=Math.max(0,Math.min(items.length-1,i));
  if(items[i].deck){viewDeck(v,id,i,items);return}
  const it=items[i],s=D.songs[it.song];const k=setKey(it);
  const band=P.playMode==='band';
  const pst=band?((VP[s.id]||{}).pst||0):0;/* musicians can move the key on their own phone, on top of the lineup's key */
  const st0=s.key&&k?((C.semis(s.key,k)+6)%12)-6:0;const st=(((st0+pst)%12+18)%12)-6;const capo=(VP[s.id]||{}).capo!=null?VP[s.id].capo:(+s.capo||0);
  v.innerHTML=`<div class="play${band?' band':''}" id="play">
    <div class="pbar"><div class="ptop"><a class="btn ghost sm" href="#/set/${id}">✕</a><span class="pi">${items.some(x=>x.deck)?T('itemOf',i+1,items.length):T('songOf',i+1,items.length)}</span><div class="sp"></div>
      ${band?'':`<button class="ib" data-act="sz" data-d="-2">A−</button><button class="ib" data-act="sz" data-d="2">A+</button>
      ${simple()?'':`<select data-act="cols" aria-label="${T('cols')}">${['auto','1','2','3'].map(n=>`<option value="${n}"${P.cols===n?' selected':''}>${n==='auto'?T('auto'):n+' col'}</option>`).join('')}</select>`}
      <button class="tg" data-act="chords" aria-pressed="${P.chords}">${T('chords')}</button>`}${simple()&&!band?'':`<button class="tg" data-act="fit" aria-pressed="${P.fit}">${T('fit')}</button>`}${simple()||band?'':`
      <button class="tg" data-act="scroll" aria-pressed="false">▶</button>`}
      ${wsMeta().team?`<span class="leadgrp"><button class="tg leadbtn" data-act="lead" aria-pressed="${!!(LEAD&&LEAD.set===id)}">📡 ${T('lead')}</button><button class="tg" data-act="follow" aria-pressed="${!!(FOLLOW&&FOLLOW.set===id)}">${T('follow')}</button></span>`:''}
      <button class="tg pm" data-act="pmode" title="${T('playHow')}">${band?'🎤 '+T('playSing'):'🎸 '+T('playBand')}</button>
      ${band?`<button class="tg" data-act="btools" aria-pressed="${P.bandTools!==false}" aria-expanded="${P.bandTools!==false}">🎚 ${T('toolsBtn')} ${P.bandTools!==false?'▴':'▾'}</button>`:''}
      ${band?'':'<button class="ib" data-act="full">⛶</button>'}</div>
    ${band&&P.bandTools!==false?toolsHTML({...s,key:k||s.key},pst,capo,true):''}</div>
    <article class="song ${colsClass()}${P.fit?' fit':''}" id="song">${sheetHTML(s,st,capo)}${it.note?`<p class="notes">${esc(it.note)}</p>`:''}</article>
    <nav class="pnav">${i>0?`<a class="btn ghost" href="#/play/${id}/${i-1}">‹ ${esc(itemName(items[i-1]))}</a>`:'<span></span>'}<button class="pmid" data-act="bars" aria-label="${esc(T('barsBtn'))}" title="${esc(T('barsBtn'))}">☰ <small>${i+1}/${items.length}</small></button>${i<items.length-1?`<a class="btn" href="#/play/${id}/${i+1}">${esc(itemName(items[i+1]))} ›</a>`:'<span></span>'}</nav></div>`;
  if(P.fit)fitSong();
  v.onclick=e=>{const b=e.target.closest('[data-act]');if(!b)return;const a=b.dataset.act;
    if(a==='bars'){togglePBars();return}
    if(a==='sz'){P.size=Math.max(12,Math.min(44,P.size+ +b.dataset.d));P.fit=false;saveP();render()}
    if(a==='chords'){P.chords=!P.chords;saveP();render()}
    if(a==='fit'){P.fit=!P.fit;saveP();render()}
    if(a==='scroll')toggleScroll(b);
    if(a==='lead'){if(LEAD&&LEAD.set===id)leadStop();else leadStart(id)}
    if(a==='follow'){if(FOLLOW&&FOLLOW.set===id)followStop();else followStart(id)}
    if(a==='full')fullScreen($('#play'));
    if(a==='pmode'){P.playMode=band?'sing':'band';saveP();render()}
    if(a==='tr'){let x=((pst+ +b.dataset.d)%12+12)%12;if(x>6)x-=12;VP[s.id]={...VP[s.id],pst:x};saveVP();render()}
    if(a==='nums'){P.nums=!P.nums;saveP();render()}
    if(a==='diag'){P.diag=!P.diag;if(P.diag)P.chords=true;saveP();render()}
    if(a==='btools'){P.bandTools=P.bandTools===false;saveP();render()}
    if(a==='compact'){P.compact=!P.compact;saveP();render()}};
  if(LEAD&&LEAD.set===id&&LEAD.song!==it.song){LEAD.i=i;LEAD.song=it.song;leadSend(-1)}
  if(LEAD&&LEAD.set!==id)leadStop();
  if(FOLLOW&&FOLLOW.set===id&&FOLLOW.sec>=0){const el=$$('#song .sheet .sec')[FOLLOW.sec];if(el)el.classList.add('cur')}
  v.onchange=e=>{const a=e.target.dataset.act;if(a==='cols'){P.cols=e.target.value;saveP();render()}
    if(a==='capo'){VP[s.id]={...VP[s.id],capo:+e.target.value};saveVP();render()}if(a==='inst'){P.inst=e.target.value;saveP();render()}};
  /* swipe between songs */
  let sx=null,sy=0;const el=$('#song');
  el.addEventListener('touchstart',e=>{sx=e.touches[0].clientX;sy=e.touches[0].clientY},{passive:true});
  el.addEventListener('touchend',e=>{if(sx==null)return;const dx=e.changedTouches[0].clientX-sx,dy=e.changedTouches[0].clientY-sy;sx=null;
    if(Math.abs(dx)>80&&Math.abs(dx)>Math.abs(dy)*2){go('#/play/'+id+'/'+(dx<0?i+1:i-1))}},{passive:true});
}

/* ---------------- leading and following ---------------- */
let LEAD=null,FOLLOW=null;
async function shareIdFor(setId){const w=wsMeta();const r=await api('/api/t/'+w.team.id+'/shares',{method:'POST',body:{kind:'set',ref:setId}});return r.sid}
async function leadStart(setId){
  const w=wsMeta();if(!w.team){toast(T('leadNeed'));return}
  try{await sync();const sid=await shareIdFor(setId);const [,,i]=route;const items=playItems(D.sets[setId]);const x0=items[+i||0]||{};
    LEAD={set:setId,sid,i:+i||0,song:x0.deck||x0.song||''};if(FOLLOW)followStop();await leadSend(-1);toast(T('leadOn'),6000);render()}
  catch(e){toast(e.code===401?T('badLink'):T('syncErr'),4000)}
}
async function leadSend(sec){
  if(!LEAD)return;const w=wsMeta();
  $$('#song .sheet .sec.cur').forEach(x=>x.classList.remove('cur'));if(sec>=0){const el=$$('#song .sheet .sec')[sec];if(el)el.classList.add('cur')}
  try{await api('/api/t/'+w.team.id+'/live',{method:'POST',body:{sid:LEAD.sid,state:{on:true,i:LEAD.i,song:LEAD.song,sec}}})}catch(e){}
}
async function leadStop(){if(!LEAD)return;const L=LEAD;LEAD=null;const w=wsMeta();try{await api('/api/t/'+w.team.id+'/live',{method:'POST',body:{sid:L.sid,state:{on:false,i:L.i,song:L.song,sec:-1}}})}catch(e){}toast(T('leadOff'));if(route[0]==='play')render()}
async function followStart(setId){
  try{const sid=await shareIdFor(setId);FOLLOW={set:setId,sid,v:0,sec:-1};if(LEAD)leadStop();render();followLoop(FOLLOW)}catch(e){toast(T('syncErr'))}
}
function followStop(){FOLLOW=null;if(route[0]==='play')render()}
/* sticky bars on top (app bar, worship view bar, tools): sections scroll to just below them */
function stickyTop(){let h=0;for(const el of document.querySelectorAll('.top,.ptop')){const r=el.getBoundingClientRect();if(r.height&&getComputedStyle(el).position==='sticky')h+=r.height}
  document.documentElement.style.setProperty('--stk',Math.round(h+10)+'px')}
addEventListener('resize',stickyTop);
async function followLoop(F){
  let first=true;
  while(FOLLOW===F){
    try{const t0=Date.now();const r=await fetch(API+'/api/s/'+F.sid+'/live?v='+F.v,{cache:'no-store'});const st=await r.json();
      if(FOLLOW!==F)return;
      /* nobody leads yet: the team server keeps the request waiting and answers the moment someone does (an older server answers at once: ask again in 15 s) */
      if(!st.on){if(first)toast(T('noLeader'));F.v=st.v||F.v;if(Date.now()-t0<1500)await new Promise(r=>setTimeout(r,15000));first=false;continue}
      first=false;
      if(st.v!==F.v){F.v=st.v;F.sec=st.sec;
        /* "song" is the song's id, or the sermon slides' id when they are on the TV */
        const items=playItems(D.sets[F.set]);
        /* the same song can be in a lineup twice: use the leader's place when it matches, else the nearest copy of that song */
        const hit=x=>st.song&&(x.song===st.song||x.deck===st.song);let i=-1;
        if(items[st.i]&&hit(items[st.i]))i=st.i;else items.forEach((x,k)=>{if(hit(x)&&(i<0||Math.abs(k-st.i)<Math.abs(i-st.i)))i=k});
        if(i<0)i=Math.min(st.i,items.length-1);
        if(route[0]!=='play'||route[1]!==F.set||+route[2]!==i)go('#/play/'+F.set+'/'+i);
        setTimeout(()=>{$$('#song .sheet .sec.cur').forEach(x=>x.classList.remove('cur'));const el=$$('#song .sheet .sec')[st.sec];if(el){stickyTop();el.classList.add('cur');el.scrollIntoView({behavior:'smooth',block:'start'})}},120)}
    }catch(e){await new Promise(r=>setTimeout(r,5000))}
  }
}
window.addEventListener('hashchange',()=>{if(LEAD&&route[0]!=='play'&&!location.hash.startsWith('#/play/'))leadStop()});
/* Fit to screen: the whole song on one screen, no scrolling. Tries 1 to 4 columns and keeps the layout with the biggest letters
   where every line still fits its column. A song too long even at the smallest size stays scrollable. */
function fitSong(){const el=$('#song');if(!el)return;const sh=$('.sheet',el);if(!sh)return;
  const nav=$('.pnav'),navH=nav?nav.getBoundingClientRect().height:0;let after=0,x=sh.nextElementSibling;for(;x;x=x.nextElementSibling)after+=x.getBoundingClientRect().height+12;
  const avail=innerHeight-navH-(sh.getBoundingClientRect().top+scrollY)-after-10;
  const W=el.clientWidth,maxC=Math.max(1,Math.min(5,Math.floor(W/175))),lines=$$('.ln',sh),MIN=8;
  /* tries every line kept whole (no line broken in two) and with long lines allowed to wrap */
  const ok=m=>{sh.style.setProperty('--fs',m+'px');return sh.getBoundingClientRect().height<=avail&&!lines.some(l=>l.scrollWidth>l.clientWidth+1)};
  const tryAll=()=>{let best=null;for(let n=1;n<=maxC;n++){sh.style.columns=n;if(!ok(MIN))continue;let lo=MIN,hi=48;for(let k=0;k<9;k++){const m=(lo+hi)/2;ok(m)?lo=m:hi=m}
    if(!best||lo>best.fs+.6)best={fs:lo,n}}return best};
  sh.classList.add('nw');const whole=tryAll();sh.classList.remove('nw');const wrap=tryAll()||{fs:MIN,n:maxC};
  /* whole lines win unless that makes the letters much smaller (narrow phones) */
  const best=whole&&whole.fs>=wrap.fs*.82?whole:wrap;sh.classList.toggle('nw',best===whole);
  sh.style.columns=best.n;sh.style.setProperty('--fs',best.fs+'px')}
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>{if(route[0]==='play'&&P.fit)fitSong()});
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
  return {n:S.name||'',d:S.date||'',s:items.map(it=>{const s=D.songs[it.song];return [s.title,s.artist||'',s.key||'',s.body||'',it.key||'',s.flow||'']})}}
function showShare(url,isLive,title,heading,text){
  const w=wsMeta();
  modal(`<h2>${heading||T('liveT')}</h2><p>${text||T('liveP')}</p><div class="linkbox"><input readonly value="${esc(url)}" id="lk"><button class="btn" data-a="copy">${T('copy')}</button></div>
    <div class="row"><button class="btn ghost" data-a="share">${T('shareBtn')}</button><a class="btn ghost" href="${esc(url)}" target="_blank" rel="noopener">${T('openLive')}</a><button class="btn ghost" data-a="qr">${T('qr')}</button></div>
    <p class="soft">${isLive?T('liveLive'):T('liveOnce')+(w.team?'':' '+T('orTeam'))}</p>${!isLive&&!w.team?`<p><a href="#/team" data-a="x">${T('makeTeam')} ›</a></p>`:''}<div id="qrbox"></div>
    <p class="soft small">${T('termsResp')} <a href="/songs/terms/" target="_blank">${T('terms')}</a></p>`);
  $('#dlg-in').onclick=e=>{const a=e.target.closest('[data-a]');if(!a)return;
    if(a.dataset.a==='copy')copyText(url);if(a.dataset.a==='share')shareLink(url,title);if(a.dataset.a==='qr')drawQR($('#qrbox'),url);if(a.dataset.a==='x')closeModal()};
}
async function shareSet(id){
  const S=D.sets[id],w=wsMeta();
  if(w.team){
    try{const r=await api('/api/t/'+w.team.id+'/shares',{method:'POST',body:{kind:'set',ref:id}});await sync();showShare(SITE+'/songs/live/#'+r.sid,true,S.name||'Lineup');return}
    catch(e){if(e.code===401){toast(T('badLink'),5000);return}toast(T('syncErr'),4000)}
  }
  showShare(SITE+'/songs/live/#d='+await b64url(JSON.stringify(setPayload(S))),false,S.name||'Lineup');
}
async function shareSong(id){
  const s=D.songs[id],w=wsMeta();
  if(w.team){
    try{await sync();const r=await api('/api/t/'+w.team.id+'/shares',{method:'POST',body:{kind:'song',ref:id}});showShare(SITE+'/songs/live/#'+r.sid,true,s.title,T('shareSongT'),T('shareSongP'));return}
    catch(e){if(e.code===401){toast(T('badLink'),5000);return}toast(T('syncErr'),4000)}
  }
  const pl={n:s.title,d:'',s:[[s.title,s.artist||'',s.key||'',s.body||'','',s.flow||'']]};
  showShare(SITE+'/songs/live/#d='+await b64url(JSON.stringify(pl)),false,s.title,T('shareSongT'),T('shareSongP'));
}
/* ---------- adding songs from a shared link ---------- */
async function inflateB64(b64){b64=b64.replace(/-/g,'+').replace(/_/g,'/');const bin=Uint8Array.from(atob(b64),c=>c.charCodeAt(0));
  const ds=new DecompressionStream('deflate-raw');const w=ds.writable.getWriter();w.write(bin);w.close();return new TextDecoder().decode(await new Response(ds.readable).arrayBuffer())}
async function addFromLink(code){
  history.replaceState(null,'',location.pathname+'#/songs');render();
  let data;
  try{
    if(code.startsWith('d=')){const j=JSON.parse(await inflateB64(code.slice(2)));data={kind:'set',name:j.n,date:j.d,team:'',songs:j.s.map(a=>({title:a[0],artist:a[1],key:a[2],body:a[3],setKey:a[4]||'',flow:a[5]||''}))}}
    else{const r=await fetch(API+'/api/s/'+encodeURIComponent(code.replace(/[^A-Za-z0-9]/g,'')));if(!r.ok)throw new Error(T('badLink'));data=await r.json()}
  }catch(e){toast(e.message||T('badLink'),5000);return}
  addSongsDialog(data);
}
/* choose songs from a share link or a file from another church; songs you already have start unticked */
function addSongsDialog(data){
  const songs=data.songs||[];if(!songs.length)return;
  if(lockedSongs())return;
  const nk=x=>((x.title||'')+'|'+(x.artist||'')).toLowerCase().replace(/[^\p{L}\p{N}|]+/gu,'');
  const have=new Set(live(D.songs).map(nk));
  modal(`<h2>${T('addT')}</h2><p>${T('addP',songs.length)}</p>${data.team?`<p class="soft">${esc(T('sharedBy',data.team))}</p>`:''}
    ${songs.length>3?`<p class="row"><button type="button" class="btn ghost sm" data-a="all">${T('pickAll')}</button><button type="button" class="btn ghost sm" data-a="none">${T('pickNone')}</button></p>`:''}
    <ul class="pick">${songs.map((s,i)=>{const h=have.has(nk(s));return `<li><label><input type="checkbox" value="${i}"${h?'':' checked'}> <span>${esc(s.title)}</span> <small>${esc(s.artist||'')}${h?' · <i>'+T('haveIt')+'</i>':''}</small> <b>${esc(s.setKey||s.key||'')}</b></label></li>`}).join('')}</ul>
    ${data.kind==='set'&&songs.length>1?`<label class="chk"><input type="checkbox" id="mkset" checked> ${T('addSet')}${data.name?' “'+esc(data.name)+'”':''}</label>`:''}
    <p class="soft small">${T('termsResp')} <a href="/songs/terms/" target="_blank">${T('terms')}</a></p>
    <div class="row end"><button class="btn ghost" data-a="no">${T('cancel')}</button><button class="btn" data-a="yes">${T('addBtn')}</button></div>`,{wide:true});
  $('#dlg-in').onclick=e=>{const a=e.target.closest('[data-a]');if(!a)return;if(a.dataset.a==='no'){closeModal();return}
    if(a.dataset.a==='all'||a.dataset.a==='none'){$$('#dlg .pick input').forEach(x=>x.checked=a.dataset.a==='all');return}
    /* ticked songs are added; unticked songs you already have are not added again, but the lineup still uses your copy */
    const picked=new Set($$('#dlg .pick input:checked').map(x=>+x.value)),mine=new Map(live(D.songs).map(x=>[nk(x),x.id]));const items=[];let added=0;
    songs.forEach((x,i)=>{if(!picked.has(i)){const own=mine.get(nk(x));if(own)items.push({song:own,key:x.setKey&&x.setKey!==(D.songs[own].key||'')?x.setKey:'',note:x.note||''});return}
      added++;const id=uid();D.songs[id]={id,title:x.title||'',artist:x.artist||'',key:x.key||'',capo:+x.capo||0,tempo:x.tempo||'',time:x.time||'',tags:x.tags||'',ccli:x.ccli||'',lang:x.lang||'',flow:x.flow||'',body:x.body||'',
      notes:[x.notes||'',data.team?T('sharedBy',data.team):''].filter(Boolean).join('\n'),file:'',created:now()};touch('song',id);items.push({song:id,key:x.setKey&&x.setKey!==x.key?x.setKey:'',note:x.note||''})});
    /* the same lineup already here (for example a team member opening their own team's link): open it instead of making a copy */
    const same=$('#mkset')&&$('#mkset').checked&&live(D.sets).find(t=>(t.name||'')===(data.name||'')&&(t.date||'')===(data.date||'')&&(t.items||[]).filter(z=>z.song).length===items.length);
    if(same){closeModal();toast(added?T('addedN',added):T('haveAll'),4000);go('#/set/'+same.id);return}
    if(!added&&!($('#mkset')&&$('#mkset').checked)){closeModal();toast(T('haveAll'),4000);return}
    if($('#mkset')&&$('#mkset').checked&&items.length){const sid=uid();D.sets[sid]={id:sid,name:data.name||'',date:data.date||nextSunday(),items,updated:now(),...mkBy()};touch('set',sid);closeModal();toast(added?T('addedN',added):T('haveAll'),4000);go('#/set/'+sid);return}
    closeModal();toast(T('addedN',added));render()};
}
/* ---------- reports ---------- */
function reportDialog(kind,ref){
  modal(`<h2>${T('reportT')}</h2><p>${T('reportP')}</p>
    <label>${T('rReason')}<select id="rr"><option value="copyright">${T('rCopy')}</option><option value="wrong">${T('rWrong')}</option><option value="other">${T('rOther')}</option></select></label>
    <label>${T('rDetails')}<textarea id="rd" rows="4" maxlength="3000"></textarea></label>
    <label>${T('rContact')}<input id="rc" maxlength="200"></label>
    <div class="row end"><button class="btn ghost" data-a="no">${T('cancel')}</button><button class="btn" data-a="yes">${T('rSend')}</button></div>`);
  $('#dlg-in').onclick=async e=>{const a=e.target.closest('[data-a]');if(!a)return;if(a.dataset.a==='no'){closeModal();return}
    try{const r=await fetch(API+'/api/report',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({kind,ref,reason:$('#rr').value,details:$('#rd').value,contact:$('#rc').value})});
      if(!r.ok)throw 0;closeModal();toast(T('rSent'),4000)}catch(err){toast(T('syncErr'),4000)}};
}
/* the editor link as a picture to save or print: team name, QR code, the link, and why to keep it safe */
async function saveEditorCard(w){
  w=w||wsMeta();if(!w||!w.team)return;
  const link=teamLink(w);
  await loadScript('/register/qrcode.js');const q=qrcode(0,'M');q.addData(link);q.make();
  const W=1080,H=1500,cv=document.createElement('canvas');cv.width=W;cv.height=H;const g=cv.getContext('2d');
  const ff='Outfit, system-ui, sans-serif';
  g.fillStyle='#fffdf8';g.fillRect(0,0,W,H);g.fillStyle='#e3c786';g.fillRect(0,0,W,210);
  g.fillStyle='#2b2414';g.font='700 64px '+ff;g.fillText('🔐 '+T('cardTitle'),60,110);g.font='600 40px '+ff;g.fillText((w.name||'Team').slice(0,40),60,170);
  const n=q.getModuleCount(),cell=Math.floor(600/(n+4)),qs=cell*(n+4),qx=(W-qs)/2,qy=250;
  g.fillStyle='#fff';g.fillRect(qx,qy,qs,qs);g.fillStyle='#000';
  for(let r=0;r<n;r++)for(let c=0;c<n;c++)if(q.isDark(r,c))g.fillRect(qx+(c+2)*cell,qy+(r+2)*cell,cell,cell);
  const wrap=(text,x,y,maxW,lh,font,color)=>{g.font=font;g.fillStyle=color;const words=String(text).split(' ');let line='';
    for(const wd of words){const t=line?line+' '+wd:wd;if(g.measureText(t).width>maxW&&line){g.fillText(line,x,y);y+=lh;line=wd}else line=t}if(line){g.fillText(line,x,y);y+=lh}return y};
  let y=qy+qs+70;
  g.font='500 30px ui-monospace, Menlo, Consolas, monospace';g.fillStyle='#2b2414';
  for(let i=0;i<link.length;i+=52){g.fillText(link.slice(i,i+52),60,y);y+=42}
  y+=20;g.font='500 30px '+ff;g.fillStyle='#6f6450';g.fillText('Team ID: '+w.team.id+'   ·   '+T('cardDate')+': '+new Date().toLocaleDateString(LANG==='tl'?'fil-PH':'en-PH'),60,y);y+=70;
  y=wrap(T('cardKeep'),60,y,W-120,46,'700 34px '+ff,'#a3202c')+16;
  y=wrap(T('cardLost'),60,y,W-120,46,'600 34px '+ff,'#2b2414')+16;
  wrap(T('cardHow'),60,y,W-120,44,'400 32px '+ff,'#2b2414');
  g.font='400 26px '+ff;g.fillStyle='#6f6450';g.fillText('agapay.dunong.org/songs · Made by Dunong',60,H-50);
  const blob=await new Promise(ok=>cv.toBlob(ok,'image/png'));
  download('Awitan editor link - '+fileSafe(w.name||'Team')+'.png',blob);
  w.cardSaved=now();saveWSL();
}
function editorCardReminder(){modal(`<h2>🔐 ${T('cardT')}</h2><p>${T('cardP')}</p><div class="row end"><button class="btn ghost" data-a="no">${T('wzLater')}</button><button class="btn" data-a="card">💾 ${T('cardBtn')}</button></div>`);
  $('#dlg-in').onclick=async e=>{const a=e.target.closest('[data-a]');if(!a)return;if(a.dataset.a==='card')await saveEditorCard();closeModal();render()}}
async function drawQR(box,url){
  try{await loadScript('/register/qrcode.js');const q=qrcode(0,url.length>600?'L':'M');q.addData(url);q.make();box.innerHTML=q.createSvgTag({cellSize:4,margin:2,scalable:true});box.firstElementChild.style.maxWidth='280px'}
  catch(e){box.textContent=e.message}
}

/* ---------------- import ---------------- */
function viewImport(v){
  v.innerHTML=`<h2 class="vh">${T('impT')}</h2><p class="lead">${T('impP')}</p>
  <div class="drop" id="drop"><label class="btn">${T('choose')}<input type="file" id="fi" multiple hidden accept=".pdf,.docx,.odt,.xlsx,.csv,.tsv,.cho,.chopro,.chordpro,.crd,.pro,.txt,.onsong,.json,.png,.jpg,.jpeg,.webp,.gif,.bmp,image/*,application/pdf,text/plain,application/vnd.openxmlformats-officedocument.wordprocessingml.document"></label><span class="soft">${T('drop')}</span>
    <p class="soft fmts">PDF · Word (.docx) · Excel / Google Sheets (.xlsx, .csv) · OpenDocument (.odt) · ChordPro · Text · ${T('shotT')} (PNG, JPG)</p>
    <label class="chk"><input type="checkbox" id="pp"> ${T('perPage')}</label><p id="ist" class="soft" aria-live="polite"></p></div>
  ${simple()?`<details class="moredet"><summary>${T('moreWays')}</summary>`:''}<h3>${T('gdocT')}</h3><p class="soft">${T('gdocP')}</p><div class="linkbox"><input id="gd" type="url" placeholder="https://docs.google.com/…"><button class="btn" data-act="gdoc">${T('gdocBtn')}</button></div>${simple()?`<h3>${T('bkT')}</h3><p><button class="btn ghost" data-act="bk">${T('backup')}</button></p></details>`:''}
  <h3>${T('pasteT')}</h3><p class="soft">${T('pasteP')} ${T('shotP')}</p><textarea id="pa" rows="10" spellcheck="false"></textarea><p><button class="btn" data-act="paste">${T('readPaste')}</button></p>
  ${simple()?'':`<h3>${T('bkT')}</h3><p><button class="btn ghost" data-act="bk">${T('backup')}</button></p>`}`;
  $('#fi').onchange=e=>importFiles([...e.target.files]);
  const dz=$('#drop');dz.ondragover=e=>{e.preventDefault();dz.classList.add('on')};dz.ondragleave=()=>dz.classList.remove('on');
  dz.ondrop=e=>{e.preventDefault();dz.classList.remove('on');importFiles([...e.dataTransfer.files])};
  $('#pa').addEventListener('paste',e=>{const it=[...(e.clipboardData||{}).items||[]].find(x=>x.type.startsWith('image/'));if(!it)return;e.preventDefault();const f=it.getAsFile();importFiles([new File([f],'screenshot.png',{type:f.type})])});
  v.onclick=async e=>{const b=e.target.closest('[data-act]');if(!b)return;
    if(b.dataset.act==='paste'){const t=$('#pa').value;if(!t.trim())return;queueDrafts(textDrafts([t],LANG==='tl'?'na-paste':'pasted',$('#pp')&&$('#pp').checked))}
    if(b.dataset.act==='gdoc'){const u=$('#gd').value;if(/\/spreadsheets\//.test(u))importGsheet(u);else importGdoc(u)}
    if(b.dataset.act==='bk')backupDialog()};
}
/* ---------- Word, OpenDocument and Google Docs ---------- */
async function zipXml(buf,path){await loadScript('/sermon-slides/lib/jszip.min.js');const z=await JSZip.loadAsync(buf);const f=z.file(path);if(!f)throw new Error('not a Word file');return new DOMParser().parseFromString(await f.async('string'),'application/xml')}
/* returns an array of texts: one, or one per song when split is on */
async function docxTexts(buf,split){
  const x=await zipXml(buf,'word/document.xml');const W='http://schemas.openxmlformats.org/wordprocessingml/2006/main';
  const chunks=[];let cur=[];const flush=()=>{if(cur.join('').trim())chunks.push(cur.join('\n'));cur=[]};
  for(const p of x.getElementsByTagNameNS(W,'p')){
    const sty=p.getElementsByTagNameNS(W,'pStyle')[0];const style=sty?sty.getAttributeNS(W,'val')||sty.getAttribute('w:val')||'':'';
    if(split&&/^(heading1|heading 1|title|berschrift1)$/i.test(style.replace(/\s/g,'').replace('Heading','heading'))||split&&/^(Heading1|Title)$/.test(style))flush();
    let line='';
    const walk=n=>{for(const c of n.childNodes){if(c.nodeType!==1)continue;const ln=c.localName;
      if(ln==='t')line+=c.textContent;else if(ln==='tab')line+='\t';
      else if(ln==='br'||ln==='cr'){const t=c.getAttributeNS(W,'type')||c.getAttribute('w:type');if(t==='page'&&split){cur.push(line);line='';flush()}else{cur.push(line);line=''}}
      else if(ln==='lastRenderedPageBreak'){}
      else if(['r','hyperlink','smartTag','ins','sdt','sdtContent','fldSimple'].includes(ln))walk(c);
      else if(ln==='del'||ln==='rPr'||ln==='pPr'||ln==='instrText')continue;}};
    walk(p);cur.push(line);
    const pPr=p.getElementsByTagNameNS(W,'pageBreakBefore')[0];if(pPr&&split){const l=cur.pop();flush();cur.push(l)}
  }
  flush();return chunks.length?chunks:[''];
}
async function odtTexts(buf,split){
  const x=await zipXml(buf,'content.xml');const TX='urn:oasis:names:tc:opendocument:xmlns:text:1.0';
  const chunks=[];let cur=[];const flush=()=>{if(cur.join('').trim())chunks.push(cur.join('\n'));cur=[]};
  const body=x.getElementsByTagNameNS('urn:oasis:names:tc:opendocument:xmlns:office:1.0','text')[0]||x.documentElement;
  const para=el=>{let line='';const w=n=>{for(const c of n.childNodes){if(c.nodeType===3)line+=c.nodeValue;else if(c.nodeType===1){const ln=c.localName;
      if(ln==='s')line+=' '.repeat(+(c.getAttributeNS(TX,'c')||c.getAttribute('text:c')||1));else if(ln==='tab')line+='\t';else if(ln==='line-break'){cur.push(line);line=''}
      else if(ln==='soft-page-break'){if(split){cur.push(line);line='';flush()}}else if(ln!=='note')w(c)}}};w(el);cur.push(line)};
  const walk=n=>{for(const c of n.children){if(c.localName==='h'){if(split&&(+(c.getAttributeNS(TX,'outline-level')||1))<=1)flush();para(c)}else if(c.localName==='p')para(c);else if(c.localName==='soft-page-break'){if(split)flush()}else walk(c)}};
  walk(body);flush();return chunks.length?chunks:[''];
}
async function importGdoc(link){
  const m=/\/document\/(?:u\/\d+\/)?d\/([A-Za-z0-9_-]{20,})/.exec(link||'')||/^([A-Za-z0-9_-]{25,})$/.exec((link||'').trim());
  if(!m){toast(LANG==='tl'?'Hindi ito Google Docs link.':'This is not a Google Docs link.');return}
  const st=$('#ist');st.textContent=T('reading')+' Google Doc…';
  try{const r=await fetch(API+'/api/gdoc?id='+m[1]);
    if(!r.ok){let msg='';try{msg=(await r.json()).error}catch(e){}throw new Error(msg||T('serverOff'))}
    const buf=await r.arrayBuffer();const per=$('#pp')&&$('#pp').checked;
    const texts=await docxTexts(buf,per);st.textContent='';
    queueDrafts(textDrafts(texts,'Google Doc',per));
  }catch(e){st.textContent='';toast(/fetch|network|Failed/i.test(e.message)?T('serverOff'):e.message,6000)}
}

/* ---------- spreadsheets (Google Sheets, Excel, CSV) ---------- */
const SCOLS=['ID','Title','Artist','Key','Capo','Tempo','Time','Tags','Language','CCLI No.','Order','Rights','Lyrics & Chords','Notes','Updated'];
const RNAME={pd:'Public domain',own:"Church's own song",permission:'Shared with permission',details:'Details only'};
function parseCSV(t,sep=','){
  t=String(t).replace(/^﻿/,'');const rows=[];let row=[],cell='',q=false;
  for(let i=0;i<t.length;i++){const c=t[i];
    if(q){if(c==='"'){if(t[i+1]==='"'){cell+='"';i++}else q=false}else cell+=c}
    else if(c==='"'&&cell==='')q=true;else if(c===sep){row.push(cell);cell=''}
    else if(c==='\n'||c==='\r'){if(c==='\r'&&t[i+1]==='\n')i++;row.push(cell);rows.push(row);row=[];cell=''}
    else cell+=c}
  if(cell!==''||row.length){row.push(cell);rows.push(row)}
  return rows.filter(r=>r.some(x=>x.trim()));
}
function csvOut(rows){return '﻿'+rows.map(r=>r.map(v=>{let t=String(v==null?'':v);if(/^[=+@]/.test(t))t="'"+t;return /[",\n\r]/.test(t)?'"'+t.replace(/"/g,'""')+'"':t}).join(',')).join('\r\n')}
async function xlsxRows(buf){
  await loadScript('/sermon-slides/lib/jszip.min.js');const z=await JSZip.loadAsync(buf);
  const P=s=>new DOMParser().parseFromString(s,'application/xml');
  const ss=[];const sf=z.file('xl/sharedStrings.xml');
  if(sf){const x=P(await sf.async('string'));for(const si of x.getElementsByTagName('si'))ss.push([...si.getElementsByTagName('t')].map(t=>t.textContent).join(''))}
  /* every sheet except a "How to use" one; songs from all of them are combined */
  let targets=[];
  try{const wb=P(await z.file('xl/workbook.xml').async('string'));const rel=P(await z.file('xl/_rels/workbook.xml.rels').async('string'));
    for(const sh of wb.getElementsByTagName('sheet')){if(/how to|paano/i.test(sh.getAttribute('name')))continue;
      const rid=sh.getAttribute('r:id')||sh.getAttributeNS('http://schemas.openxmlformats.org/officeDocument/2006/relationships','id');
      const r=[...rel.getElementsByTagName('Relationship')].find(x=>x.getAttribute('Id')===rid);if(r)targets.push('xl/'+r.getAttribute('Target').replace(/^\/?xl\//,'').replace(/^\//,''))}}catch(e){}
  if(!targets.length)targets=['xl/worksheets/sheet1.xml'];
  const colN=ref=>{const m=/^([A-Z]+)/.exec(ref);let n=0;for(const ch of m[1])n=n*26+ch.charCodeAt(0)-64;return n-1};
  const all=[];
  for(const tg of targets){const f=z.file(tg);if(!f)continue;const x=P(await f.async('string'));const rows=[];
    for(const r of x.getElementsByTagName('row')){const row=[];
      for(const c of r.getElementsByTagName('c')){const i=colN(c.getAttribute('r')||'A1');const t=c.getAttribute('t');let v='';
        if(t==='s'){const vv=c.getElementsByTagName('v')[0];v=vv?ss[+vv.textContent]||'':''}
        else if(t==='inlineStr'){v=[...c.getElementsByTagName('t')].map(z=>z.textContent).join('')}
        else{const vv=c.getElementsByTagName('v')[0];v=vv?vv.textContent:''}
        row[i]=v}
      rows.push([...row].map(v=>v==null?'':v))}
    all.push(rows.filter(r=>r.some(v=>String(v).trim())))}
  return all;
}
/* a time signature back from a spreadsheet: 4⁄4 (fraction slash) → 4/4; a date that Sheets or Excel made of it (4/4/2026, 2026-04-04) → 4/4 */
function fixTime(v){let t=String(v==null?'':v).trim().replace(/\u2044/g,'/');let m=t.match(/^(\d{1,2})\/(\d{1,2})\/\d{2,4}$/);if(m)return m[1]+'/'+m[2];m=t.match(/^\d{4}-(\d{2})-(\d{2})/);if(m)return String(+m[1])+'/'+String(+m[2]);return t}
function rowsToSongs(rows){
  if(!rows.length)return [];
  if(rows[0]&&rows[0].some(c=>/^\s*(setlist|lineup)\s*$/i.test(c)))return [];
  const hi=rows.findIndex(r=>r.some(c=>/^\s*(title|pamagat|song|song title)\s*$/i.test(c)));if(hi<0)return [];
  const H=rows[hi].map(h=>String(h).trim().toLowerCase());
  const col=(...names)=>H.findIndex(h=>names.includes(h));
  const ix={id:col('id'),title:col('title','pamagat','song','song title'),artist:col('artist','author','composer','singer','writer'),key:col('key','tono'),capo:col('capo'),tempo:col('tempo','bpm'),time:col('time','time signature'),
    tags:col('tags','tag','category'),lang:col('language','wika','lang'),ccli:col('ccli no.','ccli','ccli number','ccli #'),flow:col('order','flow','arrangement'),rights:col('rights'),
    body:col('lyrics & chords','lyrics and chords','lyrics','chords','body','chordpro','song text'),notes:col('notes','note','remarks'),updated:col('updated')};
  const g=(r,k)=>ix[k]>=0?String(r[ix[k]]==null?'':r[ix[k]]).replace(/⏎/g,'\n').trim():'';
  const rv=t=>{t=t.toLowerCase();return /public/.test(t)?'pd':/own|sarili/.test(t)?'own':/permission|pahintulot/.test(t)?'permission':/detail/.test(t)?'details':''};
  return rows.slice(hi+1).map(r=>{const title=g(r,'title');if(!title)return null;let body=g(r,'body');if(body&&!/\[[^\]]+\]/.test(body))body=C.toChordPro(body);else if(body)body=body.replace(/\r\n?/g,'\n')+'\n';
    return {sid:g(r,'id'),title,artist:g(r,'artist'),key:g(r,'key').replace(/\s/g,''),capo:+g(r,'capo')||0,tempo:g(r,'tempo'),time:fixTime(g(r,'time')),tags:g(r,'tags'),lang:g(r,'lang'),ccli:g(r,'ccli'),flow:g(r,'flow'),rights:rv(g(r,'rights')),body,notes:g(r,'notes')}}).filter(Boolean);
}
function setlistRows(sheets){
  const out={};
  for(const rows of sheets){if(!rows[0]||!rows[0].some(c=>/^\s*(setlist|lineup)\s*$/i.test(c)))continue;const H=rows[0].map(h=>String(h).trim().toLowerCase().replace(/^setlist/,'lineup'));const c=n=>H.indexOf(n.replace(/^setlist/,'lineup'));
    for(const r of rows.slice(1)){const key=(r[c('setlist id')]||'')+'|'+(r[c('setlist')]||'')+'|'+(r[c('date')]||'');if(!out[key])out[key]={id:r[c('setlist id')]||'',name:r[c('setlist')]||'',date:r[c('date')]||'',items:[]};
      out[key].items.push({pos:+r[c('position')]||0,sid:r[c('song id')]||'',title:r[c('song name')]||'',key:r[c('key')]||'',note:r[c('note')]||''})}}
  return Object.values(out).map(s=>({...s,items:s.items.sort((a,b)=>a.pos-b.pos)}));
}
function sheetRows(rows,name,multi){
  if(lockedSongs())return;
  const list=multi?rows.flatMap(r=>rowsToSongs(r)):rowsToSongs(rows);const SETS=multi?setlistRows(rows):[];if(!list.length){toast(T('noRows'),5000);return}
  const match=x=>x.sid&&live(D.songs).find(s=>s.id===x.sid||s.libId===x.sid);
  const nUpd=list.filter(match).length;
  modal(`<h2>${T('sheetsT')}</h2><p>${T('sheetsP',list.length)} <span class="soft">${esc(name||'')}</span></p>
    <ul class="pick">${list.slice(0,300).map((x,i)=>`<li><label><input type="checkbox" value="${i}" checked> <span>${esc(x.title)}</span> <small>${esc(x.artist)}</small> <b>${esc(x.key)}</b></label></li>`).join('')}</ul>
    ${nUpd?`<label class="chk"><input type="checkbox" id="supd" checked> ${T('sheetsUpd',nUpd)}</label>`:''}
    ${SETS.length?`<label class="chk"><input type="checkbox" id="ssets" checked> ${T('restoreSets',SETS.length)}</label>`:''}
    <p class="soft small">${T('termsResp')} <a href="/songs/terms/" target="_blank">${T('terms')}</a></p>
    <div class="row end"><button class="btn ghost" data-a="no">${T('cancel')}</button><button class="btn" data-a="yes">${T('addBtn')}</button></div>`,{wide:true});
  $('#dlg-in').onclick=e=>{const a=e.target.closest('[data-a]');if(!a)return;if(a.dataset.a==='no'){closeModal();return}
    const upd=$('#supd')&&$('#supd').checked;let n=0;const idMap={};
    for(const el of $$('#dlg .pick input:checked')){const x=list[+el.value];const ex=match(x);if(ex&&!upd){if(x.sid)idMap[x.sid]=ex.id;continue}
      const id=ex?ex.id:(x.sid&&!D.songs[x.sid]&&/^[a-z0-9]{6,20}$/i.test(x.sid)?x.sid:uid());const keep=ex||{};if(x.sid)idMap[x.sid]=id;
      D.songs[id]={...keep,id,title:x.title,artist:x.artist,key:x.key,capo:x.capo,tempo:x.tempo,time:x.time,tags:x.tags,ccli:x.ccli,flow:x.flow,lang:x.lang,
        body:x.body||keep.body||'',notes:x.notes||keep.notes||'',file:keep.file||'',created:keep.created||now(),libId:keep.libId||(x.rights&&x.sid&&!/^example/.test(x.sid)?x.sid:undefined)};
      if(D.songs[id].deleted)delete D.songs[id].deleted;touch('song',id);n++}
    if($('#ssets')&&$('#ssets').checked)for(const st of SETS){
      const items=st.items.map(it=>{let sid=idMap[it.sid]||(D.songs[it.sid]&&!D.songs[it.sid].deleted?it.sid:null);if(!sid){const f=live(D.songs).find(s=>s.title===it.title);sid=f&&f.id}return sid?{song:sid,key:it.key&&D.songs[sid]&&it.key!==D.songs[sid].key?it.key:'',note:it.note}:null}).filter(Boolean);
      if(!items.length)continue;const sid=st.id&&/^[a-z0-9]{6,20}$/i.test(st.id)?st.id:uid();D.sets[sid]={...(D.sets[sid]||{}),id:sid,name:st.name,date:st.date,items};delete D.sets[sid].deleted;touch('set',sid)}
    closeModal();toast(T('addedN',n));go('#/songs');render()};
}
async function importGsheet(link){
  const m=/\/spreadsheets\/(?:u\/\d+\/)?d\/([A-Za-z0-9_-]{20,})/.exec(link||'');if(!m){toast(T('badLink'));return}
  const gid=(/[#&?]gid=(\d+)/.exec(link)||[])[1]||'';const st=$('#ist');st.textContent=T('reading')+' Google Sheet…';
  try{const r=await fetch(API+'/api/gsheet?id='+m[1]+(gid?'&gid='+gid:''));
    if(!r.ok){let msg='';try{msg=(await r.json()).error}catch(e){}throw new Error(msg||T('serverOff'))}
    st.textContent='';sheetRows(parseCSV(await r.text()),'Google Sheet')}
  catch(e){st.textContent='';toast(/fetch|network|Failed/i.test(e.message)?T('serverOff'):e.message,6000)}
}
function exportCSV(){
  const rows=[SCOLS,...live(D.songs).sort(songSort).map(s=>[s.libId||s.id,s.title,s.artist,s.key,s.capo||'',s.tempo,s.time,s.tags,s.lang||'',s.ccli,s.flow||'','',C.toChordsAbove(s.body||''),s.notes,new Date(s.updated||now()).toISOString().slice(0,10)])];
  download(fileSafe(wsName(wsMeta()))+' songs '+new Date().toISOString().slice(0,10)+'.csv',csvOut(rows),'text/csv');
}
/* ---------- reading pictures (screenshots, photos, scanned PDFs) ---------- */
let ocrWorker=null;
async function ocr(){
  if(ocrWorker)return ocrWorker;
  const st=$('#ist');if(st)st.textContent=T('ocrLoad');
  await loadScript('/songs/ocr/tesseract.min.js');
  ocrWorker=await Tesseract.createWorker('eng',1,{workerPath:'/songs/ocr/worker.min.js',corePath:'/songs/ocr/',langPath:'/songs/ocr/lang',gzip:true,
    logger:m=>{const st=$('#ist');if(st&&m.status==='recognizing text')st.textContent=T('ocrRun',Math.round((m.progress||0)*100))}});
  return ocrWorker;
}
function prepCanvas(src,w,h){
  /* make small screenshots bigger, gray, and dark text on light */
  const sc=w<1400?Math.min(3,1800/w):1;const c=document.createElement('canvas');c.width=Math.round(w*sc);c.height=Math.round(h*sc);
  const g=c.getContext('2d',{willReadFrequently:true});g.imageSmoothingQuality='high';g.drawImage(src,0,0,c.width,c.height);
  const d=g.getImageData(0,0,c.width,c.height),a=d.data;let sum=0;
  for(let i=0;i<a.length;i+=4){const y=0.3*a[i]+0.59*a[i+1]+0.11*a[i+2];a[i]=a[i+1]=a[i+2]=y;sum+=y}
  if(sum/(a.length/4)<110)for(let i=0;i<a.length;i+=4){a[i]=a[i+1]=a[i+2]=255-a[i]}
  g.putImageData(d,0,0);return c;
}
async function ocrCanvas(c){
  const w=await ocr();const {data}=await w.recognize(c);
  const H=c.height;
  return (data.words||[]).filter(x=>x.text&&x.text.trim()&&x.confidence>20).map(x=>{const b=x.bbox,h=Math.max(4,b.y1-b.y0);
    return {str:x.text,transform:[h,0,0,h,b.x0,H-b.y1],width:b.x1-b.x0,height:h}});
}
async function readImage(f){
  const bmp=await createImageBitmap(f);const c=prepCanvas(bmp,bmp.width,bmp.height);
  const items=await ocrCanvas(c);return C.pdfToSong([items])||{};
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
/* text chunks → drafts; with "many songs" ticked, also split where numbered titles start ("125. Amazing Grace") */
function textDrafts(texts,name,per){
  const out=[];let k=0;
  texts.forEach(t=>{const parts=C.splitTextSongs(t,per)||[{text:t}];
    parts.forEach(p=>{const d=draftFromText(p.title?p.title+'\n'+p.text:p.text,name);if(p.num)d.num=p.num;out.push(d)})});
  const many=out.length>1;
  return out.map(d=>({...d,_name:name+(many?' · '+(d.num?'#'+d.num:++k):'')}));
}
async function importFiles(files){
  const st=$('#ist');const drafts=[];const per=$('#pp')&&$('#pp').checked;
  for(const f of files){
    st.textContent=T('reading')+' '+f.name;
    try{
      if(/\.json$/i.test(f.name)){await restoreFile(f);continue}
      if(/\.pdf$/i.test(f.name)||f.type==='application/pdf'){
        const res=await readPdf(f,per);
        res.forEach((r,k)=>{if(!r.body){toast(T('noText'),5000)}drafts.push({...r,title:r.title||f.name.replace(/\.pdf$/i,'')+(res.length>1?' '+(k+1):''),_file:res.length===1?f:null,_name:f.name+(r.page?' p.'+r.page:r.num?' · #'+r.num:'')})});
      }else if(/\.docx$/i.test(f.name)){drafts.push(...textDrafts(await docxTexts(await f.arrayBuffer(),per),f.name,per))}
      else if(/\.(csv|tsv)$/i.test(f.name)){sheetRows(parseCSV(await f.text(),/\.tsv$/i.test(f.name)?'\t':','),f.name);continue}
      else if(/\.xlsx$/i.test(f.name)){sheetRows(await xlsxRows(await f.arrayBuffer()),f.name,true);continue}
      else if(/\.odt$/i.test(f.name)){drafts.push(...textDrafts(await odtTexts(await f.arrayBuffer(),per),f.name,per))}
      else if(/\.doc$/i.test(f.name)){toast(LANG==='tl'?'Hindi mabasa ang lumang .doc. I-save ito bilang .docx sa Word o Google Docs.':'Old .doc files cannot be read. Save it as .docx in Word or Google Docs.',6000)}
      else if(f.type.startsWith('image/')||/\.(png|jpe?g|webp|gif|bmp)$/i.test(f.name)){const r=await readImage(f);
        drafts.push({...r,title:r.title||f.name.replace(/\.[^.]+$/,''),_ocr:true,_name:f.name})}
      else{drafts.push(...textDrafts([await f.text()],f.name,per))}
    }catch(e){toast(f.name+': '+e.message,5000)}
  }
  st.textContent='';
  queueDrafts(drafts);
}
function queueDrafts(drafts){
  if(lockedSongs())return;
  drafts=drafts.filter(d=>d&&(d.body||d.title||d._file));
  if(!drafts.length)return;
  IMPQ=drafts.map((d,i)=>{d={...d};
    /* song number from a songbook: keep it as a tag (#125) so it can be searched, not in the title */
    if(d.num){d.tags=[d.tags,'#'+d.num].filter(Boolean).join(', ')}
    delete d.num;return {...d,_i:i+1,_n:drafts.length}});
  go('#/edit/draft?'+Date.now());
}

/* ---------------- backup ---------------- */
function backupDialog(){
  modal(`<h2>${T('bkT')}</h2><p>${T('bkP')}</p><label class="chk"><input type="checkbox" id="bkp"> ${T('bkPdf')}</label>
    <div class="row"><button class="btn" data-a="dl">${T('bkDl')} (.json)</button><button class="btn ghost" data-a="xlsx">${T('bkXlsx')}</button></div>
    <p><button class="btn ghost" data-a="pick">☑ ${T('pickT')}</button> <span class="soft small">${T('pickP')}</span></p>
    <div class="row"><label class="btn ghost">${T('bkRestore')}<input type="file" accept=".json,.xlsx,.csv,application/json" hidden id="bkf"></label><span class="soft small">${T('bkFiles')}</span></div>
    <p><button class="btn ghost sm" data-a="csv">${T('bkCsv')}</button> <button class="btn ghost sm" data-a="zip">${T('bkCho')}</button></p>
    <h3>${T('shareCh')}</h3><p class="soft">${T('shareChP')} <a href="/songs/terms/" target="_blank">${T('terms')}</a></p><p><button class="btn ghost" data-a="share">${T('shareChBtn')}</button> <button class="btn ghost" data-a="sharex">${T('shareChX')}</button></p>`);
  $('#bkf').onchange=async e=>{const f=e.target.files[0];if(!f)return;closeModal();
    if(/\.xlsx$/i.test(f.name))sheetRows(await xlsxRows(await f.arrayBuffer()),f.name,true);else if(/\.csv$/i.test(f.name))sheetRows(parseCSV(await f.text()),f.name);else restoreFile(f)};
  $('#dlg-in').onclick=async e=>{const a=e.target.closest('[data-a]');if(!a)return;
    if(a.dataset.a==='dl'){const inc=$('#bkp').checked;const out={app:'dunong-lyrics-chords',v:1,exported:new Date().toISOString(),library:wsName(wsMeta()),songs:live(D.songs),sets:liveSets(),files:[]};
      if(inc)for(const f of live(D.files)){const b=await getBlob(f.id).catch(()=>null);if(b)out.files.push({...f,up:undefined,data:await blobB64(b)})}
      download('Awitan-backup-'+new Date().toISOString().slice(0,10)+'.json',JSON.stringify(out),'application/json');D.lastBackup=now();persist()}
    if(a.dataset.a==='xlsx'){await exportXlsx();return}
    if(a.dataset.a==='pick'){closeModal();setTimeout(pickSongsFile,50);return}
    if(a.dataset.a==='share'){shareChurchFile();return}
    if(a.dataset.a==='sharex'){await exportXlsx({share:true});return}
    if(a.dataset.a==='csv'){exportCSV();D.lastBackup=now();persist();return}
    if(a.dataset.a==='zip'){await loadScript('/sermon-slides/lib/jszip.min.js');const z=new JSZip();const used={};
      for(const s of live(D.songs)){let n=fileSafe(s.title);if(used[n])n+=' '+(++used[n]);else used[n]=1;z.file(n+'.cho',toChoFile(s))}
      download('Awitan-ChordPro.zip',await z.generateAsync({type:'blob'}))}};
}
/* save only some songs as a file (.json): pick them one by one, by a lineup's songs or by tag; the file opens in From files
   (or another church's Awitan), where songs already there are not added twice */
function pickSongsFile(){
  const all=live(D.songs).sort(songSort),sel=new Set();let q='';
  const sets=liveSets().sort((a,b)=>(b.date||'').localeCompare(a.date||'')).slice(0,40);
  const tags=[...new Set(all.flatMap(x=>String(x.tags||'').split(',').map(t=>t.trim()).filter(Boolean)))].sort((a,b)=>a.localeCompare(b));
  modal(`<h2>☑ ${T('pickT')}</h2><p class="soft small">${T('pickP2')}</p>
    <div class="row" style="gap:6px;flex-wrap:wrap"><input id="pkq" placeholder="${esc(T('search'))}" style="flex:1;min-width:150px">
      ${sets.length?`<select id="pks"><option value="">${T('pickSet')}</option>${sets.map(t=>`<option value="${esc(t.id)}">${esc((t.name||'Lineup')+(t.date?' · '+fmtDate(t.date):''))}</option>`).join('')}</select>`:''}
      ${tags.length?`<select id="pkt"><option value="">${T('pickTag')}</option>${tags.map(t=>`<option>${esc(t)}</option>`).join('')}</select>`:''}</div>
    <div class="row" style="gap:6px;margin:6px 0"><button class="btn sm ghost" data-p="all">${T('pickAll')}</button><button class="btn sm ghost" data-p="none">${T('pickNone')}</button><span class="soft small" id="pkn"></span></div>
    <ul class="list pick" id="pkl" style="max-height:45vh;overflow:auto"></ul>
    <label>${T('pickName')}<input id="pkf" value="${esc(T('pickDef'))}" maxlength="60"></label>
    <div class="row end"><button class="btn ghost" data-p="no">${T('cancel')}</button><button class="btn" data-p="save" id="pkgo">💾 ${T('pickSave')}</button></div>`);
  const shown=()=>all.filter(x=>!q||(x.title+' '+(x.artist||'')+' '+(x.tags||'')).toLowerCase().includes(q));
  const draw=()=>{$('#pkl').innerHTML=shown().map(x=>`<li><label><input type="checkbox" value="${esc(x.id)}"${sel.has(x.id)?' checked':''}> <span>${esc(x.title||T('untitled'))}</span> <small>${esc(x.artist||'')}</small> <b>${esc(x.key||'')}</b></label></li>`).join('')||`<li class="empty">${T('noMatch')}</li>`;cnt()};
  const cnt=()=>{$('#pkn').textContent=T('pickN',sel.size);$('#pkgo').disabled=!sel.size};
  draw();
  $('#pkq').oninput=e=>{q=e.target.value.trim().toLowerCase();draw()};
  $('#pkl').onchange=e=>{const c=e.target;if(c.type!=='checkbox')return;c.checked?sel.add(c.value):sel.delete(c.value);cnt()};
  if($('#pks'))$('#pks').onchange=e=>{const t=D.sets[e.target.value];if(t){(t.items||[]).forEach(i=>{if(i.song&&D.songs[i.song]&&!D.songs[i.song].deleted)sel.add(i.song)});$('#pkf').value=t.name||$('#pkf').value;draw()}e.target.value=''};
  if($('#pkt'))$('#pkt').onchange=e=>{const tg=e.target.value.toLowerCase();if(tg){all.forEach(x=>{if(String(x.tags||'').toLowerCase().split(',').map(z=>z.trim()).includes(tg))sel.add(x.id)});draw()}e.target.value=''};
  $('#dlg-in').onclick=e=>{const b=e.target.closest('[data-p]');if(!b)return;const k=b.dataset.p;
    if(k==='all'){shown().forEach(x=>sel.add(x.id));draw()}
    if(k==='none'){sel.clear();draw()}
    if(k==='no')closeModal();
    if(k==='save'&&sel.size){const w=wsMeta(),from=w.team?(w.name||''):'';
      const songs=all.filter(x=>sel.has(x.id)).map(x=>({title:x.title||'',artist:x.artist||'',key:x.key||'',capo:x.capo||0,tempo:x.tempo||'',time:x.time||'',tags:x.tags||'',ccli:x.ccli||'',lang:x.lang||'',flow:x.flow||'',notes:x.notes||'',rights:x.rights||'',credit:x.credit||'',body:x.body||''}));
      const name=fileSafe($('#pkf').value.trim()||T('pickDef'));
      download(name+' - Awitan.json',JSON.stringify({app:'dunong-lyrics-chords',kind:'share',v:1,from,exported:new Date().toISOString(),songs}),'application/json');
      closeModal();toast(T('pickDone',songs.length),6000)}};
}
/* a file another church can open in From files: songs only, nothing about the team */
function shareChurchFile(){
  const w=wsMeta();const from=w.team?(w.name||''):'';
  const songs=live(D.songs).filter(x=>x.body||x.title).map(x=>({title:x.title||'',artist:x.artist||'',key:x.key||'',capo:x.capo||0,tempo:x.tempo||'',time:x.time||'',tags:x.tags||'',ccli:x.ccli||'',lang:x.lang||'',flow:x.flow||'',notes:x.notes||'',body:x.body||''}));
  download('Awitan songs'+(from?' - '+fileSafe(from):'')+'.json',JSON.stringify({app:'dunong-lyrics-chords',kind:'share',v:1,from,exported:new Date().toISOString(),songs}),'application/json');
}
function blobB64(b){return new Promise(ok=>{const r=new FileReader();r.onload=()=>ok(String(r.result).split(',')[1]);r.readAsDataURL(b)})}
async function restoreFile(f){
  let j;try{j=JSON.parse(await f.text())}catch(e){toast('Not a backup file');return}
  if(j.app!=='dunong-lyrics-chords'){toast('Not a backup file');return}
  if(lockedSongs())return;
  if(j.kind==='share'){addSongsDialog({kind:'share',team:j.from||'',songs:j.songs||[]});return}
  if(!await ask(T('restoreQ',(j.songs||[]).length,(j.sets||[]).length)))return;
  let n=0;
  for(const s of j.songs||[]){const l=D.songs[s.id];if(!l||l.deleted||(s.updated||0)>(l.updated||0)){D.songs[s.id]={...s,updated:now()};delete D.songs[s.id].deleted;D.dirty['song:'+s.id]=1;n++}}
  for(const s of j.sets||[]){const l=D.sets[s.id];if(!l||l.deleted||(s.updated||0)>(l.updated||0)){D.sets[s.id]={...s,updated:now()};delete D.sets[s.id].deleted;D.dirty['set:'+s.id]=1;n++}}
  for(const f of j.files||[]){if(!f.data)continue;const bin=Uint8Array.from(atob(f.data),c=>c.charCodeAt(0));await idb.put('blobs',f.id,new Blob([bin],{type:f.type||'application/pdf'}));const m={...f};delete m.data;m.up=false;D.files[f.id]=m;D.dirty['file:'+f.id]=1}
  for(const s of j.songs||[])if(s.file&&!D.files[s.file])D.songs[s.id].file='';
  await persistNow();scheduleSync(500);toast(T('restored',n));go('#/songs');render();
}

/* ---------------- team ---------------- */
const slugOf=s=>String(s||'').normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'').slice(0,40);
const roleSlug=(role,gname)=>role==='group'?(slugOf(gname)||'small-group'):role==='team'?'worship-team':'editor';
function linkFor(id,key,role,gname){return SITE+'/songs/#join='+id+'.'+key+'/'+roleSlug(role,gname)}
function teamLink(w){return linkFor(w.team.id,w.team.key,w.team.role||'admin',w.team.grpName||grpName(w.team.grp||''))}
/* the message that goes with a shared team link says which link it is and who it is for */
function shareMsg(role,team,gname){return role==='group'?T('shareMsgGroup',team,gname):role==='team'?T('shareMsgTeam',team):T('shareMsgAdmin',team)}
async function viewTeam(v){
  const w=wsMeta();
  if(!w.team){
    v.innerHTML=`<h2 class="vh">${T('teamT')}</h2><p class="lead">${T('teamP')}</p>${wtBox('coord','wtCoord')}<p><a href="/guides/${LANG==='tl'?'':'en/'}awitan-team/" target="_blank" rel="noopener">📖 ${T('teamGuide')}</a> · <a href="/guides/${LANG==='tl'?'':'en/'}awitan-faq/#team" target="_blank" rel="noopener">❓ ${T('faqL')}</a></p>
    <p class="impnote">${NEWTEAM?T('newTeamP'):T('teamHave')}</p>
    ${WSL.some(x=>x.team)?`<p>${T('teamMine')} ${WSL.filter(x=>x.team).map(x=>`<button class="btn sm" data-act="openws" data-id="${esc(x.id)}">${T('teamOpen')}: ${esc(wsName(x))}</button>`).join(' ')}</p>`:''}
    <form class="card" id="jn"><h3>${T('join')}</h3><p class="soft">${T('joinP')}</p><input name="l" placeholder="${SITE}/songs/#join=…"><p><button class="btn ghost">${T('joinBtn')}</button></p></form>
    <form class="card" id="mk"><h3>${T('makeTeam')}</h3><label>${T('teamName')}<input name="n" required placeholder="${esc(T('teamNameP'))}" maxlength="80"></label>
      ${WSL.some(x=>x.team&&(x.team.role||'admin')==='admin')?`<label>${T('fPick')}<select name="fs"><option value="">${T('fNone')}</option>${WSL.filter(x=>x.team&&(x.team.role||'admin')==='admin').map(x=>`<option value="${esc(x.id)}">${esc(T('fOpt',wsName(x)))}</option>`).join('')}</select></label><p class="soft small">${T('fPickP')}</p>`:''}
      <label class="chk" id="cml"><input type="checkbox" name="c"${NEWTEAM||WSL.some(x=>x.team)?'':' checked'}> ${T('copyMine')}</label><p class="soft small">${T('termsAgree')} <a href="/songs/terms/" target="_blank">${T('terms')}</a>. ${T('termsResp')}</p><p><button class="btn">${T('makeTeam')}</button></p><p class="soft" id="mkst" aria-live="polite"></p></form>
    <section class="card"><h3>${T('bkT')}</h3><p class="soft">${T('bkP')}</p><button class="btn ghost" data-act="bk">${T('backup')}</button></section>`;
    if($('#mk').fs)$('#mk').fs.onchange=e=>{$('#cml').hidden=!!e.target.value};
    v.querySelectorAll('[data-act=openws]').forEach(b=>b.onclick=()=>{const sel=$('#ws');sel.value=b.dataset.id;sel.onchange({target:sel})});
    $('#mk').onsubmit=async e=>{e.preventDefault();const f=e.target;if(!NEWTEAM&&!await ask(T('makeQ')))return;$('#mkst').textContent='…';
      try{const r=await api('/api/teams',{method:'POST',body:{name:f.n.value},noAuth:true});
        const nw={id:'t-'+r.id,name:r.name,team:{id:r.id,key:r.key}};
        const fws=f.fs&&f.fs.value?WSL.find(x=>x.id===f.fs.value):null;
        await persistNow();let copy=null;if(f.c.checked&&!fws)copy=JSON.parse(JSON.stringify(D));
        WSL.push(nw);CUR=nw.id;saveWSL();
        D={songs:{},sets:{},files:{},groups:{},decks:{},scheds:{},meta:{},cursor:0,dirty:{},synced:0,_ws:nw.id};
        if(copy){for(const k of ['songs','sets','files'])for(const [id,x] of Object.entries(copy[k])){if(x.deleted)continue;D[k][id]={...x,updated:now()};if(k==='files')D[k][id].up=false;D.dirty[(k==='songs'?'song':k==='sets'?'set':'file')+':'+id]=1}}
        if(fws){try{await startFollow(fws)}catch(err){toast(T('fNet'),5000)}}
        await persistNow();renderHeader();await sync();NEWTEAM=false;render();editorCardReminder();if(fws)followSync(true);
      }catch(err){$('#mkst').textContent=/fetch|network|Failed/i.test(err.message)?T('serverOff'):err.message}};
    $('#jn').onsubmit=e=>{e.preventDefault();const m=/join=([A-Za-z0-9]+\.[A-Za-z0-9]+)/.exec(e.target.l.value);if(m)joinFromHash(m[1]);else toast(T('badLink'))};
    v.onclick=e=>{if(e.target.closest('[data-act=bk]'))backupDialog()};
    return;
  }
  const link=teamLink(w);
  v.innerHTML=`<h2 class="vh">${esc(w.name||'Team')}</h2>${(r=>r==='group'?wtBox('group','wtGroup'):r==='team'?wtBox('music','wtMusic'):wtBox('coord','wtCoord'))(ROLE())}<p><a href="/guides/${LANG==='tl'?'':'en/'}awitan-team/" target="_blank" rel="noopener">📖 ${T('teamGuide')}</a> · <a href="/guides/${LANG==='tl'?'':'en/'}awitan-faq/#team" target="_blank" rel="noopener">❓ ${T('faqL')}</a></p>
  ${followCard()}
  <section class="card"><h3>👋 ${T('nameT')}</h3><p class="soft small">${T('nameP')}</p>${P.myName?'':`<p class="impnote">🔒 ${heldN()?T('nameHeldN',heldN()):T('nameReq')}</p>`}<div class="linkbox"><input id="myn" maxlength="40" autocomplete="name" placeholder="${esc(T('nameEx'))}" value="${esc(P.myName||'')}" aria-label="${esc(T('nameT'))}"></div></section>
  ${ROLE()!=='admin'?`<p class="impnote">${ROLE()==='group'?T('roleGroupNote',grpName(MYGRP())):T('roleTeamNote')}</p>`:''}
  <section class="card"><h3>${ROLE()==='admin'?T('roleAdmin'):ROLE()==='team'?T('roleTeam'):T('roleGroup')+' · '+esc(grpName(MYGRP()))}</h3><div class="linkbox"><input readonly value="${esc(link)}"><button class="btn" data-act="copy">${T('copy')}</button></div>
    <p class="warn">${ROLE()==='admin'?T('editorWarn'):ROLE()==='team'?T('teamLinkP'):T('groupLinkP')}</p>
    ${canAdmin()?`<p class="${w.cardSaved?'soft':'impnote'}">${w.cardSaved?T('cardSaved',new Date(w.cardSaved).toLocaleDateString()):'⚠️ '+T('cardNot')}</p><p><button class="btn${w.cardSaved?' ghost':''}" data-act="card">💾 ${T('cardBtn')}</button></p>`:''}<div class="row"><button class="btn ghost" data-act="share">${T('shareBtn')}</button><button class="btn ghost" data-act="qr">${T('qr')}</button><button class="btn ghost" data-act="sync">${T('syncNow')}</button></div><div id="qrbox"></div>
    <p class="soft" id="syt"></p><label>${T('syncModeL')}<select id="smode"><option value="auto"${SLOW()?'':' selected'}>${T('syncAuto')}</option><option value="15"${SLOW()?' selected':''}>${T('sync15')}</option></select></label><p class="soft small">${T('syncModeP')}</p><p class="soft">${T('teamId')}: <code>${esc(w.team.id)}</code></p>
    ${canAdmin()?`<label>${T('teamName')}<input id="tn" value="${esc(w.name||'')}" maxlength="80"></label>`:''}</section>
  ${canAdmin()?`<section class="card"><h3>🔐 ${T('linksT')}</h3><p class="soft">${T('linksP')}</p><div id="keys"><p class="soft">…</p></div></section>`:''}
  <section class="card"><h3>📺 ${T('presT')}</h3><p class="soft">${T('presP')}</p><p class="wtbox"><a href="/guides/${LANG==='tl'?'':'en/'}presenter-walkthrough-first-setup/" target="_blank" rel="noopener">${T('wtPres')} ›</a></p><div class="linkbox" id="presLink"><input readonly value="${ROLE()==='admin'?'…':SITE+'/presenter/#join='+esc(w.team.id+'.'+w.team.key)}"><button class="btn" data-act="copyurl" data-u="${ROLE()==='admin'?'':SITE+'/presenter/#join='+esc(w.team.id+'.'+w.team.key)}">${T('copy')}</button></div>
    <div class="row"><a class="btn ghost" href="/presenter/#team=${esc(w.team.id)}" target="awitan-presenter">${T('presOpen')} ↗</a></div></section>
  ${canSongs()?`<section class="card"><h3>${T('bookT')}</h3><p class="soft">${T('bookP')}</p><div id="book"></div></section>`:''}
  <section class="card"><h3>${T('setLinks')}</h3><ul class="pick" id="shl"><li class="soft">…</li></ul></section>
  <section class="card"><h3>${T('bkT')}</h3><button class="btn ghost" data-act="bk">${T('backup')}</button></section>
  ${CURATOR[CUR]&&canAdmin()?`<section class="card"><h3>⚑ ${T('reportsT')}</h3><ul class="pick" id="rpl"><li class="soft">…</li></ul></section>`:''}
  <section class="card"><h3>${T('dangerT')}</h3>
    <p><button class="btn ghost danger" data-act="leave">${T('leave')}</button></p><p class="soft small">${T('leaveP')}</p>
    ${canAdmin()?`<hr class="sep"><p><button class="btn ghost danger" data-act="rekey">${T('rekey')}</button></p>
    <p><button class="btn ghost danger" data-act="empty">🗑 ${T('emptyLib')}</button></p><p class="soft small">${T('emptyLibP')}</p>
    <p><button class="btn danger" data-act="delteam">⚠ ${T('delTeam')}</button></p><p class="soft small">${T('delTeamP')}</p>`:''}</section>`;
  $('#syt').textContent=D.synced?T('synced',timeAgo(D.synced)):'';
  $('#myn').onchange=e=>setMyName(e.target.value);
  if($('#smode'))$('#smode').onchange=e=>{P.syncMode=e.target.value;saveP();if(!SLOW()){syncNow();watch()}toast(T(SLOW()?'sync15On':'syncAutoOn'),5000)};
  if($('#fcard'))$('#fcard').onclick=async e=>{const b=e.target.closest('[data-f]');if(!b)return;const src=srcOf();
    if(b.dataset.f==='now'){$('#flst').textContent='…';await followSync(true);return}
    if(b.dataset.f==='stop'&&src&&await ask(T('fStopQ',src.tname))){live(D.songs).forEach(x=>{if(x.fid&&!x.own){x.own=1;touch('song',x.id)}});removeItem('team','src');render();return}
    if(b.dataset.f==='start'){const ws=WSL.find(x=>x.id===$('#fsel').value);if(!ws)return;try{await startFollow(ws);await sync();await followSync(true);render()}catch(err){toast(T('fNet'),5000)}}};
  if($('#tn'))$('#tn').onchange=e=>{w.name=e.target.value;saveWSL();renderHeader();teamRename(e.target.value)};
  /* editor: the worship team link and the small group links */
  let KEYS=[];
  const keyLink=(k,role,grp)=>linkFor(w.team.id,k,role,role==='group'?grpName(grp):'');
  const keyRow=(role,grp,label,desc)=>{const k=KEYS.find(x=>x.role===role&&(x.grp||'')===grp);const U=k?keyLink(k.key,role,grp):'';
    return `<div class="keyrow"><h4>${esc(label)}</h4><p class="soft small">${desc}</p>${k?`<div class="linkbox"><input readonly value="${esc(U)}"><button class="btn" data-act="copyurl" data-u="${esc(U)}">${T('copy')}</button></div>
      <div class="row"><button class="btn ghost sm" data-act="kshare" data-u="${esc(U)}" data-n="${esc(label)}" data-role="${role}" data-grp="${esc(grp)}">${T('shareBtn')}</button><button class="btn ghost sm" data-act="kqr" data-u="${esc(U)}">${T('qr')}</button>
      <button class="btn ghost sm" data-act="kmake" data-role="${role}" data-grp="${esc(grp)}" data-renew="1">${T('renewLink')}</button><button class="btn ghost sm danger" data-act="koff" data-role="${role}" data-grp="${esc(grp)}">${T('offLink')}</button>
      ${role==='group'?`<button class="btn ghost sm danger" data-act="gdel" data-grp="${esc(grp)}">${T('delGroup')}</button>`:''}</div><div class="kqr"></div>`
      :`<div class="row"><button class="btn ghost sm" data-act="kmake" data-role="${role}" data-grp="${esc(grp)}">${T('makeLinkBtn')}</button>${role==='group'?`<button class="btn ghost sm danger" data-act="gdel" data-grp="${esc(grp)}">${T('delGroup')}</button>`:''}</div>`}</div>`};
  const drawKeys=()=>{if(!$('#keys'))return;const groups=live(D.groups).sort((a,b)=>(a.name||'').localeCompare(b.name||''));
    $('#keys').innerHTML=keyRow('team','',T('roleTeam'),T('teamLinkP'))+`<h4 class="sech">${T('secGroups')}</h4><p class="soft small">${T('groupLinkP')}</p>`
      +(groups.length?groups.map(g=>keyRow('group',g.id,T('roleGroup')+' · '+(g.name||T('secGroup1')),'')).join(''):`<p class="soft">${T('noGroups')}</p>`)
      +`<form class="row" id="gadd"><input name="g" required maxlength="60" placeholder="${esc(T('groupNameP'))}" aria-label="${esc(T('groupName'))}"><button class="btn sm">+ ${T('addGroup')}</button></form>`;
    $('#gadd').onsubmit=async e=>{e.preventDefault();const name=e.target.g.value.trim();if(!name)return;const gid=uid(10);D.groups[gid]={id:gid,name,updated:now()};touch('grp',gid);await persistNow();
      try{await sync();const r=await api('/api/t/'+w.team.id+'/keys',{method:'POST',body:{role:'group',grp:gid}});KEYS.push(r)}catch(err){toast(T('syncErr'))}drawKeys()}};
  /* the Presenter link an editor hands out carries the worship team key, never the editor key */
  const presLink=key=>{const b=$('#presLink');if(!b)return;const u=SITE+'/presenter/#join='+w.team.id+'.'+key;const i=b.querySelector('input');i.value=u;i.setAttribute('value',u);b.querySelector('button').dataset.u=u};
  const loadKeys=async()=>{if(!$('#keys')){if(ROLE()==='admin')presLink(w.team.key);return}
    try{KEYS=(await api('/api/t/'+w.team.id+'/keys')).keys||[]}catch(e){KEYS=[];presLink(w.team.key);if(e.code===403||e.code===404){$('#keys').innerHTML=`<p class="soft">${T('keysOld')}</p>`;return}}
    if(ROLE()==='admin'){let k=KEYS.find(x=>x.role==='team');
      if(!k){try{k=await api('/api/t/'+w.team.id+'/keys',{method:'POST',body:{role:'team',grp:''}});KEYS.push(k)}catch(e){}}
      presLink(k?k.key:w.team.key)}
    drawKeys()};
  loadKeys();
  const loadShares=async()=>{try{const r=await api('/api/t/'+w.team.id+'/shares');if(!$('#shl'))return;/* the page changed meanwhile */
      const book=r.shares.find(s=>s.kind==='book');
      if($('#book'))$('#book').innerHTML=book?`<div class="linkbox"><input readonly value="${SITE}/songs/live/#${book.sid}"><button class="btn" data-act="copyurl" data-u="${SITE}/songs/live/#${book.sid}">${T('copy')}</button></div><button class="btn ghost sm" data-act="revoke" data-s="${book.sid}">${T('revoke')}</button>`:`<button class="btn ghost" data-act="mkbook">${T('makeLink')}</button>`;
      const sets=r.shares.filter(s=>s.kind==='set');
      $('#shl').innerHTML=sets.length?sets.map(s=>{const st=D.sets[s.ref];return `<li><span>${esc(st&&!st.deleted?(st.name||T('setName')):'—')}</span> <button class="btn sm ghost" data-act="copyurl" data-u="${SITE}/songs/live/#${s.sid}">${T('copy')}</button> <button class="btn sm ghost" data-act="revoke" data-s="${s.sid}">${T('revoke')}</button></li>`}).join(''):`<li class="soft">${T('noLinks')}</li>`;
    }catch(e){if(!$('#shl'))return;$('#shl').innerHTML=`<li class="soft">${esc(e.code===401?T('badLink'):T('syncErr'))}</li>`;if($('#book'))$('#book').textContent=''}};
  loadShares();
  const loadReports=async()=>{if(!$('#rpl'))return;try{const r=await api('/api/t/'+w.team.id+'/reports');
    $('#rpl').innerHTML=r.reports.length?r.reports.map(x=>`<li class="rep"><b>${esc({copyright:T('rCopy'),wrong:T('rWrong'),other:T('rOther')}[x.reason]||x.reason)}</b> <small>${new Date(x.created).toLocaleString()}</small><br>
      <span>${esc(x.details||'')}</span>${x.contact?`<br><small>${esc(x.contact)}</small>`:''}<div class="row">
      ${x.kind==='lib'?`<a class="btn sm ghost" href="#/lib/${esc(x.ref)}">${T('openIt')}</a><button class="btn sm ghost danger" data-act="rmlib" data-r="${esc(x.ref)}">${T('rmLib')}</button>`:x.kind==='share'?`<a class="btn sm ghost" target="_blank" href="/songs/live/#${esc(x.ref)}">${T('openIt')}</a><button class="btn sm ghost danger" data-act="offlink" data-r="${esc(x.ref)}">${T('offLink')}</button>`:''}
      <button class="btn sm" data-act="rdone" data-id="${x.id}">${T('rDone')}</button></div></li>`).join(''):`<li class="soft">${T('noReports')}</li>`}catch(e){$('#rpl').innerHTML=`<li class="soft">${T('syncErr')}</li>`}};
  loadReports();
  v.onclick=async e=>{const b=e.target.closest('[data-act]');if(!b)return;const a=b.dataset.act;
    if(a==='rmlib'){if(await ask(T('rmLib')+'?')){await api('/api/t/'+w.team.id+'/lib/'+b.dataset.r,{method:'DELETE'}).catch(()=>toast(T('syncErr')));LIB=null;toast('✓')}return}
    if(a==='offlink'){if(await ask(T('offLink')+'?')){await api('/api/t/'+w.team.id+'/admin/shares/'+b.dataset.r,{method:'DELETE'}).catch(()=>toast(T('syncErr')));toast('✓')}return}
    if(a==='rdone'){await api('/api/t/'+w.team.id+'/reports/'+b.dataset.id,{method:'DELETE'}).catch(()=>{});loadReports();return}
    if(a==='copy')copyText(link);if(a==='share')shareLink(link,w.name,shareMsg(ROLE(),w.name||'Awitan',grpName(MYGRP())));if(a==='qr')drawQR($('#qrbox'),link);
    if(a==='card'){await saveEditorCard(w);render();return}
    if(a==='kshare')shareLink(b.dataset.u,(w.name||'')+' · '+b.dataset.n,shareMsg(b.dataset.role,w.name||'Awitan',grpName(b.dataset.grp||'')));
    if(a==='kqr'){const box=b.closest('.keyrow').querySelector('.kqr');drawQR(box,b.dataset.u)}
    if(a==='kmake'){if(b.dataset.renew&&!await ask(T('renewQ')))return;try{await api('/api/t/'+w.team.id+'/keys',{method:'POST',body:{role:b.dataset.role,grp:b.dataset.grp}});loadKeys();toast('✓')}catch(err){toast(err.code===404?T('keysOld'):T('syncErr'),6000)}}
    if(a==='koff'){if(await ask(T('offKeyQ'))){await api('/api/t/'+w.team.id+'/keys/'+b.dataset.role+'/'+(b.dataset.grp||''),{method:'DELETE'}).catch(()=>toast(T('syncErr')));loadKeys()}}
    if(a==='gdel'){const g=b.dataset.grp;if(await ask(T('delGroupQ',grpName(g)))){await api('/api/t/'+w.team.id+'/keys/group/'+g,{method:'DELETE'}).catch(()=>{});removeItem('grp',g);
      /* that group's lineups move to the worship team so nothing is lost */
      for(const x of Object.values(D.sets))if(x&&x.grp===g){x.grp='';touch('set',x.id)}loadKeys()}}
    if(a==='sync'){scheduleSync.force=1;await sync();scheduleSync.force=0;$('#syt').textContent=syncState==='ok'?T('synced',timeAgo(D.synced)):(lastErr||T('syncErr'))}
    if(a==='copyurl')copyText(b.dataset.u);
    if(a==='mkbook'){try{await api('/api/t/'+w.team.id+'/shares',{method:'POST',body:{kind:'book'}});loadShares()}catch(err){toast(T('syncErr'))}}
    if(a==='revoke'){if(await ask(T('revokeQ'))){await api('/api/t/'+w.team.id+'/shares/'+b.dataset.s,{method:'DELETE'}).catch(()=>toast(T('syncErr')));loadShares()}}
    if(a==='bk')backupDialog();
    if(a==='rekey'){if(await ask(T('rekeyQ'))){try{const r=await api('/api/t/'+w.team.id+'/rekey',{method:'POST'});w.team.key=r.key;saveWSL();render();toast('✓')}catch(err){toast(err.code===401?T('badLink'):T('syncErr'))}}}
    if(a==='empty'&&canAdmin()){const songs=live(D.songs),sets=live(D.sets);
      modal(`<h2>🗑 ${T('emptyLib')}</h2><p>${T('emptyQ',songs.length)}</p><p class="soft">${T('emptyLibP')}</p>
        <label class="chk"><input type="checkbox" id="esets"> ${T('emptyAlsoSets')} (${sets.length})</label>
        <div class="row end"><button class="btn ghost" data-a="no">${T('cancel')}</button><button class="btn danger" data-a="yes">${T('emptyLib')}</button></div>`);
      $('#dlg-in').onclick=async e2=>{if(!$('#esets'))return;const x=e2.target.closest('[data-a]');if(!x)return;$('#dlg-in').onclick=null;if(x.dataset.a==='no'){closeModal();return}
        const alsoSets=$('#esets').checked;closeModal();
        for(const sg of songs)removeItem('song',sg.id);if(alsoSets)for(const st of sets)removeItem('set',st.id);
        await persistNow();toast(T('emptied',songs.length+(alsoSets?sets.length:0)),5000);sync();render()};return}
    if(a==='delteam'&&canAdmin()){const tn=w.name||'Team';if(!await ask(T('delTeamQ1',tn)))return;
      modal(`<h2>⚠ ${T('delTeam')}</h2><p>${T('delTeamQ2',esc(tn))}</p><input id="dtt" autocomplete="off" placeholder="${T('delTeamType')}">
        <div class="row end"><button class="btn ghost" data-a="no">${T('cancel')}</button><button class="btn danger" data-a="yes" disabled>${T('delTeamBtn')}</button></div>`);
      $('#dtt').oninput=e2=>{$('#dlg-in [data-a=yes]').disabled=e2.target.value.trim().toUpperCase()!=='DELETE'};
      $('#dlg-in').onclick=async e2=>{if(!$('#dtt'))return;const x=e2.target.closest('[data-a]');if(!x)return;if(x.dataset.a==='no'){$('#dlg-in').onclick=null;closeModal();return}
        if($('#dtt').value.trim().toUpperCase()!=='DELETE')return;$('#dlg-in').onclick=null;x.disabled=true;
        try{await api('/api/t/'+w.team.id,{method:'DELETE'})}catch(err){x.disabled=false;toast(/not found|404/i.test(err.message)?T('keysOld'):T('syncErr'),6000);return}
        closeModal();await idb.del('data',w.id);WSL=WSL.filter(y=>y.id!==w.id);CUR='local';saveWSL();await loadWS();renderHeader();go('#/songs');toast(T('delTeamDone',tn),6000)};return}
    if(a==='leave'){if(await ask(T('leaveQ'))){await idb.del('data',w.id);WSL=WSL.filter(x=>x.id!==w.id);CUR='local';saveWSL();await loadWS();renderHeader();go('#/songs')}}};
}
async function teamRename(name){const w=wsMeta();try{await api('/api/t/'+w.team.id+'/sync',{method:'POST',body:{since:D.cursor||0,changes:[{kind:'team',id:'name',data:{name},updated:now()}]}})}catch(e){}}

/* ---------------- settings ---------------- */
function settingsDialog(){
  modal(`<h2>${T('settings')}</h2>
    <label>${T('mode')}<select id="smo"><option value="simple"${simple()?' selected':''}>${T('simple')}</option><option value="full"${simple()?'':' selected'}>${T('full2')}</option></select></label>
    <label>${T('lang')}<select id="sl1"><option value="en"${LANG==='en'?' selected':''}>English</option><option value="tl"${LANG==='tl'?' selected':''}>Tagalog</option></select></label>
    <label>${T('theme')}<select id="sth">${[['sys','sys'],['light','light'],['dark','dark']].map(([v,l])=>`<option value="${v}"${P.theme===v?' selected':''}>${T(l)}</option>`).join('')}</select></label>
    <label>${T('font')}<select id="sfo">${FONTS.map(([v,l])=>`<option value="${v}"${P.font===v?' selected':''}>${l}</option>`).join('')}</select></label><p class="fontprev" id="fprev">Amazing grace, how sweet the sound</p>
    <label>${T('chordColor')}<input type="color" id="scc" value="${esc(P.chordColor)}"></label>
    <div class="row"><button class="btn ghost" data-a="inst">📲 ${T('instT')}</button></div><p class="soft">${T('instS')}</p>
    <div class="row end"><button class="btn" data-a="ok">${T('done')}</button></div>`);
  $('#dlg [data-a=inst]').onclick=()=>{closeModal();installApp()};
  $('#sl1').onchange=e=>setLang(e.target.value);
  $('#smo').onchange=e=>{P.mode=e.target.value;saveP();renderHeader();render()};
  $('#sth').onchange=e=>{P.theme=e.target.value;saveP();applyTheme()};
  const fp=()=>{if($('#fprev'))$('#fprev').style.fontFamily=FONTCSS[P.font]||FONTCSS.sans};fp();
  $('#sfo').onchange=e=>{P.font=e.target.value;saveP();applyTheme();fp()};
  $('#scc').oninput=e=>{P.chordColor=e.target.value;saveP();applyTheme()};
  $('#dlg [data-a=ok]').onclick=closeModal;
}
/* ---------------- install on home screen ----------------
   Like Tinda: the browser's own Install prompt when it offers one, else the steps for this phone or computer. */
let INSTEV=null;
addEventListener('beforeinstallprompt',e=>{e.preventDefault();INSTEV=e});
addEventListener('appinstalled',()=>{INSTEV=null;toast(T('instDone'),5000)});
const isInstalled=()=>matchMedia('(display-mode: standalone)').matches||navigator.standalone===true;
async function installApp(){
  if(INSTEV&&!isInstalled()){const ev=INSTEV;INSTEV=null;ev.prompt();try{const c=await ev.userChoice;if(c&&c.outcome==='accepted')toast(T('instDone'),5000)}catch(e){}return}
  installDialog()}
function installDialog(){
  const ua=navigator.userAgent||'',ios=/iPad|iPhone|iPod/.test(ua)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1),mob=ios||/Android|Mobile/i.test(ua);
  const inApp=/FBAN|FBAV|FB_IAB|FBIOS|Messenger|Instagram|Line\/|MicroMessenger|TikTok|musical_ly|Bytedance/i.test(ua);
  const and=`<p><b>Android:</b> ${T('instAnd')}</p>`,io=`<p><b>iPhone / iPad:</b> ${T('instIos')}</p>`,pc=`<p><b>${T('instPcL')}:</b> ${T('instPc')}</p>`;
  const body=isInstalled()?`<p>${T('instHave','Awitan')}</p>`:inApp?`<p>${T('instInApp')}</p>`
    :(ios?io+and+pc:mob?and+io+pc:pc+and+io)+`<p class="soft">${T('instAfter','Awitan')}</p><p class="soft">${T('instIosNote')}</p><p class="soft">${T('instNone')}</p>`;
  modal(`<h2>📲 ${T('instT')}</h2>${body}<p><a href="${LANG==='tl'?'/guides/install-apps/':'/guides/en/install-apps/'}" target="_blank" rel="noopener">${T('instHelp')}</a></p><div class="row end"><button class="btn" data-a="ok">${T('done')}</button></div>`);
  $('#dlg [data-a=ok]').onclick=closeModal}
/* The install invite all Dunong apps share (/assets/install-card.js). It waits until Awitan has helped: a team is joined, or a
   lineup was opened. Only on the song and lineup lists, never in the worship view. Messenger and Facebook have their own notice (inAppNote). */
let ICARD=null;
function installCard(){
  if(!window.DunongInstall)return;
  if(!ICARD)ICARD=DunongInstall({box:$('#icard'),app:'Awitan',icon:'/songs/awitan-icon-192.png',key:'awitan',inApp:false,lang:()=>LANG,
    when:()=>['songs','sets','set'].includes((route&&route[0])||'songs')&&!LEAD&&!!(P.sawSet||WSL.some(w=>w.team)),
    why:{tl:'Isang tap na lang ang songs at lineup, kahit walang signal sa church.',en:'Your songs and lineup are one tap away, even with no signal at church.'},
    iosNote:{tl:'Sa iPhone, sumali ulit sa team sa loob ng na-install na app: i-paste ang team link sa tab na Team.',en:'On iPhone, join your team again inside the installed app: paste the team link in the Team tab.'}});
  else ICARD.draw()}
function setLang(l){LANG=l==='tl'?'tl':'en';try{localStorage.setItem('songs-lang',LANG);localStorage.setItem('agapay-lang',LANG);window.AgapayLang&&AgapayLang.show(LANG)}catch(e){}renderHeader();render()}

/* ---------------- start ---------------- */
document.addEventListener('click',e=>{
  const b=e.target.closest('[data-g]');if(!b)return;const g=b.dataset.g;
  if(g==='settings'){closeMenus();settingsDialog()}
  if(g==='install'){closeMenus();installApp()}
  if(g==='mode'){closeMenus();P.mode=simple()?'full':'simple';saveP();TOOLSOPEN=false;renderHeader();render();toast(simple()?T('simple'):T('full2'))}
  if(g==='setup'){closeMenus();setupWizard()}
  if(g==='langt'){closeMenus();setLang(LANG==='tl'?'en':'tl')}if(g==='backup'){closeMenus();backupDialog()}if(g==='sharech'){closeMenus();backupDialog();setTimeout(()=>{const h=$$('#dlg h3').pop();h&&h.scrollIntoView({block:'start'})},50)}
  if(g==='lang')setLang(b.dataset.lang);
  if(g==='welcome'){}
});
document.addEventListener('click',e=>{if(e.target.closest('[data-act=welcome]')){P.welcome=false;saveP();render()}});
let NEWTEAM=false;
$('#ws').onchange=async e=>{await persistNow();
  /* "Add another team…": a separate team (for example for another church), made from this device's own library */
  if(e.target.value==='__new'){NEWTEAM=true;CUR='local';saveWSL();syncState='';await loadWS();renderHeader();go('#/team');render();return}
  CUR=e.target.value;saveWSL();syncState='';await loadWS();renderHeader();go('#/songs');render();sync();checkCurator()};
$('#dlg').addEventListener('click',e=>{if(e.target===$('#dlg'))closeModal()});
setTimeout(()=>loadPacks().catch(()=>{}),4000);
window.addEventListener('online',()=>{if(!SLOW()||now()-(D&&D.synced||0)>SLOWMS)syncNow()});
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible'){if(!SLOW()||now()-(D&&D.synced||0)>SLOWMS)syncNow()}else persistNow()});
/* backup check: every 10 minutes (auto; the waiting check below does the rest) or every 15 minutes (15-minute mode) */
setInterval(()=>{if(document.visibilityState==='visible'&&D&&now()-(D.synced||0)>(SLOW()?SLOWMS:10*60000))syncNow()},60000);
/* someone using the app: after 10 minutes untouched (and not in worship view), Awitan stops waiting for changes and checks every 3 minutes */
let LASTACT=Date.now(),IDLE=false;
['pointerdown','keydown','wheel','touchstart'].forEach(ev=>addEventListener(ev,()=>{LASTACT=Date.now();if(IDLE){IDLE=false;watch()}},{passive:true}));
/* While Awitan is on screen, the team server answers the moment anything in the team changes, and this phone syncs at once
   (other phones used to wait up to a minute). An older team server without /wait: the once-a-minute sync above still runs. */
let watchTok=0,watchOK=true;
async function watch(){const tok=++watchTok;const again=ms=>setTimeout(()=>{if(tok===watchTok)watch()},ms);const w=wsMeta();
  if(!watchOK)return;
  if(!w||!w.team||document.visibilityState!=='visible'||!navigator.onLine||!D||D._ws!==CUR||!D.cursor){again(4000);return}
  if(SLOW())return;
  if(Date.now()-LASTACT>10*60000&&route[0]!=='play'){IDLE=true;if(now()-(D.synced||0)>3*60000)sync();again(3*60000);return}
  const c0=D.cursor,t0=Date.now();
  try{const r=await api('/api/t/'+w.team.id+'/wait?since='+c0);if(tok!==watchTok)return;
    if(r.changed){if(Date.now()-t0<400)await new Promise(r=>setTimeout(r,600));await sync();again(D&&D.cursor===c0?5000:200)}else again(200)}
  catch(e){if(tok!==watchTok)return;if(/HTTP 40[45]|not found/i.test(e.message||''))watchOK=false;else again(8000)}}
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')watch()});
setTimeout(watch,2500);
(async function start(){
  const H0=location.hash;
  applyTheme();
  await loadWS();renderHeader();
  if(!location.hash)history.replaceState(null,'',location.pathname+'#/songs');
  render();sync();checkCurator();
  if(!P.setupDone){if(/join=|add=|report=/.test(H0)){P.setupDone=1;P.welcome=false;saveP()}else setupWizard()}
  if('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register('/songs/sw.js',{scope:'/songs/'}).catch(()=>{});
  inAppNote(H0);
})();
/* Opened inside Messenger, Facebook or another app's browser: it works, but it cannot be installed there,
   and a team joined there is saved only inside that app. Show how to open it in the phone's browser. */
function inAppNote(h0){
  if(!/FBAN|FBAV|FB_IAB|FBIOS|Messenger|Instagram|Line\/|MicroMessenger|TikTok|musical_ly|Bytedance/i.test(navigator.userAgent||''))return;
  try{if(sessionStorage.getItem('songs-iab-x'))return}catch(e){}
  const tl=LANG==='tl',join=/join=/.test(h0||'');
  const txt=join?(tl?'<b>Bumukas ang team link sa loob ng Messenger o Facebook.</b> Dito lang sa loob nila mase-save ang team. Buksan muna ito sa browser: i-tap ang ⋮ o ⋯ at piliin ang <b>Open in browser</b> (Chrome o Safari). O kopyahin ang link at i-paste sa browser.':'<b>This team link opened inside Messenger or Facebook.</b> The team would be saved only inside that app. Open it in your browser first: tap ⋮ or ⋯ and choose <b>Open in browser</b> (Chrome or Safari). Or copy the link and paste it in your browser.')
    :(tl?'<b>Nasa loob ka ng Messenger o Facebook.</b> Gumagana ang Awitan dito, pero para ma-install ito at manatili ang songs at team, buksan ito sa browser: i-tap ang ⋮ o ⋯ at piliin ang <b>Open in browser</b>.':'<b>You are inside Messenger or Facebook.</b> Awitan works here, but to install it and keep your songs and team, open it in your browser: tap ⋮ or ⋯ and choose <b>Open in browser</b>.');
  const d=document.createElement('div');d.className='iabnote';d.setAttribute('role','note');
  d.style.cssText='position:fixed;left:8px;right:8px;bottom:8px;z-index:9999;background:#2b2414;color:#fff8e6;border-radius:14px;padding:12px 14px;font:15px/1.4 Outfit,system-ui,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.35)';
  d.innerHTML='<div>'+txt+'</div><div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:10px;align-items:center"><button type="button" data-k="copy" style="font:inherit;font-weight:700;background:#e3c786;color:#2b2414;border:0;border-radius:999px;padding:7px 14px">'+(tl?'Kopyahin ang link':'Copy link')+'</button><a href="'+(tl?'/guides/install-apps/#messenger':'/guides/en/install-apps/#messenger')+'" style="color:#e3c786;font-weight:700">'+(tl?'Paano? ›':'How? ›')+'</a><button type="button" data-k="x" aria-label="'+(tl?'Isara':'Close')+'" style="margin-left:auto;font:inherit;background:none;border:0;color:#fff8e6;font-size:20px;padding:2px 8px">✕</button></div>';
  d.onclick=async e=>{const k=e.target.dataset&&e.target.dataset.k;if(!k)return;
    if(k==='x'){d.remove();try{sessionStorage.setItem('songs-iab-x','1')}catch(x){}return}
    const u=join?location.origin+location.pathname+'#'+String(h0).replace(/^#/,''):location.href.split('#')[0];
    try{await navigator.clipboard.writeText(u);e.target.textContent=tl?'Nakopya na ✓':'Copied ✓'}catch(x){prompt(tl?'Kopyahin ang link:':'Copy the link:',u)}};
  document.body.appendChild(d);
}

/* "Reload the app": fetch fresh files (for a stuck old version). Songs, lineups and settings stay on the device. */
document.addEventListener('click',e=>{const a=e.target&&e.target.closest&&e.target.closest('[data-ag-reload]');if(!a)return;e.preventDefault();
  (async()=>{try{const rs=await navigator.serviceWorker.getRegistrations();await Promise.all(rs.map(r=>r.unregister()))}catch(_){}
    try{const ks=await caches.keys();await Promise.all(ks.filter(k=>!/bibles|ocr/.test(k)).map(k=>caches.delete(k)))}catch(_){}
    const u=new URL(location.href);u.searchParams.set('fresh',Date.now());location.replace(u.href)})()});
