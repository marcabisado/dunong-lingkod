# Awitan FAQ (Taglish + English). Run: python3 tools/faq_guides.py, then python3 tools/build.py
# Uses page() from team_guides.py (importing it also rebuilds the Awitan Team guides).
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import team_guides as G
page=G.page

def links(EN):
    if EN:
        L=[('/guides/en/worship-service-suite/','Start here: the Worship Service Suite'),('/guides/en/lyrics-and-chords-app/','How to use Awitan'),('/guides/en/awitan-team/','Awitan Team'),('/guides/en/awitan-team-setup/','Start a Team'),
           ('/guides/en/awitan-team-links/','Editor, worship team and small group links'),('/guides/en/awitan-lineup-sync/','Lineups that sync'),('/guides/en/awitan-presenter/','Awitan Presenter'),('/guides/en/awitan-presenter-faq/','Awitan Presenter FAQ'),('/guides/en/pangaral-faq/','Pangaral FAQ'),('/guides/en/whats-new/','What’s new')]
        return '<aside class="series" aria-label="Guides"><b>📚 Step-by-step guides</b><ul>'+''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in L)+'</ul></aside>'
    L=[('/guides/worship-service-suite/','Simulan dito: ang Worship Service Suite'),('/guides/lyrics-and-chords-app/','Paano gamitin ang Awitan'),('/guides/awitan-team/','Awitan Team'),('/guides/awitan-team-setup/','Paano gumawa ng Team'),
       ('/guides/awitan-team-links/','Editor, worship team at small group links'),('/guides/awitan-lineup-sync/','Lineup na kusang nagsi-sync'),('/guides/awitan-presenter/','Awitan Presenter'),('/guides/awitan-presenter-faq/','Awitan Presenter FAQ'),('/guides/pangaral-faq/','Pangaral FAQ'),('/guides/whats-new/','Ano ang bago')]
    return '<aside class="series" aria-label="Mga gabay"><b>📚 Hakbang-hakbang na gabay</b><ul>'+''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in L)+'</ul></aside>'

U=lambda t:f'<span class="ui">{t}</span>'

