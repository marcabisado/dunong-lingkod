# How-to guides: one short page per task in Awitan, Awitan Presenter and Pangaral (English and Taglish),
# plus a hub page (/guides/how-to/). Every task was walked in the real apps and the screenshots in
# guides/img/howto/ were taken from those runs (EN screenshots on English pages, TL on Tagalog pages).
# Run: python3 tools/howto_guides.py, then python3 tools/build.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import suite_guides as S   # also rebuilds the suite guides (and, through them, the team guides)
from PIL import Image
page = S.page; cta = S.cta; U = S.U; VERSION = S.VERSION
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = 'https://agapay.dunong.org'
IMG = '/guides/img/howto/'

def fig(name, lang, cap, phone):
    f = f'{name}-{"en" if lang == "en" else "tl"}.webp'
    w, h = Image.open(ROOT + IMG + f).size
    return f'<figure class="shot{" phone" if phone else ""}"><img src="{IMG}{f}" width="{w}" height="{h}" alt="{cap}" decoding="async"><figcaption>{cap}</figcaption></figure>'

ALL = []   # (app, slug, en_h1, tl_h1, en_one_line, tl_one_line)

def guide(app, slug, img, en, tl, img2=None):
    """en/tl: dict(title, desc, h1, lead, cap, steps=[...], after='', faq=[...], rel=[(url,text)], cap2='')"""
    phone = app == 'awitan'
    for lang, d in (('en', en), ('fil', tl)):
        EN = lang == 'en'
        body = fig(img, lang, d['cap'], phone)
        body += f'<h2 id="steps">{"Steps" if EN else "Mga hakbang"}</h2><ol class="steps">' + ''.join(f'<li>{s}</li>' for s in d['steps']) + '</ol>'
        if img2: body += fig(img2, lang, d['cap2'], phone and img2 != 'countdown-timer-church-tv-controls')
        tocs = [('steps', 'Steps' if EN else 'Mga hakbang')]
        if d.get('after'):
            body += f'<h2 id="tips">{"Good to know" if EN else "Dapat malaman"}</h2>' + d['after']; tocs.append(('tips', 'Good to know' if EN else 'Dapat malaman'))
        rel = d.get('rel', [])
        hub = ('/guides/en/how-to/', 'All how-to guides') if EN else ('/guides/how-to/', 'Lahat ng how-to guides')
        body += f'<h2 id="related">{"Related guides" if EN else "Kaugnay na gabay"}</h2><ul>' + ''.join(f'<li><a href="{u}">{t}</a></li>' for u, t in rel + [hub]) + '</ul>'
        if d.get('faq'): tocs.append(('faq', 'Questions' if EN else 'Mga tanong'))
        appname = {'awitan': 'Awitan', 'presenter': 'Awitan Presenter', 'pangaral': 'Pangaral'}[app]
        small = ('How-to · ' if EN else 'Paano · ') + appname + ' · ' + ('Version ' if EN else 'Version ') + VERSION
        page(slug, d['title'], d['desc'], d['h1'], d['lead'], small, tocs, body, d.get('faq', []), lang=lang,
             ser=cta(EN, {'awitan': 'suite', 'presenter': 'presenter', 'pangaral': 'pangaral'}[app]),
             og=B + IMG + f'{img}-{"en" if EN else "tl"}.webp')
    ALL.append((app, slug, en['h1'], tl['h1'], en['desc'], tl['desc']))

# ============================== AWITAN ==============================
guide('awitan', 'add-song-with-chords', 'add-song-with-chords', dict(
 title='How to Add a Song with Chords in Awitan · How-To',
 desc='Type or paste a song with the chords above the words, choose its key and save it. It shows up on every phone of your worship team.',
 h1='How to add a song with chords',
 lead='Write the chords on the line above the words, the way your team already does on paper.',
 cap='A new song in Awitan: the chords sit on the line above the words.',
 steps=[f'Open Awitan, tap {U("Songs")}, then {U("+ New song")}.',
        f'Type the {U("Title")} and the {U("Artist")}, and choose the {U("Key")}.',
        f'In {U("Lyrics and chords")}, write each chord on the line above the words, right over the syllable where it is played. Put part names on their own line: Verse 1, Chorus, Bridge. {U("+ Section")} adds one for you.',
        f'Tap {U("Save")}. The song opens with the chords in color, ready to change key with ♭ and ♯.'],
 after=f'''<ul><li><b>Pasting works too.</b> Copy a song with the chords above the words from a website, Word or Messenger and paste it into {U("Lyrics and chords")} as it is.</li>
<li><b>More details</b> (capo, tempo, tags, song order and CCLI number) are under {U("More details (capo, tempo, tags, song order, CCLI)")}.</li>
<li><b>In a team,</b> the new song appears on every phone and on the church laptop within seconds. No need to send it.</li></ul>''',
 faq=[('Do the chords have to line up exactly?','Put each chord over the syllable where it is played. The editor uses letters of equal width, so what lines up there lines up in the song. If a few slip, open the song, tap Edit and move them with spaces.'),
      ('Can I add a song that is copyrighted?','Your church decides what to add, and is responsible for having the right to use it (for example a CCLI license). See the <a href="/songs/terms/">Terms of Use</a>.')],
 rel=[('/guides/en/import-songs-pdf-word/','How to import songs from PDF, Word or Google Docs'),('/guides/en/how-to-transpose-chords/','How to transpose chords')]),
dict(
 title='Paano Magdagdag ng Song na May Chords sa Awitan · How-To',
 desc='I-type o i-paste ang song na nasa itaas ng lyrics ang chords, piliin ang key at i-save. Lalabas ito sa bawat phone ng worship team.',
 h1='Paano magdagdag ng song na may chords',
 lead='Isulat ang chords sa linya sa itaas ng lyrics, gaya ng nakasanayan ng team sa papel.',
 cap='Bagong song sa Awitan: nasa linya sa itaas ng lyrics ang chords.',
 steps=[f'Buksan ang Awitan, i-tap ang {U("Songs")}, tapos {U("+ Bagong song")}.',
        f'I-type ang {U("Title")} at ang {U("Artist")}, at piliin ang {U("Key")}.',
        f'Sa {U("Lyrics at chords")}, isulat ang bawat chord sa linya sa itaas ng lyrics, sa tapat mismo ng pantig kung saan ito tinutugtog. Ilagay sa sariling linya ang pangalan ng bahagi: Verse 1, Chorus, Bridge. Si {U("+ Section")} ang maglalagay nito para sa iyo.',
        f'I-tap ang {U("I-save")}. Bubukas ang song na may kulay ang chords, handa nang palitan ang key gamit ang ♭ at ♯.'],
 after=f'''<ul><li><b>Puwede ring mag-paste.</b> Kopyahin ang song na nasa itaas ng lyrics ang chords mula sa website, Word o Messenger at i-paste ito sa {U("Lyrics at chords")} nang ganoon lang.</li>
<li><b>Iba pang detalye</b> (capo, tempo, tags, ayos ng song at CCLI number) ay nasa {U("Iba pang detalye (capo, tempo, tags, ayos ng song, CCLI)")}.</li>
<li><b>Kapag may team,</b> lalabas ang bagong song sa bawat phone at sa laptop ng church sa loob ng ilang segundo. Hindi na kailangang ipadala.</li></ul>''',
 faq=[('Kailangan bang eksaktong nakahanay ang chords?','Ilagay ang bawat chord sa tapat ng pantig kung saan ito tinutugtog. Pantay ang lapad ng letters sa editor, kaya kung ano ang nakahanay doon, nakahanay rin sa song. Kung may lumihis, buksan ang song, i-tap ang I-edit at iusog ito gamit ang spaces.'),
      ('Puwede bang magdagdag ng song na may copyright?','Ang church ninyo ang nagpapasya kung ano ang idadagdag, at responsable kayo na may karapatan kayong gamitin ito (halimbawa, CCLI license). Tingnan ang <a href="/songs/terms/">Terms of Use</a>.')],
 rel=[('/guides/import-songs-pdf-word/','Paano mag-import ng songs mula sa PDF, Word o Google Docs'),('/guides/how-to-transpose-chords/','Paano mag-transpose ng chords')]))

guide('awitan', 'import-songs-pdf-word', 'import-songs-pdf-word', dict(
 title='How to Import Songs from PDF, Word, Excel or Google Docs · Awitan',
 desc='Bring your church’s existing song files into Awitan: PDF chord charts, Word, Excel, ChordPro, text files and Google Docs. Many songs at once.',
 h1='How to import songs from PDF, Word or Google Docs',
 lead='Bring the song files your church already has into Awitan, many songs at once.',
 cap='From files: choose the files, or drop them on the box.',
 steps=[f'Open Awitan and tap {U("From files")}.',
        f'If one file holds many songs, tick {U("One file has many songs (split by page, heading, or song number like “125. Title”)")}.',
        f'Tap {U("Choose files")} and pick the files: PDF, Word (.docx), Excel or Google Sheets (.xlsx, .csv), OpenDocument (.odt), ChordPro or text.',
        f'Each song opens in the editor so you can check it. Tap {U("Save and next")}, {U("Skip this song")}, or {U("Save all")} when they all look right.'],
 after=f'''<ul><li><b>Google Docs or Google Sheets:</b> open {U("More ways to add songs (Google Docs, Google Sheets, backup)")}, share the file as “Anyone with the link”, paste the link and tap {U("Import")}. Or download it as Word or Excel and import that file.</li>
<li><b>A scanned PDF</b> (a picture of a page, with no text in it) is kept as a PDF-only song you can still open and show. To get its words, use <a href="/guides/en/screenshot-to-lyrics-chords/">a screenshot or photo</a> instead.</li>
<li>Songs from SongBook Pro, OnSong and other apps come in as ChordPro files (.cho, .chopro, .pro).</li></ul>''',
 faq=[('Will the chords stay above the right words?','Awitan reads the lines as they are in the file. Chords typed above the words in a fixed-width font (like Courier New) come in lined up. Check each song in the editor before saving.'),
      ('Can I import our whole songbook at once?','Yes. Choose all the files together, or one big file with “One file has many songs” ticked. Then use Save all.')],
 rel=[('/guides/en/add-song-with-chords/','How to add a song with chords'),('/guides/en/screenshot-to-lyrics-chords/','How to turn a screenshot into lyrics and chords'),('/guides/en/attach-pdf-chord-chart/','How to attach a PDF chord chart')]),
dict(
 title='Paano Mag-import ng Songs mula sa PDF, Word, Excel o Google Docs · Awitan',
 desc='Ilipat sa Awitan ang song files ng church: PDF chord charts, Word, Excel, ChordPro, text files at Google Docs. Maraming song nang sabay-sabay.',
 h1='Paano mag-import ng songs mula sa PDF, Word o Google Docs',
 lead='Ilipat sa Awitan ang song files na mayroon na ang church ninyo, maraming song nang sabay-sabay.',
 cap='Mula sa file: piliin ang files, o i-drop sa kahon.',
 steps=[f'Buksan ang Awitan at i-tap ang {U("Mula sa file")}.',
        f'Kung maraming song sa iisang file, i-tsek ang {U("Maraming song sa isang file (hatiin bawat page, heading, o song number gaya ng “125. Title”)")}.',
        f'I-tap ang {U("Pumili ng files")} at piliin ang files: PDF, Word (.docx), Excel o Google Sheets (.xlsx, .csv), OpenDocument (.odt), ChordPro o text.',
        f'Bubukas sa editor ang bawat song para masuri mo. I-tap ang {U("I-save at susunod")}, {U("Laktawan ang song na ito")}, o {U("I-save lahat")} kapag maayos na ang lahat.'],
 after=f'''<ul><li><b>Google Docs o Google Sheets:</b> buksan ang {U("Iba pang paraan (Google Docs, Google Sheets, backup)")}, i-share ang file bilang “Anyone with the link”, i-paste ang link at i-tap ang {U("I-import")}. O i-download ito bilang Word o Excel at i-import ang file na iyon.</li>
<li><b>Ang na-scan na PDF</b> (picture ng page, walang text sa loob) ay nase-save bilang PDF-only song na mabubuksan at maipapakita pa rin. Para makuha ang lyrics nito, gumamit na lang ng <a href="/guides/screenshot-to-lyrics-chords/">screenshot o litrato</a>.</li>
<li>Ang songs mula sa SongBook Pro, OnSong at ibang app ay pumapasok bilang ChordPro files (.cho, .chopro, .pro).</li></ul>''',
 faq=[('Mananatili bang nasa tamang salita ang chords?','Binabasa ng Awitan ang linya kung paano ito nasa file. Ang chords na tinype sa itaas ng lyrics gamit ang font na pantay ang lapad (gaya ng Courier New) ay papasok nang nakahanay. Suriin ang bawat song sa editor bago i-save.'),
      ('Puwede bang i-import ang buong songbook nang sabay?','Oo. Piliin nang sabay ang lahat ng files, o isang malaking file na naka-tsek ang “Maraming song sa isang file”. Tapos gamitin ang I-save lahat.')],
 rel=[('/guides/add-song-with-chords/','Paano magdagdag ng song na may chords'),('/guides/screenshot-to-lyrics-chords/','Paano gawing lyrics at chords ang screenshot'),('/guides/attach-pdf-chord-chart/','Paano mag-attach ng PDF chord chart')]))

guide('awitan', 'screenshot-to-lyrics-chords', 'screenshot-to-lyrics-chords', dict(
 title='How to Turn a Screenshot or Photo of a Song into Lyrics and Chords · Awitan',
 desc='Awitan reads the words and chords from a screenshot or a clear photo of a songbook page, so you don’t have to type the song.',
 h1='How to turn a screenshot into lyrics and chords',
 lead='Got a song as a picture in the group chat, or a page in an old songbook? Awitan reads the words and chords for you.',
 cap='The words and chords read from a screenshot, ready to check and save.',
 steps=[f'Open Awitan and tap {U("From files")}.',
        f'Tap {U("Choose files")} and pick the screenshot or photo (PNG or JPG). You can also paste a screenshot into the {U("Paste a song")} box.',
        'Wait a few seconds while Awitan reads it. The first time, it gets its text reader ready (about 4.5 MB, once).',
        f'Check the chords and words in the editor, since some may be read wrong, then tap {U("Save")}.'],
 after='''<ul><li><b>For the best reading:</b> crop the picture to the song, keep the page straight, and use good light with no shadows.</li>
<li>Do the first one on Wi-Fi, because the text reader downloads that first time. After that it works without internet.</li>
<li>The picture is read on your phone or computer. It is not sent anywhere.</li></ul>''',
 faq=[('Does it read handwritten songs?','It is made for printed or typed text. Neat handwriting may partly work, but expect to fix more by hand.'),
      ('Does it work for Tagalog songs?','Yes. It reads the letters, whatever the language. Check words with accents or unusual spellings.')],
 rel=[('/guides/en/import-songs-pdf-word/','How to import songs from PDF, Word or Google Docs'),('/guides/en/mobile-data/','How much mobile data the apps use')]),
dict(
 title='Paano Gawing Lyrics at Chords ang Screenshot o Litrato ng Song · Awitan',
 desc='Binabasa ng Awitan ang lyrics at chords mula sa screenshot o malinaw na litrato ng songbook, kaya hindi na kailangang i-type ang song.',
 h1='Paano gawing lyrics at chords ang screenshot',
 lead='May song na picture lang sa group chat, o page sa lumang songbook? Babasahin ng Awitan ang lyrics at chords para sa iyo.',
 cap='Ang lyrics at chords na nabasa mula sa screenshot, handang suriin at i-save.',
 steps=[f'Buksan ang Awitan at i-tap ang {U("Mula sa file")}.',
        f'I-tap ang {U("Pumili ng files")} at piliin ang screenshot o litrato (PNG o JPG). Puwede ring i-paste ang screenshot sa kahon ng {U("Mag-paste ng song")}.',
        'Maghintay ng ilang segundo habang binabasa ito ng Awitan. Sa unang beses, inihahanda nito ang pambasa ng text (mga 4.5 MB, isang beses lang).',
        f'Suriin ang chords at lyrics sa editor, dahil may ilang puwedeng mabasa nang mali, tapos i-tap ang {U("I-save")}.'],
 after='''<ul><li><b>Para mabasa nang maayos:</b> i-crop ang picture sa song lang, panatilihing tuwid ang page, at gumamit ng maliwanag na ilaw na walang anino.</li>
<li>Gawin sa Wi-Fi ang una, dahil sa unang beses nagda-download ang pambasa ng text. Pagkatapos noon, gumagana na ito kahit walang internet.</li>
<li>Sa phone o computer mo mismo binabasa ang picture. Hindi ito ipinapadala kahit saan.</li></ul>''',
 faq=[('Nababasa ba nito ang sulat-kamay?','Para ito sa printed o tinype na text. Puwedeng bahagyang gumana ang malinis na sulat-kamay, pero asahang mas marami ang aayusin.'),
      ('Gumagana ba ito sa Tagalog songs?','Oo. Letters ang binabasa nito, anuman ang wika. Suriin ang mga salitang may accent o kakaibang baybay.')],
 rel=[('/guides/import-songs-pdf-word/','Paano mag-import ng songs mula sa PDF, Word o Google Docs'),('/guides/mobile-data/','Gaano kalaking data ang nagagamit ng apps')]))

