"""The "Church Office" strip: the four church-office tools of Dunong Agapay (Pagbati, Certificate Maker,
ID Maker, Memory Verse Maker) link to each other from the same row under every header, so people see
they belong together. Shared look: /assets/church-office.css.

Run on its own:  python3 tools/church_office.py        (build.py runs it too)
The strip sits between <!-- church-office --> and <!-- /church-office --> and is refreshed in place."""
import os, re, sys

START, END = "<!-- church-office -->", "<!-- /church-office -->"
CSS = '<link rel="stylesheet" href="/assets/church-office.css">'

APPS = [
    ("/pagbati/", "🎂", "Pagbati"),
    ("/certificate/", "📜", "Certificate Maker"),
    ("/id/", "🪪", "ID Maker"),
    ("/memory-verse/", "📖", "Memory Verse Maker"),
]

# pages that carry the strip: file -> the app it belongs to
PAGES = {
    "pagbati/index.html": "/pagbati/",
    "id/index.html": "/id/",
    "memory-verse/index.html": "/memory-verse/",
    "tools/template.html": "/certificate/",   # every certificate page is built from this
}


def block(current):
    links = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == current else ""}><span aria-hidden="true">{emo}</span> {name}</a>'
        for href, emo, name in APPS)
    return (START + '<nav class="office-nav" aria-label="Church Office tools" data-tl-aria="Mga tool ng Church Office">'
            '<span class="office-k"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#e3c786" d="M12 2.5l2.9 6.2 6.6.8-4.9 4.6 1.3 6.6L12 17.4 6.1 20.7l1.3-6.6L2.5 9.5l6.6-.8z"/></svg>Church Office</span>'
            + links +
            '<a class="office-list" href="/templates/" data-tl="Iisang Members list ›">One Members list ›</a></nav>' + END)


def apply(html, current):
    html = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: block(current), html, count=1, flags=re.S)
    if START not in html:
        # first time: right before the header closes
        i = html.find("</header>")
        if i < 0:
            return html
        html = html[:i] + "  " + block(current) + "\n" + html[i:]
    if CSS not in html:
        html = html.replace("</head>", CSS + "\n</head>", 1)
    return html


def apply_all(root="."):
    n = 0
    for rel, cur in PAGES.items():
        p = os.path.join(root, rel)
        if not os.path.exists(p):
            continue
        old = open(p, encoding="utf-8").read()
        new = apply(old, cur)
        if new != old:
            open(p, "w", encoding="utf-8").write(new)
            n += 1
    # the built certificate pages, if they exist already (build.py rebuilds them from the template anyway)
    for dp, dns, fns in os.walk(os.path.join(root, "certificate")):
        for fn in fns:
            if fn != "index.html":
                continue
            p = os.path.join(dp, fn)
            old = open(p, encoding="utf-8").read()
            if "<header class=\"top\">" not in old:
                continue
            new = apply(old, "/certificate/")
            if new != old:
                open(p, "w", encoding="utf-8").write(new)
                n += 1
    return n


if __name__ == "__main__":
    print(f"church office strip: {apply_all(sys.argv[1] if len(sys.argv) > 1 else '.')} pages updated")
