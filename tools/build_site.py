#!/usr/bin/env python3
"""Construit le site statique de l'atlas (docs/) à partir de fiches/ et plans/.

Usage : python3 tools/build_site.py
Aucune dépendance hors bibliothèque standard. Vérifie aussi que chaque
empreinte SHA-256 écrite dans une fiche correspond au plan déposé.
"""
import hashlib, html, json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHES, PLANS, DOCS = (os.path.join(ROOT, d) for d in ("fiches", "plans", "docs"))

SECTIONS = [
    ("abc", "abc et courbes de Frey"),
    ("farey", "Farey, pavages et 12-gone"),
    ("kit", "Le kit (section à part : ne borde aucun énoncé d'Alpöge)"),
    ("lecture", "Lectures de l'archive (case c)"),
]
CASES = {"a": "graines / statistique", "b": "recensement exhaustif", "c": "lecture"}
VCLASS = {"mort": "mort", "indéterminé": "indetermine", "vivant": "vivant",
          "vrai (connu)": "vrai-connu", "vrai (peut-être neuf)": "vrai-neuf"}
DATA = os.path.join(ROOT, "data")
HITS = "v51_hits_c3e7.txt"
HITS_SHA = "983b9cb6f21a7205984de93f0c7300f677357a01bdeb8946818cfffcbe9637a6"
NAV = [("index.html", "Carte"), ("hits.html", "Plan des hits"), ("fiches.html", "Fiches"),
       ("https://github.com/subwheat/atlas-nogo", "Dépôt")]
THEME_JS = ("<script>(function(){var t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t;})();"
            "function toggleTheme(){var d=document.documentElement,dark=d.dataset.theme?d.dataset.theme==='dark':"
            "matchMedia('(prefers-color-scheme: dark)').matches;d.dataset.theme=dark?'light':'dark';"
            "localStorage.setItem('theme',d.dataset.theme);document.dispatchEvent(new Event('themechange'));}</script>")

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
        t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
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


def page(title, body, up="", here="", extra="", wide=False):
    nav = "".join(
        f'<a href="{h if h.startswith("http") else up + h}"{" aria-current=page" if h == here else ""}>{l}</a>'
        for h, l in NAV)
    return (f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>{html.escape(title)} · sorry-abc</title>"
            f'<link rel="stylesheet" href="{up}assets/carnet.css">{THEME_JS}</head><body>'
            f'<div class="page{" wide" if wide else ""}"><header class="top">'
            f'<a class="logo" href="{up}index.html">sorry<b>-</b>abc</a><nav>{nav}</nav><span class="sp"></span>'
            f'<button class="theme" onclick="toggleTheme()" aria-label="Basculer clair ou sombre">clair / sombre</button></header>'
            f'<main>{body}</main><footer class="foot">Atlas des no-go du papier C · Julien Tournier, avec Claude, Grok et Gemini · '
            f'texte CC BY 4.0, code MIT · <a href="https://github.com/subwheat/atlas-nogo">sources</a></footer></div>{extra}</body></html>')


def badge(v):
    return f'<span class="v {VCLASS.get(v, "")}">{html.escape(v)}</span>'


def parse_enonces(txt):
    """'4 ; 17' -> [4, 17] ; 'tous (…)' -> tous ; '7 (indirect)' -> indirect."""
    t = txt.strip()
    tous = t.startswith("tous")
    sans = re.sub(r"\([^)]*\)", "", t)
    nums = [] if tous else [int(x) for x in re.findall(r"\b(\d+)\b", sans)]
    return nums, tous, "indirect" in t