guide('awitan', 'make-worship-lineup', 'make-worship-lineup', dict(
 title='How to Make a Worship Lineup for Sunday in Awitan · How-To',
 desc='Make the song lineup for Sunday or your cell group: choose the songs, set each key and the order. It saves by itself and reaches the whole team.',
 h1='How to make a worship lineup',
 lead='Choose the songs for Sunday or your cell group, set the keys and the order. It saves by itself.',
 cap='A new lineup with three songs, each with its own key.',
 steps=[f'Open Awitan and tap {U("Lineups")}, then {U("+ New lineup")}.',
        f'Type the {U("Lineup name")} (for example, Sunday Worship) and pick the {U("Date")}.',
        f'Tap {U("+ Add songs")}, tick the songs, then tap {U("Done")}.',
        'Set the key of each song with its key menu. Use ↑ and ↓ to change the order, and ✕ to take a song out.'],
 after=f'''<ul><li><b>There is no Save button:</b> the lineup saves by itself as you change it.</li>
<li><b>From a song:</b> open the song, tap ⋯ beside Edit, then {U("Add to lineup")}.</li>
<li><b>In a team,</b> the lineup shows on every phone of the team and in Awitan Presenter on the church laptop within seconds. There is nothing to send.</li>
<li>The key you set in the lineup is for that lineup only. The song keeps its own key everywhere else.</li></ul>''',
 faq=[('How do I show the lineup to the whole church?',f'Open the lineup and tap {U("🔗 Send to group")}. See <a href="/guides/en/send-lineup-to-group-chat/">How to send the lineup to your group chat</a>.'),
      ('Can a small group make its own lineups?','Yes. Give the small group leader the small group link from the Team tab. Their lineups stay separate from the worship team’s. See <a href="/guides/en/awitan-team-links/">Team links</a>.')],
 rel=[('/guides/en/send-lineup-to-group-chat/','How to send the lineup to your group chat'),('/guides/en/awitan-lineup-sync/','Build a lineup that syncs to the whole worship team')]),
dict(
 title='Paano Gumawa ng Worship Lineup para sa Linggo sa Awitan · How-To',
 desc='Gawin ang lineup ng songs para sa Linggo o cell group: piliin ang songs, ang key at ayos ng bawat isa. Kusa itong nase-save at nakakarating sa buong team.',
 h1='Paano gumawa ng worship lineup',
 lead='Piliin ang songs para sa Linggo o cell group, ang key at ang ayos. Kusa itong nase-save.',
 cap='Bagong lineup na may tatlong song, may sariling key ang bawat isa.',
 steps=[f'Buksan ang Awitan at i-tap ang {U("Lineups")}, tapos {U("+ Bagong lineup")}.',
        f'I-type ang {U("Pangalan ng lineup")} (halimbawa, Sunday Worship) at piliin ang {U("Petsa")}.',
        f'I-tap ang {U("+ Magdagdag ng songs")}, i-tsek ang songs, tapos i-tap ang {U("Tapos na")}.',
        'Itakda ang key ng bawat song gamit ang key menu nito. Gamitin ang ↑ at ↓ para baguhin ang ayos, at ✕ para alisin ang song.'],
 after=f'''<ul><li><b>Walang Save button:</b> kusang nase-save ang lineup habang binabago mo ito.</li>
<li><b>Mula sa song:</b> buksan ang song, i-tap ang ⋯ sa tabi ng I-edit, tapos {U("Idagdag sa lineup")}.</li>
<li><b>Kapag may team,</b> lalabas ang lineup sa bawat phone ng team at sa Awitan Presenter sa laptop ng church sa loob ng ilang segundo. Walang kailangang ipadala.</li>
<li>Para sa lineup na iyon lang ang key na itinakda mo rito. Hindi nagbabago ang sariling key ng song sa ibang lugar.</li></ul>''',
 faq=[('Paano ipapakita ang lineup sa buong church?',f'Buksan ang lineup at i-tap ang {U("🔗 Ipadala sa grupo")}. Tingnan ang <a href="/guides/send-lineup-to-group-chat/">Paano ipadala ang lineup sa group chat</a>.'),
      ('Puwede bang gumawa ng sariling lineups ang small group?','Oo. Ibigay sa small group leader ang small group link mula sa Team tab. Hiwalay ang lineups nila sa lineups ng worship team. Tingnan ang <a href="/guides/awitan-team-links/">Team links</a>.')],
 rel=[('/guides/send-lineup-to-group-chat/','Paano ipadala ang lineup sa group chat'),('/guides/awitan-lineup-sync/','Gumawa ng lineup na nagsi-sync sa buong worship team')]))

guide('awitan', 'send-lineup-to-group-chat', 'send-lineup-to-group-chat', dict(
 title='How to Send the Song Lineup to Your Group Chat (Messenger) · Awitan',
 desc='Send one link in Messenger and members open the lyrics of the whole lineup on their phones. No app and no sign-up. The link updates when the lineup changes.',
 h1='How to send the lineup to your group chat',
 lead='One link in Messenger, and every member has the lyrics on their phone. No app, no sign-up.',
 cap='Send to group: copy the link and paste it in your group chat.',
 steps=[f'Open Awitan, tap {U("Lineups")} and open the lineup.',
        f'Tap {U("🔗 Send to group")}.',
        f'Tap {U("Copy")} (or {U("Share")}) and paste the link in your group chat. For people in the room, tap {U("QR code")} for them to scan.',
        'Members tap the link. The lyrics of the whole lineup open on their phone in big letters, with a Chords button for musicians.'],
 after=f'''<ul><li><b>The link stays the same.</b> When you change the lineup or fix a song, everyone sees the change. No need to send a new link.</li>
<li><b>Following the TV:</b> when Awitan Presenter shows the lineup, members’ phones jump to the part on the TV.</li>
<li><b>Just the words:</b> {U("Copy as text for Messenger")} copies the lyrics themselves, to paste in the chat for members with very little data.</li>
<li>Without a team library, Awitan makes a one-time link that holds the songs as they are now. If you change the lineup, send a new link.</li></ul>''',
 faq=[('Do members need to install anything?','No. The link opens in the phone’s browser, also inside Messenger. It works on Android and iPhone.'),
      ('How much data does it use?','About 0.8 MB the first time a phone opens the link, then about 2 KB for each slide change while following the TV. See <a href="/guides/en/mobile-data/">How much mobile data the apps use</a>.')],
 rel=[('/guides/en/make-worship-lineup/','How to make a worship lineup'),('/guides/en/worship-without-tv/','Cell group worship with no TV, only phones')]),
dict(
 title='Paano Ipadala ang Lineup ng Songs sa Group Chat (Messenger) · Awitan',
 desc='Isang link lang sa Messenger at mabubuksan ng members sa phone ang lyrics ng buong lineup. Walang app at walang sign-up. Kusang nag-a-update ang link.',
 h1='Paano ipadala ang lineup sa group chat',
 lead='Isang link sa Messenger, at nasa phone na ng bawat member ang lyrics. Walang app, walang sign-up.',
 cap='Ipadala sa grupo: kopyahin ang link at i-paste sa group chat.',
 steps=[f'Buksan ang Awitan, i-tap ang {U("Lineups")} at buksan ang lineup.',
        f'I-tap ang {U("🔗 Ipadala sa grupo")}.',
        f'I-tap ang {U("Kopyahin")} (o {U("I-share")}) at i-paste ang link sa group chat. Para sa mga nasa loob ng kuwarto, i-tap ang {U("QR code")} para i-scan nila.',
        'I-tap ng members ang link. Bubukas sa phone nila ang lyrics ng buong lineup sa malalaking letters, may Chords button para sa musicians.'],
 after=f'''<ul><li><b>Hindi nagbabago ang link.</b> Kapag binago mo ang lineup o inayos ang song, makikita ito ng lahat. Hindi na kailangang magpadala ng bagong link.</li>
<li><b>Pagsunod sa TV:</b> kapag ipinapakita ng Awitan Presenter ang lineup, lilipat ang phones ng members sa bahaging nasa TV.</li>
<li><b>Lyrics lang:</b> kinokopya ng {U("Kopyahin bilang text para sa Messenger")} ang lyrics mismo, para i-paste sa chat para sa members na kaunti lang ang data.</li>
<li>Kapag walang team library, gagawa ang Awitan ng one-time link na hawak ang songs kung ano ito ngayon. Kapag binago mo ang lineup, magpadala ng bagong link.</li></ul>''',
 faq=[('Kailangan bang mag-install ng members?','Hindi. Bumubukas ang link sa browser ng phone, pati sa loob ng Messenger. Gumagana ito sa Android at iPhone.'),
      ('Gaano kalaking data ang nagagamit?','Mga 0.8 MB sa unang bukas ng link sa phone, tapos mga 2 KB sa bawat palit ng slide habang sumusunod sa TV. Tingnan ang <a href="/guides/mobile-data/">Gaano kalaking data ang nagagamit ng apps</a>.')],
 rel=[('/guides/make-worship-lineup/','Paano gumawa ng worship lineup'),('/guides/worship-without-tv/','Worship sa cell group kahit walang TV, phones lang')]))

guide('awitan', 'attach-pdf-chord-chart', 'attach-pdf-chord-chart', dict(
 title='How to Attach a PDF Chord Chart or Sheet Music to a Song · Awitan',
 desc='Keep the PDF chord chart or sheet music with the song in Awitan. Musicians switch between the chart and the PDF, and the whole team gets it.',
 h1='How to attach a PDF chord chart to a song',
 lead='Keep the PDF chord chart or sheet music with the song, for musicians who read from it.',
 cap='Attach a PDF in the song editor. Here it has been added and can be replaced or removed.',
 steps=[f'Open the song in Awitan and tap {U("Edit")}.',
        f'Scroll down and tap {U("Attach a PDF")}, then choose the PDF file.',
        f'Tap {U("Save")}.',
        f'The song now has a {U("Chart")} and {U("PDF")} switch at the top. Tap {U("PDF")} to see the file.'],
 after=f'''<ul><li>To change the file, tap {U("Replace PDF")}. To take it off, tap {U("Remove PDF")}. The song’s words and chords stay.</li>
<li><b>In a team,</b> the PDF goes to every device of the team. A PDF bigger than 6 MB stays only on the device where it was added.</li>
<li><b>A PDF as a new song:</b> {U("From files")} makes a song from a PDF and reads its words. A scanned PDF becomes a PDF-only song.</li></ul>''',
 faq=[('Can I attach a PowerPoint or Word file?','Only PDF. Save the file as a PDF with your own app first, then attach it.'),
      ('Does the PDF use mobile data?','Once per device, at the size of the file. After that it opens from the saved copy, even without internet.')],
 rel=[('/guides/en/import-songs-pdf-word/','How to import songs from PDF, Word or Google Docs'),('/guides/en/print-song-sheet-pdf/','How to print a song sheet or save it as PDF')]),
dict(
 title='Paano Mag-attach ng PDF Chord Chart o Sheet Music sa Song · Awitan',
 desc='Itabi kasama ng song sa Awitan ang PDF chord chart o sheet music. Nakakapagpalit ang musicians sa chart at PDF, at makukuha ito ng buong team.',
 h1='Paano mag-attach ng PDF chord chart sa song',
 lead='Itabi kasama ng song ang PDF chord chart o sheet music, para sa musicians na doon nagbabasa.',
 cap='Mag-attach ng PDF sa song editor. Dito, naidagdag na ito at puwedeng palitan o alisin.',
 steps=[f'Buksan ang song sa Awitan at i-tap ang {U("I-edit")}.',
        f'Mag-scroll pababa at i-tap ang {U("Mag-attach ng PDF")}, tapos piliin ang PDF file.',
        f'I-tap ang {U("I-save")}.',
        f'May {U("Chart")} at {U("PDF")} na pagpipilian na sa itaas ng song. I-tap ang {U("PDF")} para makita ang file.'],
 after=f'''<ul><li>Para palitan ang file, i-tap ang {U("Palitan ang PDF")}. Para alisin, i-tap ang {U("Alisin ang PDF")}. Naiiwan ang lyrics at chords ng song.</li>
<li><b>Kapag may team,</b> mapupunta ang PDF sa bawat device ng team. Ang PDF na lampas 6 MB ay sa device lang kung saan ito idinagdag.</li>
<li><b>PDF bilang bagong song:</b> gumagawa ng song mula sa PDF ang {U("Mula sa file")} at binabasa ang lyrics nito. Nagiging PDF-only song ang na-scan na PDF.</li></ul>''',
 faq=[('Puwede bang mag-attach ng PowerPoint o Word file?','PDF lang. I-save muna ang file bilang PDF gamit ang sarili mong app, tapos i-attach ito.'),
      ('Gumagamit ba ng mobile data ang PDF?','Isang beses bawat device, kasinlaki ng file. Pagkatapos noon, bumubukas ito mula sa naka-save na kopya, kahit walang internet.')],
 rel=[('/guides/import-songs-pdf-word/','Paano mag-import ng songs mula sa PDF, Word o Google Docs'),('/guides/print-song-sheet-pdf/','Paano mag-print ng song sheet o i-save bilang PDF')]))