# ======================= TAGLISH =======================
FIL=[
 ('Worship Service Suite','suite',[
  ('Ano ang Worship Service Suite?','Tatlong libreng app na nagtutulungan para sa worship service: Awitan (lyrics at chords), Awitan Presenter (lyrics sa TV ng church) at Pangaral (sermon verse slides). Gumagana ang bawat isa kahit mag-isa, pero mas malakas kapag magkakasama. Basahin ang <a href="/guides/worship-service-suite/">Simulan dito</a>.'),
  ('Bakit Awitan ang unang dapat buksan?','Dahil sa Awitan ginagawa ang team link. Iyon din ang team na ginagamit ng Awitan Presenter at Pangaral, kaya kapag naka-setup na ang team sa Awitan, madali nang ikabit ang dalawa.'),
  ('Kailangan ko bang gamitin ang Presenter at Pangaral?','Hindi. Buo na ang Awitan kahit mag-isa, lalo na para sa cell group na phones lang ang gamit. Gamitin ang Presenter kapag may TV, at ang Pangaral kapag gusto ninyong nasa lineup din ang sermon slides.'),
  ('Lalabas ba sa phones ang sermon slides mula sa Pangaral?',f'Oo. Nasa lineup ang sermon, sa pagitan ng songs. Sa {U("Simulan ang worship")} at sa lineup link, lumalabas ito bilang madaling basahing text kasama ang verse references, at kasama rin ito sa {U("Kopyahin bilang text para sa Messenger")}.'),
  ('Saan kami magre-report ng problema o magbibigay ng mungkahi?','<a href="https://www.facebook.com/share/193kXb8V5a/" target="_blank" rel="noopener">Mag-message sa amin sa Facebook</a> o mag-email sa <a href="mailto:balitangpanalo@gmail.com?subject=Worship%20Service%20Suite%20feedback">balitangpanalo@gmail.com</a>. Pakisama ang version number, ang app, ang phone o computer mo, at screenshot kung puwede.'),
  ('Anong version ang gamit namin?','Iisang version number ang gamit ng tatlong app. Version 1.1 ang kasalukuyan (December 2026). Tingnan ang <a href="/guides/whats-new/">Ano ang bago</a>. Kusang nag-a-update ang apps: i-reload lang ang page.'),
 ]),
 ('Pagsisimula','simula',[
  ('Libre ba ang Awitan?','Oo. Libre itong gamitin ng kahit anong church o grupo, at walang bayad bawat member. Huwag lang alisin ang “Made by Dunong” at huwag itong ibenta.'),
  ('Kailangan ba ng account o password?','Hindi. Walang sign-up, email o password. Ang team link mismo ang susi para makapasok sa team.'),
  ('Kaya ba itong i-setup ng pastor na hindi techy?',f'Oo. Sa unang bukas, may {U("Setup guide")} na isa-isang nagtatanong ng kailangan. May {U("Simple mode")} din na ang buttons lang na kailangan ng karamihan ang lumalabas. Puwedeng ibalik ang setup guide sa menu (⋯).'),
  ('Gumagana ba kahit walang internet?','Oo. Pagkatapos ng unang bukas, nasa phone na ang songs at lineups. Ang binago habang offline ay magsi-sync pagbalik ng internet. Ang Lead group lang ang laging kailangan ng internet.'),
  ('Saan nakatago ang songs ng church namin?','Sa bawat phone o computer na nagbukas ng team link, at may kopya sa team server para magkapareho ang lahat. Kaya kahit mawala ang isang phone, nasa team pa rin ang songs. Bawat church ay may sariling team at sariling song library.'),
 ]),
 ('Team at team links','team',[
  ('Ano ang kailangan para sumali sa team ng church namin?',f'Ang team link lang. Hingin ito sa worship leader, o kopyahin sa tab na {U("Team")} ng device na kasali na ({U("Copy")}, {U("Share")} o {U("QR code")}). Buksan ang link sa bagong phone o computer, o i-paste ito sa {U("Join a team")}.'),
  ('Binuksan ko ang team link sa Messenger. Bakit wala ang team sa Chrome?','Sa loob lang ng Messenger na-save ang team, dahil may sariling browser ang Messenger. Buksan ulit ang team link sa Chrome o Safari: i-tap ang ⋮ o ⋯ › Open in browser, o kopyahin at i-paste ang link. Nagpapakita ang Awitan ng paalala na may Copy link kapag binuksan ito sa loob ng Messenger o Facebook. Tingnan ang <a href="/guides/install-apps/#messenger">Paano i-install ang apps</a>.'),
  ('Gumagana ba ang parehong team links sa Presenter at Pangaral?','Oo. Iisang team links ang gamit ng tatlong app, at sa Awitan lang ito ginagawa. Tingnan ang <a href="/guides/awitan-team-links/#tatlo">iisang links sa tatlong app</a>.'),
  ('Gumawa ako ng team sa isang computer. Paano ko ito bubuksan sa laptop nang hindi nadodoble?',f'Huwag nang gumawa ng bagong team sa laptop. Kopyahin ang team link mula sa Team tab ng unang computer at buksan ito sa laptop. Lalabas ang pangalan ng team sa itaas, may berdeng tuldok, at darating ang songs.'),
  ('Napindot ko ang “Start our team library” kahit may team na kami. Ano ang gagawin ko?',f'Walang nasira; may bago lang na hiwalay na library. Kung may songs kang naidagdag doon, i-download muna gamit ang {U("Share our songs with another church")} sa menu (⋯). Sa maling team, i-tap ang {U("Remove this team from this device")}, tapos buksan ang team link ng totoong team. Kung may na-download kang file, i-import ito sa {U("From files")}; naka-uncheck na ang songs na nasa team na, kaya walang doble.'),
  ('Puwede bang i-lock ang songs para hindi mabago ng iba?',f'Oo. Gamit ang editor link, pumunta sa Team › {U("Team links")}. Ibigay sa singers at musicians ang <b>worship team link</b>, at sa song leader ng bawat cell group ang <b>small group link</b>. Sa small group link, naka-lock ang songs. Ang team server mismo ang tumatanggi sa changes na hindi pinapayagan, hindi lang ang buttons.'),
  ('Ano ang pagkakaiba ng editor link at worship team link?','Pareho silang puwedeng magdagdag, magbago at magbura ng songs at gumawa ng worship team lineups. Ang editor link lang ang puwedeng magbago ng lineups ng small groups at maglipat ng lineup sa ibang grupo, gumawa o mag-off ng ibang links, magdagdag o magbura ng small groups, magpalit ng team name, at gumawa ng bagong editor link. Sa leaders lang ang editor link; sa singers at musicians ang worship team link.'),
  ('Paano kung ang isang worship team member ay small group leader din?','Buksan lang niya ang dalawang link sa phone niya. Magiging dalawang library ito sa itaas ng app, halimbawa “Born in Zion · Worship team” at “Born in Zion · Cell Tondo”. I-tap ang pangalan sa itaas para lumipat. Iisa pa rin ang songs: ang binago niya sa worship team library ay makikita rin sa small group library pagka-sync. Ang lineups ng grupo niya ay ginagawa at binabago sa small group library.'),
  ('Paano kung nawala ang team link o Team ID?','Hindi sapat ang Team ID; kailangan ang buong team link. Kopyahin ito sa Team tab ng kahit anong device na kasali pa, o hanapin sa group chat kung saan ito ipinadala. Walang account ang Awitan, kaya kapag nawala ang editor link sa lahat ng device at chat, hindi na ito mababawi sa loob ng app. Kaya i-save ang editor link card.'),
  ('Ano ang editor link card?',f'Isang larawan na may pangalan ng team, ang editor link at QR code nito, at paalala kung bakit ito dapat ingatan. I-tap ang {U("Save the editor link (card)")} sa Team tab o sa setup guide, tapos i-print o itago sa files ng church. Kapag kailangang buksan ang team sa bagong device, i-scan lang ang QR code.'),
  ('Puwede bang mag-ayos ng team para sa ibang church ang iisang editor?','Oo. Sa menu ng library sa itaas ng Awitan, piliin ang “＋ Magdagdag ng ibang team…”. I-type ang pangalan ng church at huwag i-check ang “Copy the songs…” para walang laman ang bagong library. Magkakaroon ito ng sariling songs, sariling editor link at sariling links para sa members. Lumipat sa pagitan ng mga team gamit ang parehong menu. I-save din ang editor link card ng bawat team.'),
  ('Puwede bang palitan ang pangalan ng team?',f'Oo, gamit ang editor link. Sa Team tab, i-type ang bagong pangalan sa {U("Team name")}. Kusa itong mase-save at makikita ng lahat pagka-sync. Hindi nagbabago ang team links. I-save ulit ang editor link card kung gusto mong nakasulat doon ang bagong pangalan.'),
  ('Puwede bang burahin ang laman ng buong library?','Oo, gamit ang editor link. Sa Team, i-tap ang “Burahin ang laman ng library”. Ililipat ang lahat ng songs (at kung gusto mo, pati lineups) sa Recently deleted. Mananatili ang team, ang links at ang members. Sa loob ng 30 araw, puwedeng i-tap ang “Ibalik lahat” sa Recently deleted.'),
  ('Puwede bang burahin ang buong team?','Oo, pero editor link lang ang makakagawa nito. Sa Team, i-tap ang “Burahin ang team na ito”. Dalawang beses itong magtatanong, at sa pangalawa ay kailangang i-type ang DELETE. Mabubura sa server ang lahat ng songs, lineups at PDFs, at hihinto ang lahat ng link (editor, worship team at small groups). Hindi na ito maibabalik, kaya mag-backup muna.'),
  ('Paano aalis ang isang member sa team?','Sa Team, i-tap ang “Remove this team from this device”. Puwede ito sa kahit anong link, dahil ang phone o computer lang niya ang apektado: mananatili ang team at songs para sa iba. Gagana pa rin ang link kapag binuksan ulit. Para tuluyang alisin ang access ng isang tao, gumawa ang editor ng bagong link at ipadala sa mga natitira.'),
  ('Paano kung may umalis sa team o kumalat ang link?',f'Sa Team links, i-tap ang {U("New link")} sa link na iyon, o {U("Turn off this link")}. Para sa editor link, i-tap ang {U("Make a new team link")}. Hindi na gagana ang luma, kaya ipadala ang bago sa mga natitirang kasama.'),
 ]),
 ('Lineups, cell groups at Presenter','lineups',[
  ('Sabay-sabay ang ilang cell group namin. Hindi ba maghahalo ang lineups nila?',f'Hindi. Gumawa ng small group para sa bawat cell group sa Team links. May sariling lineups ang bawat grupo, at lineups lang ng sariling grupo ang nakikita sa small group link. Sa tab na {U("Lineups")}, may buttons para sa Lahat, Worship team at bawat small group. May sariling lineup link at sariling Lead group ang bawat lineup, kaya hindi nagkakahalo kahit sabay-sabay.'),
  ('Kailangan bang ipadala ulit ang lineup kapag binago ko?',f'Hindi, basta may team kayo. Kusang nagsi-sync ang lineup sa team, at pareho pa rin ang lineup link na ipinadala mo gamit ang {U("Send to group")}; laging pinakabago ang makikita.'),
  ('Paano sasabay ang phones ng lahat sa kinakanta?',f'Buksan ang lineup, i-tap ang {U("Start worship")} at {U("Lead group")}. Lilipat ang phones ng may lineup link kasabay mo. Sa musicians na nasa team, i-tap ang {U("Follow the leader")}. Puwedeng i-tap ng kahit sino ang {U("Stop following")} para mag-scroll mag-isa.'),
  ('Sino ang “leader” sa Sundan ang leader, at sa aling app?',f'Ang taong nag-tap ng {U("Lead group")} sa Awitan, kadalasan ang song leader, sa sarili niyang phone. Kapag nag-tap ang members ng {U("Sundan ang leader")} sa lineup link, sinusundan nila ang bahaging bukas sa phone niya. Sa Awitan Presenter naman, ang 📱 Phones ang nagpapasunod sa phones sa nasa TV. Isang leader lang bawat lineup.'),
  ('Paano makikita ng musicians ang chords at ibang tools habang nagwo-worship?','Kapag pinindot ang “Start worship”, pipili kung Singers o Musicians. Sa Singers, malaki at simpleng lyrics. Sa Musicians, nandoon ang lahat ng tools: key, capo, 1 4 5, chord diagrams, columns at auto-scroll. Puwedeng lumipat anumang oras gamit ang button sa itaas. Ang key na binago ng musician ay sa phone lang niya.'),
  ('Lalabas ba sa Awitan Presenter ang lineups ng small groups?','Oo, depende sa link. Kapag binuksan ang Presenter gamit ang editor link o worship team link, makikita ang lahat ng lineups: nasa ilalim ng “Worship team” ang lineups ng worship team, at nasa ilalim ng pangalan ng bawat small group ang sa kanila. Kapag kusa itong pumili, ang worship team lineup ngayong araw ang uunahin. Kapag small group link ang ginamit, lineups lang ng grupong iyon ang lalabas.'),
 ]),
 ('Pag-import ng songs','import',[
  ('Nag-upload ako ng PDF na maraming songs. Kailangan ko bang i-cancel isa-isa?',f'Hindi na. Kapag marami ang na-import, may tatlong button sa itaas: {U("Skip this song")}, {U("Save all")} at {U("Cancel all")}.'),
  ('Kaya bang hatiin ng Awitan ang songbook ayon sa song number?',f'Oo. Hinahanap nito ang numbered titles gaya ng “125. Amazing Grace”, kahit dalawa o tatlong song sa isang page, isang song na tumatawid sa dalawang page, o songbook na nakaayos sa dalawang column. Ang song number ay inilalagay sa Tags (halimbawa #125). Kung hindi kusang nahati, lagyan ng check ang {U("One file has many songs")} bago pumili ng file.'),
  ('Puwede bang mag-import mula sa Word o Google Docs?',f'Oo. Pumili ng .docx file sa {U("From files")}, o i-paste ang link ng Google Doc na naka-share bilang “Anyone with the link”. Kung may lyrics-only at may chords na kopya ang file, ang may chords ang gamitin.'),
  ('Paano isinusulat ang chords?','Nasa itaas ng lyrics ang chords, sa sariling linya, gaya ng nakasanayan sa songbook. Hindi kailangang isulat ang chords sa loob ng lyrics. Pareho rin ito sa spreadsheet na nai-download mula sa Awitan.'),
  ('Puwede bang basahin ang screenshot o litrato ng song?','Oo. Pumili ng larawan sa From files o i-paste ang screenshot. Babasahin ang lyrics at chords, pero laging i-check pagkatapos dahil may ilang puwedeng mali ang basa.'),
 ]),
 ('Pag-share at backup','backup',[
  ('Puwede bang i-share ang buong song library namin sa ibang church?',f'Oo. Sa menu (⋯), piliin ang {U("Share our songs with another church")} at ipadala ang file. Sa Awitan nila, pipiliin nila ito sa {U("From files")} at pipili ng songs na idadagdag. Songs lang ang laman ng file: walang lineups at walang team link. May Excel (.xlsx) din kung mas gusto nila ng spreadsheet; pareho itong ini-import sa From files at nagiging hiwalay na kopya sa library nila. Puwede ring ipadala ang song book link mula sa Team.'),
  ('Paano mag-backup, at puwede ba sa Google Sheets?',f'Sa menu (⋯), piliin ang {U("Save a copy (backup)")}. Puwedeng i-download bilang backup file o bilang Excel / Google Sheets (.xlsx) na may tab ng Songs at Lineups. Puwede itong i-restore sa kahit anong device. Itago ito sa Google Drive.'),
  ('Paano kung may nabura nang hindi sinasadya?','Nasa “Recently deleted” sa ibaba ng listahan ng songs ang nabura nang 30 araw. I-tap ang Restore at babalik ito para sa buong team.'),
 ]),
 ('Copyright','copyright',[
  ('Puwede bang ilagay ang copyrighted songs?','Oo, sa sariling library ng church ninyo. Ang church ninyo ang nagpapasya kung anong songs ang idadagdag at ishe-share, at responsable kayo sa paggamit nito. Karaniwang sakop ng church copyright license gaya ng CCLI ang lyrics na ginagamit sa services at small groups; may hiwalay na license para sa livestream. Basahin ang <a href="/songs/terms/">Terms of Use</a>.'),
  ('Bakit walang lyrics ang ilang songs sa “Free songs”?','Public domain hymns, sariling songs ng churches, at songs na ibinahagi nang may pahintulot lang ang may lyrics sa pampublikong Awitan Library. Details lang ang nakalista para sa ibang songs.'),
 ]),
]
EN=[
 ('Worship Service Suite','suite',[
  ('What is the Worship Service Suite?','Three free apps that work together for the worship service: Awitan (lyrics and chords), Awitan Presenter (lyrics on the church TV) and Pangaral (sermon verse slides). Each works on its own, and they are more powerful together. Read <a href="/guides/en/worship-service-suite/">Start here</a>.'),
  ('Why should Awitan be the first app we open?','Because Awitan makes the team link. Awitan Presenter and Pangaral use that same team, so once the team is set up in Awitan, connecting the other two is easy.'),
  ('Do I have to use the Presenter and Pangaral?','No. Awitan is complete on its own, especially for a cell group with only phones. Add the Presenter when you have a TV, and Pangaral when you want the sermon slides in the lineup too.'),
  ('Do sermon slides from Pangaral show on phones?',f'Yes. The sermon sits in the lineup, between the songs. In {U("Start worship")} and in the lineup link, it shows as easy-to-read text with the verse references, and {U("Copy as text for Messenger")} includes it too.'),
  ('Where do we report a problem or share an idea?','<a href="https://www.facebook.com/share/193kXb8V5a/" target="_blank" rel="noopener">Message us on Facebook</a> or email <a href="mailto:balitangpanalo@gmail.com?subject=Worship%20Service%20Suite%20feedback">balitangpanalo@gmail.com</a>. Please include the version number, the app, your phone or computer, and a screenshot if you can.'),
  ('Which version are we using?','The three apps share one version number. The current one is version 1.1 (December 2026). See <a href="/guides/en/whats-new/">What’s new</a>. The apps update by themselves: just reload the page.'),
 ]),
 ('Getting started','start',[
  ('Is Awitan free?','Yes. Any church or group can use it for free, with no per-member fee. Please keep the “Made by Dunong” credit and do not sell it.'),
  ('Do we need an account or password?','No. There is no sign-up, email or password. The team link itself is the key to the team.'),
  ('Can a pastor who isn\'t techy set it up?',f'Yes. The first time Awitan opens, a {U("Setup guide")} asks one thing at a time. {U("Simple mode")} shows only the buttons most people need. You can open the setup guide again from the ⋯ menu.'),
  ('Does it work without internet?','Yes. After the first visit, the songs and lineups are on the phone. Changes made offline sync when the internet comes back. Only Lead group always needs internet.'),
  ('Where are our church\'s songs kept?','On every phone or computer that opened the team link, with a copy on the team server so everyone has the same songs. Even if one phone is lost, the songs are still with the team. Each church has its own team and its own song library.'),
 ]),
 ('Team and team links','team',[
  ('What do we need to join our church\'s team?',f'Just the team link. Ask your worship leader, or copy it from the {U("Team")} tab of a device that\'s already on the team ({U("Copy")}, {U("Share")} or {U("QR code")}). Open it on the new phone or computer, or paste it under {U("Join a team")}.'),
  ('I opened the team link in Messenger. Why is the team not in Chrome?','The team was saved only inside Messenger, because Messenger has its own browser. Open the team link again in Chrome or Safari: tap ⋮ or ⋯ › Open in browser, or copy and paste the link. Awitan shows a reminder with Copy link when it is opened inside Messenger or Facebook. See <a href="/guides/en/install-apps/#messenger">How to install the apps</a>.'),
  ('Do the same team links work in the Presenter and Pangaral?','Yes. The three apps share the same team links, and they are made only in Awitan. See <a href="/guides/en/awitan-team-links/#three">the same links in all three apps</a>.'),
  ('I made a team on one computer. How do I open it on my laptop without making a duplicate?','Don\'t make a new team on the laptop. Copy the team link from the first computer\'s Team tab and open it on the laptop. The team\'s name shows at the top with a green dot, and the songs come in.'),
  ('I tapped “Start our team library” when we already had a team. What now?',f'Nothing is broken; you just made a separate library. If you added songs there, first download them with {U("Share our songs with another church")} in the ⋯ menu. In the wrong team, tap {U("Remove this team from this device")}, then open your real team\'s link. If you saved a file, import it in {U("From files")}; songs the team already has are unticked, so nothing is doubled.'),
  ('Can we lock the songs so others can\'t change them?',f'Yes. With the editor link, go to Team › {U("Team links")}. Give singers and musicians the <b>worship team link</b>, and each cell group\'s song leader a <b>small group link</b>. Songs are locked on a small group link. The team server itself refuses changes that aren\'t allowed, not just the buttons.'),
  ('What is the difference between the editor link and the worship team link?','Both can add, change and delete songs and make worship team lineups. Only the editor link can change small group lineups or move a lineup to another group, make or turn off other links, add or delete small groups, rename the team, and make a new editor link. Keep the editor link with leaders; give singers and musicians the worship team link.'),
  ('What if a worship team member is also a small group leader?','They just open both links on their phone. They become two libraries at the top of the app, for example “Born in Zion · Worship team” and “Born in Zion · Cell Tondo”. Tap the name at the top to switch. The songs are still shared: a change made in the worship team library shows up in the small group library after it syncs. Their group\'s lineups are made and changed in the small group library.'),
  ('What if we lose the team link or Team ID?','The Team ID alone isn\'t enough; you need the whole team link. Copy it from the Team tab of any device still on the team, or find it in the group chat where it was sent. Awitan has no accounts, so if the editor link is lost from every device and chat, it can\'t be recovered in the app. That\'s why you should save the editor link card.'),
  ('What is the editor link card?',f'A picture with the team name, the editor link and its QR code, and a reminder of why to keep it safe. Tap {U("Save the editor link (card)")} in the Team tab or the setup guide, then print it or keep it in the church files. To open the team on a new device, just scan the QR code.'),
  ('Can one editor manage a team for another church too?','Yes. In the library menu at the top of Awitan, choose “＋ Add another team…”. Type the church\'s name and leave “Copy the songs…” unticked for an empty library. It gets its own songs, its own editor link and its own member links. Switch between teams with the same menu. Save each team\'s editor link card too.'),
  ('Can I rename the team?',f'Yes, with the editor link. In the Team tab, type the new name in {U("Team name")}. It saves by itself and everyone sees it after the next sync. Team links don\'t change. Save the editor link card again if you want the new name on it.'),
  ('Can we empty the whole library?','Yes, with the editor link. In Team, tap “Empty the library”. Every song (and, if you choose, every lineup) moves to Recently deleted. The team, its links and its members stay. For 30 days you can tap “Restore all” in Recently deleted.'),
  ('Can we delete the whole team?','Yes, but only with the editor link. In Team, tap “Delete this team”. It asks twice, and the second time you must type DELETE. All songs, lineups and PDFs are deleted from the server, and every link (editor, worship team and small groups) stops working. It cannot be undone, so save a backup first.'),
  ('How does a member leave the team?','In Team, tap “Remove this team from this device”. Any link can do this, because it only affects their own phone or computer: the team and its songs stay for everyone else. The link still works if they open it again. To take away someone\'s access for good, the editor makes a new link and sends it to everyone else.'),
  ('What if someone leaves the team or a link gets out?',f'In Team links, tap {U("New link")} for that link, or {U("Turn off this link")}. For the editor link, tap {U("Make a new team link")}. The old link stops working, so send the new one to everyone still on the team.'),
 ]),
 ('Lineups, cell groups and Presenter','lineups',[
  ('Several of our cell groups meet at the same time. Won\'t their lineups get mixed up?',f'No. Add a small group for each cell group in Team links. Each group has its own lineups, and a small group link only sees its own group\'s lineups. The {U("Lineups")} tab has buttons for All, Worship team and each small group. Every lineup has its own lineup link and its own Lead group, so nothing mixes even when groups meet at once.'),
  ('Do I need to send the lineup again after I change it?',f'No, as long as you have a team. The lineup syncs to the team by itself, and the lineup link you sent with {U("Send to group")} stays the same and always shows the latest.'),
  ('How do everyone\'s phones follow what we\'re singing?',f'Open the lineup and tap {U("Start worship")}, then {U("Lead group")}. Phones with the lineup link move with you. Musicians on the team tap {U("Follow the leader")}. Anyone can tap {U("Stop following")} to scroll on their own.'),
  ('Who is the “leader” in Follow the leader, and in which app?',f'The person who tapped {U("Lead group")} in Awitan, usually the song leader, on their own phone. When members tap {U("Follow the leader")} in the lineup link, they follow the part that is open on that phone. In Awitan Presenter, 📱 Phones makes phones follow what is on the TV instead. There is one leader per lineup.'),
  ('How do musicians get the chords and other tools during worship?','When you tap “Start worship”, choose Singers or Musicians. Singers get big, simple lyrics. Musicians get every tool: key, capo, 1 4 5, chord diagrams, columns and auto-scroll. Switch any time with the button at the top. A key a musician changes stays on their own phone.'),
  ('Will Awitan Presenter show small group lineups?','Yes, depending on the link. Opened with the editor link or the worship team link, the Presenter shows all lineups: worship team lineups under “Worship team”, and each small group\'s under its own name. When it picks on its own, it chooses today\'s worship team lineup first. Opened with a small group link, it shows only that group\'s lineups.'),
 ]),
 ('Importing songs','import',[
  ('I uploaded a PDF with many songs. Do I have to cancel them one by one?',f'Not anymore. When several songs are imported, three buttons appear at the top: {U("Skip this song")}, {U("Save all")} and {U("Cancel all")}.'),
  ('Can Awitan split a songbook by song number?',f'Yes. It looks for numbered titles like “125. Amazing Grace”, even with two or three songs on a page, one song running across two pages, or a songbook printed in two columns. The song number goes into Tags (for example #125). If it doesn\'t split by itself, tick {U("One file has many songs")} before choosing the file.'),
  ('Can we import from Word or Google Docs?',f'Yes. Choose a .docx file in {U("From files")}, or paste the link of a Google Doc shared as “Anyone with the link”. If a file has both a lyrics-only copy and a copy with chords, the one with chords is what to use.'),
  ('How are chords written?','Chords go above the lyrics, on their own line, the way songbooks usually show them. You don\'t have to put chords inside the lyrics. Spreadsheets downloaded from Awitan show them the same way.'),
  ('Can it read a screenshot or photo of a song?','Yes. Choose a picture in From files or paste a screenshot. The lyrics and chords are read for you, but always check afterwards, because a few things can be misread.'),
 ]),
 ('Sharing and backup','backup',[
  ('Can we share our whole song library with another church?',f'Yes. In the ⋯ menu, choose {U("Share our songs with another church")} and send the file. In their Awitan, they choose it in {U("From files")} and pick the songs to add. The file holds only songs: no lineups and no team link. There is also an Excel (.xlsx) version if they prefer a spreadsheet; both import in From files and become a separate copy in their own library. You can also send the song book link from Team.'),
  ('How do we back up, and can it go to Google Sheets?',f'In the ⋯ menu, choose {U("Save a copy (backup)")}. Download a backup file, or an Excel / Google Sheets (.xlsx) file with Songs and Lineups tabs. Either can be restored on any device. Keep it in Google Drive.'),
  ('What if something gets deleted by mistake?','Deleted items stay in “Recently deleted” at the bottom of the song list for 30 days. Tap Restore and it comes back for the whole team.'),
 ]),
 ('Copyright','copyright',[
  ('Can we add copyrighted songs?','Yes, in your church\'s own library. Your church decides which songs to add and share, and is responsible for how it uses them. Lyrics used in services and small groups are usually covered by a church copyright license such as CCLI; livestreaming needs a separate license. Read the <a href="/songs/terms/">Terms of Use</a>.'),
  ('Why do some songs in “Free songs” have no lyrics?','The public Awitan Library only has lyrics for public domain hymns, churches\' own songs and songs shared with the writer\'s permission. Other songs are listed with their details only.'),
 ]),
]
def toc(groups):return [(gid,gh) for gh,gid,_ in groups]

