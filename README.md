# Dunong Agapay

Free tools for churches and ministries, live at https://agapay.dunong.org

## Certificate Maker

All certificate pages are generated from one template:

- `tools/template.html` holds the app.
- `tools/build.py` holds each certificate type (wording, verses, colors, page text).

After changing either file, run `python3 tools/build.py` from this folder. It rewrites every page under `certificate/` and `sitemap.xml`.

## Raffle Draw Maker

`raffle/index.html` is one hand-written page (no build step for its content). It holds the app, its SEO text and the Dunong sites strip. `tools/build.py` only fills its footer and analytics markers and lists it in `sitemap.xml`, so still run the build after changing site settings.

TV screen: the "TV screen" button opens the same page with `#tv` in a second window. The two windows talk through a BroadcastChannel (`raffle-draw-sync`): the control window picks each winner and sends it, the TV window only shows it and plays the sounds.

## ID Maker

`id/index.html` is one hand-written page, like the Raffle Draw Maker. Names go one per line; `Name | Level` (or two pasted Excel columns) gives a person their own level. It fits as many IDs as it can on Letter, Long bond (8.5 × 13) or A4, turning the page sideways when more fit, and draws dashed cut lines or edge marks. The PDF puts each ID in at 300 dpi with vector cut lines. It reuses the Certificate Maker's saved logo if no ID logo is set. `tools/build.py` fills its footer and analytics markers and lists it in `sitemap.xml`.

## Sermon Verse Slides

`sermon-slides/index.html` is one hand-written page. It reads a sermon (.docx and .odt through JSZip, PDF through pdf.js, or pasted text) in the browser, finds Bible references in English and Tagalog (book names and short forms are in the `BK` list near the top of the script), lets the pastor check, fix, reorder or add them, takes italic text next to a reference as that verse's own words (version from a tag like "(NKJV)", else matched against the built-in Bibles, else the own-version name; shown in regular letters), turns bold text and headings into main point slides (in Lecture or Bible class mode, bold text at least 15% bigger than the main text size, or Word/ODT headings, become headers: a header slide, then the header stays on top of the following point and verse slides until the next header) (docx run/heading styles, ODT bold styles, PDF bold font names, bold in pasted HTML, or `**markdown**`), and draws the slides on a canvas (preview, full-screen Present, and a `#tv` window synced through the BroadcastChannel `sermon-slides-sync`, like the Raffle Draw Maker). Downloads: PowerPoint (PptxGenJS) and PDF (jsPDF from cdnjs).