guide('awitan', 'free-hymns-with-chords', 'free-hymns-with-chords', dict(
 title='Free Hymns with Chords: Add Them to Your Church Songbook · Awitan',
 desc='Awitan’s Free songs library has classic public domain hymns with lyrics and chords. Add one, or all of them, to your church’s songbook with a tap.',
 h1='How to add free hymns with chords',
 lead='Classic public domain hymns with lyrics and chords, ready to add to your church’s songbook.',
 cap='Free songs: add one hymn, or all the songs with lyrics at once.',
 steps=[f'Open Awitan and tap {U("Free songs")}.',
        'Search by title, artist or a line of the lyrics, or filter by key and language.',
        f'Tap {U("Add to my songs")} on a song, or {U("+ Add all songs with lyrics")} to add them all.',
        'The songs are now in your Songs, ready for lineups. In a team, every device gets them.'],
 after='''<ul><li>The library has public domain hymns, and songs shared with the writer’s permission.</li>
<li>Copyrighted songs are listed with their details only (title, artist, key). Add their lyrics in your own library, covered by your church’s license.</li>
<li>Want the library in a spreadsheet? Use <b>Download as spreadsheet</b>, or get your own copy of the Awitan Song Sheet in Google Sheets.</li></ul>''',
 faq=[('Are these hymns really free to use?','The hymns marked Public domain are out of copyright, so any church can sing, print and show them. Songs marked Shared with permission are shared by their writers for churches to use.'),
      ('Can our church add our own songs to the library?','Songs written by your church can be shared with the library. Message us on the <a href="'+S.FB+'" target="_blank" rel="noopener">Dunong Facebook page</a> or email '+S.MA+'.')],
 rel=[('/guides/en/make-worship-lineup/','How to make a worship lineup'),('/guides/en/add-song-with-chords/','How to add a song with chords')]),
dict(
 title='Libreng Hymns na May Chords: Idagdag sa Songbook ng Church · Awitan',
 desc='May classic public domain hymns na may lyrics at chords ang Libreng songs ng Awitan. Idagdag ang isa, o lahat, sa songbook ng church sa isang tap.',
 h1='Paano magdagdag ng libreng hymns na may chords',
 lead='Classic public domain hymns na may lyrics at chords, handang idagdag sa songbook ng church ninyo.',
 cap='Libreng songs: idagdag ang isang hymn, o lahat ng songs na may lyrics nang sabay.',
 steps=[f'Buksan ang Awitan at i-tap ang {U("Libreng songs")}.',
        'Maghanap ayon sa title, artist o isang linya ng lyrics, o salain ayon sa key at wika.',
        f'I-tap ang {U("Idagdag sa songs ko")} sa isang song, o {U("+ Idagdag lahat ng songs na may lyrics")} para idagdag lahat.',
        'Nasa Songs mo na ang mga ito, handa para sa lineups. Kapag may team, makukuha ito ng bawat device.'],
 after='''<ul><li>May public domain hymns ang library, at songs na ibinahagi nang may pahintulot ng sumulat.</li>
<li>Ang songs na may copyright ay nakalista na detalye lang (title, artist, key). Idagdag ang lyrics nito sa sarili ninyong library, sakop ng license ng church ninyo.</li>
<li>Gusto ang library sa spreadsheet? Gamitin ang <b>I-download bilang spreadsheet</b>, o kumuha ng sariling kopya ng Awitan Song Sheet sa Google Sheets.</li></ul>''',
 faq=[('Talaga bang libreng gamitin ang hymns na ito?','Wala nang copyright ang hymns na may markang Public domain, kaya puwede itong awitin, i-print at ipakita ng kahit anong church. Ang songs na may markang Shared with permission ay ibinahagi ng sumulat para gamitin ng churches.'),
      ('Puwede bang idagdag ng church namin ang sarili naming songs sa library?','Puwedeng i-share sa library ang songs na isinulat ng church ninyo. Mag-message sa <a href="'+S.FB+'" target="_blank" rel="noopener">Dunong Facebook page</a> o mag-email sa '+S.MA+'.')],
 rel=[('/guides/make-worship-lineup/','Paano gumawa ng worship lineup'),('/guides/add-song-with-chords/','Paano magdagdag ng song na may chords')]))

guide('awitan', 'backup-restore-songs', 'backup-restore-songs-menu', dict(
 title='How to Back Up and Restore Your Church Songs · Awitan',
 desc='Save a copy of all your songs and lineups in one file, keep it in Google Drive, and restore it on any phone or computer.',
 h1='How to back up and restore your songs',
 lead='Save all your songs and lineups in one file, and bring them back on any device.',
 cap='The ⋯ menu at the top: Save a copy (backup).',
 cap2='The backup window: download a copy, or restore from a backup file.',
 steps=[f'In Awitan, tap ⋯ at the top right, then {U("Save a copy (backup)")}.',
        f'Tap {U("Download backup")}. Tick {U("Include PDFs (bigger file)")} if your songs have PDFs.',
        'Keep the file in Google Drive, or send it to yourself in Messenger.',
        f'To restore, open the same window on any device, tap {U("Restore from a backup file")} and choose the file (.json, .xlsx or .csv).'],
 after='''<ul><li><b>For a spreadsheet,</b> the same window downloads all songs and lineups as Excel or Google Sheets (.xlsx).</li>
<li><b>A team library is already online,</b> so losing a phone does not lose the songs. A backup file is an extra copy you keep yourself.</li>
<li>Awitan reminds you to save a copy when a month has passed since the last one.</li></ul>''',
 faq=[('Does restoring delete the songs I have now?','No. Restoring adds the songs and lineups that are missing, brings back deleted ones, and keeps your newer edits: a song is replaced only when the copy in the file is newer.'),
      ('Can I move our songs to a new phone with a backup?','Yes. But in a team, it is easier to open the team link on the new phone: all the songs come in by themselves.')],
 rel=[('/guides/en/restore-deleted-song/','How to restore a deleted song'),('/guides/en/awitan-team-setup/','How to start a team in Awitan')]),
dict(
 title='Paano Mag-backup at Mag-restore ng Songs ng Church · Awitan',
 desc='Mag-save ng kopya ng lahat ng songs at lineups sa iisang file, itago sa Google Drive, at i-restore sa kahit anong phone o computer.',
 h1='Paano mag-backup at mag-restore ng songs',
 lead='I-save ang lahat ng songs at lineups sa iisang file, at ibalik ito sa kahit anong device.',
 cap='Ang ⋯ menu sa itaas: Mag-save ng kopya (backup).',
 cap2='Ang backup window: mag-download ng kopya, o mag-restore mula sa backup file.',
 steps=[f'Sa Awitan, i-tap ang ⋯ sa kanang itaas, tapos {U("Mag-save ng kopya (backup)")}.',
        f'I-tap ang {U("I-download ang backup")}. I-tsek ang {U("Isama ang PDFs (mas malaking file)")} kung may PDFs ang songs ninyo.',
        'Itago ang file sa Google Drive, o ipadala sa sarili sa Messenger.',
        f'Para mag-restore, buksan ang parehong window sa kahit anong device, i-tap ang {U("Mag-restore mula sa backup file")} at piliin ang file (.json, .xlsx o .csv).'],
 after='''<ul><li><b>Para sa spreadsheet,</b> nagda-download din ang parehong window ng lahat ng songs at lineups bilang Excel o Google Sheets (.xlsx).</li>
<li><b>Online na ang team library,</b> kaya hindi nawawala ang songs kapag nawala ang phone. Dagdag na kopya na ikaw mismo ang may hawak ang backup file.</li>
<li>Pinapaalalahanan ka ng Awitan na mag-save ng kopya kapag isang buwan na mula sa huli.</li></ul>''',
 faq=[('Mabubura ba ng pag-restore ang songs na mayroon ako ngayon?','Hindi. Idinadagdag ng pag-restore ang songs at lineups na wala pa, ibinabalik ang mga nabura, at hindi ginagalaw ang mas bagong edits mo: papalitan lang ang song kapag mas bago ang kopya sa file.'),
      ('Puwede bang ilipat ang songs namin sa bagong phone gamit ang backup?','Oo. Pero kapag may team, mas madaling buksan ang team link sa bagong phone: kusang papasok ang lahat ng songs.')],
 rel=[('/guides/restore-deleted-song/','Paano i-restore ang binurang song'),('/guides/awitan-team-setup/','Paano gumawa ng team sa Awitan')]),
 img2='backup-restore-songs')

guide('awitan', 'restore-deleted-song', 'restore-deleted-song', dict(
 title='How to Restore a Deleted Song or Lineup · Awitan',
 desc='Deleted a song or lineup by mistake? Awitan keeps it in Recently deleted for 30 days. Restore it with one tap, for the whole team.',
 h1='How to restore a deleted song',
 lead='Deleted a song or lineup by mistake? It waits in Recently deleted for 30 days.',
 cap='Recently deleted: tap Restore beside the song.',
 steps=[f'Open Awitan and tap {U("Songs")}.',
        f'Scroll to the bottom of the list and tap {U("🗑 Recently deleted")}. (For a lineup, the link is at the top of {U("Lineups")}.)',
        f'Tap {U("Restore")} beside the song or lineup.',
        'It is back in your Songs or Lineups. In a team, it comes back for everyone.'],
 after=f'''<ul><li>Songs and lineups stay in Recently deleted for 30 days, then they are removed for good.</li>
<li>{U("🗑 Empty Recently deleted")} removes everything there for good, right away. Use it only when you are sure.</li>
<li>The Recently deleted link shows only when something was deleted.</li></ul>''',
 faq=[('Someone in our team deleted a song. Can I bring it back?','Yes. In a team, Recently deleted holds what anyone deleted, and restoring brings it back on every device.'),
      ('It has been more than 30 days. Is it gone?','From Awitan, yes. If you saved a backup file before it was deleted, restore the song from that file.')],
 rel=[('/guides/en/backup-restore-songs/','How to back up and restore your songs'),('/guides/en/awitan-faq/','Awitan FAQ')]),
dict(
 title='Paano I-restore ang Binurang Song o Lineup · Awitan',
 desc='Nabura ang song o lineup nang hindi sinasadya? Itinatabi ito ng Awitan sa Kamakailang binura nang 30 araw. I-restore ito sa isang tap, para sa buong team.',
 h1='Paano i-restore ang binurang song',
 lead='Nabura ang song o lineup nang hindi sinasadya? Naghihintay ito sa Kamakailang binura nang 30 araw.',
 cap='Kamakailang binura: i-tap ang I-restore sa tabi ng song.',
 steps=[f'Buksan ang Awitan at i-tap ang {U("Songs")}.',
        f'Mag-scroll sa ibaba ng listahan at i-tap ang {U("🗑 Kamakailang binura")}. (Para sa lineup, nasa itaas ng {U("Lineups")} ang link.)',
        f'I-tap ang {U("I-restore")} sa tabi ng song o lineup.',
        'Bumalik na ito sa Songs o Lineups mo. Kapag may team, babalik ito para sa lahat.'],
 after=f'''<ul><li>Nananatili ang songs at lineups sa Kamakailang binura nang 30 araw, pagkatapos ay tuluyan nang buburahin.</li>
<li>Tuluyang binubura agad ng {U("🗑 Burahin lahat nang tuluyan")} ang lahat ng naroon. Gamitin lang ito kapag sigurado ka na.</li>
<li>Lumalabas lang ang link ng Kamakailang binura kapag may nabura.</li></ul>''',
 faq=[('May binurang song ang kasama namin sa team. Maibabalik ko ba?','Oo. Kapag may team, nasa Kamakailang binura ang binura ng kahit sino, at ibinabalik ito ng pag-restore sa bawat device.'),
      ('Lampas na sa 30 araw. Wala na ba ito?','Sa Awitan, wala na. Kung nakapag-save ka ng backup file bago ito nabura, i-restore ang song mula sa file na iyon.')],
 rel=[('/guides/backup-restore-songs/','Paano mag-backup at mag-restore ng songs'),('/guides/awitan-faq/','Awitan FAQ')]))

guide('awitan', 'print-song-sheet-pdf', 'print-song-sheet-pdf', dict(
 title='How to Print a Song Sheet with Chords or Save It as PDF · Awitan',
 desc='Print a song with its chords in the key you need, or save it as a PDF to send. Lyrics only for the congregation, chords for the band.',
 h1='How to print a song sheet or save it as PDF',
 lead='Print the song in the key you need, with or without chords, or save it as a PDF to send.',
 cap='The song menu (⋯ beside Edit): Print or save as PDF.',
 steps=['Open the song in Awitan.',
        f'Set it up the way you want it on paper: the key with ♭ and ♯, and {U("Chords")} on or off for a lyrics-only sheet.',
        f'Tap ⋯ beside {U("Edit")}, then {U("Print or save as PDF")}.',
        'Choose your printer, or choose “Save as PDF” to keep a file you can send.'],
 after='''<ul><li>The sheet prints the song as it shows on the screen, so a transposed song prints in the new key.</li>
<li>On Android, the print window may say “Save as PDF” in the printer list. On iPhone, pinch out on the preview, then share it to save as a PDF.</li></ul>''',
 faq=[('Can I print the whole lineup at once?','Not yet as one sheet. Print each song, or use Copy as text for Messenger in the lineup to get all the words in one place.'),
      ('Can I print a lyrics-only sheet for the congregation?','Yes. Turn off Chords on the song before you print. Only the words go on the paper.')],
 rel=[('/guides/en/how-to-transpose-chords/','How to transpose chords'),('/guides/en/attach-pdf-chord-chart/','How to attach a PDF chord chart')]),
dict(
 title='Paano Mag-print ng Song Sheet na May Chords o I-save Bilang PDF · Awitan',
 desc='I-print ang song na may chords sa key na kailangan, o i-save bilang PDF para ipadala. Lyrics lang para sa congregation, may chords para sa banda.',
 h1='Paano mag-print ng song sheet o i-save bilang PDF',
 lead='I-print ang song sa key na kailangan, may chords man o wala, o i-save bilang PDF para ipadala.',
 cap='Ang menu ng song (⋯ sa tabi ng I-edit): I-print o i-save bilang PDF.',
 steps=['Buksan ang song sa Awitan.',
        f'Ayusin ito gaya ng gusto mo sa papel: ang key gamit ang ♭ at ♯, at naka-on o naka-off ang {U("Chords")} para sa lyrics lang.',
        f'I-tap ang ⋯ sa tabi ng {U("I-edit")}, tapos {U("I-print o i-save bilang PDF")}.',
        'Piliin ang printer, o piliin ang “Save as PDF” para magkaroon ng file na maipapadala.'],
 after='''<ul><li>Ipi-print ng sheet ang song kung paano ito nasa screen, kaya ang na-transpose na song ay mapi-print sa bagong key.</li>
<li>Sa Android, puwedeng nasa listahan ng printer ang “Save as PDF”. Sa iPhone, i-pinch out ang preview, tapos i-share para i-save bilang PDF.</li></ul>''',
 faq=[('Puwede bang i-print ang buong lineup nang sabay?','Hindi pa bilang iisang sheet. I-print ang bawat song, o gamitin ang Kopyahin bilang text para sa Messenger sa lineup para makuha ang lahat ng lyrics sa iisang lugar.'),
      ('Puwede bang mag-print ng lyrics lang para sa congregation?','Oo. I-off ang Chords sa song bago mag-print. Lyrics lang ang lalabas sa papel.')],
 rel=[('/guides/how-to-transpose-chords/','Paano mag-transpose ng chords'),('/guides/attach-pdf-chord-chart/','Paano mag-attach ng PDF chord chart')]))

