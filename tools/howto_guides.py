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
        appname = {'awitan': 'Awitan', 'presenter': 'Awitan Presenter', 'pangaral': 'Pangaral', 'takda': 'Takda + Awitan'}[app]
        small = ('How-to · ' if EN else 'Paano · ') + appname + ' · ' + ('Version ' if EN else 'Version ') + VERSION
        page(slug, d['title'], d['desc'], d['h1'], d['lead'], small, tocs, body, d.get('faq', []), lang=lang,
             ser=cta(EN, {'awitan': 'suite', 'presenter': 'presenter', 'pangaral': 'pangaral', 'takda': 'takda'}[app]),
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
        f'Choose the {U("Version")} (BSB, KJV, MSB, WEB, Ang Biblia 1905 or Ang Salita ng Diyos) and {U("Verses per slide")}.',
        f'Click {U("Show verses")}, click the first slide, then {U("▶ Show on TV")}. {U("Next ▶")} goes to the next verses.'],
 after='''<ul><li>The first time a version is used, it downloads once (about 1.2 MB). After that it works without internet.</li>
<li>The verses you showed are kept under Recent, so you can show them again with one click.</li>
<li>For the verses of the sermon, use <a href="/guides/en/sermon-verse-slides/">Pangaral</a>: it finds every verse in the sermon and sends the slides to the lineup.</li></ul>''',
 faq=[('Can I show NKJV or NIV?','These versions are copyrighted and not built in. In Pangaral you can put them on slides by typing the verse in italics in your sermon. See <a href="/guides/en/nkjv-verse-slides/">How to make NKJV verse slides</a>.'),
      ('Which Tagalog Bible is it?','Ang Biblia (1905), which is in the public domain.')],
 rel=[('/guides/en/sermon-verse-slides/','How to make Bible verse slides for the Sunday service'),('/guides/en/church-tv-lyrics/','How to put lyrics on the church TV')]),
dict(
 title='Paano Ipakita ang Bible Verse sa TV ng Church (English o Tagalog) · Awitan Presenter',
 desc='I-type ang reference gaya ng John 3:16 o Juan 3:16 at ipakita sa TV ng church ang verses sa BSB, KJV, MSB, WEB, Ang Biblia 1905 o Ang Salita ng Diyos.',
 h1='Paano ipakita ang Bible verse sa TV ng church',
 lead='I-type ang reference sa English o Tagalog, at handa na ang verses para sa TV.',
 cap='Ang Bible tab: nahanap at ipinakita sa TV ang “Juan 3:16-17”.',
 steps=[f'Sa Awitan Presenter, buksan ang {U("Bible")} tab.',
        f'I-type ang reference sa {U("Bible verses")}, sa English o Tagalog: John 3:16-17, Juan 3:16, Awit 23.',
        f'Piliin ang {U("Version")} (BSB, KJV, MSB, WEB, Ang Biblia 1905 o Ang Salita ng Diyos) at ang {U("Verses bawat slide")}.',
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
        f'In Pangaral, upload or paste the sermon and click {U("Make the slides")}. Check the list.',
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
        f'Sa Pangaral, i-upload o i-paste ang sermon at i-click ang {U("Gawin ang slides")}. Suriin ang listahan.',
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
        f'Upload the sermon in Pangaral (or copy everything and paste it). In step 3, {U("Verses on the slides")}, choose {U("The English verses in my sermon")}.',
        f'Click {U("Find the verses")}. The verse shows as “Italic text from your sermon (NKJV)” and its slide uses your words.',
        'Under “Your own Bible version (NKJV and others)”, check the version name and copyright line. For NKJV it is filled in for you, and it shows on the last slide.'],
 after='''<ul><li><b>Forgot a verse?</b> In the verse list, tap “Use my own text (NKJV and other versions)” under a verse and paste it there.</li>
<li>Verses without italics come from the built-in version you choose (BSB, KJV, MSB, WEB, Ang Biblia 1905 or Ang Salita ng Diyos).</li>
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
        f'I-upload ang sermon sa Pangaral (o kopyahin lahat at i-paste). Sa step 3, {U("Verses sa slides")}, piliin ang {U("Ang English verses sa sermon ko")}.',
        f'I-click ang {U("Hanapin ang verses")}. Lalabas ang verse bilang text na naka-italic mula sa sermon (NKJV), at ang salita mo ang gagamitin ng slide nito.',
        'Sa “Sarili mong Bible version (NKJV at iba pa)”, suriin ang pangalan ng version at ang copyright line. Para sa NKJV, nakalagay na ito, at lalabas sa huling slide.'],
 after='''<ul><li><b>May nakalimutang verse?</b> Sa listahan ng verses, i-tap ang “Gamitin ang sarili kong text” sa ilalim ng verse at i-paste ito roon.</li>
<li>Ang verses na walang italic ay kukunin sa built-in version na pipiliin mo (BSB, KJV, MSB, WEB, Ang Biblia 1905 o Ang Salita ng Diyos).</li>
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
 cap='Teacher: “1. God is faithful” stays on top while Lamentations 3:22-23 shows below.',
 steps=['In your lesson (Word or Google Docs), write each header in bold with a bigger font size, or use Word’s Heading styles.',
        f'Open Pangaral and choose {U("Teacher")} at the top.',
        f'Upload the lesson (or paste it) and click {U("Make the slides")}.',
        'Each header gets its own slide, then stays at the top, smaller, while the points and verses under it show one by one. The next header replaces it.',
        f'Click {U("Present")}, or download PowerPoint or PDF.'],
 after='''<ul><li>For a sermon with main points, choose “Preacher” instead: bold main points get their own big slides between the verses.</li>
<li>Pictures, lists and tables in your Word file become slides too: a picture with its caption, a bulleted or numbered list (tick “Show list points one at a time” to reveal them one by one), and a table with its first row as the header.</li>
<li>The rest of your text becomes speaker notes. They show under the preview while the slides are on the TV, with what comes next and a timer, and in the PowerPoint download.</li>
<li>For a class with no Bible verses, like science or history, untick “Find Bible verses”.</li>
<li>Verses can be in English or Tagalog references: John 3:16, Juan 3:16, Awit 23.</li></ul>''',
 faq=[('My headers are not found. Why?','Headers must be bold and bigger than the rest of the text, or use Word’s Heading styles. Plain bold text of the same size counts as a main point.'),
      ('Can I send these slides to Awitan Presenter?','Yes, the same way as sermon slides. See <a href="/guides/en/send-sermon-slides-to-presenter/">How to send sermon slides to the Presenter</a>.')],
 rel=[('/guides/en/sermon-slides-powerpoint/','How to make sermon slides in PowerPoint for free'),('/guides/en/present-sermon-slides-clicker/','How to present the slides with a clicker')]),