- `sermon-slides/bibles/`: `kjv.json`, `bsb.json` (Berean Standard Bible) and `abtag1905.json` (Ang Biblia 1905), all public domain, from scrollmapper/bible_databases. Each is `[book][chapter][verse]` text in KJV book order. They are loaded only when needed.
- `sermon-slides/lib/`: self-hosted JSZip, pdf.js 3.11.174, PptxGenJS 4.0.1 and jsPDF 2.5.1 (MIT / Apache-2.0; licenses alongside). `sermon-slides/fonts/`: Outfit, Lora and Montserrat (latin and latin-ext woff2 from Fontsource, OFL) with `fonts.css`, so nothing loads from other sites.
- Offline: `sermon-slides/sw.js` (scope `/sermon-slides/`) keeps the page, tools, fonts and icons in the `ss-core-VERSION` cache and each Bible in `ss-bibles-v1` once it is used or saved with step 4's button. The page is fetched fresh when the internet answers within 4 seconds. **When you change a file listed in `FILES` (tools, fonts, icons), bump `VERSION` in `sw.js`**; changes to `index.html` alone arrive by themselves. `manifest.webmanifest` makes it installable as an app.
- Copyrighted versions (NKJV and others) are not built in. The pastor can paste their own text for any verse; the version name and copyright line (NKJV's is filled in) go on a last "Scripture" slide.

`tools/build.py` fills its footer and analytics markers and lists it in `sitemap.xml`.

## Awitan: Lyrics & Chords

`songs/` is a hand-written app for worship teams and cell groups (no build step for its content):

- `songs/index.html`: page, styles, header and the search text below the app. `window.SONGS_API` (top of the page) is the team server address.
- `songs/app.js`: the team app (songs, editor, setlists, Play, import, team links, backup, English/Tagalog strings in `TX`). Hash routes: `#/songs`, `#/song/ID`, `#/edit/ID|new|draft`, `#/sets`, `#/set/ID`, `#/play/SETID/N`, `#/import`, `#/team`. A team link is `/songs/#join=TEAMID.KEY`.
- `songs/diagrams.js` (`window.ChordDiagrams`): guitar (open shapes, then E- and A-shape barres), ukulele (favorites, then a search for the easiest fingering) and piano diagrams as SVG.
- `songs/ocr/`: self-hosted Tesseract.js 5.1.1 (Apache-2.0) with the English `best_int` data, loaded only when a screenshot, photo or scanned PDF is imported. `prepCanvas` in `app.js` enlarges small screenshots, makes them gray and flips dark-mode screenshots; the word boxes go through `pdfToSong` like PDF text.
- `songs/core.js`: shared by both pages. `arrange(body, flow, {compact})` puts sections in the song's Order (`flow`, e.g. `V1 C V2 Cx2 B C`), fills in a section that is only named again or `{chorus}`, and with `compact` shows repeats as `{repeat: Chorus}`. ChordPro parsing and rendering, chords-above-lyrics to ChordPro, transposing, capo, Nashville numbers, key guessing, and `pdfToSong` (rebuilds lines from pdf.js text positions, finds two-column pages, puts each chord row's chords into the lyric row under it by x position, and picks out title, artist, key, tempo, CCLI/copyright lines).
- `songs/live/index.html`: the simple view for cell group phones (lyrics only by default, A−/A+, chords, dark mode, English/Tagalog). `#SID` reads a live setlist or song book from the team server and keeps a copy on the phone for offline use; `#d=…` is a one-time link with the songs packed inside (deflate-raw, base64url JSON `{n, d, s:[[title, artist, key, body, setKey]]}`).
- Leading: in Play, the Lead button posts `{i, song, sec}` to `/api/t/:id/live` for the setlist's share; `/songs/live/` and team members who tap Follow wait on `/api/s/:sid/live?v=N` (the worker answers when the leader moves, or after about 25 s). `sec` is the index of the `.sec` block in the rendered song.
- Import: PDF, Word (.docx, read with JSZip), OpenDocument (.odt), ChordPro/text, images (OCR), and Google Docs links (the worker's `/api/gdoc` fetches the doc as .docx when it is shared as "anyone with the link"). With "One file has many songs", files are split at page breaks and Heading 1/Title paragraphs. Numbered song titles ("125. Title", "#12 Title", "No. 7 Title", or a number alone above the title) split songs too: in PDFs automatically when 2+ such titles are in a larger font than the lyrics (several songs per page, or one song across pages), and for same-size titles: core.js `findHeads` takes the longest run of numbered titles whose numbers keep going up (gaps up to 4 and a repeated number allowed, lines with chords right above them penalised). A run of 8+ splits automatically (tested with the 619-song ZMI songbook); shorter runs need the "many songs" box. Chord rows split on dashes (`Am-G/B-C`, `D/F#–`). The number goes to Tags as #125. The import queue has Skip this song / Save all N / Cancel all.
- Church-to-church: menu › "Share our songs with another church" downloads `Awitan songs.json` (`kind:'share'`, songs only, no lineups/team info). Opening it in From files (or Backup › Restore) shows the add-songs picker (same as share links), with songs already in the library (same title+artist) unticked. The song book link page now also shows "Add these songs to my Awitan" on the list view.
- The about section in songs/index.html has an English and a Taglish version (`data-ab="en"|"tl"`), switched with the EN/TL toggle.
- Awitan Library: the Library tab (`#/library`, `#/lib/ID`) reads `/api/lib` (summaries, cached in localStorage `songs-libcache`) and `/api/lib/:id`. "Add to my songs" copies a song into the current library with `libId` and `libUpdated`, so the list can show ✓ or Updated. Curator teams (Worker variable `CURATOR_TEAMS`) see "Publish to the Awitan Library" in a song's ⋯ menu and must pick the rights; `details` keeps no lyrics.
- Sharing between churches: a song's ⋯ › Share this song makes a `song` share (or a one-time `#d=` link). `/songs/live/` has "Add these songs to my Awitan", which opens `/songs/#add=SID` (or `#add=d=…`) and lets the person pick songs to copy, optionally as a setlist.
- Terms of Use: `songs/terms/` (English and Tagalog). Churches decide what to add and share and are responsible for it; the public Awitan Library stays limited to public domain, own and permitted lyrics. "Report a problem" (library songs and shared links, `/songs/#report=SID`) posts to `/api/report`; curator teams see reports on the Team page and can remove a library song or turn off any shared link.
- Spreadsheets: Import reads .csv/.tsv (`parseCSV`), .xlsx (`xlsxRows`, every sheet except "How to use", combined) and Google Sheets links (worker `/api/gsheet`, CSV export of a sheet shared as "anyone with the link"). Columns are matched by name (`rowsToSongs`: ID, Title, Artist, Key, Capo, Tempo, Time, Tags, Language, CCLI No., Order, Rights, Lyrics & Chords, Notes, Updated; `⏎` becomes a line break). Rows whose ID matches a song (or its `libId`) can update it. Backup and restore has a CSV download of the library.
- Spreadsheet lyrics are written with chords above the words (`toChordsAbove`; the worker's `chordsAbove` for `/api/lib.csv`), in Courier New in the .xlsx and the template so the chords stay lined up. Import turns them back into ChordPro.
- Google Sheet template: "Awitan Song Sheet" in Ptr. A's Drive (version 3, Courier New lyrics column) (`SHEET_COPY` in `app.js` is its `/copy` link). Its "Awitan Library" tab is `=IFERROR(ARRAYFORMULA(SUBSTITUTE(IMPORTDATA(".../api/lib.csv?sheet=1"),"⏎",CHAR(10))),...)`; people must tap Allow access once in their copy. "My Songs" is for their own rows.
- Recently deleted: deleting a song or setlist keeps its data with `deleted` and `deletedAt` (also on the server), so `#/trash` can restore it for 30 days; restoring a setlist also restores its deleted songs. Backups: .json (songs, setlists, optional PDFs), .xlsx made in the browser (`exportXlsx`: Songs and Setlists sheets, restorable from Backup and restore or Import), .csv and ChordPro .zip. `D.lastBackup`/`D.backupSnooze` drive the monthly backup reminder on the Songs list (libraries with 5+ songs).
- First-time setup guide (`setupWizard`): language, role, Simple/Full mode, start or join a team library, send the invite, tips (iPhone Add to Home Screen). Shown once (`P.setupDone`), skipped when the app is opened from a team, add or report link; menu › Setup guide runs it again. It also asks the browser for persistent storage.
- Simple mode (`P.mode`, default for new users) shows only key, text size, Chords and full screen on a song ("More tools" opens the rest), hides advanced menu items, folds extra song fields into "More details" and extra import ways into "More ways", and hides columns, fit and auto-scroll in Start worship. Full mode shows everything.
- Plain labels: Setlists are "Lineups" in the interface (data and code still say set/setlist), Import is "From files", the Library tab is "Free songs", Play is "Start worship", Share link is "Send to group", Make a team link is "Start our team library".
- Chord style in the editor: chords on the line above the words (default, `P.chordStyle='above'`, always in Simple mode). The textarea shows `C.toChordsAbove(body)` and saves `C.toChordPro(text)`, so songs are still stored as ChordPro (needed for transposing, diagrams and numbers). Full mode can switch the editor to "Chords in [brackets]". Everything people see (song view, live link, print) shows chords above the words.
- Data on the device: IndexedDB `dunong-songs` (`data`: one record per library, `blobs`: PDFs). Settings in localStorage (`songs-prefs`, `songs-wslist`, `songs-lang`).
- Reuses `/sermon-slides/lib/` (pdf.js, JSZip), `/sermon-slides/fonts/` and `/register/qrcode.js`.
- Offline: `songs/sw.js` (scope `/songs/`). **When you change a file in its `FILES` list other than the pages, `app.js` and `core.js`, bump `VERSION`.**
- Team server: `tools/songs-api/worker.js` (Cloudflare Worker + D1). Set-up steps are in `tools/songs-api/README.md`. Without it the app still works on each device and makes one-time setlist links.
- The three sample songs are public domain hymns. Do not add copyrighted lyrics as samples.

`tools/build.py` fills the footer and analytics markers of `songs/index.html` and lists it in `sitemap.xml`. Its guides are `guides/lyrics-and-chords-app/`, `guides/how-to-transpose-chords/` and `guides/worship-without-tv/`.

## Registration Form

`register/index.html` is one hand-written page with two modes. Without a `#r=` hash it is the set-up page: the worker picks the event, questions and color, connects a Google Sheet, and gets a link, QR code and printable poster. With `#r=…` it shows the live form: the hash is the form settings as base64url JSON (`e` event, `g` organization, `m` message, `d` last day, `l` language, `c` color, `k` agreement line, `a` = `k` when parents or guardians register children (parent wording and consent), `p` privacy contact, `ph` = 1 to ask photo permission, `f` questions as `[type, label, required, choices, key]` or, for a ready-made question with its standard wording, just its key (`"age*"`, `*` = required), `s` Apps Script deployment id or `u` full Workspace URL). Nothing is stored on our side.

Every form shows a short privacy notice (who collects, why, who sees it, removal on request, Dunong keeps nothing). The answers end with "Agreed to privacy notice" and, if asked, "Photo permission".

`register/code.gs` is the Google Apps Script the worker pastes into their sheet (the page fetches it for the "Copy the code" button). It is `@OnlyCurrentDoc`, makes one tab per event with `No.`, `Date and time` and an empty `Class` column for workers (version 2 also adds Class to older tabs), adds a column for each new question, numbers registrations, keeps answers as text (no formulas, leading zeros kept), and ignores a repeated submission id for 6 hours so a retry never makes a second row. If you change it, bump `VERSION` and `CODE_V` in `register/index.html` (the set-up page tells workers with older code how to update); workers who want the change must paste it again and pick Deploy › Manage deployments › Edit › New version.

`register/qrcode.js` is Kazuhiko Arase's QR Code Generator 1.4.4 (MIT), minified. `tools/build.py` fills the page's footer and analytics markers and lists it in `sitemap.xml`.

## Guides

`guides/` holds hand-written Taglish guide pages (`church-christmas-raffle/`, `certificate-wording/`, `sermon-verse-slides/`, `lyrics-and-chords-app/`, `how-to-transpose-chords/`, `worship-without-tv/`, `online-registration/` (the old `vbs-online-registration/` address only redirects there)) and an index. Edit the HTML directly. `tools/build.py` fills their footer and analytics markers and lists them in `sitemap.xml`. The footer on every page links to `/guides/`.

## Dunong sites strip

The "Bahagi ng Dunong" block just before `</body>` (between `<!-- dunong-family -->` comments) links Balitang Panalo, Dunong Basa and Dunong Agapay. The same block is on all three sites; change it in all three repos together. Here it lives in `tools/template.html`, `index.html`, `raffle/index.html`, `songs/index.html`, `id/index.html`, `register/index.html` and the guide pages, so rerun `python3 tools/build.py` after editing.

## Site settings

At the top of `tools/build.py`:
- `FEEDBACK_URL`: link for "Send feedback" (empty hides it)
- `ANALYTICS_TOKEN`: Cloudflare Web Analytics token (empty adds no analytics)

Run `python3 tools/build.py` after changing them. The privacy page is built from `tools/parts/privacy.html`.

## License

Free to use, copy, host and embed, as long as the visible "Made by Dunong" credit stays and the tools are not sold. See `LICENSE`.

## Tab icon

`favicon.svg` is the source (gold #e3c786 square, dark-brown star with a cream inner star, same flat style as the Dunong Basa and Balitang Panalo icons). `favicon.ico`, `apple-touch-icon.png` (180), `icon-192.png` and `icon-512.png` are made from it. The `<link rel="icon">` tags are in `tools/template.html`, `tools/parts/privacy.html` and each hand-written page; add them to any new page.

## Importing a sheet into the ID Maker, Raffle Draw Maker and Certificate Maker

`assets/import.js` (`window.DunongImport`) reads .xlsx/.xls/.ods (SheetJS from cdnjs, loaded only when needed), .csv/.tsv, or a table pasted from Google Sheets or Excel. It finds the header row and the `Full name` (or Name, Pangalan, First name + Last name) and `Class` (or Level, Grade, Group) columns, and asks which tab to use when a file has several. All three tools have an "Import from Google Sheets or Excel" button and recognise a pasted table with headers. The ID Maker and Certificate Maker get `Name | Class` lines; the Raffle Draw Maker offers to split names into its 2 or 3 draws by Class.

## Sheet templates

`register/templates/registration-list-children.xlsx` and `registration-list-general.xlsx` have the same column names as the registration sheet, a Class dropdown and Each has a "How to use" (English) and "Paano gamitin" (Tagalog) tab. Rebuild them with `python3 tools/make_templates.py`; after a rebuild, upload them to Drive again as new Google Sheets and update the IDs, since the connector cannot edit an existing sheet.

The same templates live as Google Sheets in the owner's Drive (msabisado@borninzion.org), shared as "anyone with the link can view", and the site links to their `/copy` address ("Make a copy"): children `1VmdnEQUWjoCFvv0hmo4AIvjUkwkFSkllcPqyFBEWg3k`, general `1cbCTpXYni8UplKbNfSMRym94KPZOOqMV4hsBKtI75o8`. Don't delete or unshare them, or the links break.

The templates have their own page, `templates/index.html` (hand-written), a card on the home page, and a shared "Free Google Sheets templates" block (icon, heading, Make a copy buttons) that `tools/build.py` puts into every tool: between `<!--tpl-->` markers in the ID Maker, Raffle Draw Maker and Registration Form, and at `{{TEMPLATES}}` in the certificate template. The template IDs live at the top of `tools/build.py` (`TPL_CHILDREN`, `TPL_GENERAL`).

## Free Bible Illustrations for Kids

`bible-illustrations/` is built by `tools/illustrations.py`, which holds every scene (title, verse, English and Taglish caption and gospel hint, alt text). To add a picture, save it as `bible-illustrations/genesis/img/genesis-NN-<slug>.jpg` using the slug listed for that scene, then run `python3 tools/illustrations.py && python3 tools/build.py`. The script makes the .webp preview, the "download all" zip and both pages; scenes without a picture show under "Coming soon".

## Awitan Presenter

`presenter/` is a hand-written app for the laptop connected to the church TV or projector (no build step for its content; `tools/build.py` fills its footer and analytics markers and lists it in `sitemap.xml`). It is the projection side of Awitan, like Quelea or OpenLP in the browser: one person keeps the songs and lineups in Awitan, another presents.

- `presenter/index.html`: page, styles, three panes (left: Lineup / Songs / Bible / More; middle: Preview; right: live mirror, controls, live slides, message to singers) and the English/Tagalog search text (`data-ab`).
- `presenter/app.js`: the operator. Sources: team libraries Awitan already has on this computer (localStorage `songs-wslist`, same origin), teams added here with a team link (`presenter-teams`, or `/presenter/#join=TEAM.KEY`), or Awitan's own library on this computer (`#local`, read straight from IndexedDB `dunong-songs` › `data` › `local`, checked every 2 s). Team libraries are pulled with the existing `/api/t/:id/sync` (empty `changes`, so the Presenter never writes songs) every 3 s while visible or while the TV window is open (15 s when hidden, slower after errors). The copy is kept in IndexedDB `awitan-presenter` › `data` › `team:ID` for offline use. When a song or lineup changes, the preview and the live slides are rebuilt, and the TV stays on the same part (`sec`/`part`) of the song.
- Slides: `songBlocks` walks `Chords.parse(Chords.arrange(body, flow))` the same way `Chords.render` makes `.sec` blocks, so a slide's `sec` is the same index Awitan's Lead and `/songs/live/` use. Blocks are split into slides of `P.lines` lines (default 4, 0 = whole part). Chords are transposed to the lineup key for the stage screen only. Bible slides read `/sermon-slides/bibles/*.json` (KJV, BSB, Ang Biblia 1905) with the same book list as Sermon Verse Slides. Announcements, countdown, pictures (IndexedDB `media`), blank, logo and a scrolling notice are kept on this laptop (`presenter-prefs`).
- `presenter/screen.js` (`window.AwScreen`): `drawScreen` (TV: background preset/color/picture/video, darkening, fitted text that keeps each lyric line whole when it can, fade, black/hide text/logo, notice ticker, countdown) and `drawStage` (chords over lyrics in monospace, next part or next song, clock, message to singers). Used by the operator's live mirror and the screen windows.
- `presenter/screen/`: the TV (`#tv`) and stage (`#stage`) windows. They talk to the operator through the BroadcastChannel `awitan-presenter` (`hello` → `state`; keys pressed in a screen window are sent back as `key`). "Open TV screen" uses the Window Management API (Chrome/Edge) to open on the second display when allowed. Click to go full screen; the mouse pointer hides; a wake lock keeps the TV on.
- Phones follow: with a team source and a lineup song live, the Presenter posts `{on, i, song, sec}` to `/api/t/:id/live` for the lineup's share, so `/songs/live/` and Awitan's Follow highlight the part on the TV. Off by default; turned off (`on:false`) when the page closes.
- Keys: → Space PgDn next (then the next song), ← PgUp back, C chorus, 1–9 parts, B or . black, H hide text, L logo, Esc back to the lyrics.
- Awitan links to it: a lineup's 📺 TV button opens `/presenter/?set=ID#team=TEAMID` (or `#local`), and the Team page shows the Presenter link `/presenter/#join=TEAM.KEY` for the media laptop. Awitan now sends changes 1.5 s after an edit (was 3 s).
- Offline: `presenter/sw.js` (scope `/presenter/`) keeps the pages, scripts and fonts in `presenter-core-VERSION` and the Bibles in `ss-bibles-v1`. Bump `VERSION` when a file in `FILES` other than the pages and scripts changes.
- Guides: `tools/presenter_guides.py` writes `guides/church-tv-lyrics/` (HDMI, Extend, full screen, troubleshooting), `guides/awitan-presenter/` (part 6 of the Awitan Team series, also listed in the TV series) and `guides/quelea-openlp-alternative/` (comparison), each in Taglish and English (`guides/en/`). It imports `team_guides.py` (whose `page()` now takes `ser=` for a different series box), so run it, then `python3 tools/build.py`.
- Light and dark: the operator page follows the computer's light or dark setting; the 🌓 button cycles Auto › Light › Dark (`presenter-theme` in localStorage, read by a small script in the head so the page does not flash). Colors are CSS variables in three blocks at the top of `presenter/index.html` (dark, `[data-theme=light]`, and the `prefers-color-scheme: light` copy). The TV and stage screens are not affected.
- Lineup choice: the lineup picked (or first shown) today stays on screen even when the team adds another lineup dated today (`P.set[source] = {id, day}`, local date). Among lineups of the same day, ones with songs come first. The TV window no longer closes when the operator page reloads or closes.
- Tests: `tools/tests/server.mjs` runs the real `tools/songs-api/worker.js` on Node 22+ with a SQLite stand-in for D1 and serves the site on http://localhost:8800 (`/__offline?v=1|0` simulates losing the internet). `tools/tests/presenter_e2e.py` (Playwright; set `CHROME=/path/to/chrome` if needed) builds a team, songs and a lineup in Awitan, then checks the Presenter, TV and stage windows, live edits, lineup changes, deletes, Phones follow with `/songs/live/`, Bible, extras, keys, Look, theme, language, reload, offline and the Awitan TV button (125 checks). Run `node tools/tests/server.mjs` and the script in another terminal.
- Media tab (`drawMedia` in `presenter/app.js`): PDF slides, photos and videos, kept on the laptop in IndexedDB `awitan-presenter` › `media` and listed in `P.extras` (`kind:'deck'` with `pages`, from a PDF or several photos; `kind:'video'` with `media`, `thumb`, `dur`, `loop`). PDFs are drawn page by page with the self-hosted pdf.js from `sermon-slides/lib/` into JPEG pictures that fit 1920×1080. Videos are checked before they are kept (a video the browser cannot play, such as some iPhone HEVC files, is refused with a note to use MP4/H.264) and get a thumbnail. PowerPoint, Keynote and ODP files are not converted: picking one shows how to save it as PDF. Files can also be dropped anywhere on the page. The Media tab shows the space used and the laptop's free space; each item has Delete. Older "Pictures" from the More tab still show here.
- Videos on the TV: `drawScreen` plays a `kind:'video'` slide with sound in the TV window (the operator's small copy is muted and follows the TV's time). The video bar under the controls sends `{t:'vid', cmd: play|pause|restart|seek|loop}`; the TV window answers twice a second with `{t:'vstat'}`. If the browser blocks sound until a click in the TV window, the video plays muted, the operator is told, and the first click there turns the sound on. Space plays or pauses a live video. Black covers a video without stopping it; changing the text look does not restart it.
- Transitions: Look › "Change between slides": Fade, Cut or Slide (from the left when going back), at Quick, Normal or Slow (`theme.trans`, `theme.speed`; the old "Fade between slides" box becomes Fade or Cut).
- Small group lineups (Awitan's `grp` on a lineup): listed in the lineup menu under the group's name after the worship team's lineups, and never picked by themselves for the church TV.
- `tools/tests/presenter_media.py` checks the Media tab (PDF, photos, video controls, blocked sound, PowerPoint note, delete, transitions) with the same test server; it makes its test files with reportlab, Pillow and ffmpeg.
- Changing a lineup from the Presenter (team libraries only): drag a row (⋮⋮), or use the ↑ ↓ ✕ buttons that show on hover (Alt+↑/↓ on a focused row; ✕ has Undo), and Songs › ＋ Lineup adds a song at the end of the lineup on screen. `saveSet` saves the whole lineup with a new `updated`, like Awitan (newest wins), keeps its id in localStorage `presenter-pending` until the server has it, and `pull()` sends it right away as a `set` change. If the link may not change that lineup (a small group link, or a worship team link on a small group's lineup), the server's copy comes back in `rejected` and is put back, with a note. Awitan on other devices gets the change when it next checks (when opened or brought to the front, and once a minute while open). Awitan's own library on this computer (`#local`) cannot be changed from the Presenter.
- 📱 Phones (top bar, `phonesDlg`): makes or reuses the lineup's share (`/api/t/:id/shares`, the same link as Awitan's Send to group), shows `/songs/live/#SID` with Copy and Share and a QR code (`/register/qrcode.js`, loaded when needed), turns phones-follow on (the button lights up while phones follow; the switch is in this dialog), and "Show QR code on TV" puts a `kind:'qr'` slide (QR picture, "Lyrics on your phone", short address) on the TV. Needs a team library.