# ============================== AWITAN PRESENTER ==============================
guide('presenter', 'add-announcements-church-tv', 'add-announcements-church-tv', dict(
 title='How to Show Church Announcements on the TV · Awitan Presenter',
 desc='Type the announcements once, put them in the Sunday lineup, and show them on the church TV between songs. Every Presenter laptop of the team has them.',
 h1='How to show announcements on the church TV',
 lead='Type the announcements once and put them in the lineup, so they show on the TV right where they belong.',
 cap='The More tab: a saved announcement, with ＋ to put it in the lineup.',
 steps=[f'In Awitan Presenter, open the {U("More")} tab.',
        f'Under {U("📢 Announcement")}, type the {U("Title")} and the text. An empty line starts a new slide.',
        f'Click {U("Save announcement")}.',
        f'Click {U("＋")} beside it and choose the lineup. It appears in the lineup with 📢; drag it to its place.',
        f'During the service, click it in the lineup and click {U("▶ Show on TV")}. {U("Next ▶")} goes through its slides.'],
 after='''<ul><li><b>In a team,</b> the announcements are saved in the team library: every Presenter laptop of the team has them.</li>
<li>To run the announcements by themselves before the service, see <a href="/guides/en/loop-announcements-before-service/">How to loop announcements</a>.</li>
<li>Announcements show on the TV only. Members’ phones follow the songs and sermon slides.</li></ul>''',
 faq=[('Can I change the look of the announcement slides?','Yes. Click 🎨 Look at the top: background, letters and size apply to announcements and Bible verses.'),
      ('Can I use a poster instead of text?','Yes. Add the picture in the Media tab and click ＋ beside it to put it in the lineup. See <a href="/guides/en/show-videos-pdf-on-church-tv/">How to show videos, PDF slides and pictures</a>.')],
 rel=[('/guides/en/loop-announcements-before-service/','How to loop announcements before the service'),('/guides/en/countdown-timer-church-tv/','How to show a countdown timer')]),
dict(
 title='Paano Ipakita ang Announcements ng Church sa TV · Awitan Presenter',
 desc='I-type nang minsan ang announcements, ilagay sa lineup ng Linggo, at ipakita sa TV ng church sa pagitan ng songs. Nasa bawat Presenter laptop ng team.',
 h1='Paano ipakita ang announcements sa TV ng church',
 lead='I-type nang minsan ang announcements at ilagay sa lineup, para lumabas sa TV sa mismong puwesto nito.',
 cap='Ang Iba pa tab: naka-save na announcement, may ＋ para ilagay sa lineup.',
 steps=[f'Sa Awitan Presenter, buksan ang {U("Iba pa")} tab.',
        f'Sa {U("📢 Announcement")}, i-type ang {U("Title")} at ang text. Ang bakanteng line ay bagong slide.',
        f'I-click ang {U("I-save ang announcement")}.',
        f'I-click ang {U("＋")} sa tabi nito at piliin ang lineup. Lalabas ito sa lineup na may 📢; i-drag sa tamang puwesto.',
        f'Habang service, i-click ito sa lineup at i-click ang {U("▶ Ilabas sa TV")}. Dinadaanan ng {U("Susunod ▶")} ang slides nito.'],
 after='''<ul><li><b>Kapag may team,</b> naka-save ang announcements sa team library: nasa bawat Presenter laptop ng team.</li>
<li>Para kusang umikot ang announcements bago ang service, tingnan ang <a href="/guides/loop-announcements-before-service/">Paano i-loop ang announcements</a>.</li>
<li>Sa TV lang lumalabas ang announcements. Ang songs at sermon slides ang sinusundan ng phones ng members.</li></ul>''',
 faq=[('Puwede bang baguhin ang itsura ng announcement slides?','Oo. I-click ang 🎨 Itsura sa itaas: ang background, letters at laki ay para rin sa announcements at Bible verses.'),
      ('Puwede bang poster ang gamitin sa halip na text?','Oo. Idagdag ang picture sa Media tab at i-click ang ＋ sa tabi nito para ilagay sa lineup. Tingnan ang <a href="/guides/show-videos-pdf-on-church-tv/">Paano ipakita ang videos, PDF slides at pictures</a>.')],
 rel=[('/guides/loop-announcements-before-service/','Paano i-loop ang announcements bago ang service'),('/guides/countdown-timer-church-tv/','Paano magpakita ng countdown timer')]))

guide('presenter', 'countdown-timer-church-tv', 'countdown-timer-church-tv', dict(
 title='How to Show a Countdown Timer Before the Service on the Church TV',
 desc='Show “The service starts in 5:00” on the church TV, counting down by minutes or to a set time. Free in Awitan Presenter, and it can go in the lineup.',
 h1='How to show a countdown timer on the church TV',
 lead='Show the minutes left before the service starts, big enough to read from the back.',
 cap='The countdown on the church TV.',
 cap2='The countdown settings in the More tab.',
 steps=[f'In Awitan Presenter, click {U("📺 Open TV screen")} and put the window on the TV.',
        f'Open the {U("More")} tab and find {U("⏱ Countdown")}.',
        f'Type the {U("Minutes")}, or set {U("Or until (time)")} to count down to a clock time like 9:00 AM.',
        f'Change {U("Words above it")} if you like (it starts as “The service starts in”).',
        f'Click {U("▶ Show countdown")}. To have it ready in the lineup instead, click {U("＋ Put in the lineup")}.'],
 after=f'''<ul><li>To take it off the TV, click {U("⏹ Stop")} or show the first song.</li>
<li>A countdown in the lineup shows as ⏱ and starts when you show it.</li>
<li>The countdown shows on the TV only, not on members’ phones.</li></ul>''',
 faq=[('Does the countdown need internet?','No. It runs on the church laptop.'),
      ('Can I show announcements with the countdown?','Put the announcements in the lineup and loop them, then show the countdown when it is almost time. See <a href="/guides/en/loop-announcements-before-service/">How to loop announcements</a>.')],
 rel=[('/guides/en/add-announcements-church-tv/','How to show announcements on the church TV'),('/guides/en/church-tv-lyrics/','How to put lyrics on the church TV')]),
dict(
 title='Paano Magpakita ng Countdown Timer Bago ang Service sa TV ng Church',
 desc='Ipakita ang “Magsisimula ang service sa 5:00” sa TV ng church, nagbibilang pababa ayon sa minutes o hanggang sa oras. Libre sa Awitan Presenter.',
 h1='Paano magpakita ng countdown timer sa TV ng church',
 lead='Ipakita ang natitirang minutes bago magsimula ang service, malaki para mabasa mula sa likod.',
 cap='Ang countdown sa TV ng church.',
 cap2='Ang settings ng countdown sa Iba pa tab.',
 steps=[f'Sa Awitan Presenter, i-click ang {U("📺 Buksan ang TV screen")} at ilagay ang window sa TV.',
        f'Buksan ang {U("Iba pa")} tab at hanapin ang {U("⏱ Countdown")}.',
        f'I-type ang {U("Minutes")}, o itakda ang {U("O hanggang (oras)")} para magbilang pababa hanggang sa oras gaya ng 9:00 AM.',
        f'Palitan ang {U("Salita sa itaas")} kung gusto mo (“Magsisimula ang service sa” ang simula nito).',
        f'I-click ang {U("▶ Ipakita ang countdown")}. Para nakahanda ito sa lineup, i-click ang {U("＋ Ilagay sa lineup")}.'],
 after=f'''<ul><li>Para alisin sa TV, i-click ang {U("⏹ Stop")} o ilabas ang unang song.</li>
<li>Ang countdown sa lineup ay may ⏱ at nagsisimula kapag inilabas mo.</li>
<li>Sa TV lang lumalabas ang countdown, hindi sa phones ng members.</li></ul>''',
 faq=[('Kailangan ba ng internet ang countdown?','Hindi. Sa laptop ng church ito tumatakbo.'),
      ('Puwede bang ipakita ang announcements kasama ng countdown?','Ilagay ang announcements sa lineup at i-loop, tapos ilabas ang countdown kapag malapit na ang oras. Tingnan ang <a href="/guides/loop-announcements-before-service/">Paano i-loop ang announcements</a>.')],
 rel=[('/guides/add-announcements-church-tv/','Paano ipakita ang announcements sa TV ng church'),('/guides/church-tv-lyrics/','Paano maglagay ng lyrics sa TV ng church')]),
 img2='countdown-timer-church-tv-controls')

guide('presenter', 'show-videos-pdf-on-church-tv', 'show-videos-pdf-on-church-tv', dict(
 title='How to Show Videos, PDF Slides and Pictures on the Church TV · Awitan Presenter',
 desc='Show PowerPoint slides (saved as PDF), videos and posters on the church TV from the same app as the lyrics. They stay on the laptop and work offline.',
 h1='How to show videos, PDF slides and pictures on the church TV',
 lead='Show PowerPoint slides, videos and posters from the same window as the lyrics.',
 cap='The Media tab: a poster and a 3-page PDF added. Every page becomes a slide.',
 steps=[f'In Awitan Presenter, open the {U("Media")} tab.',
        f'Click {U("＋ Add PDF, photos or videos")} and choose the files, or drop them on the window.',
        'For PowerPoint, Google Slides or Canva, save the slides as a PDF first with your own app. Every page becomes a slide.',
        f'Click a file to see it in the preview, then click {U("▶ Show on TV")}. {U("Next ▶")} goes through the pages.'],
 after=f'''<ul><li><b>Videos:</b> use MP4 (H.264). If the TV plays a video with no sound, click the TV window once.</li>
<li><b>Pictures in the lineup:</b> click {U("＋")} beside a picture to put it in a lineup. It is made small so the team’s other Presenter laptops get it too.</li>
<li>PDF slides and videos stay on this laptop and work without internet.</li></ul>''',
 faq=[('Can I open a PowerPoint file directly?','No. Save it as a PDF first (in PowerPoint: File › Save As › PDF). Every slide becomes a page, and every page becomes a slide on the TV. Animations and embedded videos don’t carry over, so add videos separately as MP4.'),
      ('My iPhone video won’t play. What do I do?','On the iPhone, go to Settings › Camera › Formats and choose Most Compatible, or share the video as MP4. Then add it again.')],
 rel=[('/guides/en/add-announcements-church-tv/','How to show announcements on the church TV'),('/guides/en/awitan-presenter/','Awitan Presenter: lyrics on the church TV')]),
dict(
 title='Paano Ipakita ang Videos, PDF Slides at Pictures sa TV ng Church · Awitan Presenter',
 desc='Ipakita sa TV ng church ang PowerPoint slides (naka-save bilang PDF), videos at posters mula sa iisang app ng lyrics. Nasa laptop lang at gumagana offline.',
 h1='Paano ipakita ang videos, PDF slides at pictures sa TV ng church',
 lead='Ipakita ang PowerPoint slides, videos at posters mula sa parehong window ng lyrics.',
 cap='Ang Media tab: may poster at PDF na may 3 pages. Nagiging slide ang bawat page.',
 steps=[f'Sa Awitan Presenter, buksan ang {U("Media")} tab.',
        f'I-click ang {U("＋ Magdagdag ng PDF, photos o videos")} at piliin ang files, o i-drop sa window.',
        'Para sa PowerPoint, Google Slides o Canva, i-save muna bilang PDF ang slides gamit ang sarili mong app. Nagiging slide ang bawat page.',
        f'I-click ang file para makita sa preview, tapos i-click ang {U("▶ Ilabas sa TV")}. Dinadaanan ng {U("Susunod ▶")} ang pages.'],
 after=f'''<ul><li><b>Videos:</b> gumamit ng MP4 (H.264). Kung walang tunog ang video sa TV, i-click nang isang beses ang TV window.</li>
<li><b>Pictures sa lineup:</b> i-click ang {U("＋")} sa tabi ng picture para ilagay sa lineup. Pinaliliit ito para makuha rin ng ibang Presenter laptops ng team.</li>
<li>Nasa laptop na ito lang ang PDF slides at videos at gumagana kahit walang internet.</li></ul>''',
 faq=[('Puwede bang buksan nang direkta ang PowerPoint file?','Hindi. I-save muna bilang PDF (sa PowerPoint: File › Save As › PDF). Nagiging page ang bawat slide, at nagiging slide sa TV ang bawat page. Hindi kasama ang animations at videos na nasa loob ng PowerPoint, kaya idagdag nang hiwalay ang videos bilang MP4.'),
      ('Ayaw mag-play ng video mula sa iPhone. Ano ang gagawin?','Sa iPhone, pumunta sa Settings › Camera › Formats at piliin ang Most Compatible, o i-share ang video bilang MP4. Tapos idagdag ulit.')],
 rel=[('/guides/add-announcements-church-tv/','Paano ipakita ang announcements sa TV ng church'),('/guides/awitan-presenter/','Awitan Presenter: lyrics sa TV ng church')]))

guide('presenter', 'show-bible-verse-on-tv', 'show-bible-verse-on-tv', dict(
 title='How to Show a Bible Verse on the Church TV (English or Tagalog) · Awitan Presenter',
 desc='Type a reference like John 3:16 or Juan 3:16 and show the verses on the church TV in KJV, the Berean Standard Bible or Ang Biblia 1905.',
 h1='How to show a Bible verse on the church TV',
 lead='Type the reference in English or Tagalog, and the verses are ready for the TV.',
 cap='The Bible tab: “Juan 3:16-17” found and shown on the TV.',
 steps=[f'In Awitan Presenter, open the {U("Bible")} tab.',
        f'Type the reference in {U("Bible verses")}, in English or Tagalog: John 3:16-17, Juan 3:16, Awit 23.',
        f'Choose the {U("Version")} (KJV, Berean Standard Bible or Ang Biblia 1905) and {U("Verses per slide")}.',
        f'Click {U("Show verses")}, click the first slide, then {U("▶ Show on TV")}. {U("Next ▶")} goes to the next verses.'],
 after='''<ul><li>The first time a version is used, it downloads once (about 1.2 MB). After that it works without internet.</li>
<li>The verses you showed are kept under Recent, so you can show them again with one click.</li>
<li>For the verses of the sermon, use <a href="/guides/en/sermon-verse-slides/">Pangaral</a>: it finds every verse in the sermon and sends the slides to the lineup.</li></ul>''',
 faq=[('Can I show NKJV or NIV?','These versions are copyrighted and not built in. In Pangaral you can put them on slides by typing the verse in italics in your sermon. See <a href="/guides/en/nkjv-verse-slides/">How to make NKJV verse slides</a>.'),
      ('Which Tagalog Bible is it?','Ang Biblia (1905), which is in the public domain.')],
 rel=[('/guides/en/sermon-verse-slides/','How to make Bible verse slides for the Sunday service'),('/guides/en/church-tv-lyrics/','How to put lyrics on the church TV')]),
dict(
 title='Paano Ipakita ang Bible Verse sa TV ng Church (English o Tagalog) · Awitan Presenter',
 desc='I-type ang reference gaya ng John 3:16 o Juan 3:16 at ipakita sa TV ng church ang verses sa KJV, Berean Standard Bible o Ang Biblia 1905.',
 h1='Paano ipakita ang Bible verse sa TV ng church',
 lead='I-type ang reference sa English o Tagalog, at handa na ang verses para sa TV.',
 cap='Ang Bible tab: nahanap at ipinakita sa TV ang “Juan 3:16-17”.',
 steps=[f'Sa Awitan Presenter, buksan ang {U("Bible")} tab.',
        f'I-type ang reference sa {U("Bible verses")}, sa English o Tagalog: John 3:16-17, Juan 3:16, Awit 23.',
        f'Piliin ang {U("Version")} (KJV, Berean Standard Bible o Ang Biblia 1905) at ang {U("Verses bawat slide")}.',
        f'I-click ang {U("Ipakita ang verses")}, i-click ang unang slide, tapos {U("▶ Ilabas sa TV")}. Pupunta ang {U("Susunod ▶")} sa susunod na verses.'],
 after='''<ul><li>Sa unang gamit ng isang version, isang beses itong nagda-download (mga 1.2 MB). Pagkatapos noon, gumagana na ito kahit walang internet.</li>
<li>Nakatabi sa Recent ang verses na ipinakita mo, para maipakita ulit sa isang click.</li>
<li>Para sa verses ng sermon, gamitin ang <a href="/guides/sermon-verse-slides/">Pangaral</a>: hinahanap nito ang bawat verse sa sermon at ipinapadala ang slides sa lineup.</li></ul>''',
 faq=[('Puwede bang ipakita ang NKJV o NIV?','May copyright ang versions na ito at hindi built-in. Sa Pangaral, mailalagay mo ito sa slides sa pag-type ng verse nang naka-italic sa sermon mo. Tingnan ang <a href="/guides/nkjv-verse-slides/">Paano gumawa ng NKJV verse slides</a>.'),
      ('Aling Tagalog Bible ito?','Ang Biblia (1905), na nasa public domain.')],
 rel=[('/guides/sermon-verse-slides/','Paano gumawa ng Bible verse slides para sa Sunday service'),('/guides/church-tv-lyrics/','Paano maglagay ng lyrics sa TV ng church')]))