page('awitan-faq',
 'Awitan FAQ: Mga Madalas Itanong Tungkol sa Lyrics at Chords App, Team Links at Lineups · Gabay',
 'Mga sagot sa madalas itanong tungkol sa Awitan: pagsali sa team, editor at worship team links, naka-lock na songs, lineups ng cell groups, Presenter, pag-import ng PDF at Word, backup at copyright.',
 'Awitan: mga madalas itanong',
 'Mabilis na sagot tungkol sa team links, lineups ng cell groups, pag-import ng songs, backup at iba pa.',
 'Gabay · Awitan FAQ',
 toc(FIL),
 '<p>Narito ang mga tanong na madalas itanong ng pastors, worship leaders at musicians tungkol sa Awitan. Para sa hakbang-hakbang na paliwanag, buksan ang mga gabay sa ibaba.</p>'+links(False),
 FIL,lang='fil',ser=lambda s,E:'<div class="cta"><p>Libre, walang sign-up, at gumagana sa phone, tablet at laptop.</p><a class="btn" href="/songs/">Buksan ang Awitan ›</a></div>')

page('awitan-faq',
 'Awitan FAQ: Questions About the Lyrics and Chords App, Team Links and Lineups · Guide',
 'Answers to common questions about Awitan: joining a team, editor and worship team links, locked songs, cell group lineups, Presenter, importing PDF and Word files, backup and copyright.',
 'Awitan: frequently asked questions',
 'Quick answers about team links, cell group lineups, importing songs, backup and more.',
 'Guide · Awitan FAQ',
 toc(EN),
 '<p>Here are the questions pastors, worship leaders and musicians ask most about Awitan. For step-by-step help, open the guides below.</p>'+links(True),
 EN,lang='en',ser=lambda s,E:'<div class="cta"><p>Free, no sign-up, and it works on phones, tablets and laptops.</p><a class="btn" href="/songs/">Open Awitan ›</a></div>')
print('faq ok')