def main():
    fiches = []
    errors = []
    for f in sorted(os.listdir(FICHES)):
        if f.endswith(".md"):
            meta, body = parse(os.path.join(FICHES, f))
            fiches.append((meta, body))
            plans = re.findall(r"plans/(PREREG_[\w]+\.md)", body)
            shas = re.findall(r"\b[0-9a-f]{64}\b", body)
            for p, h in zip(plans, shas):
                real = hashlib.sha256(open(os.path.join(PLANS, p), "rb").read()).hexdigest()
                if real != h:
                    errors.append(f"{f}: empreinte de {p} fausse")
    raw_hits = open(os.path.join(DATA, HITS), "rb").read()
    if hashlib.sha256(raw_hits).hexdigest() != HITS_SHA:
        errors.append(f"data/{HITS} : empreinte fausse")
    if errors:
        sys.exit("\n".join(errors))

    for d in ("fiches", "plans", "data", "assets"):
        os.makedirs(os.path.join(DOCS, d), exist_ok=True)
    open(os.path.join(DOCS, ".nojekyll"), "w").close()
    for a in os.listdir(os.path.join(ROOT, "assets")):
        shutil.copy(os.path.join(ROOT, "assets", a), os.path.join(DOCS, "assets", a))

    # Données de la carte.
    enonces = []
    for line in open(os.path.join(DATA, "enonces_alpoge.tsv"), encoding="utf-8"):
        if line.startswith("#") or not line.strip():
            continue
        n, fichier, famille, resume, cst = line.rstrip("\n").split("\t")
        enonces.append({"n": int(n), "fichier": fichier, "famille": famille, "resume": resume, "constantes": cst})
    order = {"F": 0, "T": 1, "V": 2, "L": 3}
    key = lambda m: (order.get(m["id"][0], 2), int(re.sub(r"\D", "", m["id"]) or 0), m["id"])
    metas = sorted((m for m, _ in fiches), key=key)
    fj = []
    for i, m in enumerate(metas):
        nums, tous, ind = parse_enonces(m["enonce"])
        fj.append({"id": m["id"], "titre": m["titre"], "verdict": m["verdict"], "vclass": VCLASS.get(m["verdict"], ""),
                   "section": m["section"], "case": m["case"], "date": m["date"], "enonce_txt": m["enonce"],
                   "enonces": nums, "tous": tous, "indirect": ind, "ord": i})
    json.dump({"enonces": enonces, "fiches": fj, "vclass": VCLASS},
              open(os.path.join(DOCS, "data", "atlas.json"), "w", encoding="utf-8"), ensure_ascii=False)

    # Données du plan des hits.
    hits = [list(map(int, l.split())) for l in raw_hits.decode().splitlines() if l and not l.startswith("#")]
    json.dump({"cmax": 30_000_000, "source": f"data/{HITS}", "sha256": HITS_SHA, "h": hits},
              open(os.path.join(DOCS, "data", "hits.json"), "w"), separators=(",", ":"))
    shutil.copy(os.path.join(DATA, HITS), os.path.join(DOCS, "data", HITS))

    for meta, body in fiches:
        title = f'{meta["id"]} — {meta["titre"]}'
        head = (f'<p class="meta"><a href="../fiches.html">Fiches</a> · {html.escape(meta["section"])}</p>'
                f"<h1>{html.escape(title)}</h1><p>{badge(meta['verdict'])} · "
                f"<span class=meta>case {meta['case']} : {CASES.get(meta['case'], '')} · {meta['date']}</span></p>")
        open(os.path.join(DOCS, "fiches", meta["id"] + ".html"), "w", encoding="utf-8").write(
            page(title, head + md(body), up="../"))
    for p in sorted(os.listdir(PLANS)):
        raw = open(os.path.join(PLANS, p), "rb").read()
        h = hashlib.sha256(raw).hexdigest()
        body = (f'<p class="meta">Plan scellé</p><h1 class="mono" style="font-size:1.4rem">{html.escape(p)}</h1>'
                f"<p>SHA-256 : <code>{h}</code></p><pre>{html.escape(raw.decode('utf-8'))}</pre>")
        open(os.path.join(DOCS, "plans", p[:-3] + ".html"), "w", encoding="utf-8").write(page(p, body, up="../"))

    # Liste des fiches.
    rows = []
    for sec, label in SECTIONS:
        ms = [m for m in metas if m["section"] == sec]
        rows.append(f"<h2>{html.escape(label)} ({len(ms)})</h2><table><tr><th>Test</th><th>Question</th>"
                    f"<th>Case</th><th>Verdict</th><th>Énoncé bordé</th></tr>")
        for m in ms:
            rows.append(f'<tr><td class="id"><a href="fiches/{m["id"]}.html">{m["id"]}</a></td><td>{html.escape(m["titre"])}</td>'
                        f'<td class="id">{m["case"]}</td><td>{badge(m["verdict"])}</td><td class="id">{html.escape(m["enonce"])}</td></tr>')
        rows.append("</table>")
    intro = md(open(os.path.join(ROOT, "INTRO.md"), encoding="utf-8").read())
    intro = re.sub(r"^<h2>.*?</h2>", "", intro)
    open(os.path.join(DOCS, "fiches.html"), "w", encoding="utf-8").write(
        page("Fiches", f'<h1>Les {len(metas)} fiches</h1><p class="lede">Une fiche par test : question, plan scellé, '
             f'témoin, verdict, énoncé bordé.</p>' + "".join(rows), here="fiches.html"))

    # Accueil : la carte.
    n_ab = sum(1 for f in fj if f["enonces"] or f["tous"])
    home = (f'<h1>Atlas des no-go</h1><p class="lede">Ce qu\'une sonde numérique voit, ou ne voit pas, autour des 41 '
            f'énoncés Lean d\'Alpöge. L\'atlas borde les <span class="sorry">sorry</span>, il ne les remplit pas.</p>'
            f'<h2>La carte</h2><p>Au centre, les 41 énoncés de l\'archive, groupés par famille (plein : au moins une fiche le borde). '
            f'Autour, les {n_ab} fiches qui bordent un énoncé, reliées à lui (pointillés : lien indirect). En bas, les fiches '
            f'hors archive. Survolez un énoncé ou une fiche ; cliquez une fiche pour l\'ouvrir. Le cercle vide marque un '
            f'résultat exhaustif vrai, le point central un résultat peut-être neuf.</p>'
            f'<div class="legend" id="legend" aria-label="Filtrer par verdict"></div>'
            f'<div class="carte-wrap"><div class="carte" id="carte"></div><aside class="panel" id="panel" aria-live="polite">'
            f'<p class="meta">Survolez un énoncé ou une fiche.</p><p>Énoncés : notes de M. Rubinstein, '
            f'<a href="https://math.uwaterloo.ca/~mrubinst/alpoge_41_statements/">Alpöge\'s 41 Lean files described</a> '
            f'(numérotation reprise).</p></aside></div>'
            f'<h2>D\'où ça vient</h2>{intro}')
    open(os.path.join(DOCS, "index.html"), "w", encoding="utf-8").write(
        page("Atlas des no-go", home, here="index.html", wide=True, extra='<script src="assets/carte.js"></script>'))

    hp = ('<h1>Plan de qualité des hits abc</h1>'
          '<p class="lede">Les <span id="nhits">5 529</span> triplets a + b = c, premiers entre eux, a &lt; b, '
          'avec rad(abc) &lt; c et c ≤ 3·10<sup>7</sup>. Recensement exact (V51).</p>'
          '<div class="controls"><label>Seuil de qualité <input type="range" id="qseuil" min="1" max="1.6" step="0.01" value="1.4" '
          'style="width:10rem;vertical-align:middle"></label><span id="qn" class="meta"></span>'
          '<label>Aller à c = <input id="cherche" inputmode="numeric" placeholder="ex. 6436343"></label></div>'
          '<div class="carte-wrap"><div><div class="plot"><canvas id="plot" role="img" '
          'aria-label="Nuage de points : qualité de chaque triplet en fonction de c"></canvas><div class="tip" id="tip"></div></div>'
          '<p class="meta">Survolez un point pour lire le triplet, cliquez pour le détail. Chaque triplet a une adresse '
          'propre (#a+b=c).</p></div>'
          '<aside class="panel" id="detail" aria-live="polite"><p class="meta">Cliquez un point.</p></aside></div>'
          '<h2>Les douze meilleurs</h2><table><tr><th>#</th><th>Triplet</th><th>q</th></tr><tbody id="top"></tbody></table>'
          f'<h2>Source</h2><p>Catalogue <a href="data/{HITS}"><code>{HITS}</code></a> (SHA-256 <code>{HITS_SHA}</code>), '
          'produit par <code>data/v51_hits.py</code> : on énumère les entiers de petit radical et on teste le partenaire. '
          'La qualité q = log c / log rad(abc) est recalculée dans le navigateur.</p>')
    open(os.path.join(DOCS, "hits.html"), "w", encoding="utf-8").write(
        page("Plan des hits", hp, here="hits.html", wide=True, extra='<script src="assets/hits.js"></script>'))
    print(f"{len(fiches)} fiches, {len(os.listdir(PLANS))} plans, {len(hits)} hits, empreintes vérifiées")


if __name__ == "__main__":
    main()