guide('presenter', 'stage-screen-for-musicians', 'stage-screen-for-musicians', dict(
 title='How to Set Up a Stage Screen (Confidence Monitor) for Singers and Musicians',
 desc='Give the worship team their own screen with the chords in the lineup’s key, the next part and a clock, and send them messages like “Repeat the chorus”.',
 h1='How to set up a stage screen for singers and musicians',
 lead='The worship team gets its own screen: chords in the lineup’s key, the next part, a clock, and your messages.',
 cap='The stage screen, with the message “Repeat the chorus” on top.',
 cap2='The 🎤 Stage screen button at the top of Awitan Presenter.',
 steps=['Connect a second monitor or TV facing the stage to the church laptop, as an extra screen (Windows: Win + P › Extend).',
        f'In Awitan Presenter, click {U("🎤")} (Stage screen) at the top.',
        'Drag the new window to the stage monitor and click it once to fill the screen.',
        f'To talk to the team during worship, type in {U("Message to singers (stage screen)")} at the bottom and click {U("Send")}. {U("Clear")} takes it off.'],
 after='''<ul><li>The stage screen shows the song title, the key, which slide of how many, the clock, the part on the TV with its chords, and the next part.</li>
<li>It follows the TV by itself as you go through the slides.</li>
<li>The laptop needs a free video output for the extra screen, besides the one going to the church TV.</li></ul>''',
 faq=[('Can the musicians use their phones instead?','Yes. In Awitan, they open the lineup and tap Start worship › Follow the leader: their chord charts follow the TV in their own key and capo.'),
      ('Does the stage screen need internet?','No. It runs from the same laptop as the TV.')],
 rel=[('/guides/en/awitan-presenter/','Awitan Presenter: lyrics on the church TV'),('/guides/en/how-to-transpose-chords/','How to transpose chords and use a capo')]),
dict(
 title='Paano Mag-set Up ng Stage Screen (Confidence Monitor) para sa Singers at Musicians',
 desc='Bigyan ang worship team ng sariling screen na may chords sa key ng lineup, susunod na bahagi at orasan, at padalhan sila ng message gaya ng “Ulitin ang chorus”.',
 h1='Paano mag-set up ng stage screen para sa singers at musicians',
 lead='May sariling screen ang worship team: chords sa key ng lineup, susunod na bahagi, orasan, at ang messages mo.',
 cap='Ang stage screen, may message na “Ulitin ang chorus” sa itaas.',
 cap2='Ang 🎤 Stage screen button sa itaas ng Awitan Presenter.',
 steps=['Ikabit sa laptop ng church ang pangalawang monitor o TV na nakaharap sa stage, bilang dagdag na screen (Windows: Win + P › Extend).',
        f'Sa Awitan Presenter, i-click ang {U("🎤")} (Stage screen) sa itaas.',
        'I-drag ang bagong window sa stage monitor at i-click ito nang isang beses para mapuno ang screen.',
        f'Para kausapin ang team habang worship, mag-type sa {U("Message sa singers (stage screen)")} sa ibaba at i-click ang {U("Send")}. Inaalis ito ng {U("Alisin")}.'],
 after='''<ul><li>Ipinapakita ng stage screen ang title ng song, ang key, kung pang-ilang slide na, ang orasan, ang bahaging nasa TV kasama ang chords, at ang susunod na bahagi.</li>
<li>Kusa itong sumusunod sa TV habang dinadaanan mo ang slides.</li>
<li>Kailangan ng laptop ng bakanteng video output para sa dagdag na screen, bukod sa papunta sa TV ng church.</li></ul>''',
 faq=[('Puwede bang phones na lang ng musicians ang gamitin?','Oo. Sa Awitan, buksan nila ang lineup at i-tap ang Simulan ang worship › Follow the leader: susunod sa TV ang chord charts nila, sa sarili nilang key at capo.'),
      ('Kailangan ba ng internet ang stage screen?','Hindi. Sa parehong laptop ng TV ito tumatakbo.')],
 rel=[('/guides/awitan-presenter/','Awitan Presenter: lyrics sa TV ng church'),('/guides/how-to-transpose-chords/','Paano mag-transpose ng chords at gumamit ng capo')]),
 img2='stage-screen-for-musicians-button')

guide('presenter', 'loop-announcements-before-service', 'loop-announcements-before-service', dict(
 title='How to Loop Announcements and Slides Before the Service · Awitan Presenter',
 desc='Let the announcements, posters or slides change by themselves on the church TV and start over, until the service begins. Set the seconds and a stop time.',
 h1='How to loop announcements before the service',
 lead='Let the announcements and posters change by themselves on the TV and start over, until the service begins.',
 cap='The Loop settings: seconds per slide, an optional stop time, and what happens when it stops.',
 steps=[f'Put the announcements or pictures in the lineup (see <a href="/guides/en/add-announcements-church-tv/">announcements</a>).',
        'To loop several items together, click ⟳ on each of their rows in the lineup.',
        'Show the first one on the TV.',
        f'Click ▾ beside ⟳ (under LIVE) to set the {U("Seconds per slide")}, an optional {U("Stop at")} time, and {U("When it stops")}: stay on the last slide, or show the next lineup item.',
        f'Click {U("⟳ Start")}. The slides change by themselves and start over.'],
 after='''<ul><li>The loop stops when you press Next or Back, click a slide, or put something else on the TV.</li>
<li>With a stop time and “Show the next lineup item”, the TV moves on to the next item in the lineup at that time, for example the countdown or the first song.</li></ul>''',
 faq=[('Can I loop a PDF or sermon slides?','Yes. Any item with slides can loop: announcements, pictures, PDF slides and sermon slides.'),
      ('Can the loop run while I prepare the songs?','Yes. Click songs in the lineup to see them in the preview; only Show on TV changes what is on the TV.')],
 rel=[('/guides/en/add-announcements-church-tv/','How to show announcements on the church TV'),('/guides/en/countdown-timer-church-tv/','How to show a countdown timer')]),
dict(
 title='Paano I-loop ang Announcements at Slides Bago ang Service · Awitan Presenter',
 desc='Hayaang kusang magpalit sa TV ng church ang announcements, posters o slides at umulit, hanggang magsimula ang service. Itakda ang segundo at oras ng paghinto.',
 h1='Paano i-loop ang announcements bago ang service',
 lead='Hayaang kusang magpalit sa TV ang announcements at posters at umulit, hanggang magsimula ang service.',
 cap='Settings ng loop: segundo bawat slide, oras ng paghinto kung gusto, at ang mangyayari pagkahinto.',
 steps=[f'Ilagay sa lineup ang announcements o pictures (tingnan ang <a href="/guides/add-announcements-church-tv/">announcements</a>).',
        'Para sabay-sabay i-loop ang ilang item, i-click ang ⟳ sa bawat row nila sa lineup.',
        'Ilabas sa TV ang una.',
        f'I-click ang ▾ sa tabi ng ⟳ (sa ilalim ng LIVE) para itakda ang {U("Segundo bawat slide")}, ang {U("Ihinto sa oras na")} kung gusto, at ang {U("Pagkahinto")}: manatili sa huling slide, o ilabas ang susunod sa lineup.',
        f'I-click ang {U("⟳ Simulan")}. Kusang nagpapalit ang slides at umuulit.'],
 after='''<ul><li>Humihinto ang loop kapag pinindot ang Susunod o Back, nag-click ng slide, o naglabas ng iba sa TV.</li>
<li>Kapag may oras ng paghinto at “Ilabas ang susunod sa lineup”, lilipat ang TV sa susunod na item sa lineup sa oras na iyon, halimbawa ang countdown o ang unang song.</li></ul>''',
 faq=[('Puwede bang i-loop ang PDF o sermon slides?','Oo. Puwedeng i-loop ang kahit anong item na may slides: announcements, pictures, PDF slides at sermon slides.'),
      ('Puwede bang tumakbo ang loop habang inihahanda ko ang songs?','Oo. I-click ang songs sa lineup para makita sa preview; ang Ilabas sa TV lang ang nagpapalit ng nasa TV.')],
 rel=[('/guides/add-announcements-church-tv/','Paano ipakita ang announcements sa TV ng church'),('/guides/countdown-timer-church-tv/','Paano magpakita ng countdown timer')]))

# ============================== PANGARAL ==============================
guide('pangaral', 'send-sermon-slides-to-presenter', 'send-sermon-slides-to-presenter', dict(
 title='How to Send Sermon Slides to the Church TV Lineup · Pangaral and Awitan Presenter',
 desc='Make the verse slides from your sermon in Pangaral and send them to Sunday’s lineup. The media volunteer sees them in Awitan Presenter within seconds.',
 h1='How to send sermon slides to the Presenter',
 lead='Make the slides from your sermon at home, and they are waiting in Sunday’s lineup on the church laptop.',
 cap='Send to Awitan Presenter: choose the team and the lineup.',
 steps=['On the pastor’s phone or laptop, open the team link in Awitan once, so Pangaral knows the team.',
        f'In Pangaral, upload or paste the sermon and click {U("Find the verses")}. Check the list.',
        f'Click {U("🎵 Send to Awitan Presenter")}.',
        f'Choose the team and the lineup, then click {U("Send to the lineup")}. The 📖 sermon shows in the lineup in Awitan and in Awitan Presenter within seconds.'],
 after='''<ul><li><b>Fixed something later?</b> Send it again to the same lineup: the slides update in the same place. There is no second sermon.</li>
<li>No lineup yet? Choose “Save to the team’s sermon slides (no lineup)”. The media volunteer finds it under More › Sermon slides.</li>
<li>Members’ phones that opened the lineup link follow the sermon slides too.</li></ul>''',
 faq=[('The team does not show up in Pangaral. Why?','Pangaral uses the team saved on that device by Awitan. Open the team link in Awitan once on the same phone or computer, then reload Pangaral.'),
      ('Does the pastor need the editor link?','No. The worship team link is enough to send sermon slides.')],
 rel=[('/guides/en/sermon-verse-slides/','How to make Bible verse slides for the Sunday service'),('/guides/en/worship-service-suite/','How the three apps work together')]),
dict(
 title='Paano Ipadala ang Sermon Slides sa Lineup ng TV ng Church · Pangaral at Awitan Presenter',
 desc='Gawin ang verse slides mula sa sermon sa Pangaral at ipadala sa lineup ng Linggo. Makikita ito ng media volunteer sa Awitan Presenter sa loob ng ilang segundo.',
 h1='Paano ipadala ang sermon slides sa Presenter',
 lead='Gawin sa bahay ang slides mula sa sermon, at naghihintay na ito sa lineup ng Linggo sa laptop ng church.',
 cap='Ipadala sa Awitan Presenter: piliin ang team at ang lineup.',
 steps=['Sa phone o laptop ng pastor, buksan nang isang beses ang team link sa Awitan, para kilala ng Pangaral ang team.',
        f'Sa Pangaral, i-upload o i-paste ang sermon at i-click ang {U("Hanapin ang verses")}. Suriin ang listahan.',
        f'I-click ang {U("🎵 Ipadala sa Awitan Presenter")}.',
        f'Piliin ang team at ang lineup, tapos i-click ang {U("Ipadala sa lineup")}. Lalabas ang 📖 sermon sa lineup sa Awitan at sa Awitan Presenter sa loob ng ilang segundo.'],
 after='''<ul><li><b>May inayos pagkatapos?</b> Ipadala ulit sa parehong lineup: maa-update ang slides sa parehong puwesto. Walang pangalawang sermon.</li>
<li>Wala pang lineup? Piliin ang “I-save sa sermon slides ng team (walang lineup)”. Makikita ito ng media volunteer sa Iba pa › Sermon slides.</li>
<li>Sumusunod din sa sermon slides ang phones ng members na nagbukas ng lineup link.</li></ul>''',
 faq=[('Hindi lumalabas ang team sa Pangaral. Bakit?','Ginagamit ng Pangaral ang team na naka-save ng Awitan sa device na iyon. Buksan nang isang beses ang team link sa Awitan sa parehong phone o computer, tapos i-reload ang Pangaral.'),
      ('Kailangan ba ng pastor ang editor link?','Hindi. Sapat na ang worship team link para magpadala ng sermon slides.')],
 rel=[('/guides/sermon-verse-slides/','Paano gumawa ng Bible verse slides para sa Sunday service'),('/guides/worship-service-suite/','Paano nagtutulungan ang tatlong app')]))

