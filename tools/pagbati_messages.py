"""Build pagbati/messages.js from tools/pagbati_messages_data.py.
Verse text comes from sermon-slides/bibles/kjv.json and abtag1905.json (KJV and Ang Biblia 1905, public domain).
Run from the repo root: python3 tools/pagbati_messages.py"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import pagbati_messages_data as D

EN = ["Genesis","Exodus","Leviticus","Numbers","Deuteronomy","Joshua","Judges","Ruth","1 Samuel","2 Samuel","1 Kings","2 Kings","1 Chronicles","2 Chronicles","Ezra","Nehemiah","Esther","Job","Psalms","Proverbs","Ecclesiastes","Song of Solomon","Isaiah","Jeremiah","Lamentations","Ezekiel","Daniel","Hosea","Joel","Amos","Obadiah","Jonah","Micah","Nahum","Habakkuk","Zephaniah","Haggai","Zechariah","Malachi","Matthew","Mark","Luke","John","Acts","Romans","1 Corinthians","2 Corinthians","Galatians","Ephesians","Philippians","Colossians","1 Thessalonians","2 Thessalonians","1 Timothy","2 Timothy","Titus","Philemon","Hebrews","James","1 Peter","2 Peter","1 John","2 John","3 John","Jude","Revelation"]
TL = ["Genesis","Exodo","Levitico","Mga Bilang","Deuteronomio","Josue","Mga Hukom","Ruth","1 Samuel","2 Samuel","1 Mga Hari","2 Mga Hari","1 Cronica","2 Cronica","Ezra","Nehemias","Esther","Job","Awit","Kawikaan","Eclesiastes","Awit ni Solomon","Isaias","Jeremias","Panaghoy","Ezekiel","Daniel","Oseas","Joel","Amos","Obadias","Jonas","Mikas","Nahum","Habacuc","Sofonias","Hagai","Zacarias","Malakias","Mateo","Marcos","Lucas","Juan","Mga Gawa","Roma","1 Corinto","2 Corinto","Galacia","Efeso","Filipos","Colosas","1 Tesalonica","2 Tesalonica","1 Timoteo","2 Timoteo","Tito","Filemon","Hebreo","Santiago","1 Pedro","2 Pedro","1 Juan","2 Juan","3 Juan","Judas","Apocalipsis"]
ROOT = os.path.join(os.path.dirname(__file__), "..")
KJV = json.load(open(os.path.join(ROOT, "sermon-slides/bibles/kjv.json")))
ABT = json.load(open(os.path.join(ROOT, "sermon-slides/bibles/abtag1905.json")))

def tidy(s):
    s = s.replace("'", "\u2019").replace("\u2013", "-").strip()
    s = re.sub(r"[,;:]$", ".", s)
    if not re.search(r"[.!?\u2019\"]$", s):
        s += "."
    return s

def verse(book, ch, a, b):
    i = EN.index(book)
    ref = f"{ch}:{a}" + (f"-{b}" if b != a else "")
    en = " ".join(KJV[i][ch-1][v-1] for v in range(a, b+1))
    if book == "Psalms" and a == 1:  # the KJV file puts the psalm title in front of verse 1
        en = re.sub(r"^(A (Song|Psalm)[^.]*\.|To the chief Musician[^.]*\.)\s*", "", en)
    tl = " ".join(ABT[i][ch-1][v-1] for v in range(a, b+1))
    sing = "Psalm" if book == "Psalms" else book
    return {"en": [tidy(en), f"{sing} {ref}"], "tl": [tidy(tl), f"{TL[i]} {ref}"]}

new_ids = [o[0] for o in D.NEW_OCC]
out = {"occ": [], "msg": {}, "verses": {}, "groups": [], "stick": {}, "order": {}}
for (oid, icon, en, tl, len_, ltl, stick, order) in D.NEW_OCC:
    m = D.MSG[oid]
    g = m["formal"][0]
    vs = [verse(*r) for r in D.VERSES[oid]]
    out["occ"].append({"id": oid, "i": icon, "en": en, "tl": tl, "lab": {"en": len_, "tl": ltl},
                       "g": {"tl": g[0], "en": g[1]}, "v": vs[0]})
    out["stick"][oid] = stick
    out["order"][oid] = order
for oid, m in D.MSG.items():
    rec = {}
    for tone in ("formal", "fun", "short"):
        rec[tone] = {"tl": [x[0] for x in m[tone]], "en": [x[1] for x in m[tone]]}
    out["msg"][oid] = rec
for oid, refs in D.VERSES.items():
    vs = [verse(*r) for r in refs]
    out["verses"][oid] = vs[1:] if oid in new_ids else vs
out["groups"] = [{"id": g[0], "en": g[1], "tl": g[2], "ids": g[3]} for g in D.GROUPS]

# Taglish check: no "mga" right before an English plural (rough check on common words)
bad = []
for oid, m in D.MSG.items():
    for tone in m:
        for tl, _ in m[tone]:
            for w in re.findall(r"\bmga ([A-Za-z]+s)\b", tl):
                bad.append((oid, w, tl))
if bad:
    print("Check 'mga' before English plurals:", *bad, sep="\n")

js = ("/* Pagbati message library: more occasions, more greetings per tone, more Bible verses (KJV and Ang Biblia 1905, public domain).\n"
      "   Built by tools/pagbati_messages.py. Made by Dunong · https://dunong.org */\n"
      "(function(PB){const X=" + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + ";\n"
      "X.occ.forEach(o=>{if(!PB.OCC.some(p=>p.id===o.id))PB.OCC.push(o)});Object.assign(PB.STICK,X.stick);\n"
      "PB.MORE=X.msg;PB.VX=X.verses;PB.GROUPS=X.groups;PB.ORDERX=X.order;})(window.PB);\n")
open(os.path.join(ROOT, "pagbati/messages.js"), "w").write(js)
n = sum(len(v[t]["tl"]) for v in out["msg"].values() for t in v)
print("occasions added:", len(out["occ"]), "new Taglish messages:", n, "bytes:", len(js.encode()))