dict(
 title='Paano Gumawa ng Slides para sa Bible Class o Lecture na Nasa Itaas ang Header · Pangaral',
 desc='Para sa Bible class at lectures: may sariling slide ang bawat header ng aralin, tapos nananatili ito sa itaas habang isa-isang lumalabas ang points at verses sa ilalim.',
 h1='Paano gumawa ng Bible class slides na nasa itaas ang header',
 lead='Nananatili sa itaas ng screen ang bawat header ng aralin habang lumalabas sa ilalim ang points at verses nito, kaya hindi naliligaw ang klase.',
 cap='Teacher: nasa itaas ang “1. God is faithful” habang nasa ilalim ang Lamentations 3:22-23.',
 steps=['Sa aralin mo (Word o Google Docs), isulat ang bawat header nang bold at mas malaking font size, o gamitin ang Heading styles ng Word.',
        f'Buksan ang Pangaral at piliin ang {U("Teacher")} sa itaas.',
        f'I-upload ang aralin (o i-paste) at i-click ang {U("Gawin ang slides")}.',
        'May sariling slide ang bawat header, tapos mananatili ito sa itaas, mas maliit, habang isa-isang lumalabas ang points at verses sa ilalim nito. Papalitan ito ng susunod na header.',
        f'I-click ang {U("Ipakita")}, o i-download ang PowerPoint o PDF.'],
 after='''<ul><li>Para sa sermon na may main points, piliin ang “Preacher”: may sariling malaking slide ang naka-bold na main points sa pagitan ng verses.</li>
<li>Nagiging slides din ang pictures, lists at tables sa Word file mo: ang picture kasama ang caption, ang bulleted o numbered list (i-tsek ang “Isa-isang ipakita ang points ng list” para isa-isang lumabas), at ang table na header ang unang row.</li>
<li>Ang natitirang text mo ay magiging speaker notes. Makikita mo ito sa ilalim ng preview habang nasa TV ang slides, kasama ang susunod na slide at timer, at sa PowerPoint na ida-download.</li>
<li>Para sa class na walang Bible verses, gaya ng science o history, alisin ang tsek sa “Hanapin ang Bible verses”.</li>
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
 cap2='Step 3, Slides: choose which verses go on the slides.',
 steps=[f'In Pangaral, upload or paste the sermon and click {U("Make the slides")}.',
        f'In step 3, {U("Verses on the slides")}, choose {U("English, with Tagalog below")}.',
        f'Under {U("English version")}, pick KJV or the Berean Standard Bible. Using NKJV or NIV in italics in your sermon? Choose {U("The English verses in my sermon, with Tagalog below")} instead.',
        'Every verse slide now shows the English with the Tagalog smaller below. Present it or download it.'],
 after='''<ul><li>Built in: KJV, the Berean Standard Bible (modern English) and Ang Biblia 1905 (Tagalog). Ang Biblia can go under the English, or the English under Ang Biblia (choose “Tagalog, with English below”).</li>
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
 cap2='Step 3, Slides: piliin kung aling verses ang ilalagay sa slides.',
 steps=[f'Sa Pangaral, i-upload o i-paste ang sermon at i-click ang {U("Gawin ang slides")}.',
        f'Sa step 3, {U("Verses sa slides")}, piliin ang {U("English, may Tagalog sa ilalim")}.',
        f'Sa {U("English version")}, piliin ang KJV o ang Berean Standard Bible. May NKJV o NIV na naka-italic sa sermon mo? Piliin na lang ang {U("Ang English verses sa sermon ko, may Tagalog sa ilalim")}.',
        'Nasa bawat verse slide na ang English, at mas maliit ang Tagalog sa ilalim. Ipakita o i-download ito.'],
 after='''<ul><li>Kasama na: Berean Standard Bible (modernong English), KJV, MSB, WEB, at sa Tagalog ang Ang Biblia 1905 at Ang Salita ng Diyos. Puwedeng nasa ilalim ng English ang Ang Biblia, o nasa ilalim ng Ang Biblia ang English (piliin ang “Tagalog, may English sa ilalim”).</li>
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

# ============================== THE REST ==============================
guide('awitan', 'simple-full-mode-settings', 'simple-full-mode-settings', dict(
 title='Simple and Full Mode, Theme, Font and Language in Awitan · How-To',
 desc='Switch Awitan between Simple mode (fewer buttons) and Full mode (every tool), and choose the language, light or dark theme and the font of the songs.',
 h1='How to switch Simple and Full mode, and change the theme and font',
 lead='Simple mode keeps only the buttons most people need. Full mode shows every tool. Both have the same songs.',
 cap='The ⋯ menu at the top right: Switch to Full mode, Settings, backup and sharing.',
 cap2='Settings: mode, language, theme and the font of the songs.',
 steps=[f'Tap {U("⋯")} at the top right.',
        f'Tap {U("Switch to Full mode")}. The song ⋯ menu now also has {U("Duplicate")}, {U("Download ChordPro")} and {U("Copy chord chart")}. To go back, tap {U("Switch to Simple mode")}.',
        f'For more choices, tap {U("Settings")} in the same menu.',
        f'Choose the {U("Mode")}, the {U("Language")} (English or Tagalog), the {U("Theme")} ({U("Same as device")}, {U("Light")} or {U("Dark")}) and the {U("Font")} of the songs.'],
 after='''<ul><li><b>Settings stay on this phone.</b> Each member chooses their own; it does not change anything for the team.</li>
<li><b>For older eyes</b> or a dim stage, try the font Source Sans (clean, very easy to read) and the Dark theme.</li>
<li>Oswald (narrow) fits more words on a line, which helps on small phones.</li></ul>''',
 faq=[('Does Simple mode hide any songs?','No. Simple and Full mode show the same songs and lineups. Simple mode only hides the tools most people do not use.'),
      ('Will my settings change the church TV?','No. The look of the TV is set in Awitan Presenter, under 🎨 Look.')],
 rel=[('/guides/en/duplicate-song-copy-lyrics-chordpro/','How to duplicate a song, copy the lyrics or download ChordPro'),('/guides/en/church-tv-look-and-logo/','How to change the look of the TV')]),
dict(
 title='Simple at Full Mode, Theme, Font at Wika sa Awitan · How-To',
 desc='Ilipat ang Awitan sa Simple mode (kaunting buttons) o Full mode (lahat ng tools), at piliin ang wika, maliwanag o madilim na theme at ang font ng songs.',
 h1='Paano lumipat sa Simple at Full mode, at palitan ang theme at font',
 lead='Sa Simple mode, nandoon lang ang buttons na kailangan ng karamihan. Sa Full mode, nandoon ang lahat ng tools. Pareho ang songs ng dalawa.',
 cap='Ang ⋯ menu sa kanang itaas: Lumipat sa Full mode, Settings, backup at pag-share.',
 cap2='Settings: mode, wika, theme at font ng songs.',
 steps=[f'I-tap ang {U("⋯")} sa kanang itaas.',
        f'I-tap ang {U("Lumipat sa Full mode")}. Madadagdagan ang song ⋯ menu ng {U("Gumawa ng kopya")}, {U("I-download bilang ChordPro")} at {U("Kopyahin ang chord chart")}. Para bumalik, i-tap ang {U("Lumipat sa Simple mode")}.',
        f'Para sa iba pang pagpipilian, i-tap ang {U("Settings")} sa parehong menu.',
        f'Piliin ang {U("Mode")}, ang {U("Wika")} (English o Tagalog), ang {U("Theme")} ({U("Kapareho ng device")}, {U("Maliwanag")} o {U("Madilim")}) at ang {U("Font")} ng songs.'],
 after='''<ul><li><b>Nasa phone na ito lang ang settings.</b> Kanya-kanyang pili ang bawat member; walang nababago para sa team.</li>
<li><b>Para sa may edad na</b> o madilim na stage, subukan ang font na Source Sans (clean, very easy to read) at ang Madilim na theme.</li>
<li>Mas maraming salita sa isang line ang kasya sa Oswald (narrow), kaya bagay ito sa maliliit na phone.</li></ul>''',
 faq=[('May itinatago bang songs ang Simple mode?','Wala. Pareho ang songs at lineups sa Simple at Full mode. Itinatago lang ng Simple mode ang tools na hindi ginagamit ng karamihan.'),
      ('Mababago ba ng settings ko ang TV ng church?','Hindi. Sa Awitan Presenter itinatakda ang itsura ng TV, sa 🎨 Itsura.')],
 rel=[('/guides/duplicate-song-copy-lyrics-chordpro/','Paano gumawa ng kopya ng song, kopyahin ang lyrics o i-download ang ChordPro'),('/guides/church-tv-look-and-logo/','Paano baguhin ang itsura ng TV')]),
 img2='simple-full-mode-settings-settings')

guide('awitan', 'song-order-sections', 'song-order-sections', dict(
 title='How to Set the Song Order (Verse, Chorus, Bridge) in Awitan · How-To',
 desc='Choose which parts of a song are sung and in what order, like V1 C V2 C B C, without retyping the song. Skip a verse or repeat the chorus.',
 h1='How to set the song order: skip a verse or repeat the chorus',
 lead='Tell Awitan the order your team sings the song in. The song is not retyped, and everyone sees the same order.',
 cap='Order (optional): tap the parts in the order they are sung.',
 steps=[f'Open the song and tap {U("Edit")}.',
        f'Open {U("More details (capo, tempo, tags, song order, CCLI)")}.',
        f'Under {U("Order (optional)")}, tap the parts in the order you sing them: for example {U("V1")}, {U("V3")}, {U("V4")} to skip verse 2. Tap {U("C")} again to repeat the chorus; {U("Cx2")} sings it twice.',
        f'Tap {U("Save")}. The song now shows only those parts, in that order, on every phone of the team.'],
 after='''<ul><li><b>Leave the order empty</b> to show the song as written.</li>
<li>The parts come from the part names in the song (Verse 1, Chorus, Bridge). If a part is missing from the buttons, give it a name on its own line in the song.</li>
<li>Awitan Presenter follows the same order on the church TV.</li></ul>''',
 faq=[('Can I use a different order for one Sunday only?','The order is saved with the song. For a one-time change, change it before the service and clear it afterwards.'),
      ('Do I need to type the chorus again to repeat it?','No. Type it once in the song, then tap C in the order as many times as it is sung.')],
 rel=[('/guides/en/add-song-with-chords/','How to add a song with chords'),('/guides/en/start-worship-singers-musicians/','How to start worship for singers and musicians')]),
dict(
 title='Paano Itakda ang Ayos ng Song (Verse, Chorus, Bridge) sa Awitan · How-To',
 desc='Piliin kung aling bahagi ng song ang kakantahin at sa anong ayos, gaya ng V1 C V2 C B C, nang hindi tina-type ulit ang song. Laktawan ang verse o ulitin ang chorus.',
 h1='Paano itakda ang ayos ng song: laktawan ang verse o ulitin ang chorus',
 lead='Sabihin sa Awitan kung paano kinakanta ng team ang song. Hindi na kailangang i-type ulit, at pareho ang ayos na nakikita ng lahat.',
 cap='Ayos ng song (optional): i-tap ang bahagi ayon sa pagkakakanta.',
 steps=[f'Buksan ang song at i-tap ang {U("I-edit")}.',
        f'Buksan ang {U("Iba pang detalye (capo, tempo, tags, ayos ng song, CCLI)")}.',
        f'Sa {U("Ayos ng song (optional)")}, i-tap ang bahagi ayon sa pagkakakanta: halimbawa {U("V1")}, {U("V3")}, {U("V4")} para laktawan ang verse 2. I-tap ulit ang {U("C")} para ulitin ang chorus; dalawang beses kinakanta ang {U("Cx2")}.',
        f'I-tap ang {U("I-save")}. Ipapakita na ng song ang bahaging iyon lang, sa ayos na iyon, sa bawat phone ng team.'],
 after='''<ul><li><b>Iwanang blangko ang ayos</b> para ipakita ang song kung paano ito isinulat.</li>
<li>Galing ang bahagi sa pangalan ng bahagi sa song (Verse 1, Chorus, Bridge). Kung wala sa buttons ang isang bahagi, lagyan ito ng pangalan sa sariling linya sa song.</li>
<li>Sinusunod din ng Awitan Presenter ang parehong ayos sa TV ng church.</li></ul>''',
 faq=[('Puwede bang ibang ayos para sa isang Linggo lang?','Naka-save ang ayos kasama ng song. Para sa isang beses lang, palitan ito bago ang service at burahin pagkatapos.'),
      ('Kailangan bang i-type ulit ang chorus para ulitin?','Hindi. I-type ito nang minsan sa song, tapos i-tap ang C sa ayos nang kung ilang beses ito kinakanta.')],
 rel=[('/guides/add-song-with-chords/','Paano magdagdag ng song na may chords'),('/guides/start-worship-singers-musicians/','Paano simulan ang worship para sa singers at musicians')]))

guide('awitan', 'share-song-link', 'share-song-link', dict(
 title='How to Share One Song as a Link from Awitan · How-To',
 desc='Send one song with its chords to a musician, another church or a group chat. They open it in the browser and can add it to their own Awitan.',
 h1='How to share one song as a link',
 lead='Send a single song, with its chords, to anyone. They open the link and can add the song to their own Awitan.',
 cap='Share this song: copy the link, share it, open it or show a QR code.',
 steps=[f'Open the song and tap {U("⋯")} at the top.',
        f'Tap {U("🔗 Share this song")}.',
        f'Tap {U("Copy")} and paste the link in Messenger or Viber, or tap {U("Share")}. {U("QR code")} shows a code to scan from your phone.',
        'The person who opens the link sees the song with its chords and can tap to add it to their own Awitan.'],
 after='''<ul><li><b>The link stays the same.</b> If you fix the song later, the people with the link see the fix.</li>
<li>They can only view it. To change your song, someone needs your team link.</li>
<li>To send a whole lineup instead, see <a href="/guides/en/send-lineup-to-group-chat/">how to send the lineup to the group chat</a>.</li></ul>''',
 faq=[('Does the other person need Awitan?','No. The link opens in any browser. They need Awitan only if they want to keep the song.'),
      ('Can I share a copyrighted song?','Your church decides what to share and is responsible for having the right to share it. See the <a href="/songs/terms/">Terms of Use</a>.')],
 rel=[('/guides/en/send-lineup-to-group-chat/','How to send the lineup to the group chat'),('/guides/en/share-songs-another-church/','How to share all your songs with another church')]),
dict(
 title='Paano I-share ang Isang Song bilang Link mula sa Awitan · How-To',
 desc='Ipadala ang isang song na may chords sa musician, ibang church o group chat. Bubuksan nila ito sa browser at puwede nilang idagdag sa sarili nilang Awitan.',
 h1='Paano i-share ang isang song bilang link',
 lead='Ipadala ang isang song, kasama ang chords, kahit kanino. Bubuksan nila ang link at puwede nilang idagdag ang song sa sarili nilang Awitan.',
 cap='I-share ang song: kopyahin ang link, i-share, buksan o ipakita ang QR code.',
 steps=[f'Buksan ang song at i-tap ang {U("⋯")} sa itaas.',
        f'I-tap ang {U("🔗 I-share ang song")}.',
        f'I-tap ang {U("Kopyahin")} at i-paste ang link sa Messenger o Viber, o i-tap ang {U("I-share")}. Nagpapakita ang {U("QR code")} ng code na puwedeng i-scan mula sa phone mo.',
        'Makikita ng magbubukas ng link ang song na may chords at puwede niya itong idagdag sa sarili niyang Awitan.'],
 after='''<ul><li><b>Hindi nagbabago ang link.</b> Kapag inayos mo ang song, makikita ng may link ang ayos.</li>
<li>Pagtingin lang ang puwede nila. Para mabago ang song ninyo, kailangan ng team link.</li>
<li>Para buong lineup ang ipadala, tingnan ang <a href="/guides/send-lineup-to-group-chat/">paano ipadala ang lineup sa group chat</a>.</li></ul>''',
 faq=[('Kailangan ba ng Awitan ang tatanggap?','Hindi. Bubukas ang link sa kahit anong browser. Kailangan lang nila ng Awitan kung gusto nilang itago ang song.'),
      ('Puwede bang i-share ang song na may copyright?','Ang church ninyo ang nagpapasya kung ano ang ishe-share, at responsable kayo na may karapatan kayong i-share ito. Tingnan ang <a href="/songs/terms/">Terms of Use</a>.')],
 rel=[('/guides/send-lineup-to-group-chat/','Paano ipadala ang lineup sa group chat'),('/guides/share-songs-another-church/','Paano i-share ang lahat ng songs sa ibang church')]))

guide('awitan', 'share-songs-another-church', 'share-songs-another-church', dict(
 title='How to Share All Your Songs with Another Church · Awitan',
 desc='Help a sister church or outreach get started: download one file with all your songs (no lineups, no team link) and send it. They choose which songs to add.',
 h1='How to share all your songs with another church',
 lead='Give a sister church or outreach your songs in one file. They choose which ones to add, and nothing of your team goes with it.',
 cap='Share our songs with another church: download one file to send.',
 steps=[f'Tap {U("⋯")} at the top right, then {U("Share our songs with another church")}.',
        f'Tap {U("Download songs for another church (.json)")}. (Or {U("Download as Excel (.xlsx)")} if they keep songs in a spreadsheet.)',
        'Send the file to the other church by Messenger or email.',
        f'On their side: open Awitan, tap {U("From files")} and choose the file. Songs they already have start unticked. They pick the ones they want and tap {U("Add songs")}.'],
 after='''<ul><li><b>Only songs go in the file:</b> no lineups and no team link. The other church cannot change your songs.</li>
<li>The songs become their own copies. Changes on either side do not reach the other.</li>
<li>Only share songs your church has the right to share.</li></ul>''',
 faq=[('Is this the same as a backup?','No. A backup has everything, lineups included, to restore your own team. This file has only the songs, for someone else.'),
      ('Can they also use our team instead?','Yes, if you want to share one library. Send them the worship team link. See <a href="/guides/en/awitan-team-links/">Team links</a>.')],
 rel=[('/guides/en/backup-restore-songs/','How to back up and restore your songs'),('/guides/en/share-song-link/','How to share one song as a link')]),
dict(
 title='Paano I-share ang Lahat ng Songs sa Ibang Church · Awitan',
 desc='Tulungang makapagsimula ang kapatid na church o outreach: i-download ang isang file na may lahat ng songs (walang lineups at walang team link) at ipadala. Sila ang pipili kung alin ang idadagdag.',
 h1='Paano i-share ang lahat ng songs ninyo sa ibang church',
 lead='Ibigay sa kapatid na church o outreach ang songs ninyo sa iisang file. Sila ang pipili kung alin ang idadagdag, at walang kasamang bahagi ng team ninyo.',
 cap='I-share ang songs namin sa ibang church: mag-download ng isang file na ipapadala.',
 steps=[f'I-tap ang {U("⋯")} sa kanang itaas, tapos {U("I-share ang songs namin sa ibang church")}.',
        f'I-tap ang {U("I-download ang songs para sa ibang church (.json)")}. (O {U("I-download bilang Excel (.xlsx)")} kung spreadsheet ang gamit nila.)',
        'Ipadala ang file sa ibang church sa Messenger o email.',
        f'Sa kanila: buksan ang Awitan, i-tap ang {U("Mula sa file")} at piliin ang file. Naka-untick na ang songs na mayroon na sila. Pipiliin nila ang gusto at i-tap ang {U("Idagdag ang songs")}.'],
 after='''<ul><li><b>Songs lang ang nasa file:</b> walang lineups at walang team link. Hindi mababago ng ibang church ang songs ninyo.</li>
<li>Magiging sarili nilang kopya ang songs. Hindi umaabot sa kabila ang pagbabago sa magkabilang panig.</li>
<li>I-share lang ang songs na may karapatan ang church ninyo na i-share.</li></ul>''',
 faq=[('Pareho ba ito ng backup?','Hindi. Nasa backup ang lahat, kasama ang lineups, para maibalik ang sarili ninyong team. Songs lang ang nasa file na ito, para sa iba.'),
      ('Puwede bang gamitin na lang nila ang team namin?','Oo, kung gusto ninyong iisang library lang. Ipadala ang worship team link. Tingnan ang <a href="/guides/awitan-team-links/">Team links</a>.')],
 rel=[('/guides/backup-restore-songs/','Paano mag-backup at mag-restore ng songs'),('/guides/share-song-link/','Paano i-share ang isang song bilang link')]))

guide('awitan', 'awitan-song-sheet-google-sheets', 'awitan-song-sheet-google-sheets', dict(
 title='How to Get the Awitan Library as a Google Sheet · How-To',
 desc='Get your own copy of the Awitan Library in Google Sheets, with a tab for your church’s songs, or download the free songs as a spreadsheet (.csv).',
 h1='How to get the Awitan Library as a Google Sheet',
 lead='Keep a list of the free songs, plus your church’s own songs, in Google Sheets.',
 cap='Free songs: Get the Google Sheet makes your own copy.',
 steps=[f'Open Awitan and tap {U("Free songs")}.',
        f'Tap {U("Get the Google Sheet")}. Google asks to make a copy; tap {U("Make a copy")}. The copy is yours, in your own Google Drive.',
        'The sheet has the library songs and a tab for your church’s songs. New library songs are filled in by themselves.',
        f'Prefer a file? Tap {U("Download as spreadsheet (.csv)")} instead and open it in Excel or Google Sheets.'],
 after='''<ul><li><b>Songs typed in the sheet can come back into Awitan.</b> Share the sheet as “Anyone with the link”, then in Awitan tap From files › More ways to add songs, paste the link and tap Import. Songs already in your library can be updated from the sheet.</li>
<li>To save your own songs and lineups as a spreadsheet, use ⋯ › Save a copy (backup) › Download as Excel / Google Sheets (.xlsx).</li></ul>''',
 faq=[('Do I need a Google account?','Yes, for Get the Google Sheet. The .csv download works without one.'),
      ('Will my copy change if I edit it?','Your copy is yours to edit. New library songs are still filled in, in their own tab.')],
 rel=[('/guides/en/free-hymns-with-chords/','How to add free hymns with chords'),('/guides/en/import-songs-pdf-word/','How to import songs from PDF, Word or Google Docs')]),
dict(
 title='Paano Kunin ang Awitan Library bilang Google Sheet · How-To',
 desc='Kumuha ng sariling kopya ng Awitan Library sa Google Sheets, may tab para sa songs ng church ninyo, o i-download ang free songs bilang spreadsheet (.csv).',
 h1='Paano kunin ang Awitan Library bilang Google Sheet',
 lead='Magtago ng listahan ng free songs, pati ng sariling songs ng church, sa Google Sheets.',
 cap='Free songs: gumagawa ng sariling kopya ang Kunin ang Google Sheet.',
 steps=[f'Buksan ang Awitan at i-tap ang {U("Free songs")}.',
        f'I-tap ang {U("Kunin ang Google Sheet")}. Magtatanong ang Google kung gagawa ng kopya; i-tap ang {U("Make a copy")}. Sa iyo ang kopya, nasa sarili mong Google Drive.',
        'Nasa sheet ang library songs at may tab para sa songs ng church ninyo. Kusa itong nadadagdagan ng bagong library songs.',
        f'Mas gusto ang file? I-tap na lang ang {U("I-download bilang spreadsheet (.csv)")} at buksan ito sa Excel o Google Sheets.'],
 after='''<ul><li><b>Puwedeng ibalik sa Awitan ang songs na tinype sa sheet.</b> I-share ang sheet bilang “Anyone with the link”, tapos sa Awitan i-tap ang Mula sa file › Iba pang paraan, i-paste ang link at i-tap ang I-import. Puwedeng i-update mula sa sheet ang songs na nasa library na.</li>
<li>Para i-save ang sarili ninyong songs at lineups bilang spreadsheet, gamitin ang ⋯ › Mag-save ng kopya (backup) › I-download bilang Excel / Google Sheets (.xlsx).</li></ul>''',
 faq=[('Kailangan ba ng Google account?','Oo, para sa Kunin ang Google Sheet. Gumagana ang .csv download kahit wala.'),
      ('Magbabago ba ang kopya ko kapag in-edit ko?','Sa iyo ang kopya, kaya puwede mo itong baguhin. Patuloy pa ring nadadagdagan ang bagong library songs, sa sarili nilang tab.')],
 rel=[('/guides/free-hymns-with-chords/','Paano magdagdag ng libreng hymns na may chords'),('/guides/import-songs-pdf-word/','Paano mag-import ng songs mula sa PDF, Word o Google Docs')]))

guide('awitan', 'report-problem-song', 'report-problem-song', dict(
 title='How to Report a Wrong Chord or a Problem with a Free Song · Awitan',
 desc='Found a wrong chord or word in a free song of the Awitan Library, or own the copyright of a song? Report it from the song page.',
 h1='How to report a problem with a free song',
 lead='Tell us about a wrong word or chord in the Awitan Library, or ask for a song to be taken down.',
 cap='Report a problem: choose a reason, say what is wrong and send.',
 steps=[f'Tap {U("Free songs")} and open the song.',
        f'Scroll down and tap {U("⚑ Report a problem")}.',
        f'Choose the {U("Reason")}: {U("Wrong lyrics or chords")}, {U("I own the copyright and want it removed")}, or {U("Something else")}.',
        f'Under {U("Details")}, say where the problem is, for example “Verse 2, line 3: a chord is on the wrong word”. Add {U("Your email or phone (optional, so we can reply)")}.',
        f'Tap {U("Send report")}.'],
 after='''<ul><li>Reports are for the free songs in the Awitan Library. Your church’s own songs you can fix yourself: open the song and tap Edit.</li>
<li>A copy of a library song already added to your songs does not change by itself. Fix it in your copy too.</li></ul>''',
 faq=[('Will I get a reply?','Only if you leave an email or phone number. It is optional.'),
      ('How do copyright owners ask for removal?','Choose “I own the copyright and want it removed” and say which song and how to reach you.')],
 rel=[('/guides/en/free-hymns-with-chords/','How to add free hymns with chords'),('/guides/en/awitan-faq/','Awitan FAQ')]),
dict(
 title='Paano Mag-report ng Maling Chord o Problema sa Free Song · Awitan',
 desc='May nakitang maling chord o salita sa free song ng Awitan Library, o ikaw ang may copyright ng song? I-report ito mula sa page ng song.',
 h1='Paano mag-report ng problema sa free song',
 lead='Sabihin sa amin ang maling salita o chord sa Awitan Library, o hilinging ipatanggal ang song.',
 cap='Mag-report ng problema: pumili ng dahilan, sabihin kung ano ang mali at ipadala.',
 steps=[f'I-tap ang {U("Free songs")} at buksan ang song.',
        f'Mag-scroll pababa at i-tap ang {U("⚑ Mag-report ng problema")}.',
        f'Piliin ang {U("Dahilan")}: {U("Mali ang lyrics o chords")}, {U("Ako ang may copyright at gusto kong ipatanggal ito")}, o {U("Iba pa")}.',
        f'Sa {U("Detalye")}, sabihin kung saan ang problema, halimbawa “Verse 2, line 3: mali ang puwesto ng isang chord”. Ilagay ang {U("Email o phone mo (optional, para makasagot kami)")}.',
        f'I-tap ang {U("Ipadala ang report")}.'],
 after='''<ul><li>Para sa free songs ng Awitan Library ang reports. Ang sariling songs ng church ninyo, kayo na ang makakaayos: buksan ang song at i-tap ang I-edit.</li>
<li>Hindi kusang nagbabago ang kopya ng library song na naidagdag na sa songs ninyo. Ayusin din ito sa kopya ninyo.</li></ul>''',
 faq=[('Sasagutin ba ako?','Kung mag-iiwan ka lang ng email o phone number. Optional ito.'),
      ('Paano hihilingin ng may copyright na ipatanggal ang song?','Piliin ang “Ako ang may copyright at gusto kong ipatanggal ito” at sabihin kung aling song at paano kayo makokontak.')],
 rel=[('/guides/free-hymns-with-chords/','Paano magdagdag ng libreng hymns na may chords'),('/guides/awitan-faq/','Awitan FAQ')]))

guide('awitan', 'search-filter-sort-songs', 'search-filter-sort-songs', dict(
 title='How to Search, Filter and Sort Songs by Key, Artist or Tag · Awitan',
 desc='Find a song fast: search by title, artist or a line of the lyrics, filter by key, artist or tag, and sort by title, artist, key or recently edited.',
 h1='How to search, filter and sort your songs',
 lead='Find a song even if you only remember one line of it.',
 cap='The Songs list: search, filters by key, artist and tag, and sort.',
 steps=[f'Tap {U("Songs")}.',
        f'Type in {U("Search songs, artists, lyrics")}. It finds a song by its title, its artist or any words in the lyrics.',
        f'To narrow the list, choose a key in {U("All keys")}, an artist in {U("All artists")} or a tag in {U("All tags")}.',
        f'To change the order, choose {U("Title A–Z")}, {U("Artist")}, {U("Key")} or {U("Recently edited")}.'],
 after='''<ul><li><b>Tags</b> are your own labels, like “praise”, “communion” or “Tagalog”. Add them under More details when editing a song.</li>
<li>With Title A–Z, use Jump to a letter in a long list.</li>
<li>Free songs has its own search and filters, including language.</li></ul>''',
 faq=[('Does search need the internet?','No. Search works on the songs saved on the phone, even offline.'),
      ('Why does a song show up that does not have the word in its title?','Search also looks in the lyrics, so a song with that word in a verse shows up too.')],
 rel=[('/guides/en/make-worship-lineup/','How to make a worship lineup'),('/guides/en/add-song-with-chords/','How to add a song with chords')]),
dict(
 title='Paano Maghanap, Mag-filter at Mag-sort ng Songs ayon sa Key, Artist o Tag · Awitan',
 desc='Hanapin agad ang song: maghanap ayon sa title, artist o isang linya ng lyrics, mag-filter ayon sa key, artist o tag, at mag-sort ayon sa title, artist, key o huling binago.',
 h1='Paano maghanap, mag-filter at mag-sort ng songs',
 lead='Mahanap ang song kahit isang linya lang nito ang naaalala mo.',
 cap='Ang listahan ng Songs: search, filters ayon sa key, artist at tag, at sort.',
 steps=[f'I-tap ang {U("Songs")}.',
        f'Mag-type sa {U("Hanapin ang song, artist, lyrics")}. Hahanapin nito ang song ayon sa title, artist o kahit anong salita sa lyrics.',
        f'Para paliitin ang listahan, pumili ng key sa {U("Lahat ng key")}, artist sa {U("Lahat ng artist")} o tag sa {U("Lahat ng tag")}.',
        f'Para palitan ang ayos, piliin ang {U("Title A–Z")}, {U("Artist")}, {U("Key")} o {U("Huling binago")}.'],
 after='''<ul><li><b>Ang tags</b> ay sarili ninyong label, gaya ng “praise”, “communion” o “Tagalog”. Idagdag ito sa Iba pang detalye habang ine-edit ang song.</li>
<li>Kapag Title A–Z, gamitin ang Pumunta sa letra sa mahabang listahan.</li>
<li>May sariling search at filters ang Free songs, kasama ang wika.</li></ul>''',
 faq=[('Kailangan ba ng internet sa search?','Hindi. Gumagana ang search sa songs na naka-save sa phone, kahit offline.'),
      ('Bakit may lumalabas na song na wala ang salita sa title?','Naghahanap din ang search sa lyrics, kaya lalabas din ang song na may salitang iyon sa verse.')],
 rel=[('/guides/make-worship-lineup/','Paano gumawa ng worship lineup'),('/guides/add-song-with-chords/','Paano magdagdag ng song na may chords')]))

guide('awitan', 'duplicate-song-copy-lyrics-chordpro', 'duplicate-song-copy-lyrics-chordpro', dict(
 title='How to Duplicate a Song, Copy the Lyrics or Download ChordPro · Awitan',
 desc='Make a copy of a song for another arrangement, copy only the words for a slide or bulletin, copy the chord chart, or download the song as a ChordPro file.',
 h1='How to duplicate a song, copy the lyrics or download ChordPro',
 lead='Make a second arrangement of a song, or take its words or chords somewhere else.',
 cap='The song ⋯ menu in Full mode: Copy lyrics, Copy chord chart, Download ChordPro, Duplicate.',
 steps=[f'Switch to Full mode: {U("⋯")} at the top right › {U("Switch to Full mode")}. (Copy lyrics works in Simple mode too.)',
        f'Open the song and tap {U("⋯")}.',
        f'{U("Copy lyrics")} copies the words only, without chords, ready to paste in a bulletin, slide or chat. {U("Copy chord chart")} copies the words with the chords above them.',
        f'{U("Download ChordPro")} saves a .cho file for SongBook Pro, OnSong and other chord apps.',
        f'{U("Duplicate")} makes a copy of the song and opens it in the editor. Change the title (for example “Amazing Grace (acoustic)”), the key or the order, then tap {U("Save")}.'],
 after='''<ul><li>A duplicate is a separate song. Changes to one do not change the other.</li>
<li>To send a song to a person instead of a file, use <a href="/guides/en/share-song-link/">Share this song</a>.</li>
<li>To download every song as ChordPro at once, use ⋯ › Save a copy (backup) › Download all as ChordPro (.zip).</li></ul>''',
 faq=[('Why don’t I see Duplicate or ChordPro?','They are in Full mode only. Switch from the ⋯ menu at the top right.'),
      ('When should I duplicate instead of changing the key?','Changing the key with ♭ ♯ is enough for most Sundays. Duplicate when the arrangement itself is different, like other chords or another order.')],
 rel=[('/guides/en/simple-full-mode-settings/','How to switch Simple and Full mode'),('/guides/en/print-song-sheet-pdf/','How to print a song sheet or save it as PDF')]),
dict(
 title='Paano Gumawa ng Kopya ng Song, Kopyahin ang Lyrics o I-download ang ChordPro · Awitan',
 desc='Gumawa ng kopya ng song para sa ibang areglo, kopyahin ang salita lang para sa slide o bulletin, kopyahin ang chord chart, o i-download ang song bilang ChordPro file.',
 h1='Paano gumawa ng kopya ng song, kopyahin ang lyrics o i-download ang ChordPro',
 lead='Gumawa ng pangalawang areglo ng song, o dalhin ang salita o chords nito sa ibang lugar.',
 cap='Ang song ⋯ menu sa Full mode: Kopyahin ang lyrics, Kopyahin ang chord chart, I-download bilang ChordPro, Gumawa ng kopya.',
 steps=[f'Lumipat sa Full mode: {U("⋯")} sa kanang itaas › {U("Lumipat sa Full mode")}. (Gumagana rin sa Simple mode ang Kopyahin ang lyrics.)',
        f'Buksan ang song at i-tap ang {U("⋯")}.',
        f'Kinokopya ng {U("Kopyahin ang lyrics")} ang salita lang, walang chords, handang i-paste sa bulletin, slide o chat. Kinokopya ng {U("Kopyahin ang chord chart")} ang salita kasama ang chords sa itaas nito.',
        f'Nagse-save ang {U("I-download bilang ChordPro")} ng .cho file para sa SongBook Pro, OnSong at ibang chord apps.',
        f'Gumagawa ang {U("Gumawa ng kopya")} ng kopya ng song at binubuksan ito sa editor. Palitan ang title (halimbawa “Amazing Grace (acoustic)”), ang key o ang ayos, tapos i-tap ang {U("I-save")}.'],
 after='''<ul><li>Hiwalay na song ang kopya. Hindi nagbabago ang isa kapag binago ang isa pa.</li>
<li>Para ipadala ang song sa tao sa halip na file, gamitin ang <a href="/guides/share-song-link/">I-share ang song</a>.</li>
<li>Para i-download ang lahat ng songs bilang ChordPro nang sabay, gamitin ang ⋯ › Mag-save ng kopya (backup) › I-download lahat bilang ChordPro (.zip).</li></ul>''',
 faq=[('Bakit hindi ko makita ang Gumawa ng kopya o ChordPro?','Nasa Full mode lang ang mga ito. Lumipat mula sa ⋯ menu sa kanang itaas.'),
      ('Kailan dapat gumawa ng kopya sa halip na palitan ang key?','Sapat na ang pagpalit ng key gamit ang ♭ ♯ sa karamihan ng Linggo. Gumawa ng kopya kapag iba mismo ang areglo, gaya ng ibang chords o ibang ayos.')],
 rel=[('/guides/simple-full-mode-settings/','Paano lumipat sa Simple at Full mode'),('/guides/print-song-sheet-pdf/','Paano mag-print ng song sheet o i-save bilang PDF')]))

guide('awitan', 'editor-link-card-your-name', 'editor-link-card-your-name', dict(
 title='How to Save the Editor Link Card and Put Your Name on Changes · Awitan',
 desc='Keep the editor link safe by saving it as a picture card, and set your name so the team sees who last changed a song or lineup.',
 h1='How to save the editor link card and put your name on changes',
 lead='Two small things every leader should do once: keep the editor link safe, and let the team see who changed what.',
 cap='The Team page: your name on changes, and the editor link.',
 steps=[f'Tap {U("Team")}.',
        f'Under {U("👋 Your name on changes")}, type the name your team knows you by. When you add or change a song or lineup, the team sees “Last changed by” with this name.',
        f'Under {U("Editor link (for leaders)")}, tap {U("💾 Save the editor link (card)")}. A picture of the card is saved to your phone.',
        'Keep the card where you will find it: your photos, Google Drive, or a message to yourself.'],
 after='''<ul><li><b>Why it matters:</b> the editor link controls the whole team: songs, lineups and every other link. Awitan has no accounts, so a lost editor link cannot be recovered.</li>
<li>Give the editor link only to leaders. Singers and musicians use the worship team link.</li>
<li>Your name stays on this phone. Each member sets their own.</li></ul>''',
 faq=[('What if someone else gets the editor link?','Use it to make a new worship team link and new small group links, and keep the editor link to fewer people. See <a href="/guides/en/renew-turn-off-team-link/">how to renew or turn off a team link</a>.'),
      ('Do I have to set a name?','No, but it helps the team know who to ask about a change.')],
 rel=[('/guides/en/awitan-team-links/','Team links: who gets which link'),('/guides/en/renew-turn-off-team-link/','How to renew or turn off a team link')]),
dict(
 title='Paano I-save ang Editor Link Card at Ilagay ang Pangalan Mo sa Changes · Awitan',
 desc='Ingatan ang editor link sa pag-save nito bilang picture card, at ilagay ang pangalan mo para makita ng team kung sino ang huling nagbago ng song o lineup.',
 h1='Paano i-save ang editor link card at ilagay ang pangalan mo sa changes',
 lead='Dalawang maliit na bagay na dapat gawin nang minsan ng bawat leader: ingatan ang editor link, at ipakita sa team kung sino ang nagbago ng ano.',
 cap='Ang Team page: pangalan mo sa changes, at ang editor link.',
 steps=[f'I-tap ang {U("Team")}.',
        f'Sa {U("👋 Pangalan mo sa changes")}, i-type ang pangalang kilala ka ng team. Kapag nagdagdag o nagbago ka ng song o lineup, makikita ng team ang “Huling binago ni” kasama ang pangalang ito.',
        f'Sa {U("Editor link (para sa leaders)")}, i-tap ang {U("💾 I-save ang editor link (card)")}. Mase-save sa phone mo ang picture ng card.',
        'Itago ang card kung saan mo ito mahahanap: sa photos, Google Drive, o mensahe sa sarili mo.'],
 after='''<ul><li><b>Bakit mahalaga:</b> kontrolado ng editor link ang buong team: songs, lineups at lahat ng ibang link. Walang account ang Awitan, kaya hindi na maibabalik ang nawalang editor link.</li>
<li>Ibigay lang sa leaders ang editor link. Worship team link ang gamit ng singers at musicians.</li>
<li>Nasa phone na ito lang ang pangalan mo. Kanya-kanya ang bawat member.</li></ul>''',
 faq=[('Paano kung may ibang nakakuha ng editor link?','Gamitin ito para gumawa ng bagong worship team link at bagong small group links, at bawasan ang may hawak ng editor link. Tingnan ang <a href="/guides/renew-turn-off-team-link/">paano i-renew o i-off ang team link</a>.'),
      ('Kailangan bang maglagay ng pangalan?','Hindi, pero nakakatulong ito para malaman ng team kung sino ang tatanungin tungkol sa pagbabago.')],
 rel=[('/guides/awitan-team-links/','Team links: sino ang may aling link'),('/guides/renew-turn-off-team-link/','Paano i-renew o i-off ang team link')]))

guide('awitan', 'renew-turn-off-team-link', 'renew-turn-off-team-link', dict(
 title='How to Renew or Turn Off a Team Link in Awitan · How-To',
 desc='A member left, or the link was posted where it shouldn’t be? Make a new worship team link so the old one stops working, or turn a link off.',
 h1='How to renew or turn off a team link',
 lead='When a link reaches the wrong people, make a new one. The old one stops working right away.',
 cap='Team links: Copy, Share, QR code, New link and Turn off this link.',
 steps=[f'With the editor link, tap {U("Team")} and go to {U("🔐 Team links")}.',
        f'Under {U("Worship team link")}, tap {U("New link")}.',
        f'Awitan asks: “Make a new link? The old one stops working, so send the new one.” Tap {U("OK")}.',
        f'Send the new link to the members who should keep access: tap {U("Copy")}, {U("Share")} or {U("QR code")}.',
        f'To stop a link with no replacement, tap {U("Turn off this link")} instead. People who use it lose access.'],
 after='''<ul><li><b>Songs and lineups stay.</b> Only the link changes. Phones with the new link see everything as before.</li>
<li>Only the editor link can renew or turn off links. Keep it safe; see <a href="/guides/en/editor-link-card-your-name/">how to save the editor link card</a>.</li></ul>''',
 faq=[('Will members with the old link lose songs saved on their phone?','They keep what is on the phone, but get no more changes and cannot change anything until they open the new link.'),
      ('Do members have to join again?','They just open the new link once. Their songs and lineups are there as before.')],
 rel=[('/guides/en/awitan-team-links/','Team links: who gets which link'),('/guides/en/editor-link-card-your-name/','How to save the editor link card')]),
dict(
 title='Paano I-renew o I-off ang Team Link sa Awitan · How-To',
 desc='May umalis na member, o napunta ang link sa hindi dapat? Gumawa ng bagong worship team link para hindi na gumana ang luma, o i-off ang link.',
 h1='Paano i-renew o i-off ang team link',
 lead='Kapag napunta ang link sa maling tao, gumawa ng bago. Titigil agad ang luma.',
 cap='Team links: Kopyahin, I-share, QR code, Bagong link at Patayin ang link na ito.',
 steps=[f'Gamit ang editor link, i-tap ang {U("Team")} at pumunta sa {U("🔐 Team links")}.',
        f'Sa {U("Worship team link")}, i-tap ang {U("Bagong link")}.',
        f'Magtatanong ang Awitan: “Gagawa ng bagong link? Hindi na gagana ang luma, kaya ipadala ang bago.” I-tap ang {U("OK")}.',
        f'Ipadala ang bagong link sa members na dapat may access pa: i-tap ang {U("Kopyahin")}, {U("I-share")} o {U("QR code")}.',
        f'Para patigilin ang link nang walang kapalit, i-tap na lang ang {U("Patayin ang link na ito")}. Mawawalan ng access ang gumagamit nito.'],
 after='''<ul><li><b>Nananatili ang songs at lineups.</b> Link lang ang nagbabago. Nakikita pa rin ng phones na may bagong link ang lahat.</li>
<li>Editor link lang ang makakapag-renew o makakapag-off ng links. Ingatan ito; tingnan ang <a href="/guides/editor-link-card-your-name/">paano i-save ang editor link card</a>.</li></ul>''',
 faq=[('Mawawala ba ang songs na naka-save sa phone ng may lumang link?','Mananatili ang nasa phone, pero wala nang darating na pagbabago at wala na silang mababago hangga’t hindi nila binubuksan ang bagong link.'),
      ('Kailangan bang sumali ulit ang members?','Bubuksan lang nila nang minsan ang bagong link. Nandoon pa rin ang songs at lineups gaya ng dati.')],
 rel=[('/guides/awitan-team-links/','Team links: sino ang may aling link'),('/guides/editor-link-card-your-name/','Paano i-save ang editor link card')]))

guide('awitan', 'empty-library-delete-team', 'empty-library-delete-team', dict(
 title='How to Empty the Song Library, Delete a Team or Remove It from a Phone · Awitan',
 desc='Start over with an empty library, remove a team from one phone only, or delete the whole team from the server. What each one does, and what can be undone.',
 h1='How to empty the library, delete a team or remove it from a phone',
 lead='Three buttons at the bottom of the Team page. They do very different things, so read this first.',
 cap='Remove or delete: three choices at the bottom of the Team page.',
 cap2='Empty the library: songs go to Recently deleted for 30 days.',
 steps=[f'Tap {U("Team")} and scroll to {U("Remove or delete")}.',
        f'<b>{U("Remove this team from this device")}</b> takes the team off this phone or computer only. The team and its songs stay for everyone. Open the team link again to bring it back.',
        f'<b>{U("🗑 Empty the library")}</b> moves every song to Recently deleted. The team, its links and its members stay. Tick {U("Also delete all lineups")} to clear the lineups too. You can restore the songs for 30 days.',
        f'<b>{U("⚠ Delete this team")}</b> (editor link only) deletes the team from the server: all songs, lineups, PDFs and every link. Awitan asks twice, and you type DELETE, then tap {U("Delete forever")}. This cannot be undone.'],
 after='''<ul><li><b>Before deleting, save a backup:</b> ⋯ › Save a copy (backup) › Download backup (.json).</li>
<li>Emptied by mistake? See <a href="/guides/en/restore-deleted-song/">how to restore a deleted song</a>; Restore all brings them all back.</li></ul>''',
 faq=[('A member left. Should I delete the team?','No. Renew the team link instead so their link stops working. See <a href="/guides/en/renew-turn-off-team-link/">how to renew a team link</a>.'),
      ('Can a singer delete the team?','No. Delete this team needs the editor link.')],
 rel=[('/guides/en/restore-deleted-song/','How to restore a deleted song'),('/guides/en/backup-restore-songs/','How to back up and restore your songs')]),
dict(
 title='Paano Burahin ang Laman ng Library, Burahin ang Team o Alisin Ito sa Phone · Awitan',
 desc='Magsimula ulit sa bakanteng library, alisin ang team sa isang phone lang, o burahin ang buong team sa server. Ano ang ginagawa ng bawat isa, at ano ang maibabalik.',
 h1='Paano burahin ang laman ng library, burahin ang team o alisin ito sa phone',
 lead='Tatlong button sa ibaba ng Team page. Magkakaiba ang ginagawa nila, kaya basahin muna ito.',
 cap='Alisin o burahin: tatlong pagpipilian sa ibaba ng Team page.',
 cap2='Burahin ang laman ng library: mapupunta ang songs sa Recently deleted nang 30 araw.',
 steps=[f'I-tap ang {U("Team")} at mag-scroll sa {U("Alisin o burahin")}.',
        f'Inaalis ng <b>{U("Alisin ang team sa device na ito")}</b> ang team sa phone o computer na ito lang. Mananatili ang team at ang songs para sa lahat. Buksan ulit ang team link para maibalik.',
        f'Inililipat ng <b>{U("🗑 Burahin ang laman ng library")}</b> ang lahat ng songs sa Recently deleted. Mananatili ang team, ang links at ang members. I-tsek ang {U("Burahin din ang lahat ng lineups")} para burahin din ang lineups. Puwedeng ibalik ang songs sa loob ng 30 araw.',
        f'Binubura ng <b>{U("⚠ Burahin ang team na ito")}</b> (editor link lang) ang team sa server: lahat ng songs, lineups, PDFs at lahat ng link. Dalawang beses magtatanong ang Awitan, ita-type mo ang DELETE, tapos i-tap ang {U("Burahin nang tuluyan")}. Hindi na ito maibabalik.'],
 after='''<ul><li><b>Bago magbura, mag-save ng backup:</b> ⋯ › Mag-save ng kopya (backup) › I-download ang backup (.json).</li>
<li>Nabura nang hindi sinasadya? Tingnan ang <a href="/guides/restore-deleted-song/">paano ibalik ang nabura na song</a>; ibinabalik ng Ibalik lahat ang lahat.</li></ul>''',
 faq=[('Umalis ang isang member. Buburahin ko ba ang team?','Hindi. I-renew na lang ang team link para hindi na gumana ang link niya. Tingnan ang <a href="/guides/renew-turn-off-team-link/">paano i-renew ang team link</a>.'),
      ('Kaya bang burahin ng singer ang team?','Hindi. Kailangan ng editor link sa Burahin ang team na ito.')],
 rel=[('/guides/restore-deleted-song/','Paano ibalik ang nabura na song'),('/guides/backup-restore-songs/','Paano mag-backup at mag-restore ng songs')]),
 img2='empty-library-delete-team-confirm')

guide('awitan', 'lead-group-follow-leader', 'lead-group-follow-leader', dict(
 title='How to Lead the Group: Members’ Phones Follow the Worship Leader · Awitan',
 desc='With Lead group on, every phone that follows the leader jumps to the leader’s song and part. Good for a small group, cell group or practice with no TV.',
 h1='How to lead the group so everyone’s phone follows you',
 lead='No TV? The worship leader taps the part, and every member’s phone jumps there.',
 cap='Start worship: Lead group for the leader, Follow the leader for members.',
 steps=[f'Open the lineup and tap {U("▶ Start worship")}.',
        f'The leader taps {U("📡 Lead group")}. Awitan says: “You are leading. Members with the lineup link follow your song and section.”',
        'Tap a section name (V1, C, B) to show that part to everyone. Go to the next song as usual.',
        f'Members open the lineup link, tap {U("▶ Start worship")}, then {U("Follow the leader")}. Their phones now follow the leader’s song and part. {U("Stop following")} lets them look around on their own.',
        f'When done, the leader taps {U("📡 Lead group")} again to stop.'],
 after='''<ul><li>Leading needs a team link.</li>
<li>Members need internet to follow, but only a little: just the song and part number, not the songs again.</li>
<li>With a church TV, you do not need this: members can follow the TV with its QR code. See <a href="/guides/en/phones-follow-tv-qr-code/">phones follow the TV</a>.</li></ul>''',
 faq=[('What if the leader is not leading yet?','Followers see “The leader is not leading right now.” Their phone starts following as soon as the leader taps Lead group.'),
      ('Can two people lead at once?','Use one leader per lineup, so the phones do not jump between two people.')],
 rel=[('/guides/en/start-worship-singers-musicians/','How to start worship for singers and musicians'),('/guides/en/worship-without-tv/','Worship without a TV')]),
dict(
 title='Paano I-lead ang Grupo: Sumusunod ang Phones ng Members sa Worship Leader · Awitan',
 desc='Kapag naka-on ang I-lead ang grupo, lilipat ang bawat phone na sumusunod sa leader sa song at bahaging nasa leader. Bagay sa small group, cell group o practice na walang TV.',
 h1='Paano i-lead ang grupo para sumunod sa iyo ang phone ng lahat',
 lead='Walang TV? I-tap ng worship leader ang bahagi, at lilipat doon ang phone ng bawat member.',
 cap='Simulan ang worship: I-lead ang grupo para sa leader, Sundan ang leader para sa members.',
 steps=[f'Buksan ang lineup at i-tap ang {U("▶ Simulan ang worship")}.',
        f'I-tap ng leader ang {U("📡 I-lead ang grupo")}. Sasabihin ng Awitan: “Ikaw ang nagli-lead. Susunod sa song at section mo ang members na may lineup link.”',
        'I-tap ang pangalan ng section (V1, C, B) para ipakita ang bahaging iyon sa lahat. Lumipat sa susunod na song gaya ng dati.',
        f'Bubuksan ng members ang lineup link, ita-tap ang {U("▶ Simulan ang worship")}, tapos {U("Sundan ang leader")}. Susunod na ang phones nila sa song at bahagi ng leader. Sa {U("Huwag nang sundan")}, puwede silang tumingin nang sarili nila.',
        f'Pagkatapos, i-tap ulit ng leader ang {U("📡 I-lead ang grupo")} para tumigil.'],
 after='''<ul><li>Kailangan ng team link para mag-lead.</li>
<li>Kailangan ng internet ng members para sumunod, pero kaunti lang: song at numero ng bahagi lang, hindi na ulit ang songs.</li>
<li>Kung may TV ang church, hindi na ito kailangan: puwedeng sundan ng members ang TV gamit ang QR code nito. Tingnan ang <a href="/guides/phones-follow-tv-qr-code/">sumusunod sa TV ang phones</a>.</li></ul>''',
 faq=[('Paano kung hindi pa nagli-lead ang leader?','Makikita ng sumusunod ang “Hindi nagli-lead ang leader ngayon.” Susunod agad ang phone nila kapag na-tap ng leader ang I-lead ang grupo.'),
      ('Puwede bang dalawa ang mag-lead nang sabay?','Isang leader lang bawat lineup, para hindi magpalipat-lipat ang phones sa dalawang tao.')],
 rel=[('/guides/start-worship-singers-musicians/','Paano simulan ang worship para sa singers at musicians'),('/guides/worship-without-tv/','Worship kahit walang TV')]))

guide('presenter', 'black-hide-text-church-tv', 'black-hide-text-church-tv', dict(
 title='How to Black Out the Church TV or Hide the Words · Awitan Presenter',
 desc='During prayer or preaching: make the TV black, hide only the words and keep the background, show the logo, or take everything off the TV.',
 h1='How to black out the TV or hide the words',
 lead='For prayer, an altar call or the sermon: four buttons that change the TV in one click.',
 cap='Under the TV preview: Stop, Black, Hide text and Logo.',
 cap2='Hide text: the words go, the background stays.',
 steps=[f'<b>{U("Black")}</b> (key B or the period key) makes the TV fully black. Click it or press B again to show the words.',
        f'<b>{U("Hide text")}</b> (key H) takes the words off and keeps the background picture or video. Good during prayer, when a black screen feels too sudden.',
        f'<b>{U("Logo")}</b> (key L) shows the logo screen with the church name.',
        f'<b>{U("Stop")}</b> (key X) takes everything off the TV. Esc goes back to the lyrics.'],
 after='''<ul><li>Many clickers have a button that sends B or the period key, so the speaker can black out the TV from the pulpit.</li>
<li>The phones following the TV and the livestream follow the same screen.</li>
<li>Set the logo and church name under 🎨 Look. See <a href="/guides/en/church-tv-look-and-logo/">how to add the church logo</a>.</li></ul>''',
 faq=[('Black or Hide text: which one?','Black for a clean dark room, like an altar call. Hide text when you want the background to stay, like soft prayer between songs.'),
      ('Will people on the livestream see the black screen too?','Yes. The livestream follows the TV.')],
 rel=[('/guides/en/presenter-keyboard-shortcuts-clicker/','Keyboard shortcuts and clicker for Awitan Presenter'),('/guides/en/church-tv-look-and-logo/','How to change the look of the TV and add the logo')]),
dict(
 title='Paano Padilimin ang TV ng Church o Itago ang Salita · Awitan Presenter',
 desc='Habang nananalangin o nangangaral: padilimin ang TV, itago lang ang salita at panatilihin ang background, ipakita ang logo, o alisin ang lahat sa TV.',
 h1='Paano padilimin ang TV o itago ang salita',
 lead='Para sa panalangin, altar call o sermon: apat na button na nagbabago ng TV sa isang click.',
 cap='Sa ilalim ng TV preview: Stop, Black, Itago ang text at Logo.',
 cap2='Itago ang text: mawawala ang salita, maiiwan ang background.',
 steps=[f'Ginagawang itim ng <b>{U("Black")}</b> (key B o ang period key) ang buong TV. I-click o pindutin ulit ang B para ipakita ang salita.',
        f'Inaalis ng <b>{U("Itago ang text")}</b> (key H) ang salita at iniiwan ang background na picture o video. Bagay habang nananalangin, kung masyadong biglaan ang itim na screen.',
        f'Ipinapakita ng <b>{U("Logo")}</b> (key L) ang logo screen na may pangalan ng church.',
        f'Inaalis ng <b>{U("Stop")}</b> (key X) ang lahat sa TV. Babalik sa lyrics ang Esc.'],
 after='''<ul><li>May button ang maraming clicker na nagpapadala ng B o period key, kaya kayang padilimin ng speaker ang TV mula sa pulpito.</li>
<li>Pareho ang screen na sinusundan ng phones na sumusunod sa TV at ng livestream.</li>
<li>Itakda ang logo at pangalan ng church sa 🎨 Itsura. Tingnan ang <a href="/guides/church-tv-look-and-logo/">paano idagdag ang logo ng church</a>.</li></ul>''',
 faq=[('Black o Itago ang text: alin?','Black para sa malinis at madilim na silid, gaya ng altar call. Itago ang text kapag gusto mong maiwan ang background, gaya ng tahimik na panalangin sa pagitan ng songs.'),
      ('Makikita rin ba ng nasa livestream ang itim na screen?','Oo. Sinusundan ng livestream ang TV.')],
 rel=[('/guides/presenter-keyboard-shortcuts-clicker/','Keyboard shortcuts at clicker para sa Awitan Presenter'),('/guides/church-tv-look-and-logo/','Paano baguhin ang itsura ng TV at idagdag ang logo')]),
 img2='black-hide-text-church-tv-hidden')

guide('presenter', 'presenter-keyboard-shortcuts-clicker', 'presenter-keyboard-shortcuts-clicker', dict(
 title='Keyboard Shortcuts and Clicker for Awitan Presenter · How-To',
 desc='Run the church TV from the keyboard or a presentation clicker: next and back, go to the chorus, jump to a part, black screen, hide text, logo and text size.',
 h1='Keyboard shortcuts and clicker for Awitan Presenter',
 lead='Keep your eyes on the worship leader, not the mouse. Every key, in one list.',
 cap='The help window (?) lists every key.',
 steps=[f'<b>Next slide</b> (then the next song): → , Space or PgDn. <b>Back</b>: ← or PgUp. A presentation clicker sends PgDn and PgUp, so it works with no setup.',
        '<b>C</b> goes to the chorus. <b>1 to 9</b> go to that part of the song (the small number on each slide).',
        '<b>B</b> or <b>.</b> black screen (press again to show). <b>H</b> hides the words and keeps the background. <b>L</b> logo screen. <b>Esc</b> back to the lyrics.',
        '<b>− + 0</b> make the slide on the TV smaller, bigger or normal size. Saved for that slide.',
        '<b>Space</b> on a video plays or pauses it.',
        f'Forgot a key? Click {U("?")} at the top right.'],
 after='''<ul><li>The keys also work when the TV window is the one in front. To get the mouse back from a full-screen TV window, press Esc.</li>
<li>At the last slide of a song, Next goes to the next song in the lineup.</li></ul>''',
 faq=[('Which clicker should we buy?','Any USB presentation clicker that works with PowerPoint works here, since it sends PgDn and PgUp.'),
      ('Can the preacher use the same clicker for sermon slides?','Yes. Sermon slides in the lineup move with the same keys.')],
 rel=[('/guides/en/black-hide-text-church-tv/','How to black out the TV or hide the words'),('/guides/en/present-sermon-slides-clicker/','How to present sermon slides with a clicker')]),
dict(
 title='Keyboard Shortcuts at Clicker para sa Awitan Presenter · How-To',
 desc='Patakbuhin ang TV ng church gamit ang keyboard o presentation clicker: susunod at balik, pumunta sa chorus, lumipat sa bahagi, black screen, itago ang text, logo at laki ng text.',
 h1='Keyboard shortcuts at clicker para sa Awitan Presenter',
 lead='Nasa worship leader ang mata mo, hindi sa mouse. Lahat ng key, sa iisang listahan.',
 cap='Nakalista sa help window (?) ang lahat ng key.',
 steps=[f'<b>Susunod na slide</b> (tapos susunod na song): → , Space o PgDn. <b>Balik</b>: ← o PgUp. Nagpapadala ng PgDn at PgUp ang presentation clicker, kaya gagana ito nang walang setup.',
        'Pupunta sa chorus ang <b>C</b>. Pupunta ang <b>1 hanggang 9</b> sa bahaging iyon ng song (ang maliit na numero sa bawat slide).',
        '<b>B</b> o <b>.</b> black screen (pindutin ulit para ipakita). Itinatago ng <b>H</b> ang salita at iniiwan ang background. <b>L</b> logo screen. <b>Esc</b> balik sa lyrics.',
        'Pinaliliit, pinalalaki o ibinabalik sa normal ng <b>− + 0</b> ang slide sa TV. Naka-save para sa slide na iyon.',
        'Sa video, nagpe-play o nagpo-pause ang <b>Space</b>.',
        f'Nakalimutan ang key? I-click ang {U("?")} sa kanang itaas.'],
 after='''<ul><li>Gumagana rin ang keys kapag ang TV window ang nasa harap. Para makuha ulit ang mouse mula sa full-screen na TV window, pindutin ang Esc.</li>
<li>Sa huling slide ng song, pupunta ang Susunod sa susunod na song sa lineup.</li></ul>''',
 faq=[('Anong clicker ang dapat bilhin?','Gagana rito ang kahit anong USB presentation clicker na gumagana sa PowerPoint, dahil PgDn at PgUp ang ipinapadala nito.'),
      ('Puwede bang gamitin ng mangangaral ang parehong clicker sa sermon slides?','Oo. Gumagalaw ang sermon slides sa lineup gamit ang parehong keys.')],
 rel=[('/guides/black-hide-text-church-tv/','Paano padilimin ang TV o itago ang salita'),('/guides/present-sermon-slides-clicker/','Paano ipakita ang sermon slides gamit ang clicker')]))

guide('presenter', 'slide-transitions-church-tv', 'slide-transitions-church-tv', dict(
 title='How to Change the Slide Transition: Fade, Cut or Slide · Awitan Presenter',
 desc='Choose how the church TV changes from one slide to the next: a soft fade, an instant cut or a slide, and how fast.',
 h1='How to change how slides change on the TV',
 lead='A soft fade for slow songs, an instant cut for fast ones. Choose once; it is saved on the laptop.',
 cap='Look › Slides: Change between slides and Speed.',
 steps=[f'Click {U("🎨")} (Look) at the top.',
        f'Under Slides, open {U("Change between slides")} and choose {U("Fade")}, {U("Cut (instant)")} or {U("Slide")}.',
        f'Choose the {U("Speed")}: {U("Quick")}, {U("Normal")} or {U("Slow")}.',
        f'Click {U("Done")}. The next slide on the TV uses the new transition.'],
 after='''<ul><li><b>Cut</b> is best for fast songs and for the livestream, since nothing is half-faded when the camera switches.</li>
<li>The transition is saved on this laptop, so it is ready every Sunday.</li></ul>''',
 faq=[('Does a slow fade make the words late?','A little. If the singers wait for the words, choose Quick or Cut.')],
 rel=[('/guides/en/church-tv-look-and-logo/','How to change the look of the TV'),('/guides/en/presenter-keyboard-shortcuts-clicker/','Keyboard shortcuts and clicker')]),
dict(
 title='Paano Palitan ang Paglipat ng Slides: Fade, Cut o Slide · Awitan Presenter',
 desc='Piliin kung paano lilipat ang TV ng church mula sa isang slide papunta sa susunod: dahan-dahang fade, biglaang cut o slide, at kung gaano kabilis.',
 h1='Paano palitan kung paano lumilipat ang slides sa TV',
 lead='Dahan-dahang fade para sa mabagal na songs, biglaang cut para sa mabilis. Pumili nang minsan; naka-save ito sa laptop.',
 cap='Itsura › Slides: Paglipat ng slides at Bilis.',
 steps=[f'I-click ang {U("🎨")} (Itsura) sa itaas.',
        f'Sa Slides, buksan ang {U("Paglipat ng slides")} at piliin ang {U("Fade")}, {U("Cut (biglaan)")} o {U("Slide")}.',
        f'Piliin ang {U("Bilis")}: {U("Mabilis")}, {U("Katamtaman")} o {U("Mabagal")}.',
        f'I-click ang {U("Tapos")}. Gagamitin ng susunod na slide sa TV ang bagong paglipat.'],
 after='''<ul><li><b>Cut</b> ang pinakamainam sa mabilis na songs at sa livestream, dahil walang kalahating naka-fade kapag lumipat ang camera.</li>
<li>Naka-save sa laptop na ito ang paglipat, kaya handa ito tuwing Linggo.</li></ul>''',
 faq=[('Mahuhuli ba ang salita kapag mabagal ang fade?','Kaunti. Kung naghihintay ang singers sa salita, piliin ang Mabilis o Cut.')],
 rel=[('/guides/church-tv-look-and-logo/','Paano baguhin ang itsura ng TV'),('/guides/presenter-keyboard-shortcuts-clicker/','Keyboard shortcuts at clicker')]))

guide('presenter', 'sermon-slides-library-presenter', 'sermon-slides-library-presenter', dict(
 title='How to Use the Sermon Slides Library in Awitan Presenter · How-To',
 desc='Every sermon sent from Pangaral is kept under More › Sermon slides. Add one to any lineup, show it, move it to another lineup, search or delete.',
 h1='How to use the sermon slides library',
 lead='Sermons sent from Pangaral stay in one list, ready to add to any lineup, this Sunday or next.',
 cap='More › Sermon slides: ＋ adds to a lineup, ▶ shows it, 🗑 deletes it.',
 steps=[f'In Awitan Presenter, click the {U("More")} tab, then find {U("📖 Sermon slides")}.',
        f'Click {U("＋")} next to a sermon and choose the lineup. It is added at the end; drag it to its place.',
        f'Click {U("▶")} to open it right away, or {U("🗑")} to delete it.',
        f'With many sermons, type in {U("Search sermon slides")}. Each one shows how many lineups it is in.',
        f'To move a sermon that is in the wrong lineup, click {U("⇄")} (Move to another lineup) on its row in the lineup.'],
 after='''<ul><li>Sermons get here when the preacher clicks Send to Awitan Presenter in Pangaral. See <a href="/guides/en/send-sermon-slides-to-presenter/">how to send sermon slides to Presenter</a>.</li>
<li>If the preacher changes the sermon and sends it again, the slides are updated in the lineup.</li></ul>''',
 faq=[('Does deleting a sermon remove it from Pangaral?','No. It is removed from this list and the lineups. The preacher still has it in Pangaral and can send it again.'),
      ('Can I use last year’s sermon again?','Yes. Click ＋ and add it to this Sunday’s lineup.')],
 rel=[('/guides/en/send-sermon-slides-to-presenter/','How to send sermon slides to Awitan Presenter'),('/guides/en/present-sermon-slides-clicker/','How to present sermon slides with a clicker')]),
dict(
 title='Paano Gamitin ang Library ng Sermon Slides sa Awitan Presenter · How-To',
 desc='Naitatago sa Iba pa › Sermon slides ang bawat sermon na ipinadala mula sa Pangaral. Idagdag sa kahit anong lineup, ipakita, ilipat sa ibang lineup, hanapin o burahin.',
 h1='Paano gamitin ang library ng sermon slides',
 lead='Nasa iisang listahan ang sermons na ipinadala mula sa Pangaral, handang idagdag sa kahit anong lineup, ngayong Linggo o sa susunod.',
 cap='Iba pa › Sermon slides: nagdadagdag sa lineup ang ＋, ipinapakita ng ▶, binubura ng 🗑.',
 steps=[f'Sa Awitan Presenter, i-click ang tab na {U("Iba pa")}, tapos hanapin ang {U("📖 Sermon slides")}.',
        f'I-click ang {U("＋")} sa tabi ng sermon at piliin ang lineup. Idadagdag ito sa dulo; i-drag sa tamang puwesto.',
        f'I-click ang {U("▶")} para buksan agad, o {U("🗑")} para burahin.',
        f'Kapag marami na ang sermons, mag-type sa {U("Hanapin ang sermon slides")}. Makikita sa bawat isa kung ilang lineup ito nakalagay.',
        f'Para ilipat ang sermon na nasa maling lineup, i-click ang {U("⇄")} (Ilipat sa ibang lineup) sa row nito sa lineup.'],
 after='''<ul><li>Napupunta rito ang sermons kapag na-click ng mangangaral ang Ipadala sa Awitan Presenter sa Pangaral. Tingnan ang <a href="/guides/send-sermon-slides-to-presenter/">paano ipadala ang sermon slides sa Presenter</a>.</li>
<li>Kapag binago ng mangangaral ang sermon at ipinadala ulit, maa-update ang slides sa lineup.</li></ul>''',
 faq=[('Nabubura ba ito sa Pangaral kapag binura ko rito?','Hindi. Maaalis ito sa listahang ito at sa lineups. Nasa Pangaral pa rin ito ng mangangaral at puwede niyang ipadala ulit.'),
      ('Puwede bang gamitin ulit ang sermon noong isang taon?','Oo. I-click ang ＋ at idagdag ito sa lineup ngayong Linggo.')],
 rel=[('/guides/send-sermon-slides-to-presenter/','Paano ipadala ang sermon slides sa Awitan Presenter'),('/guides/present-sermon-slides-clicker/','Paano ipakita ang sermon slides gamit ang clicker')]))

guide('presenter', 'switch-team-library-presenter', 'switch-team-library-presenter', dict(
 title='How to Add or Switch Team Libraries in Awitan Presenter · How-To',
 desc='Use one laptop for more than one team, like the main church and an outreach: add a team library with its team link and switch between them.',
 h1='How to add or switch team libraries in Awitan Presenter',
 lead='One laptop, more than one team: the main service and an outreach, or English and Tagalog services.',
 cap='The library at the top left: choose a team, or add one.',
 cap2='Add a team library: paste the team link from Awitan.',
 steps=['Click the library list at the top left, next to the Awitan Presenter name.',
        f'Choose {U("+ Add a team library…")}.',
        'Paste the team link from Awitan (Team page, worship team link). It starts with agapay.dunong.org/songs/#join=',
        f'Click {U("Add")}. The team’s songs and lineups load.',
        'To switch, choose the other team in the same list. Each team keeps its own songs and lineups.'],
 after=f'''<ul><li>A team made in Awitan on this same laptop shows up by itself.</li>
<li>{U("This laptop (Awitan)")} is the library kept on this laptop only, with no team.</li>
<li>Use the worship team link, not the editor link, for the church laptop.</li></ul>''',
 faq=[('Do I need two laptops for two services?','No. Add both teams here and switch between services.'),
      ('Does the TV look change when I switch teams?','No. The look is saved on the laptop and used for every team.')],
 rel=[('/guides/en/awitan-team-links/','Team links: who gets which link'),('/guides/en/awitan-presenter/','Awitan Presenter: lyrics on the church TV')]),
dict(
 title='Paano Magdagdag o Lumipat ng Team Library sa Awitan Presenter · How-To',
 desc='Gamitin ang isang laptop sa higit sa isang team, gaya ng main church at outreach: magdagdag ng team library gamit ang team link at lumipat-lipat sa mga ito.',
 h1='Paano magdagdag o lumipat ng team library sa Awitan Presenter',
 lead='Isang laptop, higit sa isang team: ang main service at outreach, o English at Tagalog services.',
 cap='Ang library sa kaliwang itaas: pumili ng team, o magdagdag.',
 cap2='Magdagdag ng team library: i-paste ang team link mula sa Awitan.',
 steps=['I-click ang listahan ng library sa kaliwang itaas, sa tabi ng pangalan ng Awitan Presenter.',
        f'Piliin ang {U("+ Magdagdag ng team library…")}.',
        'I-paste ang team link mula sa Awitan (Team page, worship team link). Nagsisimula ito sa agapay.dunong.org/songs/#join=',
        f'I-click ang {U("Idagdag")}. Maglo-load ang songs at lineups ng team.',
        'Para lumipat, piliin ang ibang team sa parehong listahan. May sariling songs at lineups ang bawat team.'],
 after=f'''<ul><li>Kusang lalabas ang team na ginawa sa Awitan sa laptop ding ito.</li>
<li>Ang {U("Ang laptop na ito (Awitan)")} ay library na nasa laptop na ito lang, walang team.</li>
<li>Worship team link ang gamitin sa laptop ng church, hindi ang editor link.</li></ul>''',
 faq=[('Kailangan ba ng dalawang laptop para sa dalawang service?','Hindi. Idagdag dito ang dalawang team at lumipat sa pagitan ng services.'),
      ('Nagbabago ba ang itsura ng TV kapag lumipat ng team?','Hindi. Naka-save sa laptop ang itsura at ginagamit ito sa bawat team.')],
 rel=[('/guides/awitan-team-links/','Team links: sino ang may aling link'),('/guides/awitan-presenter/','Awitan Presenter: lyrics sa TV ng church')]),
 img2='switch-team-library-presenter-add')

guide('pangaral', 'sermon-main-points-bold', 'sermon-main-points-bold', dict(
 title='How to Make Slides for Your Sermon Main Points (Bold Text) · Pangaral',
 desc='Write your main points in bold in your sermon. Pangaral makes a big slide for each one, between the verses, in the same order as your sermon.',
 h1='How to make slides for your main points',
 lead='Write the main points in bold, the way you already do. Each one gets its own big slide.',
 cap='Make slides for words in bold (main points), ticked.',
 steps=['In your sermon (Word, Google Docs or PDF), put each main point in <b>bold</b> or as a heading.',
        f'In Pangaral, make sure {U("Make slides for words in bold (main points)")} is ticked.',
        f'Upload the sermon, or paste it, then tap {U("Find the verses")}.',
        'The count shows the verses and main points found, for example “3 verses found · 2 main points”. Each main point sits between the verses in the same order as your sermon.'],
 after='''<ul><li>Untick a main point in the list to leave it out, or use ↑ ↓ to move it.</li>
<li>Bold a full phrase, not single words, so a slide has a whole point on it.</li>
<li>You can also type a main point by hand. See <a href="/guides/en/add-verse-main-point-by-hand/">how to add a verse or main point by hand</a>.</li></ul>''',
 faq=[('I bold many words for emphasis. Will they all become slides?','Yes, each bold phrase does. Untick the ones you do not want, or untick “Make slides for words in bold” and add the points by hand.'),
      ('Do headings work too?','Yes. Headings in a Word or Google Doc are read as main points.')],
 rel=[('/guides/en/sermon-verse-slides/','Pangaral: verse slides from your sermon'),('/guides/en/add-verse-main-point-by-hand/','How to add a verse or main point by hand')]),
dict(
 title='Paano Gumawa ng Slides para sa Main Points ng Sermon (Bold Text) · Pangaral',
 desc='Isulat nang naka-bold ang main points sa sermon mo. Gagawa ang Pangaral ng malaking slide para sa bawat isa, sa pagitan ng verses, sa parehong ayos ng sermon.',
 h1='Paano gumawa ng slides para sa main points mo',
 lead='Isulat nang naka-bold ang main points, gaya ng dati mong ginagawa. Magkakaroon ng sariling malaking slide ang bawat isa.',
 cap='Gumawa ng slides para sa mga salitang naka-bold (main points), naka-tsek.',
 steps=['Sa sermon mo (Word, Google Docs o PDF), gawing <b>bold</b> o heading ang bawat main point.',
        f'Sa Pangaral, siguraduhing naka-tsek ang {U("Gumawa ng slides para sa mga salitang naka-bold (main points)")}.',
        f'I-upload ang sermon, o i-paste ito, tapos i-tap ang {U("Hanapin ang verses")}.',
        'Ipapakita ng bilang ang verses at main points na nahanap, halimbawa “3 verse ang nahanap · 2 main points”. Nasa pagitan ng verses ang bawat main point, sa parehong ayos ng sermon mo.'],
 after='''<ul><li>I-untick ang main point sa listahan para hindi isama, o gamitin ang ↑ ↓ para ilipat.</li>
<li>I-bold ang buong parirala, hindi isang salita lang, para buong punto ang nasa slide.</li>
<li>Puwede ring i-type ang main point. Tingnan ang <a href="/guides/add-verse-main-point-by-hand/">paano magdagdag ng verse o main point nang mano-mano</a>.</li></ul>''',
 faq=[('Marami akong bina-bold para sa diin. Magiging slides ba lahat?','Oo, bawat naka-bold na parirala. I-untick ang ayaw mo, o i-untick ang “Gumawa ng slides para sa mga salitang naka-bold” at idagdag nang mano-mano ang points.'),
      ('Gumagana rin ba ang headings?','Oo. Binabasa bilang main points ang headings sa Word o Google Doc.')],
 rel=[('/guides/sermon-verse-slides/','Pangaral: verse slides mula sa sermon mo'),('/guides/add-verse-main-point-by-hand/','Paano magdagdag ng verse o main point nang mano-mano')]))

guide('pangaral', 'add-verse-main-point-by-hand', 'add-verse-main-point-by-hand', dict(
 title='How to Add a Bible Verse or Main Point by Hand in Pangaral · How-To',
 desc='Add a verse Pangaral did not find, or a main point you did not bold: type it in, then move it up or down or remove it.',
 h1='How to add a verse or main point by hand',
 lead='Pangaral missed a verse, or you thought of one more point? Type it in.',
 cap='Add a verse and Add a main point, below the list of verses.',
 steps=[f'Below the list in step 2, type the reference in {U("Add a verse")}, for example “Romans 8:28” or “Juan 3:16”, and tap {U("Add")}.',
        f'To add a main point, type it in {U("Add a main point")} and tap {U("Add")}.',
        f'New items go at the end. Use {U("↑")} and {U("↓")} to move them to their place, or {U("✕")} to remove one.',
        'Untick the box at the left of any verse to leave it out of the slides without removing it.'],
 after='''<ul><li>A verse range works too, like “Psalm 23:1-4”. Long passages are split over several slides.</li>
<li>Tagalog book names work, like “Juan” and “Roma”.</li>
<li>For NKJV or another version not built in, see <a href="/guides/en/nkjv-verse-slides/">NKJV verse slides</a>.</li></ul>''',
 faq=[('Why did Pangaral miss my verse?','It looks for references written like “John 3:16”. A verse written only as words, or with a typo in the book name, is missed. Add it here.'),
      ('Can I change the words of a main point?','Yes. Tap the main point in the list and type over it.')],
 rel=[('/guides/en/sermon-main-points-bold/','How to make slides for your main points'),('/guides/en/two-bible-versions-slides/','How to show two Bible versions on one slide')]),
dict(
 title='Paano Magdagdag ng Bible Verse o Main Point nang Mano-mano sa Pangaral · How-To',
 desc='Idagdag ang verse na hindi nahanap ng Pangaral, o main point na hindi mo na-bold: i-type ito, tapos iakyat, ibaba o alisin.',
 h1='Paano magdagdag ng verse o main point nang mano-mano',
 lead='May verse na hindi nahanap ng Pangaral, o may naisip kang isa pang punto? I-type ito.',
 cap='Magdagdag ng verse at Magdagdag ng main point, sa ilalim ng listahan ng verses.',
 steps=[f'Sa ilalim ng listahan sa step 2, i-type ang reference sa {U("Magdagdag ng verse")}, halimbawa “Roma 8:28” o “Juan 3:16”, at i-tap ang {U("Idagdag")}.',
        f'Para magdagdag ng main point, i-type ito sa {U("Magdagdag ng main point")} at i-tap ang {U("Idagdag")}.',
        f'Napupunta sa dulo ang bago. Gamitin ang {U("↑")} at {U("↓")} para ilipat sa tamang puwesto, o {U("✕")} para alisin.',
        'I-untick ang box sa kaliwa ng verse para hindi ito isama sa slides nang hindi inaalis.'],
 after='''<ul><li>Gumagana rin ang range ng verses, gaya ng “Mga Awit 23:1-4”. Hinahati sa ilang slide ang mahabang passage.</li>
<li>Gumagana ang Tagalog na pangalan ng aklat, gaya ng “Juan” at “Roma”.</li>
<li>Para sa NKJV o ibang version na wala rito, tingnan ang <a href="/guides/nkjv-verse-slides/">NKJV verse slides</a>.</li></ul>''',
 faq=[('Bakit hindi nahanap ng Pangaral ang verse ko?','Hinahanap nito ang reference na nakasulat gaya ng “Juan 3:16”. Hindi makikita ang verse na salita lang ang pagkakasulat, o may mali sa pangalan ng aklat. Idagdag ito rito.'),
      ('Puwede bang palitan ang salita ng main point?','Oo. I-tap ang main point sa listahan at i-type sa ibabaw nito.')],
 rel=[('/guides/sermon-main-points-bold/','Paano gumawa ng slides para sa main points mo'),('/guides/two-bible-versions-slides/','Paano magpakita ng dalawang Bible version sa isang slide')]))

guide('pangaral', 'sermon-slide-look-title-slide', 'sermon-slide-look-title-slide', dict(
 title='How to Change the Sermon Slide Look and Add a Title Slide · Pangaral',
 desc='Choose how much text goes on each slide, dark or light colors, the letters and a background picture, and add a title slide with the sermon title, preacher and date.',
 h1='How to change the slide look and add a title slide',
 lead='Make the slides fit your church: bigger letters, your colors, a background picture, and a title slide to open the sermon.',
 cap='Slide look: text on each slide, colors, letters and background.',
 cap2='Add a title slide: sermon title, preacher and date.',
 steps=[f'In step 3, open {U("Slide look")}.',
        f'Under {U("Text on each slide")}, choose {U("Less text, bigger letters")}, {U("Normal")} or {U("More text, smaller letters")}.',
        f'Pick the colors: {U("Dark background, light words")} or {U("Light background, dark words")}, and the {U("Letters")} (Classic, Clean, Bold, Book and more).',
        f'For a background picture, tap {U("Choose a picture")}. A dark layer is added so the words stay easy to read.',
        f'Tick {U("Add a title slide")} and type the {U("Sermon title")}, {U("Preacher")} and {U("Date")}. It becomes the first slide.'],
 after='''<ul><li>The preview changes as you choose, so you can see it before presenting.</li>
<li>In Awitan Presenter, the sermon can keep this look or use the same look as the songs.</li></ul>''',
 faq=[('Which text size is best for a big church?','Less text, bigger letters. The back rows can read it, and long verses are split over more slides.'),
      ('Do I have to fill in all three: title, preacher and date?','No. Fill in what you want shown.')],
 rel=[('/guides/en/sermon-slides-powerpoint/','How to download sermon slides as PowerPoint'),('/guides/en/two-bible-versions-slides/','How to show two Bible versions on one slide')]),
dict(
 title='Paano Baguhin ang Itsura ng Sermon Slides at Magdagdag ng Title Slide · Pangaral',
 desc='Piliin kung gaano karami ang text sa bawat slide, madilim o maliwanag na kulay, ang letra at background na larawan, at magdagdag ng title slide na may pamagat ng sermon, mangangaral at petsa.',
 h1='Paano baguhin ang itsura ng slides at magdagdag ng title slide',
 lead='Iangkop ang slides sa church ninyo: mas malalaking letra, sariling kulay, background na larawan, at title slide para buksan ang sermon.',
 cap='Itsura ng slides: dami ng text, kulay, letra at background.',
 cap2='Magdagdag ng title slide: pamagat ng sermon, mangangaral at petsa.',
 steps=[f'Sa step 3, buksan ang {U("Itsura ng slides")}.',
        f'Sa {U("Dami ng text sa bawat slide")}, piliin ang {U("Kaunting text, malalaking letra")}, {U("Katamtaman")} o {U("Mas maraming text, mas maliit na letra")}.',
        f'Piliin ang kulay: {U("Madilim na background, maliwanag na letra")} o {U("Maliwanag na background, madilim na letra")}, at ang {U("Letra")} (Classic, Simple, Makapal, Aklat at iba pa).',
        f'Para sa background na larawan, i-tap ang {U("Pumili ng larawan")}. May dagdag na madilim na layer para madaling basahin ang salita.',
        f'I-tsek ang {U("Magdagdag ng title slide")} at i-type ang {U("Pamagat ng sermon")}, {U("Mangangaral")} at {U("Petsa")}. Ito ang magiging unang slide.'],
 after='''<ul><li>Nagbabago ang preview habang pumipili ka, kaya makikita mo ito bago ipakita.</li>
<li>Sa Awitan Presenter, puwedeng manatili ang itsurang ito ng sermon o gamitin ang itsura ng songs.</li></ul>''',
 faq=[('Anong laki ng text ang bagay sa malaking church?','Kaunting text, malalaking letra. Mababasa ito sa likod, at hinahati sa mas maraming slide ang mahahabang verse.'),
      ('Kailangan bang punan ang tatlo: pamagat, mangangaral at petsa?','Hindi. Punan lang ang gusto mong ipakita.')],
 rel=[('/guides/sermon-slides-powerpoint/','Paano i-download ang sermon slides bilang PowerPoint'),('/guides/two-bible-versions-slides/','Paano magpakita ng dalawang Bible version sa isang slide')]),
 img2='sermon-slide-look-title-slide-title')

guide('pangaral', 'save-bibles-offline', 'save-bibles-offline', dict(
 title='How to Use Pangaral Offline and Save the Bibles (No Internet) · How-To',
 desc='Make sermon slides with no internet: open Pangaral once online, then save all 7 Bibles (BSB, KJV, MSB, WEB, Ang Biblia 1905, Ang Salita ng Diyos) for offline, about 9 MB.',
 h1='How to use Pangaral offline and save the Bibles',
 lead='No signal in the chapel or the province? Save the Bibles once, and Pangaral works with no internet.',
 cap='Use it without internet: Save all 7 Bibles for offline.',
 steps=['Open Pangaral once with internet. From then on it opens on this device even offline.',
        f'Scroll to {U("Use it without internet")} (step 4).',
        f'Tap {U("Save all 7 Bibles for offline (about 9 MB)")}.',
        'When it is done, it says “Ready offline” with the name of each Bible. You can now make slides, present and download with no internet.'],
 after='''<ul><li>Do this on Wi-Fi, once per phone or laptop.</li>
<li>Install Pangaral as an app (the button is in the same box) to open it from the home screen like any app.</li>
<li>Sending slides to Awitan Presenter needs internet, unless Presenter is on the same laptop.</li></ul>''',
 faq=[('How much space does it take?','About 9 MB for the seven Bibles.'),
      ('Do I need to save them again after an update?','No. They stay saved. Pangaral gets its own updates the next time it is opened online.')],
 rel=[('/guides/en/mobile-data/','How much mobile data do the apps use?'),('/guides/en/sermon-verse-slides/','Pangaral: verse slides from your sermon')]),
dict(
 title='Paano Gamitin ang Pangaral nang Offline at I-save ang Bibles (Walang Internet) · How-To',
 desc='Gumawa ng sermon slides kahit walang internet: buksan nang minsan ang Pangaral nang online, tapos i-save ang 7 Bible (BSB, KJV, MSB, WEB, Ang Biblia 1905, Ang Salita ng Diyos) para sa offline, mga 9 MB.',
 h1='Paano gamitin ang Pangaral nang offline at i-save ang Bibles',
 lead='Walang signal sa kapilya o sa probinsya? I-save nang minsan ang Bibles, at gagana ang Pangaral kahit walang internet.',
 cap='Gamitin kahit walang internet: I-save ang 7 Bible para sa offline.',
 steps=['Buksan nang minsan ang Pangaral nang may internet. Mula noon, bubukas na ito sa device na ito kahit offline.',
        f'Mag-scroll sa {U("Gamitin kahit walang internet")} (step 4).',
        f'I-tap ang {U("I-save ang 7 Bible para sa offline (mga 9 MB)")}.',
        'Pagkatapos, sasabihin nito ang “Handa offline” kasama ang pangalan ng bawat Bible. Puwede ka nang gumawa ng slides, magpakita at mag-download kahit walang internet.'],
 after='''<ul><li>Gawin ito sa Wi-Fi, minsan bawat phone o laptop.</li>
<li>I-install ang Pangaral bilang app (nasa parehong box ang button) para mabuksan ito mula sa home screen gaya ng ibang app.</li>
<li>Kailangan ng internet para ipadala ang slides sa Awitan Presenter, maliban kung nasa parehong laptop ang Presenter.</li></ul>''',
 faq=[('Gaano kalaking space ang kailangan?','Mga 9 MB para sa pitong Bible.'),
      ('Kailangan ko bang i-save ulit pagkatapos ng update?','Hindi. Nananatili silang naka-save. Kusang nag-a-update ang Pangaral sa susunod na buksan ito nang online.')],
 rel=[('/guides/mobile-data/','Gaano karaming mobile data ang nagagamit ng apps?'),('/guides/sermon-verse-slides/','Pangaral: verse slides mula sa sermon mo')]))

# ============================== SCHEDULE (Takda + Awitan) AND CHORD TOOLS ==============================
guide('awitan', 'who-is-serving-lineup', 'who-is-serving-lineup', dict(
 title='How to See Who Is Serving in Each Worship Lineup · Awitan + Takda',
 desc='Each Awitan lineup shows who is serving that day: speaker, worship leader, singers and musicians, straight from the Takda schedule. Copy it to the group chat in one tap.',
 h1='How to see who is serving in each lineup',
 lead='The lineup shows the songs and the people. No more checking a separate schedule picture in the group chat.',
 cap='Who is serving, inside the lineup: every role and name for that date.',
 steps=['Make the worship team schedule in Takda and save it in your Team (see <a href="/guides/en/takda-save-schedule-team/">how to save a Takda schedule in the Team</a>). This is done once, by a leader with the editor link.',
        f'In Awitan, open a lineup whose date is on the schedule. {U("🎤 Who is serving")} shows every role and name for that date.',
        f'If that date has two services (for example a morning service and an afternoon activity), tap the one this lineup is for under {U("Service:")}. The choice is kept with the lineup. A lineup named after a service shows that service by itself.',
        f'Tap {U("🎤 Copy who is serving")} (beside {U("Copy as text for Messenger")}) to paste the list in Messenger or Viber.',
        f'Leaders with the editor link also see {U("✎ Edit in Takda")}, which opens the same schedule in Takda to change a name.'],
 after='''<ul><li><b>Everyone in the team sees it:</b> the editor link, the worship team link and, if the leader allows it, small group links. Only the editor can change it, in Takda.</li>
<li><b>Changes come in by themselves.</b> When a name is changed in Takda, the lineup shows it within seconds on every phone.</li>
<li>Days off and “serve together” partners set in Takda are never shown in Awitan, only the dates, roles and names.</li>
<li>No date match? The card says no one is scheduled yet. Change the lineup date, or add the date in Takda.</li></ul>''',
 faq=[('Do I have to type the names in Awitan?','No. The names come from Takda. Awitan only shows them.'),
      ('Does it work without a Team?','Yes, on the same phone or computer: when Takda and Awitan are on one device, Awitan reads the schedule there. To show it on everyone’s phone, save the schedule in the Team.')],
 rel=[('/guides/en/my-schedule-this-is-me/','How to see only your own serving dates'),('/guides/en/full-schedule-awitan/','How to see the full worship schedule in Awitan'),('/guides/en/worship-team-schedule/','How to make a worship team schedule')]),
dict(
 title='Paano Makita Kung Sino ang Maglilingkod sa Bawat Worship Lineup · Awitan + Takda',
 desc='Ipinapakita ng bawat lineup sa Awitan kung sino ang maglilingkod sa araw na iyon: speaker, worship leader, singers at musicians, galing mismo sa Takda schedule. Kopyahin ito para sa group chat sa isang tap.',
 h1='Paano makita kung sino ang maglilingkod sa bawat lineup',
 lead='Nasa lineup na ang songs at ang mga tao. Hindi na kailangang hanapin ang picture ng schedule sa group chat.',
 cap='Sino ang maglilingkod, nasa loob ng lineup: bawat gawain at pangalan sa petsang iyon.',
 steps=['Gawin ang worship team schedule sa Takda at i-save ito sa Team ninyo (tingnan ang <a href="/guides/takda-save-schedule-team/">paano i-save ang Takda schedule sa Team</a>). Isang beses lang ito, ng leader na may editor link.',
        f'Sa Awitan, buksan ang lineup na ang petsa ay nasa schedule. Ipapakita ng {U("🎤 Sino ang maglilingkod")} ang bawat gawain at pangalan sa petsang iyon.',
        f'Kung dalawa ang service sa petsang iyon (halimbawa, service sa umaga at activity sa hapon), i-tap sa {U("Service:")} kung para saan ang lineup na ito. Naiiwan ang pili kasama ng lineup. Kapag ipinangalan ang lineup sa isang service, iyon lang ang ipapakita nito.',
        f'I-tap ang {U("🎤 Kopyahin kung sino ang maglilingkod")} (katabi ng {U("Kopyahin bilang text para sa Messenger")}) para i-paste ang listahan sa Messenger o Viber.',
        f'Makikita rin ng leaders na may editor link ang {U("✎ Baguhin sa Takda")}, na nagbubukas ng parehong schedule sa Takda para palitan ang pangalan.'],
 after='''<ul><li><b>Nakikita ito ng buong team:</b> ng editor link, ng worship team link at, kung papayagan ng leader, ng small group links. Ang editor lang ang makakapagbago nito, sa Takda.</li>
<li><b>Kusang dumarating ang mga pagbabago.</b> Kapag pinalitan ang pangalan sa Takda, lalabas ito sa lineup sa loob ng ilang segundo sa bawat phone.</li>
<li>Hindi kailanman ipinapakita sa Awitan ang days off at partners na itinakda sa Takda, petsa, gawain at pangalan lang.</li>
<li>Walang tugmang petsa? Sasabihin ng card na wala pang naka-schedule. Palitan ang petsa ng lineup, o idagdag ang petsa sa Takda.</li></ul>''',
 faq=[('Kailangan ko bang i-type ang mga pangalan sa Awitan?','Hindi. Galing sa Takda ang mga pangalan. Ipinapakita lang ito ng Awitan.'),
      ('Gumagana ba ito kahit walang Team?','Oo, sa parehong phone o computer: kapag nasa iisang device ang Takda at Awitan, doon babasahin ng Awitan ang schedule. Para makita ito sa phone ng lahat, i-save ang schedule sa Team.')],
 rel=[('/guides/my-schedule-this-is-me/','Paano makita ang sarili mong mga petsa ng paglilingkod'),('/guides/full-schedule-awitan/','Paano makita ang buong worship schedule sa Awitan'),('/guides/worship-team-schedule/','Paano gumawa ng worship team schedule')]))

guide('awitan', 'my-schedule-this-is-me', 'my-schedule-this-is-me', dict(
 title='How to See Only Your Own Serving Dates in Awitan (My Schedule) · How-To',
 desc='Pick your name once and Awitan lists the dates you serve and your role on each, highlights your name in every lineup, and links to the lineup of that day.',
 h1='How to see only your own serving dates',
 lead='Pick your name once. Awitan remembers it and shows your next dates at the top of the Lineups page.',
 cap='Pick your name: Awitan asks once, on the Lineups page.',
 cap2='My schedule: your next dates, your role on each, and Add to my calendar.',
 steps=[f'Tap {U("Lineups")}. Near the top, Awitan asks: “Are you on the worship schedule? Pick your name to see your dates.”',
        f'Choose your name from the list. If you do not serve, choose {U("I am not on the schedule")} and the question goes away.',
        f'{U("⭐ My schedule")} shows your next date in its heading, for example “next: Sun, Dec 13 (Speaker)”. Tap it to see your next dates, the service and your role, with “This week” on the nearest one. Tap a date to open the lineup of that day.',
        f'In that lineup, your name is highlighted and the card says what you do, for example “⭐ You: Speaker”.',
        f'Picked the wrong name? Use {U("Not you? Change")} under the list.'],
 after='''<ul><li>Your choice stays on this phone only. Each member picks their own name on their own phone.</li>
<li>Takda’s own “My schedule” uses the same name, so you only pick it once on that device.</li>
<li>To get your dates in Google Calendar or your phone’s calendar, tap <a href="/guides/en/add-serving-dates-calendar/">Add to my calendar</a>.</li></ul>''',
 faq=[('My name is not in the list.','The list has the names on the schedule saved in the Team. Ask your leader to add you in Takda; the list updates by itself.'),
      ('Why does it say “and 1 more in Takda”?','My schedule shows your next 6 dates. The full list is in Lineups › 📅 Full schedule.')],
 rel=[('/guides/en/who-is-serving-lineup/','How to see who is serving in each lineup'),('/guides/en/add-serving-dates-calendar/','How to add your serving dates to your calendar')]),
dict(
 title='Paano Makita ang Sarili Mong mga Petsa ng Paglilingkod sa Awitan (Schedule Ko) · How-To',
 desc='Piliin nang minsan ang pangalan mo at ililista ng Awitan ang mga petsa ng paglilingkod mo at ang gawain mo sa bawat isa, ima-highlight ang pangalan mo sa bawat lineup, at may link papunta sa lineup ng araw na iyon.',
 h1='Paano makita ang sarili mong mga petsa ng paglilingkod',
 lead='Piliin nang minsan ang pangalan mo. Tatandaan ito ng Awitan at ipapakita ang mga susunod mong petsa sa itaas ng Lineups page.',
 cap='Piliin ang pangalan mo: isang beses lang magtatanong ang Awitan, sa Lineups page.',
 cap2='Schedule ko: ang mga susunod mong petsa, ang gawain mo sa bawat isa, at Idagdag sa calendar ko.',
 steps=[f'I-tap ang {U("Lineups")}. Sa bandang itaas, magtatanong ang Awitan: “Kasama ka ba sa worship schedule? Piliin ang pangalan mo para makita ang mga petsa mo.”',
        f'Piliin ang pangalan mo sa listahan. Kung hindi ka naglilingkod, piliin ang {U("Wala ako sa schedule")} at mawawala na ang tanong.',
        f'Ipinapakita ng heading ng {U("⭐ Schedule ko")} ang susunod mong petsa, halimbawa “susunod: Lin, Dis 13 (Speaker)”. I-tap ito para makita ang mga susunod mong petsa, ang service at ang gawain mo, may “Ngayong linggo” sa pinakamalapit. I-tap ang petsa para buksan ang lineup ng araw na iyon.',
        f'Sa lineup na iyon, naka-highlight ang pangalan mo at sinasabi ng card ang gawain mo, halimbawa “⭐ Ikaw: Speaker”.',
        f'Maling pangalan ang napili? Gamitin ang {U("Hindi ikaw? Palitan")} sa ilalim ng listahan.'],
 after='''<ul><li>Nasa phone na ito lang ang pili mo. Kanya-kanyang pili ng pangalan ang bawat member sa sarili nilang phone.</li>
<li>Pareho ang pangalang ginagamit ng “Schedule ko” sa Takda, kaya isang beses mo lang ito pipiliin sa device na iyon.</li>
<li>Para makita ang mga petsa mo sa Google Calendar o sa calendar ng phone, i-tap ang <a href="/guides/add-serving-dates-calendar/">Idagdag sa calendar ko</a>.</li></ul>''',
 faq=[('Wala ang pangalan ko sa listahan.','Nasa listahan ang mga pangalan sa schedule na naka-save sa Team. Pakiusapan ang leader na idagdag ka sa Takda; kusang mag-a-update ang listahan.'),
      ('Bakit may “at 1 pa sa Takda”?','Ipinapakita ng Schedule ko ang susunod mong 6 na petsa. Nasa Lineups › 📅 Buong schedule ang buong listahan.')],
 rel=[('/guides/who-is-serving-lineup/','Paano makita kung sino ang maglilingkod sa bawat lineup'),('/guides/add-serving-dates-calendar/','Paano idagdag sa calendar ang mga petsa ng paglilingkod')]),
 img2='my-schedule-this-is-me-list')

guide('awitan', 'full-schedule-awitan', 'full-schedule-awitan', dict(
 title='How to See the Full Worship Team Schedule in Awitan · How-To',
 desc='See every coming date of the worship schedule from Takda in Awitan: all services, roles and names, past dates, only your own dates, and a copy for Messenger.',
 h1='How to see the full worship schedule in Awitan',
 lead='The whole schedule, on every member’s phone, always the latest one.',
 cap='Full schedule: each date as a card, with every role and name.',
 steps=[f'Tap {U("Lineups")}, then {U("📅 Full schedule")}.',
        f'{U("Coming dates")} shows each date from today on: every service, role and name. Events like a Christmas party show as their own card.',
        f'Tap {U("Past dates")} to look back, or {U("⭐ Only mine")} to see only the dates where your name is.',
        f'Tap {U("Open the lineup ›")} on a date to see its songs.',
        f'To send the schedule to the group chat, tap {U("📋 Copy for Messenger")} and paste it.'],
 after='''<ul><li>It is view only. To change it, a leader with the editor link opens it in Takda.</li>
<li>If the leader uses Draft and Publish in Takda, members see the schedule as it was last published.</li>
<li>Your own name is highlighted once you have picked it in <a href="/guides/en/my-schedule-this-is-me/">My schedule</a>.</li></ul>''',
 faq=[('Is this the same as the picture the leader posts?','It has the same names and dates, but it is always the latest one, and it fits a phone screen.'),
      ('It says there is no schedule from Takda yet.','The schedule has not been saved in your Team yet. Ask the leader to turn on More options › Save in Team & show in Awitan in Takda.')],
 rel=[('/guides/en/who-is-serving-lineup/','How to see who is serving in each lineup'),('/guides/en/takda-draft-publish/','Draft and Publish in Takda')]),
dict(
 title='Paano Makita ang Buong Worship Team Schedule sa Awitan · How-To',
 desc='Makita sa Awitan ang bawat darating na petsa ng worship schedule mula sa Takda: lahat ng service, gawain at pangalan, nakaraang petsa, sarili mong petsa lang, at kopya para sa Messenger.',
 h1='Paano makita ang buong worship schedule sa Awitan',
 lead='Ang buong schedule, nasa phone ng bawat member, laging ang pinakabago.',
 cap='Buong schedule: isang card bawat petsa, may bawat gawain at pangalan.',
 steps=[f'I-tap ang {U("Lineups")}, tapos {U("📅 Buong schedule")}.',
        f'Ipinapakita ng {U("Darating na petsa")} ang bawat petsa mula ngayon: bawat service, gawain at pangalan. May sariling card ang events gaya ng Christmas party.',
        f'I-tap ang {U("Nakaraang petsa")} para tingnan ang lumipas, o {U("⭐ Akin lang")} para makita lang ang mga petsang may pangalan mo.',
        f'I-tap ang {U("Buksan ang lineup ›")} sa isang petsa para makita ang songs nito.',
        f'Para ipadala ang schedule sa group chat, i-tap ang {U("📋 Kopyahin para sa Messenger")} at i-paste.'],
 after='''<ul><li>Pagtingin lang ito. Para baguhin, bubuksan ito ng leader na may editor link sa Takda.</li>
<li>Kung Draft at I-publish ang gamit ng leader sa Takda, makikita ng members ang schedule kung paano ito huling na-publish.</li>
<li>Naka-highlight ang sarili mong pangalan kapag napili mo na ito sa <a href="/guides/my-schedule-this-is-me/">Schedule ko</a>.</li></ul>''',
 faq=[('Pareho ba ito ng picture na pino-post ng leader?','Pareho ang mga pangalan at petsa, pero laging pinakabago ito, at kasya sa screen ng phone.'),
      ('Sinasabi nitong wala pang schedule mula sa Takda.','Hindi pa naka-save sa Team ninyo ang schedule. Pakiusapan ang leader na i-on ang Iba pang options › I-save sa Team at ipakita sa Awitan sa Takda.')],
 rel=[('/guides/who-is-serving-lineup/','Paano makita kung sino ang maglilingkod sa bawat lineup'),('/guides/takda-draft-publish/','Draft at I-publish sa Takda')]))

guide('awitan', 'add-serving-dates-calendar', 'add-serving-dates-calendar', dict(
 title='How to Add Your Worship Serving Dates to Google Calendar or iPhone · Awitan',
 desc='Put the dates you serve in Google Calendar, Apple Calendar or Outlook. They update by themselves when the schedule changes, with a reminder 3 days before.',
 h1='How to add your serving dates to your calendar',
 lead='Your serving dates in the calendar you already check every day, kept up to date by themselves.',
 cap='Add to my calendar: Google Calendar, Apple Calendar, a link for Outlook, or a one-time file.',
 steps=[f'Pick your name first (see <a href="/guides/en/my-schedule-this-is-me/">My schedule</a>).',
        f'Open {U("⭐ My schedule")} on the Lineups page and tap {U("📅 Add to my calendar")}.',
        f'Choose your calendar: {U("Google Calendar")}, {U("iPhone, iPad or Mac (Apple Calendar)")}, or {U("🔗 Copy the calendar link (Outlook and others)")} and paste it in your calendar app.',
        'Confirm in your calendar app. Your serving dates appear with the service and your role.'],
 after=f'''<ul><li><b>It updates by itself.</b> When the schedule changes in Takda, your calendar changes too. Calendar apps check every few hours, so a change made just now may take a while.</li>
<li><b>Reminders:</b> each date has a reminder 3 days before in Apple Calendar and Outlook. Google Calendar uses its own reminder settings.</li>
<li>{U("⬇ Download once (.ics file, does not update)")} adds the dates as they are today, with no updates.</li>
<li>Awitan does not send notifications. The calendar is how a member gets reminded, and only if they add it.</li></ul>''',
 faq=[('Does it need the internet?','Only for your calendar app to check for changes. The link has no team key in it; it only gives your dates.'),
      ('Can a leader add it for everyone?','No. Each member adds their own name to their own calendar.')],
 rel=[('/guides/en/my-schedule-this-is-me/','How to see only your own serving dates'),('/guides/en/full-schedule-awitan/','How to see the full worship schedule')]),
dict(
 title='Paano Idagdag sa Google Calendar o iPhone ang mga Petsa ng Paglilingkod · Awitan',
 desc='Ilagay ang mga petsa ng paglilingkod mo sa Google Calendar, Apple Calendar o Outlook. Kusang nag-a-update kapag nagbago ang schedule, may paalala 3 araw bago.',
 h1='Paano idagdag sa calendar ang mga petsa ng paglilingkod mo',
 lead='Ang mga petsa ng paglilingkod mo sa calendar na tinitingnan mo araw-araw, kusang napapanahon.',
 cap='Idagdag sa calendar ko: Google Calendar, Apple Calendar, link para sa Outlook, o file na isang beses lang.',
 steps=[f'Piliin muna ang pangalan mo (tingnan ang <a href="/guides/my-schedule-this-is-me/">Schedule ko</a>).',
        f'Buksan ang {U("⭐ Schedule ko")} sa Lineups page at i-tap ang {U("📅 Idagdag sa calendar ko")}.',
        f'Piliin ang calendar mo: {U("Google Calendar")}, {U("iPhone, iPad o Mac (Apple Calendar)")}, o {U("🔗 Kopyahin ang calendar link (Outlook at iba pa)")} at i-paste ito sa calendar app mo.',
        'Kumpirmahin sa calendar app mo. Lalabas ang mga petsa ng paglilingkod mo kasama ang service at gawain mo.'],
 after=f'''<ul><li><b>Kusang nag-a-update.</b> Kapag nagbago ang schedule sa Takda, magbabago rin ang calendar mo. Ilang oras bago tingnan ng calendar apps ang mga pagbabago, kaya puwedeng matagalan ang bagong pagbabago.</li>
<li><b>Paalala:</b> may paalala 3 araw bago ang bawat petsa sa Apple Calendar at Outlook. Sariling reminder settings ang gamit ng Google Calendar.</li>
<li>Idinadagdag ng {U("⬇ I-download nang isang beses (.ics file, hindi mag-a-update)")} ang mga petsa kung ano sila ngayon, walang update.</li>
<li>Hindi nagpapadala ng notifications ang Awitan. Ang calendar ang paraan para mapaalalahanan ang member, kung idadagdag lang niya ito.</li></ul>''',
 faq=[('Kailangan ba ng internet?','Para lang matingnan ng calendar app mo ang mga pagbabago. Walang team key sa link; mga petsa mo lang ang ibinibigay nito.'),
      ('Puwede bang idagdag ito ng leader para sa lahat?','Hindi. Ang bawat member ang magdadagdag ng sarili niyang pangalan sa sarili niyang calendar.')],
 rel=[('/guides/my-schedule-this-is-me/','Paano makita ang sarili mong mga petsa ng paglilingkod'),('/guides/full-schedule-awitan/','Paano makita ang buong worship schedule')]))

guide('awitan', 'announce-new-lineup', 'announce-new-lineup', dict(
 title='How to Announce a New Worship Lineup in Messenger, Viber or Email · Awitan',
 desc='Awitan writes the message for you: the event, date and time, who made it, the songs with their keys, who is serving and a link to open the lineup. Send it in one tap.',
 h1='How to announce a new lineup to the team',
 lead='One tap writes the whole announcement: songs, keys, who is serving and the link.',
 cap='Announce this lineup: choose what to include, check the message, and send.',
 steps=[f'Open the lineup and tap {U("📣 Announce")}. If you made the lineup, a reminder at the top also offers it: “New lineup ready? Let the team know in Messenger or email.”',
        f'Choose what goes in the message: {U("Songs")} (with each song’s key), {U("Who is serving")} (from the Takda schedule, if names are set) and {U("Link to open the lineup")}.',
        'Check the message and change any words you like. It starts with the lineup name, date and time, the church and who made it.',
        f'Tap {U("💬 Messenger, Viber…")} to send it with your phone’s share menu, {U("✉️ Email")} to open an email, or {U("Copy")} to paste it anywhere.'],
 after='''<ul><li><b>The link opens the lineup with each person’s own access.</b> A member who already has your team in Awitan opens it in their own Awitan, with their own link (editor, worship team or small group). Anyone else gets a view-only page with the lyrics.</li>
<li>After announcing, the lineup says “Announced” with when and by whom, so the other leaders know.</li>
<li>Changed the lineup after announcing? No need to announce again: the link always shows the latest lineup.</li></ul>''',
 faq=[('Not now: will it keep asking?','No. Tap Not now and the reminder for that lineup goes away. The 📣 Announce button stays in the lineup.'),
      ('Are the sermon and announcements in the message too?','Yes. Sermon slides and announcements in the lineup are listed with the songs, in lineup order.')],
 rel=[('/guides/en/send-lineup-to-group-chat/','How to send the lineup to your group chat'),('/guides/en/who-is-serving-lineup/','How to see who is serving in each lineup')]),
dict(
 title='Paano I-announce ang Bagong Worship Lineup sa Messenger, Viber o Email · Awitan',
 desc='Ang Awitan na ang gagawa ng message: ang event, petsa at oras, kung sino ang gumawa, ang songs kasama ang key, kung sino ang maglilingkod at link para buksan ang lineup. Ipadala sa isang tap.',
 h1='Paano i-announce sa team ang bagong lineup',
 lead='Isang tap lang, buo na ang announcement: songs, keys, sino ang maglilingkod at ang link.',
 cap='I-announce ang lineup: piliin ang isasama, tingnan ang message, at i-send.',
 steps=[f'Buksan ang lineup at i-tap ang {U("📣 I-announce")}. Kung ikaw ang gumawa ng lineup, may paalala rin sa itaas nito para dito.',
        f'Piliin ang isasama sa message: {U("Songs")} (kasama ang key ng bawat song), {U("Sino ang maglilingkod")} (mula sa Takda schedule, kung may names na) at {U("Link para buksan ang lineup")}.',
        'Tingnan ang message at baguhin ang kahit anong salita. Nagsisimula ito sa pangalan ng lineup, petsa at oras, ang church at kung sino ang gumawa.',
        f'I-tap ang {U("💬 Messenger, Viber…")} para i-send gamit ang share menu ng phone mo, {U("✉️ Email")} para magbukas ng email, o {U("Copy")} para i-paste kahit saan.'],
 after='''<ul><li><b>Binubuksan ng link ang lineup ayon sa access ng bawat tao.</b> Ang member na may team na ninyo sa Awitan ay bubuksan ito sa sarili niyang Awitan, gamit ang sarili niyang link (editor, worship team o small group). Ang iba ay makakakita ng page na pagtingin lang, may lyrics.</li>
<li>Pagka-announce, sasabihin ng lineup na na-announce na ito, kung kailan at ni sino, para alam ng ibang leaders.</li>
<li>Binago ang lineup pagka-announce? Hindi na kailangang i-announce ulit: laging ang pinakabagong lineup ang ipinapakita ng link.</li></ul>''',
 faq=[('Mamaya na: magtatanong pa ba ito ulit?','Hindi. I-tap ang Mamaya na at mawawala ang paalala para sa lineup na iyon. Nananatili sa lineup ang button na 📣 I-announce.'),
      ('Kasama rin ba sa message ang sermon at announcements?','Oo. Nakalista kasama ng songs ang sermon slides at announcements sa lineup, ayon sa ayos ng lineup.')],
 rel=[('/guides/send-lineup-to-group-chat/','Paano ipadala ang lineup sa group chat'),('/guides/who-is-serving-lineup/','Paano makita kung sino ang maglilingkod sa bawat lineup')]))

guide('awitan', 'chord-diagrams-numbers-capo', 'chord-diagrams-numbers-capo', dict(
 title='Chord Diagrams, Capo, Number Chords (1 4 5) and Key in Awitan · How-To',
 desc='Show guitar, ukulele or piano chord diagrams, use a capo and see the chord shapes to play, switch to number chords (1 4 5), and keep a new key for the whole team.',
 h1='How to use chord diagrams, capo, number chords and the song key',
 lead='The tools musicians ask for, right above the song.',
 cap='Capo 2: Awitan shows the chord shapes to play (F), with diagrams for guitar.',
 steps=[f'Open a song. In Simple mode, tap {U("More tools")}; in Full mode they are always there.',
        f'<b>Key:</b> tap {U("♭")} or {U("♯")} to change the key for you. After changing it, you can keep the new key for the whole team: open {U("⋯")} › {U("Make this the song key")}. The chords in the song are rewritten in the new key.',
        f'<b>Capo:</b> choose a fret in {U("Capo")}. The song shows the shapes to play, and the top says so, for example “Key G · Capo 2 (chord shapes in F)”.',
        f'<b>Diagrams:</b> tap {U("Diagrams")} and choose {U("Guitar")}, {U("Ukulele")} or {U("Piano")}. A diagram of every chord in the song shows above the lyrics.',
        f'<b>Number chords:</b> tap {U("1 4 5")} to show the chords as numbers of the key (the Nashville numbers), handy when the key changes at the last minute.',
        f'More: {U("A−")} {U("A+")} for text size, {U("Columns")}, {U("Chords")} to hide the chords for singers, {U("↺ Repeats as names")} to show a repeated chorus by name only, {U("▶ Auto-scroll")}, and {U("⛶")} for full screen.'],
 after='''<ul><li>These views are for your phone only, except Make this the song key, which changes the song for the team.</li>
<li>Chord color is in ⋯ › Settings.</li>
<li>In a lineup, each song can have its own key without changing the song. See <a href="/guides/en/make-worship-lineup/">how to make a lineup</a>.</li></ul>''',
 faq=[('Does the capo change the key the singers hear?','No. The song stays in its key; only the shapes you play change.'),
      ('Do the diagrams follow the capo?','Yes. With a capo, the diagrams show the shapes you play, the same as the chords in the song.')],
 rel=[('/guides/en/how-to-transpose-chords/','How to transpose chords'),('/guides/en/start-worship-singers-musicians/','How to start worship for singers and musicians')]),
dict(
 title='Chord Diagrams, Capo, Number Chords (1 4 5) at Key sa Awitan · How-To',
 desc='Ipakita ang chord diagrams para sa gitara, ukulele o piano, gumamit ng capo at makita ang chord shapes na tutugtugin, lumipat sa number chords (1 4 5), at itakda ang bagong key para sa buong team.',
 h1='Paano gamitin ang chord diagrams, capo, number chords at key ng song',
 lead='Ang tools na hinahanap ng musicians, nasa itaas mismo ng song.',
 cap='Capo 2: ipinapakita ng Awitan ang chord shapes na tutugtugin (F), may diagrams para sa gitara.',
 steps=[f'Buksan ang song. Sa Simple mode, i-tap ang {U("Iba pang tools")}; sa Full mode, laging nandoon ang mga ito.',
        f'<b>Key:</b> i-tap ang {U("♭")} o {U("♯")} para palitan ang key para sa iyo. Pagkapalit, puwede mong itakda ang bagong key para sa buong team: buksan ang {U("⋯")} › {U("Gawin itong key ng song")}. Isusulat ulit ang chords ng song sa bagong key.',
        f'<b>Capo:</b> pumili ng fret sa {U("Capo")}. Ipapakita ng song ang shapes na tutugtugin, at sinasabi ito sa itaas, halimbawa “Key G · Capo 2 (chord shapes sa F)”.',
        f'<b>Diagrams:</b> i-tap ang {U("Diagrams")} at piliin ang {U("Gitara")}, {U("Ukulele")} o {U("Piano")}. Lalabas sa itaas ng lyrics ang diagram ng bawat chord sa song.',
        f'<b>Number chords:</b> i-tap ang {U("1 4 5")} para ipakita ang chords bilang numero ng key (Nashville numbers), magagamit kapag biglang nagbago ang key.',
        f'Iba pa: {U("A−")} {U("A+")} para sa laki ng text, {U("Columns")}, {U("Chords")} para itago ang chords para sa singers, {U("↺ Pangalan lang ng inuulit")} para pangalan lang ang ipakita sa inuulit na chorus, {U("▶ Auto-scroll")}, at {U("⛶")} para sa full screen.'],
 after='''<ul><li>Para sa phone mo lang ang mga ito, maliban sa Gawin itong key ng song, na nagbabago ng song para sa team.</li>
<li>Nasa ⋯ › Settings ang kulay ng chords.</li>
<li>Sa lineup, puwedeng may sariling key ang bawat song nang hindi binabago ang song. Tingnan ang <a href="/guides/make-worship-lineup/">paano gumawa ng lineup</a>.</li></ul>''',
 faq=[('Nababago ba ng capo ang key na naririnig ng singers?','Hindi. Nananatili sa key nito ang song; ang shapes lang na tinutugtog mo ang nagbabago.'),
      ('Sinusunod ba ng diagrams ang capo?','Oo. Kapag may capo, ipinapakita ng diagrams ang shapes na tinutugtog mo, gaya ng chords sa song.')],
 rel=[('/guides/how-to-transpose-chords/','Paano mag-transpose ng chords'),('/guides/start-worship-singers-musicians/','Paano simulan ang worship para sa singers at musicians')]))

guide('takda', 'takda-save-schedule-team', 'takda-save-schedule-team', dict(
 title='How to Save a Takda Schedule in the Team and Open It on Any Device · Takda + Awitan',
 desc='Save the worship team schedule in your Awitan Team: it is kept online, opens on any phone or laptop with the editor link, and every Awitan lineup shows who is serving.',
 h1='How to save a Takda schedule in the Team and open it on any device',
 lead='Make the schedule once, keep it safe online, and let every lineup in Awitan show who is serving.',
 cap='More options › Save in Team & show in Awitan: choose your Team.',
 cap2='The badge under the schedule name says where it is saved.',
 steps=['On this phone or laptop, open your Team in Awitan with the <b>editor link</b> first. Takda uses the Team links already on the device.',
        f'In Takda, open {U("More options")} › {U("☁ Save in Team & show in Awitan")}.',
        f'Under {U("Save this schedule in")}, choose your Team. It says {U("✅ Saved in the Team")} with the time.',
        f'From now on, changes are saved by themselves. The badge under the schedule name shows {U("☁ Saved in the Team")}, {U("Saving to the Team")}, or {U("📱 Saved on this device only")} with a {U("☁ Save in Team")} button.',
        f'On another phone or laptop: open the Team in Awitan with the editor link, then in Takda tap {U("☁ Open from Team")} and choose the schedule. Changes made on either device show on the other within seconds.'],
 after=f'''<ul><li><b>Only the editor link</b> can save, open or change a schedule. Worship team and small group links only see who is serving in their lineups: dates, roles and names, never days off or partners.</li>
<li><b>Changed on two devices at once?</b> Takda asks which to keep: {U("Use the Team copy (keep mine as a separate copy)")} or {U("Use mine (replace the Team copy)")}. Nothing is lost.</li>
<li>{U("🕘 Earlier versions")} brings back an older copy. See <a href="/guides/en/takda-draft-publish/">Draft, Publish and earlier versions</a>.</li>
<li>To stop, choose {U("Off: keep it on this device only")}. It is removed from the Team and from Awitan lineups, and stays on this device.</li></ul>''',
 faq=[('Do I still need backup files?','Saving in the Team keeps a copy online, with earlier versions. A backup file (Save backup file) is still a good extra copy to keep.'),
      ('Can a worship team member open the whole schedule in Takda?','No. They see who is serving in Awitan. Opening and changing the schedule needs the editor link.')],
 rel=[('/guides/en/who-is-serving-lineup/','How to see who is serving in each lineup'),('/guides/en/takda-draft-publish/','Draft and Publish, and earlier versions'),('/guides/en/worship-team-schedule/','How to make a worship team schedule')]),
dict(
 title='Paano I-save sa Team ang Takda Schedule at Buksan Ito sa Kahit Anong Device · Takda + Awitan',
 desc='I-save ang worship team schedule sa Awitan Team ninyo: naka-save ito online, nabubuksan sa kahit anong phone o laptop na may editor link, at ipinapakita ng bawat lineup sa Awitan kung sino ang maglilingkod.',
 h1='Paano i-save sa Team ang Takda schedule at buksan ito sa kahit anong device',
 lead='Gawin nang minsan ang schedule, itago ito nang ligtas online, at ipakita sa bawat lineup sa Awitan kung sino ang maglilingkod.',
 cap='Iba pang options › I-save sa Team at ipakita sa Awitan: piliin ang Team ninyo.',
 cap2='Sinasabi ng badge sa ilalim ng pangalan ng schedule kung saan ito naka-save.',
 steps=['Sa phone o laptop na ito, buksan muna ang Team ninyo sa Awitan gamit ang <b>editor link</b>. Ginagamit ng Takda ang Team links na nasa device na.',
        f'Sa Takda, buksan ang {U("Iba pang options")} › {U("☁ I-save sa Team at ipakita sa Awitan")}.',
        f'Sa {U("I-save ang schedule na ito sa")}, piliin ang Team ninyo. Sasabihin nito ang {U("✅ Naka-save sa Team")} kasama ang oras.',
        f'Mula ngayon, kusang nase-save ang mga pagbabago. Ipinapakita ng badge sa ilalim ng pangalan ng schedule ang {U("☁ Naka-save sa Team")}, nagse-save, o {U("📱 Sa device na ito lang naka-save")} na may button na {U("☁ I-save sa Team")}.',
        f'Sa ibang phone o laptop: buksan ang Team sa Awitan gamit ang editor link, tapos sa Takda i-tap ang {U("☁ Buksan mula sa Team")} at piliin ang schedule. Lalabas sa kabilang device sa loob ng ilang segundo ang pagbabagong ginawa sa alinman.'],
 after=f'''<ul><li><b>Editor link lang</b> ang puwedeng mag-save, magbukas o magbago ng schedule. Makikita lang ng worship team at small group links kung sino ang maglilingkod sa lineups nila: petsa, gawain at pangalan, hindi kailanman ang days off o partners.</li>
<li><b>Nabago sa dalawang device nang sabay?</b> Magtatanong ang Takda kung alin ang itatabi: ang kopya sa Team (itatabi ang sa iyo bilang hiwalay na kopya) o ang sa iyo (papalitan ang kopya sa Team). Walang mawawala.</li>
<li>Ibinabalik ng {U("🕘 Mga naunang bersyon")} ang mas lumang kopya. Tingnan ang <a href="/guides/takda-draft-publish/">Draft, I-publish at naunang bersyon</a>.</li>
<li>Para itigil, piliin ang {U("Off: sa device na ito lang")}. Aalisin ito sa Team at sa Awitan lineups, at mananatili sa device na ito.</li></ul>''',
 faq=[('Kailangan ko pa ba ng backup file?','May kopya online kapag naka-save sa Team, kasama ang naunang bersyon. Magandang dagdag na kopya pa rin ang backup file (I-save ang backup file).'),
      ('Mabubuksan ba ng worship team member ang buong schedule sa Takda?','Hindi. Makikita nila sa Awitan kung sino ang maglilingkod. Kailangan ng editor link para buksan at baguhin ang schedule.')],
 rel=[('/guides/who-is-serving-lineup/','Paano makita kung sino ang maglilingkod sa bawat lineup'),('/guides/takda-draft-publish/','Draft at I-publish, at naunang bersyon'),('/guides/worship-team-schedule/','Paano gumawa ng worship team schedule')]),
 img2='takda-save-schedule-team-badge')

guide('takda', 'takda-draft-publish', 'takda-draft-publish', dict(
 title='Draft and Publish, Earlier Versions and Small Groups in Takda · Takda + Awitan',
 desc='Work on the worship schedule as a draft and publish when it is ready, bring back an earlier version, and choose whether small group links see who is serving.',
 h1='How to use Draft and Publish, earlier versions, and small group view',
 lead='Plan next month in peace: the team sees the new schedule only when you press Publish.',
 cap='Draft: a bar says the team does not see your changes yet. Press Publish when ready.',
 cap2='Earlier versions: restore an older copy of the schedule, and undo if needed.',
 steps=[f'In Takda, open {U("More options")} › {U("☁ Save in Team & show in Awitan")} (the schedule must be saved in the Team).',
        f'Under {U("When does the team see changes?")}, choose {U("Only when I press Publish (work on a draft first)")}. ({U("Right away")} is the default.)',
        f'Change the schedule as you like. Your changes are still saved in the Team, but a bar says {U("You have changes the team does not see yet.")} and the badge says {U("📝 Draft: not published yet")}.',
        f'When it is ready, press {U("Publish")}. Every lineup in Awitan, the Full schedule and members’ calendars get the new schedule.',
        f'To go back to an older copy, tap {U("🕘 Earlier versions")} and {U("Restore")} the one you want. You can undo a restore.',
        f'To keep the schedule from small group leaders, untick {U("Small group links can see who is serving")}.'],
 after='''<ul><li>The Team keeps a copy every 10 minutes of work and each time you publish, the last 30 of them. Published copies are marked 📣.</li>
<li>Members see the schedule as it was last published, even while you work on the draft.</li>
<li>With small group view off, small group lineups no longer show who is serving, and their calendar links are empty.</li></ul>''',
 faq=[('Is the draft lost if I close Takda?','No. The draft is saved in the Team. Open it again, on this device or with Open from Team on another.'),
      ('Can another editor publish my draft?','Yes. Anyone with the editor link who opens the schedule can press Publish.')],
 rel=[('/guides/en/takda-save-schedule-team/','How to save a Takda schedule in the Team'),('/guides/en/full-schedule-awitan/','How to see the full schedule in Awitan')]),
dict(
 title='Draft at I-publish, Naunang Bersyon at Small Groups sa Takda · Takda + Awitan',
 desc='Gawin muna bilang draft ang worship schedule at i-publish kapag handa na, ibalik ang naunang bersyon, at piliin kung makikita ng small group links kung sino ang maglilingkod.',
 h1='Paano gamitin ang Draft at I-publish, naunang bersyon, at small group view',
 lead='Planuhin nang payapa ang susunod na buwan: makikita lang ng team ang bagong schedule kapag pinindot mo ang I-publish.',
 cap='Draft: sinasabi ng bar na hindi pa nakikita ng team ang mga pagbabago mo. Pindutin ang I-publish kapag handa na.',
 cap2='Mga naunang bersyon: ibalik ang mas lumang kopya ng schedule, at i-undo kung kailangan.',
 steps=[f'Sa Takda, buksan ang {U("Iba pang options")} › {U("☁ I-save sa Team at ipakita sa Awitan")} (dapat naka-save sa Team ang schedule).',
        f'Sa {U("Kailan makikita ng team ang mga pagbabago?")}, piliin ang {U("Kapag pinindot ko lang ang I-publish (draft muna)")}. ({U("Agad-agad")} ang default.)',
        f'Baguhin ang schedule ayon sa gusto mo. Naka-save pa rin sa Team ang mga pagbabago, pero sasabihin ng bar na {U("May pagbabago ka na hindi pa nakikita ng team.")} at ng badge na {U("📝 Draft: hindi pa na-publish")}.',
        f'Kapag handa na, pindutin ang {U("I-publish")}. Makukuha ng bawat lineup sa Awitan, ng Buong schedule at ng calendar ng members ang bagong schedule.',
        f'Para bumalik sa mas lumang kopya, i-tap ang {U("🕘 Mga naunang bersyon")} at {U("Ibalik")} ang gusto mo. Puwedeng i-undo ang pagbabalik.',
        f'Para hindi makita ng small group leaders ang schedule, i-untick ang {U("Makikita ng small group links kung sino ang maglilingkod")}.'],
 after='''<ul><li>Nagtatabi ang Team ng kopya bawat 10 minuto ng paggawa at bawat publish, ang huling 30. May markang 📣 ang na-publish na kopya.</li>
<li>Makikita ng members ang schedule kung paano ito huling na-publish, kahit habang ginagawa mo ang draft.</li>
<li>Kapag naka-off ang small group view, hindi na ipapakita ng small group lineups kung sino ang maglilingkod, at walang laman ang calendar links nila.</li></ul>''',
 faq=[('Mawawala ba ang draft kapag isinara ko ang Takda?','Hindi. Naka-save sa Team ang draft. Buksan ulit, sa device na ito o gamit ang Buksan mula sa Team sa iba.'),
      ('Puwede bang i-publish ng ibang editor ang draft ko?','Oo. Kahit sinong may editor link na magbubukas ng schedule ay puwedeng pumindot ng I-publish.')],
 rel=[('/guides/takda-save-schedule-team/','Paano i-save sa Team ang Takda schedule'),('/guides/full-schedule-awitan/','Paano makita ang buong schedule sa Awitan')]),
 img2='takda-draft-publish-history')

# ============================== HUB ==============================
NAMES = {'awitan': ('🎵 Awitan', '🎵 Awitan'), 'presenter': ('📺 Awitan Presenter', '📺 Awitan Presenter'), 'pangaral': ('📖 Pangaral', '📖 Pangaral'), 'takda': ('📅 Takda + Awitan: worship schedule', '📅 Takda + Awitan: worship schedule')}
for lang in ('en', 'fil'):
    EN = lang == 'en'; pre = '/guides/en/' if EN else '/guides/'
    body = ('<p>Short, step-by-step answers for one task each, with a picture of the screen. Every step was checked in the apps (version ' + VERSION + ').</p>') if EN else ('<p>Maiikling sagot na hakbang-hakbang, isang gawain bawat isa, may picture ng screen. Sinubukan sa apps ang bawat hakbang (version ' + VERSION + ').</p>')
    tocs = []
    for app in ('awitan', 'presenter', 'pangaral', 'takda'):
        items = [x for x in ALL if x[0] == app]
        aid = 'app-' + app
        body += f'<h2 id="{aid}">{NAMES[app][0 if EN else 1]}</h2><ul class="howto-list">' + ''.join(f'<li><a href="{pre}{s}/">{(h if EN else th)}</a></li>' for _, s, h, th, d, td in items) + '</ul>'
        tocs.append((aid, NAMES[app][0 if EN else 1][2:].split(':')[0]))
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