guide('pangaral', 'nkjv-verse-slides', 'nkjv-verse-slides', dict(
 title='How to Make NKJV (or NIV) Bible Verse Slides for Your Sermon · Pangaral',
 desc='Type the verse in italics after the reference in your sermon, like John 3:16 (NKJV), and Pangaral puts those words on the slide with the copyright line.',
 h1='How to make NKJV verse slides',
 lead='Type the verse in italics in your sermon, and those exact words go on the slide.',
 cap='The NKJV verse from the sermon, taken from the italic words, ready as a slide.',
 steps=['In your sermon (Word or Google Docs), write the reference with the version, like “John 3:16 (NKJV)”.',
        'Right after it, type or paste the verse from your Bible and make it italic.',
        f'Upload the sermon in Pangaral (or copy everything and paste it). Keep {U("Use italic text as the verse words")} ticked.',
        f'Click {U("Find the verses")}. The verse shows as “Italic text from your sermon (NKJV)” and its slide uses your words.',
        'Under “Your own Bible version (NKJV and others)”, check the version name and copyright line. For NKJV it is filled in for you, and it shows on the last slide.'],
 after='''<ul><li><b>Forgot a verse?</b> In the verse list, tap “Use my own text (NKJV and other versions)” under a verse and paste it there.</li>
<li>Verses without italics come from the built-in version you choose (KJV, Berean Standard Bible or Ang Biblia 1905).</li>
<li>The italic words show on the slide in regular letters.</li></ul>''',
 faq=[('Why aren’t NKJV and NIV built in?','They are copyrighted, so a free app cannot include their whole text. Pangaral only uses the verses you put in your sermon. The NKJV publisher lets churches quote a limited number of verses without written permission when its copyright line is shown, and Pangaral fills that line in for you. See <a href="/sermon-slides/copyright/">Bible versions and copyright lines</a>.'),
      ('Does it work with a pasted sermon from Google Docs?','Yes. Copy from Google Docs or Word and paste it: the italics come along. Or download it from Google Docs as Word (.docx) and upload that.')],
 rel=[('/guides/en/sermon-verse-slides/','How to make Bible verse slides for the Sunday service'),('/guides/en/sermon-slides-powerpoint/','How to make sermon slides in PowerPoint')]),
dict(
 title='Paano Gumawa ng NKJV (o NIV) Bible Verse Slides para sa Sermon · Pangaral',
 desc='I-type nang naka-italic ang verse pagkatapos ng reference sa sermon, gaya ng John 3:16 (NKJV), at ilalagay ng Pangaral ang mga salitang iyon sa slide kasama ang copyright.',
 h1='Paano gumawa ng NKJV verse slides',
 lead='I-type nang naka-italic ang verse sa sermon mo, at ang mismong mga salitang iyon ang lalabas sa slide.',
 cap='Ang NKJV verse mula sa sermon, kinuha sa naka-italic na salita, handa bilang slide.',
 steps=['Sa sermon mo (Word o Google Docs), isulat ang reference kasama ang version, gaya ng “John 3:16 (NKJV)”.',
        'Kasunod nito, i-type o i-paste ang verse mula sa Bible mo at gawing italic.',
        f'I-upload ang sermon sa Pangaral (o kopyahin lahat at i-paste). Panatilihing naka-tsek ang {U("Gamitin ang naka-italic na text bilang verse")}.',
        f'I-click ang {U("Hanapin ang verses")}. Lalabas ang verse bilang text na naka-italic mula sa sermon (NKJV), at ang salita mo ang gagamitin ng slide nito.',
        'Sa “Sarili mong Bible version (NKJV at iba pa)”, suriin ang pangalan ng version at ang copyright line. Para sa NKJV, nakalagay na ito, at lalabas sa huling slide.'],
 after='''<ul><li><b>May nakalimutang verse?</b> Sa listahan ng verses, i-tap ang “Gamitin ang sarili kong text” sa ilalim ng verse at i-paste ito roon.</li>
<li>Ang verses na walang italic ay kukunin sa built-in version na pipiliin mo (KJV, Berean Standard Bible o Ang Biblia 1905).</li>
<li>Lumalabas sa slide ang naka-italic na salita sa regular na letters.</li></ul>''',
 faq=[('Bakit hindi built-in ang NKJV at NIV?','May copyright ang mga ito, kaya hindi maisasama ng libreng app ang buong text. Ang verses lang na inilagay mo sa sermon ang ginagamit ng Pangaral. Pinapayagan ng publisher ng NKJV ang churches na mag-quote ng limitadong bilang ng verses nang walang nakasulat na pahintulot basta ipinapakita ang copyright line nito, at si Pangaral na ang naglalagay ng line na iyon. Tingnan ang <a href="/sermon-slides/copyright/">Bible versions at copyright lines</a>.'),
      ('Gumagana ba sa sermon na pinaste mula sa Google Docs?','Oo. Kopyahin mula sa Google Docs o Word at i-paste: kasama ang italics. O i-download ito mula sa Google Docs bilang Word (.docx) at i-upload iyon.')],
 rel=[('/guides/sermon-verse-slides/','Paano gumawa ng Bible verse slides para sa Sunday service'),('/guides/sermon-slides-powerpoint/','Paano gumawa ng sermon slides sa PowerPoint')]))

guide('pangaral', 'sermon-slides-powerpoint', 'sermon-slides-powerpoint', dict(
 title='How to Make Sermon Slides in PowerPoint for Free (from Your Sermon File) · Pangaral',
 desc='Upload your sermon and get a PowerPoint or PDF with a slide for every Bible verse and main point, in order. Free, no sign-up.',
 h1='How to make sermon slides in PowerPoint for free',
 lead='Upload your sermon and download a PowerPoint with a slide for every verse and main point, in order.',
 cap='The slides made from the sermon, with Download PowerPoint and Download PDF.',
 steps=[f'Open Pangaral and choose your sermon file (Word, PDF, OpenDocument or text), or paste the sermon.',
        f'Click {U("Find the verses")}. Untick any verse you won’t show, and fix a reference by typing over it.',
        'Under Slides, choose the Bible version and the look.',
        f'Click {U("Download PowerPoint")}. It opens in PowerPoint, Google Slides or Keynote. For a file that looks the same everywhere, click {U("Download PDF")}.'],
 after=f'''<ul><li>Bold words in the sermon (the main points) get their own slides, in sermon order.</li>
<li>Showing from the same computer? Click {U("Present")} or {U("TV screen")}, no download needed.</li>
<li>Your sermon is read on your own device. It is not uploaded anywhere.</li></ul>''',
 faq=[('Can I edit the PowerPoint after downloading?','Yes. It is a normal PowerPoint file: change the words, the order or the design.'),
      ('Does it work for a Tagalog sermon?','Yes. It finds Tagalog references like Juan 3:16 and Awit 23, and can show Ang Biblia 1905.')],
 rel=[('/guides/en/sermon-verse-slides/','How to make Bible verse slides for the Sunday service'),('/guides/en/send-sermon-slides-to-presenter/','How to send sermon slides to the Presenter')]),
dict(
 title='Paano Gumawa ng Sermon Slides sa PowerPoint nang Libre (mula sa Sermon File) · Pangaral',
 desc='I-upload ang sermon at makakuha ng PowerPoint o PDF na may slide para sa bawat Bible verse at main point, nasa ayos. Libre, walang sign-up.',
 h1='Paano gumawa ng sermon slides sa PowerPoint nang libre',
 lead='I-upload ang sermon at i-download ang PowerPoint na may slide sa bawat verse at main point, nasa ayos.',
 cap='Ang slides na ginawa mula sa sermon, may I-download ang PowerPoint at I-download ang PDF.',
 steps=[f'Buksan ang Pangaral at piliin ang sermon file (Word, PDF, OpenDocument o text), o i-paste ang sermon.',
        f'I-click ang {U("Hanapin ang verses")}. Alisin ang tsek sa verse na hindi ipapakita, at ayusin ang reference sa pag-type sa ibabaw nito.',
        'Sa Slides, piliin ang Bible version at ang itsura.',
        f'I-click ang {U("I-download ang PowerPoint")}. Bubukas ito sa PowerPoint, Google Slides o Keynote. Para sa file na pareho ang itsura kahit saan, i-click ang {U("I-download ang PDF")}.'],
 after=f'''<ul><li>May sariling slide ang naka-bold na salita sa sermon (ang main points), nasa ayos ng sermon.</li>
<li>Ipapakita mula sa parehong computer? I-click ang {U("Ipakita")} o {U("TV screen")}, hindi na kailangang mag-download.</li>
<li>Sa device mo mismo binabasa ang sermon. Hindi ito ina-upload kahit saan.</li></ul>''',
 faq=[('Puwede bang i-edit ang PowerPoint pagka-download?','Oo. Karaniwang PowerPoint file ito: palitan ang salita, ang ayos o ang design.'),
      ('Gumagana ba sa Tagalog na sermon?','Oo. Nahahanap nito ang Tagalog references gaya ng Juan 3:16 at Awit 23, at kayang ipakita ang Ang Biblia 1905.')],
 rel=[('/guides/sermon-verse-slides/','Paano gumawa ng Bible verse slides para sa Sunday service'),('/guides/send-sermon-slides-to-presenter/','Paano ipadala ang sermon slides sa Presenter')]))

# ============================== SUNDAY BATCH ==============================
guide('awitan', 'start-worship-singers-musicians', 'start-worship-singers-musicians', dict(
 title='Singers and Musicians View in Awitan: Big Lyrics, Chords, Capo and Diagrams',
 desc='Start worship opens the lineup for singers (big, simple lyrics) or musicians (key, capo, columns, 1 4 5, chord diagrams, auto-scroll), right on the phone.',
 h1='How to use Start worship for singers and musicians',
 lead='Open Sunday’s lineup the way you need it: big lyrics for singers, every tool for the band.',
 cap='The Musicians view with its tools open: key, capo, columns, chords, 1 4 5, diagrams, auto-scroll.',
 cap2='Start worship as… Singers or Musicians.',
 steps=[f'Open Awitan, tap {U("Lineups")} and open the lineup.',
        f'Tap {U("▶ Start worship")}.',
        f'Choose {U("🎤 Singers")} for big, simple lyrics (chords can be turned on), or {U("🎸 Musicians")} for every tool.',
        f'Musicians: tap {U("🎚 Tools")} for ♭ ♯ (key), {U("Capo")}, {U("A−")} {U("A+")}, {U("Columns")}, {U("Chords")}, {U("1 4 5")}, {U("Diagrams")} (guitar, ukulele, piano) and {U("▶ Auto-scroll")}. ⛶ fills the screen.',
        f'Tap V1, V2, C and the other part buttons to jump to a part. {U("✕")} closes the view.'],
 after=f'''<ul><li><b>Switch any time:</b> the {U("🎤 Singers")} / {U("🎸 Musicians")} button at the top changes the view.</li>
<li><b>Following the TV or the leader:</b> {U("Follow the leader")} makes your screen follow the worship leader or the church TV. The leader taps {U("📡 Lead group")}.</li>
<li><b>Capo:</b> with a capo, the chord shapes change to match, so you play easy shapes while the song sounds in its key.</li>
<li><b>The screen stays on</b> while Start worship is open, on most current phones (Chrome on Android, and iPhone with iOS 16.4 or newer). On an older phone, set a longer screen timeout before worship (Settings › Display).</li></ul>''',
 faq=[('Does changing the key here change it for everyone?','To set the key for the whole team, set it in the lineup. See <a href="/guides/en/make-worship-lineup/">How to make a worship lineup</a>.'),
      ('What is 1 4 5?','The number system: chords shown as numbers of the key (1 = the key’s chord, 4, 5 and so on), so the band can play in any key. See <a href="/guides/en/how-to-transpose-chords/">How to transpose chords</a>.')],
 rel=[('/guides/en/make-worship-lineup/','How to make a worship lineup'),('/guides/en/how-to-transpose-chords/','How to transpose chords and when to use a capo')]),
dict(
 title='Singers at Musicians View sa Awitan: Malaking Lyrics, Chords, Capo at Diagrams',
 desc='Binubuksan ng Simulan ang worship ang lineup para sa singers (malaki at simpleng lyrics) o musicians (key, capo, columns, 1 4 5, chord diagrams, auto-scroll), sa phone mismo.',
 h1='Paano gamitin ang Simulan ang worship para sa singers at musicians',
 lead='Buksan ang lineup ng Linggo ayon sa kailangan mo: malaking lyrics para sa singers, lahat ng tools para sa banda.',
 cap='Ang Musicians view na bukas ang tools: key, capo, columns, chords, 1 4 5, diagrams, auto-scroll.',
 cap2='Simulan ang worship bilang… Singers o Musicians.',
 steps=[f'Buksan ang Awitan, i-tap ang {U("Lineups")} at buksan ang lineup.',
        f'I-tap ang {U("▶ Simulan ang worship")}.',
        f'Piliin ang {U("🎤 Singers")} para sa malaki at simpleng lyrics (puwedeng ipakita ang chords), o {U("🎸 Musicians")} para sa lahat ng tools.',
        f'Musicians: i-tap ang {U("🎚 Tools")} para sa ♭ ♯ (key), {U("Capo")}, {U("A−")} {U("A+")}, {U("Columns")}, {U("Chords")}, {U("1 4 5")}, {U("Diagrams")} (guitar, ukulele, piano) at {U("▶ Auto-scroll")}. Pinupuno ng ⛶ ang screen.',
        f'I-tap ang V1, V2, C at ibang part buttons para lumipat sa bahagi. Isinasara ng {U("✕")} ang view.'],
 after=f'''<ul><li><b>Lumipat kahit kailan:</b> pinapalitan ng {U("🎤 Singers")} / {U("🎸 Musicians")} button sa itaas ang view.</li>
<li><b>Pagsunod sa TV o sa leader:</b> sinusundan ng screen mo ang worship leader o ang TV ng church kapag {U("Sundan ang leader")}. Ang leader ay nagta-tap ng {U("📡 I-lead ang grupo")}.</li>
<li><b>Capo:</b> kapag may capo, nagbabago ang chord shapes para tumugma, kaya madaling shapes ang tinutugtog mo habang nasa key pa rin ang tunog ng song.</li>
<li><b>Nananatiling bukas ang screen</b> habang nakabukas ang Simulan ang worship, sa karamihan ng phones ngayon (Chrome sa Android, at iPhone na iOS 16.4 pataas). Sa lumang phone, habaan muna ang screen timeout bago mag-worship (Settings › Display).</li></ul>''',
 faq=[('Nagbabago ba ang key para sa lahat kapag pinalitan ko rito?','Para itakda ang key para sa buong team, itakda ito sa lineup. Tingnan ang <a href="/guides/make-worship-lineup/">Paano gumawa ng worship lineup</a>.'),
      ('Ano ang 1 4 5?','Ang number system: numero ng key ang chords (1 = chord ng key, 4, 5 at iba pa), para matugtog ng banda sa kahit anong key. Tingnan ang <a href="/guides/how-to-transpose-chords/">Paano mag-transpose ng chords</a>.')],
 rel=[('/guides/make-worship-lineup/','Paano gumawa ng worship lineup'),('/guides/how-to-transpose-chords/','Paano mag-transpose ng chords at kailan gagamit ng capo')]),
 img2='start-worship-singers-musicians-choose')

guide('presenter', 'fix-lyric-live-church-tv', 'fix-lyric-live-church-tv', dict(
 title='How to Fix a Wrong Word in the Lyrics During the Service · Awitan Presenter',
 desc='See a typo on the church TV? Type over it in Edit slides. The TV changes right away, and the song is fixed for the whole team: Awitan, phones and the livestream.',
 h1='How to fix a wrong lyric live, during the service',
 lead='Spot a typo on the TV? Type over it. The TV changes right away, and the song is fixed for the whole team.',
 cap='Edit slides: each box is one part of the song, and each line is one line on the TV.',
 steps=['Click the song in the lineup (it can already be on the TV).',
        f'Click {U("✂ Edit slides")} above the preview.',
        'In the box of that part, type over the wrong word. When you stop typing, the TV changes and Awitan Presenter says “Fixed in the song for the whole team”.',
        f'Click {U("Done")} (or {U("✂ Edit slides")} again) to finish.'],
 after='''<ul><li><b>The fix goes everywhere:</b> Awitan on every phone, the TV, the phones following the TV and the livestream.</li>
<li><b>Lines and slides:</b> in the same boxes, Enter starts a new line, Backspace at the start of a line joins it to the one above, and an empty line starts a new slide. Those changes are for the TV on this laptop only; the song in Awitan stays as written.</li>
<li>Fixing words needs the editor link or the worship team link. With a small group link, you can change lines and slides only.</li></ul>''',
 faq=[('Will fixing a word move the chords?','No. Each chord stays on its word, and every line written the same way gets the same fix.'),
      ('Can the song leader fix it from a phone instead?','Yes. A fix saved in Awitan on any phone of the team reaches the TV within a few seconds.')],
 rel=[('/guides/en/awitan-presenter/','Awitan Presenter: lyrics on the church TV'),('/guides/en/church-tv-look-and-logo/','How to change the look of the TV and add the church logo')]),
dict(
 title='Paano Ayusin ang Maling Salita sa Lyrics Habang Service · Awitan Presenter',
 desc='May typo sa TV ng church? I-type sa ibabaw nito sa Ayusin ang slides. Magbabago agad ang TV, at maaayos ang song para sa buong team: Awitan, phones at livestream.',
 h1='Paano ayusin ang maling lyrics nang live, habang service',
 lead='May napansing typo sa TV? I-type sa ibabaw nito. Magbabago agad ang TV, at maaayos ang song para sa buong team.',
 cap='Ayusin ang slides: isang bahagi ng song ang bawat box, at isang line sa TV ang bawat line.',
 steps=['I-click ang song sa lineup (puwedeng nasa TV na ito).',
        f'I-click ang {U("✂ Ayusin ang slides")} sa itaas ng preview.',
        'Sa box ng bahaging iyon, i-type sa ibabaw ng maling salita. Pagtigil mo sa pag-type, magbabago ang TV at sasabihin ng Awitan Presenter na naayos na ito sa song para sa buong team.',
        f'I-click ang {U("Tapos")} (o ang {U("✂ Ayusin ang slides")} ulit) para matapos.'],
 after='''<ul><li><b>Kahit saan napupunta ang ayos:</b> Awitan sa bawat phone, ang TV, ang phones na sumusunod sa TV at ang livestream.</li>
<li><b>Lines at slides:</b> sa parehong boxes, bagong line ang Enter, isinasama ng Backspace sa simula ng line ito sa line sa itaas, at bagong slide ang bakanteng line. Para sa TV ng laptop na ito lang ang mga ito; hindi nagbabago ang song sa Awitan.</li>
<li>Kailangan ng editor link o worship team link para ayusin ang salita. Sa small group link, lines at slides lang ang mababago.</li></ul>''',
 faq=[('Lilipat ba ang chords kapag inayos ang salita?','Hindi. Nananatili ang bawat chord sa salita nito, at pareho ang ayos sa bawat line na pareho ang pagkakasulat.'),
      ('Puwede bang ayusin ito ng song leader sa phone na lang?','Oo. Ang ayos na na-save sa Awitan sa kahit anong phone ng team ay aabot sa TV sa loob ng ilang segundo.')],
 rel=[('/guides/awitan-presenter/','Awitan Presenter: lyrics sa TV ng church'),('/guides/church-tv-look-and-logo/','Paano baguhin ang itsura ng TV at idagdag ang logo ng church')]))

