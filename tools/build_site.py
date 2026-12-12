#!/usr/bin/env python3
"""Construit le site statique de l'atlas (docs/) à partir de fiches/ et plans/.

Usage : python3 tools/build_site.py
Aucune dépendance hors bibliothèque standard. Vérifie aussi que chaque
empreinte SHA-256 écrite dans une fiche correspond au plan déposé.
"""
import hashlib, html, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHES, PLANS, DOCS = (os.path.join(ROOT, d) for d in ("fiches", "plans", "docs"))

SECTIONS = [
    ("abc", "abc et courbes de Frey"),
    ("farey", "Farey, pavages et 12-gone"),
    ("kit", "Le kit (section à part : ne borde aucun énoncé d'Alpöge)"),
    ("lecture", "Lectures de l'archive (case c)"),
]
CASES = {"a": "graines / statistique", "b": "recensement exhaustif", "c": "lecture"}
COLORS = {"mort": "#b3261e", "indéterminé": "#8a6d00", "vivant": "#1b6e3a",
          "vrai (connu)": "#3d4f7a", "vrai (peut-être neuf)": "#6a3d9a"}

CSS = """body{font-family:system-ui,-apple-system,Segoe UI,sans-serif;max-width:60rem;margin:2rem auto;padding:0 1rem;line-height:1.5;color:#1c1c1c}
h1{font-size:1.6rem}h2{font-size:1.2rem;margin-top:2rem}table{border-collapse:collapse;width:100%;font-size:.92rem}
th,td{border-bottom:1px solid #ddd;padding:.35rem .5rem;text-align:left;vertical-align:top}th{background:#f4f4f4}
.b{display:inline-block;padding:0 .45rem;border-radius:.6rem;color:#fff;font-size:.8rem;white-space:nowrap}
pre{white-space:pre-wrap;background:#f7f7f7;padding:1rem;font-size:.85rem}code{font-size:.85rem;word-break:break-all}
.note{background:#fff8e1;border-left:4px solid #e0b000;padding:.6rem 1rem}a{color:#1a4d8f}"""


def parse(path):
    txt = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n(.*)", txt, re.S)
    meta = dict(l.split(": ", 1) for l in m.group(1).splitlines() if ": " in l)
    return meta, m.group(2)


def md(s):
    out, inlist = [], False
    for line in s.splitlines():
        t = html.escape(line)
        t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
        t = re.sub(r"plans/(PREREG_[\w]+)\.md", r'<a href="../plans/\1.html">plans/\1.md</a>', t)
        if line.startswith("## "):
            out.append(("</ul>" if inlist else "") + f"<h2>{t[3:]}</h2>"); inlist = False
        elif line.startswith("- "):
            out.append(("" if inlist else "<ul>") + f"<li>{t[2:]}</li>"); inlist = True
        elif line.strip():
            out.append(("</ul>" if inlist else "") + f"<p>{t}</p>"); inlist = False
    if inlist:
        out.append("</ul>")
    return "\n".join(out)


def page(title, body, up=""):
    return (f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>{html.escape(title)}</title><style>{CSS}</style></head><body>"
            f'{"<p><a href=%s>← atlas</a></p>" % (up + "index.html") if up else ""}{body}</body></html>')


def badge(v):
    return f'<span class="b" style="background:{COLORS.get(v, "#555")}">{html.escape(v)}</span>'


def main():
    fiches = []
    errors = []
    for f in sorted(os.listdir(FICHES)):
        if f.endswith(".md"):
            meta, body = parse(os.path.join(FICHES, f))
            fiches.append((meta, body))
            # contrôle des empreintes
            plans = re.findall(r"plans/(PREREG_[\w]+\.md)", body)
            shas = re.findall(r"\b[0-9a-f]{64}\b", body)
            for p, h in zip(plans, shas):
                real = hashlib.sha256(open(os.path.join(PLANS, p), "rb").read()).hexdigest()
                if real != h:
                    errors.append(f"{f}: empreinte de {p} fausse")
    if errors:
        sys.exit("\n".join(errors))

    os.makedirs(os.path.join(DOCS, "fiches"), exist_ok=True)
    os.makedirs(os.path.join(DOCS, "plans"), exist_ok=True)
    open(os.path.join(DOCS, ".nojekyll"), "w").close()

    for meta, body in fiches:
        title = f'{meta["id"]} — {meta["titre"]}'
        head = (f"<h1>{html.escape(title)}</h1><p>{badge(meta['verdict'])} · "
                f"{CASES.get(meta['case'], '')} · {meta['date']}</p>")
        open(os.path.join(DOCS, "fiches", meta["id"] + ".html"), "w", encoding="utf-8").write(
            page(title, head + md(body), up="../"))
    for p in sorted(os.listdir(PLANS)):
        raw = open(os.path.join(PLANS, p), "rb").read()
        h = hashlib.sha256(raw).hexdigest()
        body = (f"<h1>{html.escape(p)}</h1><p>SHA-256 : <code>{h}</code></p>"
                f"<pre>{html.escape(raw.decode('utf-8'))}</pre>")
        open(os.path.join(DOCS, "plans", p[:-3] + ".html"), "w", encoding="utf-8").write(page(p, body, up="../"))

    intro = md(open(os.path.join(ROOT, "INTRO.md"), encoding="utf-8").read())
    rows = []
    order = {"T": 0, "V": 1, "F": -1, "L": 3}
    key = lambda m: (order.get(m["id"][0], 2), int(re.sub(r"\D", "", m["id"]) or 0))
    for sec, label in SECTIONS:
        ms = sorted((m for m, _ in fiches if m["section"] == sec), key=key)
        rows.append(f"<h2>{html.escape(label)} ({len(ms)})</h2><table><tr><th>Test</th><th>Question</th>"
                    f"<th>Case</th><th>Verdict</th><th>Énoncé bordé</th></tr>")
        for m in ms:
            rows.append(f'<tr><td><a href="fiches/{m["id"]}.html">{m["id"]}</a></td><td>{html.escape(m["titre"])}</td>'
                        f'<td>{m["case"]}</td><td>{badge(m["verdict"])}</td><td>{html.escape(m["enonce"])}</td></tr>')
        rows.append("</table>")
    open(os.path.join(DOCS, "index.html"), "w", encoding="utf-8").write(
        page("Atlas des no-go", intro + "".join(rows)))
    print(f"{len(fiches)} fiches, {len(os.listdir(PLANS))} plans, empreintes vérifiées")


if __name__ == "__main__":
    main()