guide('presenter', 'church-tv-look-and-logo', 'church-tv-look-and-logo', dict(
 title='How to Change the Look of the Church TV and Show the Church Logo · Awitan Presenter',
 desc='Choose the font, text size, colors, background picture or video and lines per slide, and set a logo screen with the church name for before and after the service.',
 h1='How to change the look of the TV and add the church logo',
 lead='Pick the letters, colors and background once, and set a logo screen for before and after the service.',
 cap='Look of the TV: font, size, colors, where the words sit, background and lines per slide. The TV changes as you adjust.',
 cap2='The logo screen on the TV, with the church name.',
 steps=[f'In Awitan Presenter, click {U("🎨")} (Look) at the top.',
        f'Choose the {U("Font")}, {U("Text size")}, {U("Text color")}, and {U("Bold")}, {U("Shadow")} or {U("Outline")}. {U("Where")} puts the words in the middle, at the top, or at the bottom for the livestream.',
        f'Under Background, pick a color or click {U("+ Picture or video")}. {U("Darken the background")} keeps the words easy to read.',
        f'Under Slides, set {U("Lines per slide")} and how slides change (Fade, Cut or Slide).',
        f'Scroll to {U("Logo and church name")}: click {U("Upload logo")} and type the church name. Click {U("Done")}.',
        f'To show the logo screen, click {U("Logo")} (or press L). Click it again to go back.'],
 after='''<ul><li>The look is saved on this laptop, so it is ready every Sunday.</li>
<li>Bible verses and announcements use the same look. Their size is set here too, not with A− and A+.</li>
<li>Pangaral sermon slides keep their own look, or you can set Sermon slides › Same look as the songs.</li></ul>''',
 faq=[('Can the background be a moving video?','Yes. Click + Picture or video and choose an MP4. It loops behind the words.'),
      ('Can I show the logo before anything else is on the TV?','Yes. Open the TV screen and click Logo; it shows even before the first song.')],
 rel=[('/guides/en/fix-lyric-live-church-tv/','How to fix a wrong lyric live'),('/guides/en/scrolling-notice-church-tv/','How to show a scrolling notice on the TV')]),
dict(
 title='Paano Baguhin ang Itsura ng TV ng Church at Ipakita ang Logo · Awitan Presenter',
 desc='Piliin ang font, laki ng text, kulay, background na picture o video at lines bawat slide, at maglagay ng logo screen na may pangalan ng church para bago at pagkatapos ng service.',
 h1='Paano baguhin ang itsura ng TV at idagdag ang logo ng church',
 lead='Piliin nang minsan ang letters, kulay at background, at maglagay ng logo screen para bago at pagkatapos ng service.',
 cap='Itsura ng TV: font, laki, kulay, kung saan ang salita, background at lines bawat slide. Nagbabago ang TV habang inaayos mo.',
 cap2='Ang logo screen sa TV, may pangalan ng church.',
 steps=[f'Sa Awitan Presenter, i-click ang {U("🎨")} (Itsura) sa itaas.',
        f'Piliin ang {U("Font")}, {U("Laki ng text")}, {U("Kulay ng text")}, at {U("Bold")}, {U("Shadow")} o {U("Outline")}. Inilalagay ng {U("Saan")} ang salita sa gitna, sa itaas, o sa ibaba para sa livestream.',
        f'Sa Background, pumili ng kulay o i-click ang {U("+ Picture o video")}. Pinapanatiling madaling basahin ng {U("Padilimin ang background")} ang salita.',
        f'Sa Slides, itakda ang {U("Lines bawat slide")} at kung paano nagpapalit ang slides (Fade, Cut o Slide).',
        f'Mag-scroll sa {U("Logo at pangalan ng church")}: i-click ang {U("I-upload ang logo")} at i-type ang pangalan ng church. I-click ang {U("Tapos")}.',
        f'Para ipakita ang logo screen, i-click ang {U("Logo")} (o pindutin ang L). I-click ulit para bumalik.'],
 after='''<ul><li>Naka-save sa laptop na ito ang itsura, kaya handa ito tuwing Linggo.</li>
<li>Pareho ang itsura ng Bible verses at announcements. Dito rin itinatakda ang laki nila, hindi sa A− at A+.</li>
<li>May sariling itsura ang sermon slides mula sa Pangaral, o puwedeng itakda ang Sermon slides › Kapareho ng itsura ng songs.</li></ul>''',
 faq=[('Puwede bang gumagalaw na video ang background?','Oo. I-click ang + Picture o video at pumili ng MP4. Umuulit ito sa likod ng salita.'),
      ('Puwede bang ipakita ang logo bago pa may ibang nasa TV?','Oo. Buksan ang TV screen at i-click ang Logo; lalabas ito kahit bago pa ang unang song.')],
 rel=[('/guides/fix-lyric-live-church-tv/','Paano ayusin ang maling lyrics nang live'),('/guides/scrolling-notice-church-tv/','Paano magpakita ng tumatakbong notice sa TV')]),
 img2='church-tv-look-and-logo-tv')

guide('presenter', 'phones-follow-tv-qr-code', 'phones-follow-tv-qr-code', dict(
 title='How to Put the Lyrics on Everyone’s Phone with a QR Code on the TV · Awitan Presenter',
 desc='Show a QR code on the church TV. Members scan it and the lyrics of the whole lineup open on their phones, following the part on the TV. No app, no sign-up.',
 h1='How to put the lyrics on members’ phones with a QR code',
 lead='Members scan the TV, and the lyrics open on their phones and follow the part on the TV.',
 cap='📱 Lyrics on phones: copy the link, or show its QR code on the TV.',
 cap2='The QR code on the church TV.',
 steps=['Choose your team library at the top left (phones follow only with a team library from Awitan).',
        f'Click {U("📱")} at the top. The link of the lineup is ready.',
        f'Click {U("📺 Show QR code on TV")}, or {U("Copy link")} to send it in the group chat.',
        'Members scan it with the phone camera. The lyrics of the whole lineup open in big letters, with a Chords button for musicians.',
        f'Keep {U("Phones follow the TV")} ticked. As you show each song and slide, the phones jump to that part.'],
 after='''<ul><li>Phones follow songs and sermon slides. Bible verses, announcements and media show on the TV only.</li>
<li>Members far from the screen, older members and the band see the words up close.</li>
<li>About 0.8 MB the first time a phone opens the link, then about 2 KB per slide change. See <a href="/guides/en/mobile-data/">mobile data</a>.</li></ul>''',
 faq=[('Do members need an app or an account?','No. The link opens in the phone’s browser, on Android and iPhone, also inside Messenger.'),
      ('Does it work without a team library?','The link and the QR code need a team library from Awitan. Without one, send a one-time link from Awitan instead. See <a href="/guides/en/send-lineup-to-group-chat/">How to send the lineup to your group chat</a>.')],
 rel=[('/guides/en/send-lineup-to-group-chat/','How to send the lineup to your group chat'),('/guides/en/start-worship-singers-musicians/','Start worship for singers and musicians')]),
dict(
 title='Paano Ilagay ang Lyrics sa Phone ng Lahat gamit ang QR Code sa TV · Awitan Presenter',
 desc='Magpakita ng QR code sa TV ng church. I-scan ito ng members at bubukas sa phone nila ang lyrics ng buong lineup, sumusunod sa bahaging nasa TV. Walang app, walang sign-up.',
 h1='Paano ilagay ang lyrics sa phone ng members gamit ang QR code',
 lead='I-scan ng members ang TV, at bubukas sa phone nila ang lyrics at susunod ito sa bahaging nasa TV.',
 cap='📱 Lyrics sa phones: i-copy ang link, o ipakita ang QR code nito sa TV.',
 cap2='Ang QR code sa TV ng church.',
 steps=['Piliin ang team library sa kaliwang itaas (sumusunod lang ang phones kapag may team library mula sa Awitan).',
        f'I-click ang {U("📱")} sa itaas. Handa na ang link ng lineup.',
        f'I-click ang {U("📺 Ipakita ang QR code sa TV")}, o {U("I-copy ang link")} para ipadala sa group chat.',
        'I-scan ito ng members gamit ang camera ng phone. Bubukas ang lyrics ng buong lineup sa malalaking letters, may Chords button para sa musicians.',
        f'Panatilihing naka-tsek ang {U("Sumunod ang phones sa TV")}. Habang inilalabas mo ang bawat song at slide, lilipat ang phones sa bahaging iyon.'],
 after='''<ul><li>Sinusundan ng phones ang songs at sermon slides. Sa TV lang lumalabas ang Bible verses, announcements at media.</li>
<li>Malapitang nakikita ang lyrics ng members na malayo sa screen, ng mga nakatatanda at ng banda.</li>
<li>Mga 0.8 MB sa unang bukas ng link sa phone, tapos mga 2 KB bawat palit ng slide. Tingnan ang <a href="/guides/mobile-data/">mobile data</a>.</li></ul>''',
 faq=[('Kailangan ba ng app o account ang members?','Hindi. Bumubukas ang link sa browser ng phone, sa Android at iPhone, pati sa loob ng Messenger.'),
      ('Gumagana ba kahit walang team library?','Kailangan ng team library mula sa Awitan ang link at ang QR code. Kapag wala, magpadala na lang ng one-time link mula sa Awitan. Tingnan ang <a href="/guides/send-lineup-to-group-chat/">Paano ipadala ang lineup sa group chat</a>.')],
 rel=[('/guides/send-lineup-to-group-chat/','Paano ipadala ang lineup sa group chat'),('/guides/start-worship-singers-musicians/','Simulan ang worship para sa singers at musicians')]),
 img2='phones-follow-tv-qr-code-tv')

guide('presenter', 'scrolling-notice-church-tv', 'scrolling-notice-church-tv', dict(
 title='How to Show a Scrolling Notice (Ticker) on the Church TV · Awitan Presenter',
 desc='Run a line of text along the bottom of the church TV while the lyrics stay up: “Please silence your phones”, a lost child, a car to move. Free in Awitan Presenter.',
 h1='How to show a scrolling notice on the church TV',
 lead='A line of text runs along the bottom of the TV while the lyrics stay up.',
 cap='The scrolling notice along the bottom, over the lyrics.',
 cap2='The Scrolling notice box in the More tab.',
 steps=[f'In Awitan Presenter, open the {U("More")} tab.',
        f'In {U("Scrolling notice")}, type the message, for example “Please silence your phones · Fellowship lunch after the service”.',
        f'Click {U("Show")}. It runs along the bottom of the TV, over whatever is showing.',
        f'Click {U("Stop")} to take it off.'],
 after='''<ul><li>Good for short, urgent lines: a car blocking the gate, a parent being called, the Wi-Fi password.</li>
<li>The notice hides when you black out the screen, and comes back when you show something again.</li>
<li>For longer announcements with several slides, use <a href="/guides/en/add-announcements-church-tv/">announcements</a>.</li></ul>''',
 faq=[('Does the scrolling notice need internet?','No. It runs on the church laptop, like the rest of the TV.'),
      ('How fast does it scroll?','Its speed follows the length of the message, so longer messages take longer to pass.')],
 rel=[('/guides/en/add-announcements-church-tv/','How to show announcements on the church TV'),('/guides/en/countdown-timer-church-tv/','How to show a countdown timer')]),
dict(
 title='Paano Magpakita ng Tumatakbong Notice (Ticker) sa TV ng Church · Awitan Presenter',
 desc='Patakbuhin ang isang linya ng text sa ibaba ng TV ng church habang nasa screen ang lyrics: “Paki-silent ang phones”, nawawalang bata, sasakyang dapat iusog. Libre sa Awitan Presenter.',
 h1='Paano magpakita ng tumatakbong notice sa TV ng church',
 lead='Tumatakbo ang isang linya ng text sa ibaba ng TV habang nananatili ang lyrics.',
 cap='Ang tumatakbong notice sa ibaba, sa ibabaw ng lyrics.',
 cap2='Ang Tumatakbong notice box sa Iba pa tab.',
 steps=[f'Sa Awitan Presenter, buksan ang {U("Iba pa")} tab.',
        f'Sa {U("Tumatakbong notice")}, i-type ang message, halimbawa “Paki-silent ang phones · May fellowship lunch pagkatapos ng service”.',
        f'I-click ang {U("Ipakita")}. Tatakbo ito sa ibaba ng TV, sa ibabaw ng kahit anong nakalabas.',
        f'I-click ang {U("Itigil")} para alisin.'],
 after='''<ul><li>Bagay sa maiikli at mabilisang linya: sasakyang nakaharang sa gate, magulang na tinatawag, Wi-Fi password.</li>
<li>Nawawala ang notice kapag pinaitim ang screen, at bumabalik kapag may inilabas ulit.</li>
<li>Para sa mas mahabang announcements na maraming slide, gamitin ang <a href="/guides/add-announcements-church-tv/">announcements</a>.</li></ul>''',
 faq=[('Kailangan ba ng internet ang tumatakbong notice?','Hindi. Sa laptop ng church ito tumatakbo, gaya ng iba pang nasa TV.'),
      ('Gaano kabilis itong tumakbo?','Ayon sa haba ng message ang bilis nito, kaya mas matagal dumaan ang mas mahabang message.')],
 rel=[('/guides/add-announcements-church-tv/','Paano ipakita ang announcements sa TV ng church'),('/guides/countdown-timer-church-tv/','Paano magpakita ng countdown timer')]),
 img2='scrolling-notice-church-tv-controls')

guide('pangaral', 'lecture-bible-class-slides', 'lecture-bible-class-slides', dict(
 title='How to Make Bible Class or Lecture Slides with Headers That Stay on Top · Pangaral',
 desc='For Bible class and lectures: each lesson header gets its own slide, then stays at the top while the points and verses under it show one by one.',
 h1='How to make Bible class slides with headers on top',
 lead='Each lesson header stays at the top of the screen while its points and verses show below, so the class never loses its place.',
 cap='Lecture or Bible class: “1. God is faithful” stays on top while Lamentations 3:22-23 shows below.',
 steps=['In your lesson (Word or Google Docs), write each header in bold with a bigger font size, or use Word’s Heading styles.',
        f'Open Pangaral and choose {U("Lecture or Bible class")} at the top.',
        f'Upload the lesson (or paste it) and click {U("Find the verses")}.',
        'Each header gets its own slide, then stays at the top, smaller, while the points and verses under it show one by one. The next header replaces it.',
        f'Click {U("Present")}, or download PowerPoint or PDF.'],
 after='''<ul><li>For a sermon with main points, choose “Sermon” instead: bold main points get their own big slides between the verses.</li>
<li>Verses can be in English or Tagalog references: John 3:16, Juan 3:16, Awit 23.</li></ul>''',
 faq=[('My headers are not found. Why?','Headers must be bold and bigger than the rest of the text, or use Word’s Heading styles. Plain bold text of the same size counts as a main point.'),
      ('Can I send these slides to Awitan Presenter?','Yes, the same way as sermon slides. See <a href="/guides/en/send-sermon-slides-to-presenter/">How to send sermon slides to the Presenter</a>.')],
 rel=[('/guides/en/sermon-slides-powerpoint/','How to make sermon slides in PowerPoint for free'),('/guides/en/present-sermon-slides-clicker/','How to present the slides with a clicker')]),
dict(
 title='Paano Gumawa ng Slides para sa Bible Class o Lecture na Nasa Itaas ang Header · Pangaral',
 desc='Para sa Bible class at lectures: may sariling slide ang bawat header ng aralin, tapos nananatili ito sa itaas habang isa-isang lumalabas ang points at verses sa ilalim.',
 h1='Paano gumawa ng Bible class slides na nasa itaas ang header',
 lead='Nananatili sa itaas ng screen ang bawat header ng aralin habang lumalabas sa ilalim ang points at verses nito, kaya hindi naliligaw ang klase.',
 cap='Lecture o Bible class: nasa itaas ang “1. God is faithful” habang nasa ilalim ang Lamentations 3:22-23.',
 steps=['Sa aralin mo (Word o Google Docs), isulat ang bawat header nang bold at mas malaking font size, o gamitin ang Heading styles ng Word.',
        f'Buksan ang Pangaral at piliin ang {U("Lecture o Bible class")} sa itaas.',
        f'I-upload ang aralin (o i-paste) at i-click ang {U("Hanapin ang verses")}.',
        'May sariling slide ang bawat header, tapos mananatili ito sa itaas, mas maliit, habang isa-isang lumalabas ang points at verses sa ilalim nito. Papalitan ito ng susunod na header.',
        f'I-click ang {U("Ipakita")}, o i-download ang PowerPoint o PDF.'],
 after='''<ul><li>Para sa sermon na may main points, piliin ang “Sermon”: may sariling malaking slide ang naka-bold na main points sa pagitan ng verses.</li>
<li>Puwedeng English o Tagalog ang references: John 3:16, Juan 3:16, Awit 23.</li></ul>''',
 faq=[('Hindi nahahanap ang headers ko. Bakit?','Kailangang bold at mas malaki kaysa sa ibang text ang headers, o gumamit ng Heading styles ng Word. Ang bold na text na pareho ang laki ay itinuturing na main point.'),
      ('Puwede bang ipadala ang slides na ito sa Awitan Presenter?','Oo, gaya ng sermon slides. Tingnan ang <a href="/guides/send-sermon-slides-to-presenter/">Paano ipadala ang sermon slides sa Presenter</a>.')],
 rel=[('/guides/sermon-slides-powerpoint/','Paano gumawa ng sermon slides sa PowerPoint nang libre'),('/guides/present-sermon-slides-clicker/','Paano ipakita ang slides gamit ang clicker')]))

guide('pangaral', 'two-bible-versions-slides', 'two-bible-versions-slides', dict(
 title='How to Show Two Bible Versions on One Slide (English and Tagalog) · Pangaral',
 desc='Show each verse in English with the Tagalog below it (or two English versions) on the same slide, for bilingual churches. Free, from your sermon file.',
 h1='How to show two Bible versions on one slide',
 lead='English on top, Tagalog below, on the same slide, for a church that reads both.',
 cap='John 3:16 in the Berean Standard Bible, with Ang Biblia 1905 below.',
 cap2='Step 3, Slides: choose the Bible version and the second version below.',
 steps=[f'In Pangaral, upload or paste the sermon and click {U("Find the verses")}.',
        f'In step 3, Slides, choose the {U("Bible version")}, for example the Berean Standard Bible.',
        f'In {U("Second version below (optional)")}, choose the other one, for example Ang Biblia 1905.',
        'Every verse slide now shows both, the second version smaller below. Present it or download it.'],
 after='''<ul><li>Built in: KJV, the Berean Standard Bible (modern English) and Ang Biblia 1905 (Tagalog). Any two can go together.</li>
<li>Long verses with two versions get smaller letters. Check the preview.</li>
<li>To show one version again, set the second version to None.</li></ul>''',
 faq=[('Can the Tagalog be on top?','Yes. Choose Ang Biblia 1905 as the Bible version and the English version as the second one.'),
      ('Does each version download separately?','Yes, the first time each one is used (about 1.2 MB each). After that it works without internet.')],
 rel=[('/guides/en/sermon-verse-slides/','How to make Bible verse slides for the Sunday service'),('/guides/en/nkjv-verse-slides/','How to make NKJV verse slides')]),
dict(
 title='Paano Magpakita ng Dalawang Bible Version sa Isang Slide (English at Tagalog) · Pangaral',
 desc='Ipakita ang bawat verse sa English na may Tagalog sa ilalim (o dalawang English version) sa iisang slide, para sa bilingual na church. Libre, mula sa sermon file.',
 h1='Paano magpakita ng dalawang Bible version sa isang slide',
 lead='English sa itaas, Tagalog sa ibaba, sa iisang slide, para sa church na nagbabasa ng dalawa.',
 cap='John 3:16 sa Berean Standard Bible, may Ang Biblia 1905 sa ilalim.',
 cap2='Step 3, Slides: piliin ang Bible version at ang pangalawang version sa ibaba.',
 steps=[f'Sa Pangaral, i-upload o i-paste ang sermon at i-click ang {U("Hanapin ang verses")}.',
        f'Sa step 3, Slides, piliin ang {U("Bible version na gagamitin")}, halimbawa ang Berean Standard Bible.',
        f'Sa {U("Pangalawang version sa ibaba (kung gusto)")}, piliin ang isa pa, halimbawa ang Ang Biblia 1905.',
        'Nasa bawat verse slide na ang dalawa, mas maliit ang pangalawang version sa ilalim. Ipakita o i-download ito.'],
 after='''<ul><li>Kasama na: KJV, Berean Standard Bible (modernong English) at Ang Biblia 1905 (Tagalog). Puwedeng pagsamahin ang kahit anong dalawa.</li>
<li>Lumiliit ang letters ng mahahabang verse kapag dalawa ang version. Tingnan ang preview.</li>
<li>Para bumalik sa isang version, itakda sa None ang pangalawang version.</li></ul>''',
 faq=[('Puwede bang nasa itaas ang Tagalog?','Oo. Piliin ang Ang Biblia 1905 bilang Bible version at ang English version bilang pangalawa.'),
      ('Hiwalay bang nagda-download ang bawat version?','Oo, sa unang gamit ng bawat isa (mga 1.2 MB bawat isa). Pagkatapos noon, gumagana na ito kahit walang internet.')],
 rel=[('/guides/sermon-verse-slides/','Paano gumawa ng Bible verse slides para sa Sunday service'),('/guides/nkjv-verse-slides/','Paano gumawa ng NKJV verse slides')]),
 img2='two-bible-versions-slides-settings')

guide('pangaral', 'present-sermon-slides-clicker', 'present-sermon-slides-clicker', dict(
 title='How to Present Sermon Slides on the TV with a Clicker · Pangaral',
 desc='Show the sermon slides full screen from the same laptop, or in a window on the TV, and move them with a presentation clicker or the arrow keys. No PowerPoint needed.',
 h1='How to present the sermon slides with a clicker',
 lead='Show the slides straight from Pangaral, and move them with a clicker or the arrow keys.',
 cap='Present shows the slides full screen on this screen. TV screen opens them in a window for the TV.',
 cap2='Presenting: the slide fills the screen, with ‹ B › ✕ for mouse or touch.',
 steps=[f'In Pangaral, make the slides (upload the sermon and click {U("Find the verses")}).',
        f'On a laptop connected to the TV with the screen mirrored, click {U("Present")}. The slides fill the screen.',
        f'With the TV as a second screen (Windows: Win + P › Extend), click {U("TV screen")}, drag the new window to the TV and make it full screen. You control it from the laptop.',
        'Move with the clicker, or the keys: → or Space for next, ← for back, B for a black screen, Esc to stop.'],
 after='''<ul><li><b>Clickers work as they are.</b> Most presentation clickers send Page Down and Page Up, which Pangaral uses for next and back.</li>
<li>Presenting works without internet once the page and the Bibles have been loaded.</li>
<li>Running the songs on the same TV? Send the slides to the lineup and show everything from Awitan Presenter. See <a href="/guides/en/send-sermon-slides-to-presenter/">How to send sermon slides to the Presenter</a>.</li></ul>''',
 faq=[('Do I need PowerPoint?','No. Pangaral shows the slides itself. Download PowerPoint only if you want to edit them or show them from another computer.'),
      ('My clicker does nothing. What do I do?','Click the slides once so the window has focus, then try again. If it still does nothing, check that the clicker’s USB receiver is plugged in.')],
 rel=[('/guides/en/sermon-slides-powerpoint/','How to make sermon slides in PowerPoint for free'),('/guides/en/church-tv-lyrics/','How to put lyrics on the church TV (HDMI, Extend, full screen)')]),
dict(
 title='Paano Ipakita ang Sermon Slides sa TV gamit ang Clicker · Pangaral',
 desc='Ipakita ang sermon slides nang full screen mula sa parehong laptop, o sa window sa TV, at ilipat gamit ang presentation clicker o arrow keys. Hindi kailangan ng PowerPoint.',
 h1='Paano ipakita ang sermon slides gamit ang clicker',
 lead='Ipakita ang slides mula mismo sa Pangaral, at ilipat gamit ang clicker o arrow keys.',
 cap='Ipinapakita ng Ipakita ang slides nang full screen sa screen na ito. Binubuksan ng TV screen ang slides sa window para sa TV.',
 cap2='Habang nagpapakita: puno ng slide ang screen, may ‹ B › ✕ para sa mouse o touch.',
 steps=[f'Sa Pangaral, gawin ang slides (i-upload ang sermon at i-click ang {U("Hanapin ang verses")}).',
        f'Sa laptop na nakakabit sa TV na naka-mirror ang screen, i-click ang {U("Ipakita")}. Pupunuin ng slides ang screen.',
        f'Kapag pangalawang screen ang TV (Windows: Win + P › Extend), i-click ang {U("TV screen")}, i-drag ang bagong window sa TV at gawing full screen. Sa laptop mo ito kokontrolin.',
        'Ilipat gamit ang clicker, o ang keys: → o Space para sa susunod, ← para bumalik, B para sa itim na screen, Esc para huminto.'],
 after='''<ul><li><b>Gumagana agad ang clickers.</b> Page Down at Page Up ang ipinapadala ng karamihan ng presentation clickers, at iyon ang ginagamit ng Pangaral para sa susunod at pabalik.</li>
<li>Gumagana ang pagpapakita kahit walang internet kapag na-load na ang page at ang Bibles.</li>
<li>Sa parehong TV din ba ang songs? Ipadala ang slides sa lineup at ipakita ang lahat mula sa Awitan Presenter. Tingnan ang <a href="/guides/send-sermon-slides-to-presenter/">Paano ipadala ang sermon slides sa Presenter</a>.</li></ul>''',
 faq=[('Kailangan ko ba ng PowerPoint?','Hindi. Ang Pangaral mismo ang nagpapakita ng slides. I-download lang ang PowerPoint kung gusto mong i-edit o ipakita mula sa ibang computer.'),
      ('Walang nangyayari sa clicker ko. Ano ang gagawin?','I-click nang isang beses ang slides para mapunta roon ang focus ng window, tapos subukan ulit. Kung wala pa rin, tingnan kung nakasaksak ang USB receiver ng clicker.')],
 rel=[('/guides/sermon-slides-powerpoint/','Paano gumawa ng sermon slides sa PowerPoint nang libre'),('/guides/church-tv-lyrics/','Paano maglagay ng lyrics sa TV ng church (HDMI, Extend, full screen)')]),
 img2='present-sermon-slides-clicker-stage')

# ============================== HUB ==============================
NAMES = {'awitan': ('🎵 Awitan', '🎵 Awitan'), 'presenter': ('📺 Awitan Presenter', '📺 Awitan Presenter'), 'pangaral': ('📖 Pangaral', '📖 Pangaral')}
for lang in ('en', 'fil'):
    EN = lang == 'en'; pre = '/guides/en/' if EN else '/guides/'
    body = ('<p>Short, step-by-step answers for one task each, with a picture of the screen. Every step was checked in the apps (version ' + VERSION + ').</p>') if EN else ('<p>Maiikling sagot na hakbang-hakbang, isang gawain bawat isa, may picture ng screen. Sinubukan sa apps ang bawat hakbang (version ' + VERSION + ').</p>')
    tocs = []
    for app in ('awitan', 'presenter', 'pangaral'):
        items = [x for x in ALL if x[0] == app]
        aid = 'app-' + app
        body += f'<h2 id="{aid}">{NAMES[app][0 if EN else 1]}</h2><ul class="howto-list">' + ''.join(f'<li><a href="{pre}{s}/">{(h if EN else th)}</a></li>' for _, s, h, th, d, td in items) + '</ul>'
        tocs.append((aid, NAMES[app][0 if EN else 1][2:]))
    body += ('<p>Looking for the bigger picture? Start with <a href="/guides/en/worship-service-suite/">the Worship Service Suite guide</a> or the <a href="/guides/en/awitan-faq/">FAQ</a>.</p>' if EN else
             '<p>Hanap ang buong larawan? Magsimula sa <a href="/guides/worship-service-suite/">gabay sa Worship Service Suite</a> o sa <a href="/guides/awitan-faq/">FAQ</a>.</p>')
    page('how-to',
         'How-To Guides for Awitan, Awitan Presenter and Pangaral · Step by Step' if EN else 'How-To Guides para sa Awitan, Awitan Presenter at Pangaral · Hakbang-hakbang',
         'Step-by-step guides for one task each: add songs, make a lineup, send it to the group chat, show announcements, Bible verses and videos on the TV, and make sermon slides.' if EN else
         'Hakbang-hakbang na gabay, isang gawain bawat isa: magdagdag ng songs, gumawa ng lineup, ipadala sa group chat, magpakita ng announcements, Bible verses at videos sa TV, at gumawa ng sermon slides.',
         'How-to guides' if EN else 'How-to guides',
         'One task, a few steps, and a picture of the screen.' if EN else 'Isang gawain, ilang hakbang, at picture ng screen.',
         ('Guides · Worship Service Suite · Version ' if EN else 'Gabay · Worship Service Suite · Version ') + VERSION,
         tocs, body, [], lang=lang, ser=cta(EN))
print('how-to guides ok:', len(ALL))
