#!/usr/bin/env python3
"""Construit le site statique de l'atlas (docs/) à partir de fiches/, plans/ et data/.

Usage : python3 tools/build_site.py
Aucune dépendance hors bibliothèque standard. Vérifie que chaque empreinte
SHA-256 écrite dans une fiche correspond au plan déposé, et celle du catalogue
des hits. Trois langues : français (racine), anglais (en/), japonais (ja/).
Le corps des fiches reste en français ; titres, verdicts et interface sont traduits.
"""
import hashlib, html, json, os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHES, PLANS, DOCS, DATA = (os.path.join(ROOT, d) for d in ("fiches", "plans", "docs", "data"))
CNAME = "sorry-abc.org"  # domaine personnalisé ; "" pour le débrancher
VCLASS = {"mort": "mort", "indéterminé": "indetermine", "vivant": "vivant",
          "vrai (connu)": "vrai-connu", "vrai (peut-être neuf)": "vrai-neuf", "en cours": "encours"}
LANGS = ["en", "fr", "ja"]
LANG_NAME = {"fr": "FR", "en": "EN", "ja": "日本語"}
PREFIX = {"en": "", "fr": "fr/", "ja": "ja/"}   # anglais à la racine
REPO = "https://github.com/subwheat/atlas-nogo"

S = {  # chaînes de l'interface
 "fr": dict(
  title="Atlas des no-go", nav=["Carte", "Plan des hits", "Fiches", "Dépôt"], theme="clair / sombre",
  foot="Atlas des no-go du papier C · Julien Tournier &amp; AI · texte CC BY 4.0, code MIT",
  sources="sources", verdicts=dict(zip(VCLASS, ["mort", "indéterminé", "vivant", "vrai (connu)", "vrai (peut-être neuf)", "en cours"])),
  cases={"a": "graines / statistique", "b": "recensement exhaustif", "c": "lecture"}, case="case",
  sections=[("abc", "abc et courbes de Frey"), ("farey", "Farey, pavages et 12-gone"),
            ("kit", "Le kit (section à part : ne borde aucun énoncé d'Alpöge)"), ("lecture", "Lectures de l'archive (case c)")],
  th=["Test", "Question", "Case", "Verdict", "Énoncé bordé"],
  fiches_h="Les {n} fiches", fiches_lede="Une fiche par test : question, plan scellé, témoin, verdict, énoncé bordé.",
  lede="Ce qu'une expérience numérique voit, ou ne voit pas, autour des 41 énoncés Lean de Levent Alpöge. Des idées testées, la plupart mortes, gardées pour dire où il est inutile de chercher. L'atlas borde les <span class=sorry>sorry</span>, il ne les remplit pas.",
  carte_h="La carte",
  carte_p="Au centre, les 41 énoncés de l'archive, groupés par famille (plein : au moins une fiche le borde). Autour, les {n} fiches qui bordent un énoncé, reliées à lui (pointillés : lien indirect). En bas, les fiches hors archive. Survolez un énoncé ou une fiche ; cliquez une fiche pour l'ouvrir. Le cercle vide marque un résultat exhaustif vrai, le point central un résultat peut-être neuf.",
  hover="Survolez un énoncé ou une fiche.",
  src="Énoncés : notes de M. Rubinstein, <a href=\"https://math.uwaterloo.ca/~mrubinst/alpoge_41_statements/\">Alpöge's 41 Lean files described</a> (numérotation reprise).",
  origin_h="Le contexte", fiche_note="",
  heads={},
  hits_title="Plan des hits", hits_h="Plan de qualité des hits abc",
  hits_lede="Les <span id=nhits>{n}</span> triplets a + b = c, premiers entre eux, a &lt; b, avec rad(abc) &lt; c et c ≤ {cmax}. Recensement exact (V51).",
  seuil="Seuil de qualité", goto="Aller à c =", hits_help="Survolez un point pour lire le triplet, cliquez pour le détail. Chaque triplet a une adresse propre (#a+b=c).",
  click="Cliquez un point.", top_h="Les douze meilleurs", top_th=["#", "Triplet", "q"], source_h="Source",
  source_p="Catalogue {link} (SHA-256 <code>{sha}</code>), produit par <code>data/v51_hits.py</code> : on énumère les entiers de petit radical et on teste le partenaire. La qualité q = log c / log rad(abc) est recalculée dans le navigateur.",
  plan="Plan scellé",
  console_h="Derniers travaux", console_all="Tout l'historique →", console_new="nouvelle fiche", console_upd="mise à jour",
  encours_h="En cours : plan scellé et publié avant le résultat",
  js=dict(locale="fr-FR", band_farey="Farey, pavages et 12-gone : hors archive", band_kit="Le kit : ne borde aucun énoncé", band_other="Autres fiches : ne bordent aucun énoncé",
          enonce="Énoncé", constantes="Constantes", ends="se termine par", bornes1="borne", bornesN="bornes",
          none="Aucune fiche ne borde encore cet énoncé.", bordered="Énoncé bordé", open="Ouvrir la fiche →",
          case="case", filter="Filtrer par verdict",
          xlab="c (échelle logarithmique)", ylab="qualité q = log c / log rad(abc)", ntrip="Triplet n° {i} sur {n} · rang {r} par qualité",
          qual="qualité q", link="Lien direct :", nq="{k} triplets avec q ≥ {q}", nohit="Aucun hit avec c = {c} (c ≤ {m}).")),
 "en": dict(
  title="Atlas of no-go results", nav=["Map", "Hits plane", "Records", "Repository"], theme="light / dark",
  foot="Atlas of no-go results of paper C · Julien Tournier &amp; AI · text CC BY 4.0, code MIT",
  sources="sources", verdicts=dict(zip(VCLASS, ["dead", "undetermined", "alive", "true (known)", "true (possibly new)", "in progress"])),
  cases={"a": "seeds / statistics", "b": "exhaustive census", "c": "reading"}, case="box",
  sections=[("abc", "abc and Frey curves"), ("farey", "Farey, tilings and the 12-gon"),
            ("kit", "The kit (separate section: borders no statement of Alpöge's)"), ("lecture", "Readings of the archive (box c)")],
  th=["Test", "Question", "Box", "Verdict", "Statement bordered"],
  fiches_h="The {n} records", fiches_lede="One record per test: question, sealed plan, control, verdict, statement bordered.",
  lede="What a numerical experiment sees, or fails to see, around Levent Alpöge's 41 Lean statements. Tested ideas, most of them dead, kept to show where there is no point looking. The atlas borders the <span class=sorry>sorry</span>s; it does not fill them in.",
  carte_h="The map",
  carte_p="At the centre, the archive's 41 statements, grouped by family (filled: at least one record borders it). Around them, the {n} records that border a statement, linked to it (dashed: indirect link). Below, the records outside the archive. Hover a statement or a record; click a record to open it. A hollow circle marks an exhaustive true result, a centre dot a possibly new one.",
  hover="Hover a statement or a record.",
  src="Statements: M. Rubinstein's notes, <a href=\"https://math.uwaterloo.ca/~mrubinst/alpoge_41_statements/\">Alpöge's 41 Lean files described</a> (same numbering).",
  origin_h="Background", fiche_note="The body of this record is in French for now; title and verdict are translated.",
  heads={"Question": "Question", "Plan scellé": "Sealed plan", "Témoin": "Control", "Verdict": "Verdict",
         "Énoncé bordé (archive d'Alpöge)": "Statement bordered (Alpöge's archive)", "Réplication": "Replication", "Verrou formel (Lean 4)": "Formal lock (Lean 4)"},
  hits_title="Hits plane", hits_h="Quality plane of the abc hits",
  hits_lede="The <span id=nhits>{n}</span> triples a + b = c, coprime, a &lt; b, with rad(abc) &lt; c and c ≤ {cmax}. Exact census (V51).",
  seuil="Quality threshold", goto="Go to c =", hits_help="Hover a point to read the triple, click for details. Each triple has its own address (#a+b=c).",
  click="Click a point.", top_h="The twelve best", top_th=["#", "Triple", "q"], source_h="Source",
  source_p="Catalogue {link} (SHA-256 <code>{sha}</code>), produced by <code>data/v51_hits.py</code>: enumerate the integers of small radical and test the partner. The quality q = log c / log rad(abc) is recomputed in the browser.",
  plan="Sealed plan",
  console_h="Latest work", console_all="Full history →", console_new="new record", console_upd="updated",
  encours_h="In progress: plan sealed and published before the result",
  js=dict(locale="en-GB", band_farey="Farey, tilings and the 12-gon: outside the archive", band_kit="The kit: borders no statement", band_other="Other records: border no statement",
          enonce="Statement", constantes="Constants", ends="ends with", bornes1="border", bornesN="borders",
          none="No record borders this statement yet.", bordered="Statement bordered", open="Open the record →",
          case="box", filter="Filter by verdict",
          xlab="c (log scale)", ylab="quality q = log c / log rad(abc)", ntrip="Triple no. {i} of {n} · rank {r} by quality",
          qual="quality q", link="Direct link:", nq="{k} triples with q ≥ {q}", nohit="No hit with c = {c} (c ≤ {m}).")),
 "ja": dict(
  title="ノーゴー・アトラス", nav=["地図", "ヒット平面", "カード", "リポジトリ"], theme="ライト / ダーク",
  foot="論文 C のノーゴー・アトラス · Julien Tournier &amp; AI· 本文 CC BY 4.0、コード MIT",
  sources="ソース", verdicts=dict(zip(VCLASS, ["死", "未決", "生存", "真（既知）", "真（新規の可能性）", "進行中"])),
  cases={"a": "種・統計", "b": "全数調査", "c": "読解"}, case="区分",
  sections=[("abc", "abc とフライ曲線"), ("farey", "ファレイ、タイリング、12 角形"),
            ("kit", "キット（別枠：アルペーゲの命題を縁取らない）"), ("lecture", "アーカイブの読解（区分 c）")],
  th=["検定", "問い", "区分", "判定", "縁取る命題"],
  fiches_h="{n} 枚のカード", fiches_lede="一つの検定に一枚：問い、封印された計画、対照、判定、縁取る命題。",
  lede="レヴェント・アルペーゲの 41 の Lean 命題の周りで、数値実験が何を見るか、何を見ないか。検定したアイデアの多くは死んだが、探しても無駄な場所を示すために残してある。アトラスは <span class=sorry>sorry</span> を縁取るが、埋めはしない。",
  carte_h="地図",
  carte_p="中央にアーカイブの 41 命題を系統ごとに配置（塗りつぶし：少なくとも一枚のカードが縁取る）。周囲に、命題を縁取る {n} 枚のカードを命題と線で結ぶ（点線：間接的な結びつき）。下段はアーカイブ外のカード。命題やカードにカーソルを重ね、カードをクリックすると開く。白抜きの円は全数調査で真、中心の点は新規の可能性を示す。",
  hover="命題またはカードにカーソルを重ねてください。",
  src="命題：M. ルビンシュタインのノート <a href=\"https://math.uwaterloo.ca/~mrubinst/alpoge_41_statements/\">Alpöge's 41 Lean files described</a>（番号も同じ）。",
  origin_h="背景", fiche_note="このカードの本文は現在フランス語のみです。タイトルと判定は翻訳済みです。",
  heads={"Question": "問い", "Plan scellé": "封印された計画", "Témoin": "対照", "Verdict": "判定",
         "Énoncé bordé (archive d'Alpöge)": "縁取る命題（アルペーゲのアーカイブ）", "Réplication": "再現", "Verrou formel (Lean 4)": "形式的検証（Lean 4）"},
  hits_title="ヒット平面", hits_h="abc ヒットの質の平面",
  hits_lede="互いに素で a &lt; b、rad(abc) &lt; c かつ c ≤ {cmax} を満たす <span id=nhits>{n}</span> 個の三つ組 a + b = c。厳密な全数調査（V51）。",
  seuil="質のしきい値", goto="c に移動 =", hits_help="点にカーソルを重ねると三つ組を表示、クリックで詳細。各三つ組には固有のアドレス（#a+b=c）がある。",
  click="点をクリックしてください。", top_h="上位 12", top_th=["#", "三つ組", "q"], source_h="出典",
  source_p="カタログ {link}（SHA-256 <code>{sha}</code>）、<code>data/v51_hits.py</code> で生成：根基の小さい整数を列挙し、相手を検査する。質 q = log c / log rad(abc) はブラウザで再計算している。",
  plan="封印された計画",
  console_h="最新の作業", console_all="すべての履歴 →", console_new="新規", console_upd="更新",
  encours_h="進行中：結果の前に封印・公開した計画",
  js=dict(locale="ja-JP", band_farey="ファレイ、タイリング、12 角形：アーカイブ外", band_kit="キット：どの命題も縁取らない", band_other="その他のカード：どの命題も縁取らない",
          enonce="命題", constantes="定数", ends="末尾は", bornes1="枚の縁取り", bornesN="枚の縁取り",
          none="この命題を縁取るカードはまだない。", bordered="縁取る命題", open="カードを開く →",
          case="区分", filter="判定で絞り込む",
          xlab="c（対数目盛）", ylab="質 q = log c / log rad(abc)", ntrip="三つ組 {n} 個中 {i} 番 · 質の順位 {r}",
          qual="質 q", link="直接リンク：", nq="q ≥ {q} の三つ組 {k} 個", nohit="c = {c} のヒットはない（c ≤ {m}）。")),
}
CST = {"fr": {}, "en": {"explicites": "explicit", "calculables": "computable", "en partie": "partly"},
       "ja": {"explicites": "明示的", "calculables": "計算可能", "en partie": "一部"}}
NAV_PAGES = ["index.html", "hits.html", "fiches.html", "https://github.com/subwheat/atlas-nogo"]
THEME_JS = ("<script>(function(){var t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t;})();"
            "function toggleTheme(){var d=document.documentElement,dark=d.dataset.theme?d.dataset.theme==='dark':"
            "matchMedia('(prefers-color-scheme: dark)').matches;d.dataset.theme=dark?'light':'dark';"
            "localStorage.setItem('theme',d.dataset.theme);document.dispatchEvent(new Event('themechange'));}</script>")


# Traductions : fiches/<lang>/<ID>.md commence par <!-- source fr: <empreinte> -->, l'empreinte
# du corps français traduit. Si le français change, le build avertit (sans échouer).
# Après avoir mis une traduction à jour : python3 tools/build_site.py --stamp ID [ID…]
STAMP_RE = re.compile(r"<!-- source fr: ([0-9a-f]{12}) -->\n?")
def fr_hash(body):
    return hashlib.sha256(body.strip().encode("utf-8")).hexdigest()[:12]

def stamp(ids):
    for i in ids:
        body = parse(os.path.join(FICHES, i + ".md"))[1]
        for lang in LANGS:
            tr = os.path.join(FICHES, lang, i + ".md")
            if lang == "fr" or not os.path.exists(tr):
                continue
            txt = STAMP_RE.sub("", open(tr, encoding="utf-8").read(), count=1)
            open(tr, "w", encoding="utf-8").write(f"<!-- source fr: {fr_hash(body)} -->\n" + txt)
            print("tamponné", lang, i)

def parse(path):
    txt = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n(.*)", txt, re.S)
    meta = dict(l.split(": ", 1) for l in m.group(1).splitlines() if ": " in l)
    return meta, m.group(2)


def md(s, up="../", heads=None):
    """Markdown minimal : titres ##, listes, gras, code, tableaux à barres verticales,
    et ![légende](assets/x.svg) qui insère le SVG dans la page (il hérite ainsi des couleurs du thème)."""
    out, inlist, rows = [], False, []
    def inline(line):
        t = html.escape(line)
        t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
        t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
        return re.sub(r"plans/(PREREG_[\w]+)\.md", rf'<a href="{up}plans/\1.html">plans/\1.md</a>', t)
    def flush():
        nonlocal rows
        if rows:
            cells = [[inline(c.strip()) for c in r.strip().strip("|").split("|")] for r in rows]
            body = [c for c in cells if not all(re.fullmatch(r":?-+:?", x) for x in c)]
            out.append('<div class="tablewrap"><table><tr>' + "".join(f"<th>{c}</th>" for c in body[0]) + "</tr>"
                       + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in body[1:]) + "</table></div>")
            rows = []
    for line in s.splitlines():
        if line.startswith("|"):
            if inlist:
                out.append("</ul>"); inlist = False
            rows.append(line); continue
        flush()
        t = inline(line)
        img = re.fullmatch(r"!\[(.*?)\]\(assets/([\w.-]+\.svg)\)", line.strip())
        if img:
            svg = open(os.path.join(ROOT, "assets", img.group(2)), encoding="utf-8").read()
            out.append(("</ul>" if inlist else "") + f'<figure class="schema">{svg}<figcaption>{inline(img.group(1))}</figcaption></figure>'); inlist = False
        elif line.startswith("## "):
            h = (heads or {}).get(line[3:].strip(), t[3:])
            out.append(("</ul>" if inlist else "") + f"<h2>{h}</h2>"); inlist = False
        elif line.startswith("- "):
            out.append(("" if inlist else "<ul>") + f"<li>{t[2:]}</li>"); inlist = True
        elif line.strip():
            out.append(("</ul>" if inlist else "") + f"<p>{t}</p>"); inlist = False
    flush()
    if inlist:
        out.append("</ul>")
    return "\n".join(out)


def page(lang, title, body, rel, here="", extra="", wide=False):
    """rel : chemin de la page depuis la racine de sa langue (ex. 'fiches/T10.html')."""
    s = S[lang]
    depth = rel.count("/") + (1 if PREFIX[lang] else 0)
    up = "../" * depth                    # vers la racine du site
    lup = "../" * rel.count("/")          # vers la racine de la langue
    nav = "".join(f'<a href="{h if h.startswith("http") else lup + h}"{" aria-current=page" if h == here else ""}>{l}</a>'
                  for h, l in zip(NAV_PAGES, s["nav"]))
    langs = " ".join(f'<a href="{up}{PREFIX[l]}{rel}" hreflang="{l}" lang="{l}"'
                     f'{" aria-current=true" if l == lang else ""}>{LANG_NAME[l]}</a>' for l in LANGS)
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{up}{PREFIX[l]}{rel}">' for l in LANGS)
    return (f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>{html.escape(title)} · sorry-abc</title>{alt}"
            f'<link rel="stylesheet" href="{up}assets/carnet.css">{THEME_JS}</head><body>'
            f'<div class="page{" wide" if wide else ""}"><header class="top">'
            f'<a class="logo" href="{lup}index.html">sorry<b>-</b>abc</a><nav>{nav}</nav><span class="sp"></span>'
            f'<span class="langs">{langs}</span>'
            f'<button class="theme" onclick="toggleTheme()">{s["theme"]}</button></header>'
            f'<main>{body}</main><footer class="foot">{s["foot"]} · '
            f'<a href="https://github.com/subwheat/atlas-nogo">{s["sources"]}</a></footer></div>'
            f'<script>window.ROOT="{up}";window.LANG="{lang}";window.LP="{lup}";'
            f'window.T={json.dumps(s["js"], ensure_ascii=False)};</script>{extra}</body></html>')


def badge(lang, v):
    return f'<span class="v {VCLASS.get(v, "")}">{html.escape(S[lang]["verdicts"].get(v, v))}</span>'


def parse_enonces(txt):
    """'4 ; 17' -> [4, 17] ; 'tous (…)' -> tous ; '7 (indirect)' -> indirect."""
    t = txt.strip()
    tous = t.startswith("tous")
    sans = re.sub(r"\([^)]*\)", "", t)
    nums = [] if tous else [int(x) for x in re.findall(r"\b(\d+)\b", sans)]
    return nums, tous, "indirect" in t


def tsv(path):
    for line in open(path, encoding="utf-8"):
        if line.strip() and not line.startswith("#"):
            yield line.rstrip("\n").split("\t")


def commits(n=12):
    """Derniers commits de travaux : ceux qui touchent une fiche française (fiches/*.md).
    Pour chacun : (sha, date Europe/Paris, [(statut A/M, ID, verdict à ce commit)]). [] hors d'un dépôt git."""
    try:
        out = subprocess.run(["git", "log", "--no-merges", f"-n{n}", "--date=iso-strict", "--name-status",
                              "--pretty=format:\x1e%H\x1f%ad", "--", ":(glob)fiches/*.md"],
                             cwd=ROOT, capture_output=True, text=True, check=True).stdout
    except Exception:
        return []
    from datetime import datetime
    from zoneinfo import ZoneInfo
    res = []
    for blk in out.split("\x1e")[1:]:
        lines = blk.strip().splitlines()
        h, d = lines[0].split("\x1f")
        d = datetime.fromisoformat(d).astimezone(ZoneInfo("Europe/Paris")).strftime("%Y-%m-%d %H:%M")
        items = []
        for l in lines[1:]:
            parts = l.split("\t")
            st, path = parts[0][0], parts[-1]
            if st == "D" or not re.fullmatch(r"fiches/[^/]+\.md", path):
                continue
            try:
                txt = subprocess.run(["git", "show", f"{h}:{path}"], cwd=ROOT, capture_output=True,
                                     text=True, check=True).stdout
                v = re.search(r"^verdict: (.*)$", txt, re.M).group(1).strip()
            except Exception:
                v = ""
            items.append(("A" if st == "A" else "M", path[7:-3], v))
        if items:
            res.append((h, d, items))
    return res


def console(lang, titre):
    s = S[lang]
    rows = []
    for h, d, items in commits():
        for st, i, v in items:
            rows.append(f'<li><a href="{REPO}/commit/{h}"><span class="sha">{h[:7]}</span></a> <span class="d">{d}</span> '
                        f'<span class="m"><a href="fiches/{i}.html">{i}</a> {html.escape(titre(i))} · {badge(lang, v)} '
                        f'<span class="meta">{s["console_new"] if st == "A" else s["console_upd"]}</span></span></li>')
    rows = rows[:12]
    if not rows:
        return ""
    return (f'<section class="console" aria-label="{s["console_h"]}"><h2>{s["console_h"]}</h2>'
            f'<ol>{"".join(rows)}</ol><p class="meta">Europe/Paris · <a href="{REPO}/commits/main">{s["console_all"]}</a></p></section>')


def write(lang, rel, content):
    p = os.path.join(DOCS, PREFIX[lang], rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(content)


def main():
    fiches, errors = [], []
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
    sums = dict(reversed(l.split()) for l in open(os.path.join(DATA, "SHA256SUMS"), encoding="utf-8")
                if l.strip() and not l.startswith("#"))
    for name, h in sums.items():
        if hashlib.sha256(open(os.path.join(DATA, name), "rb").read()).hexdigest() != h:
            errors.append(f"data/{name} : empreinte fausse")
    cats = []   # catalogues de hits : data/*hits*.txt, en-tête « … <= c <= N … »
    for name in os.listdir(DATA):
        if "hits" in name and name.endswith(".txt"):
            m = re.search(r"<=\s*c\s*<=\s*(\d+)", open(os.path.join(DATA, name), encoding="utf-8").readline())
            if m:
                cats.append((int(m.group(1)), name))
            if name not in sums:
                errors.append(f"data/{name} : absent de data/SHA256SUMS")
    CMAX, HITS = max(cats)
    HITS_SHA = sums.get(HITS, "")
    raw_hits = open(os.path.join(DATA, HITS), "rb").read()
    titres = {r[0]: {"en": r[1], "ja": r[2]} for r in tsv(os.path.join(DATA, "i18n", "titres.tsv"))}
    for m, _ in fiches:
        if m["id"] not in titres:   # pas bloquant : on garde le titre français
            print(f"avertissement : data/i18n/titres.tsv n'a pas de titre EN/JA pour {m['id']}")
            titres[m["id"]] = {"en": m["titre"], "ja": m["titre"]}
    if errors:
        sys.exit("\n".join(errors))
    hits = [list(map(int, l.split())) for l in raw_hits.decode().splitlines() if l and not l.startswith("#")]

    if os.path.isdir(DOCS):
        for d in ("en", "fr", "ja", "fiches"):
            shutil.rmtree(os.path.join(DOCS, d), ignore_errors=True)
    for d in ("fiches", "plans", "data", "assets"):
        os.makedirs(os.path.join(DOCS, d), exist_ok=True)
    open(os.path.join(DOCS, ".nojekyll"), "w").close()
    if CNAME:
        open(os.path.join(DOCS, "CNAME"), "w").write(CNAME + "\n")   # domaine personnalisé (GitHub Pages)
    elif os.path.exists(os.path.join(DOCS, "CNAME")):
        os.remove(os.path.join(DOCS, "CNAME"))
    for a in os.listdir(os.path.join(ROOT, "assets")):
        shutil.copy(os.path.join(ROOT, "assets", a), os.path.join(DOCS, "assets", a))

    en_tr = {int(r[0]): r[1:] for r in tsv(os.path.join(DATA, "i18n", "enonces.tsv"))}
    enonces = {l: [] for l in LANGS}
    for n, fichier, famille, resume, cst in tsv(os.path.join(DATA, "enonces_alpoge.tsv")):
        n = int(n); fe, re_, fj, rj = en_tr[n]
        for l, fam, res in (("fr", famille, resume), ("en", fe, re_), ("ja", fj, rj)):
            enonces[l].append({"n": n, "fichier": fichier, "famille": fam, "resume": res, "constantes": CST[l].get(cst, cst)})
    order = {"F": 0, "T": 1, "V": 2, "L": 3}
    key = lambda m: (order.get(m["id"][0], 2), int(re.sub(r"\D", "", m["id"]) or 0), m["id"])
    metas = sorted((m for m, _ in fiches), key=key)
    byid = {m["id"]: m for m in metas}
    tit = lambda lang, m: m["titre"] if lang == "fr" else titres[m["id"]][lang]

    stale = []
    for lang in LANGS:
        s = S[lang]
        fj = []
        for i, m in enumerate(metas):
            nums, tous, ind = parse_enonces(m["enonce"])
            fj.append({"id": m["id"], "titre": tit(lang, m), "verdict": m["verdict"],
                       "vlabel": s["verdicts"].get(m["verdict"], m["verdict"]), "vclass": VCLASS.get(m["verdict"], ""),
                       "section": m["section"], "case": m["case"], "date": m["date"], "enonce_txt": m["enonce"],
                       "enonces": nums, "tous": tous, "indirect": ind, "ord": i})
        json.dump({"enonces": enonces[lang], "fiches": fj, "vclass": VCLASS, "vlabel": s["verdicts"]},
                  open(os.path.join(DOCS, "data", f"atlas.{lang}.json"), "w", encoding="utf-8"), ensure_ascii=False)

        for meta, body in fiches:
            title = f'{meta["id"]} — {tit(lang, meta)}'
            tr = os.path.join(FICHES, lang, meta["id"] + ".md")
            if lang != "fr" and os.path.exists(tr):
                body_l, body_lang, note = open(tr, encoding="utf-8").read(), lang, ""
                mm = STAMP_RE.match(body_l)
                if not mm or mm.group(1) != fr_hash(body):
                    stale.append(f"{lang}/{meta['id']}")
                body_l = STAMP_RE.sub("", body_l, count=1)
            else:
                body_l, body_lang = body, "fr"
                note = f'<p class="note">{s["fiche_note"]}</p>' if s["fiche_note"] else ""
            head = (f'<p class="meta"><a href="../fiches.html">{s["nav"][2]}</a> · {html.escape(meta["section"])}</p>'
                    f"<h1>{html.escape(title)}</h1><p>{badge(lang, meta['verdict'])} · "
                    f"<span class=meta>{s['case']} {meta['case']} : {s['cases'].get(meta['case'], '')} · {meta['date']}</span></p>{note}")
            up = "../" * (1 + bool(PREFIX[lang]))
            write(lang, f"fiches/{meta['id']}.html",
                  page(lang, title, head + f'<div lang="{body_lang}">{md(body_l, up, s["heads"])}</div>', f"fiches/{meta['id']}.html"))

        rows = []
        for sec, label in [("__encours", s["encours_h"])] + s["sections"]:
            ms = [m for m in metas if (m["verdict"] == "en cours" if sec == "__encours" else m["section"] == sec)]
            if not ms:
                continue
            rows.append(f"<h2>{html.escape(label)} ({len(ms)})</h2><table><tr>" + "".join(f"<th>{h}</th>" for h in s["th"]) + "</tr>")
            for m in ms:
                rows.append(f'<tr><td class="id"><a href="fiches/{m["id"]}.html">{m["id"]}</a></td><td>{html.escape(tit(lang, m))}</td>'
                            f'<td class="id">{m["case"]}</td><td>{badge(lang, m["verdict"])}</td><td class="id">{html.escape(m["enonce"])}</td></tr>')
            rows.append("</table>")
        write(lang, "fiches.html", page(lang, s["nav"][2], f'<h1>{s["fiches_h"].format(n=len(metas))}</h1>'
              f'<p class="lede">{s["fiches_lede"]}</p>' + "".join(rows), "fiches.html", here="fiches.html"))

        intro_file = {"fr": "INTRO.md", "en": "INTRO.en.md", "ja": "INTRO.ja.md"}[lang]
        intro = re.sub(r"^<h2>.*?</h2>\n<p>(.*?)</p>\n<h2>.*?</h2>", r'<p class="meta">\1</p>',
                       md(open(os.path.join(ROOT, intro_file), encoding="utf-8").read()), count=1, flags=re.S)
        intro = intro.replace("<h2>", "<h3>").replace("</h2>", "</h3>")
        n_ab = sum(1 for f in fj if f["enonces"] or f["tous"])
        home = (f'<h1>{s["title"]}</h1><p class="lede">{s["lede"]}</p>'
                f'<h2>{s["carte_h"]}</h2><p>{s["carte_p"].format(n=n_ab)}</p>'
                f'<div class="legend" id="legend"></div>'
                f'<div class="carte-wrap"><div class="carte" id="carte"></div><aside class="panel" id="panel" aria-live="polite">'
                f'<p class="meta">{s["hover"]}</p><p>{s["src"]}</p></aside></div>'
                f'{console(lang, lambda i: tit(lang, byid[i]) if i in byid else "")}<h2>{s["origin_h"]}</h2>{intro}')
        up = "../" if PREFIX[lang] else ""
        write(lang, "index.html", page(lang, s["title"], home, "index.html", here="index.html", wide=True,
                                       extra=f'<script src="{up}assets/carte.js"></script>'))

        e = len(str(CMAX)) - 1
        cm = f"{CMAX // 10**e}·10<sup>{e}</sup>" if CMAX % 10**e == 0 else f"{CMAX:,}"
        nh = f"{len(hits):,}".replace(",", " " if lang == "fr" else ",")
        hp = (f'<h1>{s["hits_h"]}</h1><p class="lede">{s["hits_lede"].format(n=nh, cmax=cm)}</p>'
              f'<div class="controls"><label>{s["seuil"]} <input type="range" id="qseuil" min="1" max="1.6" step="0.01" value="1.4" '
              f'style="width:10rem;vertical-align:middle"></label><span id="qn" class="meta"></span>'
              f'<label>{s["goto"]} <input id="cherche" inputmode="numeric" placeholder="6436343"></label></div>'
              f'<div class="carte-wrap"><div><div class="plot"><canvas id="plot" role="img" aria-label="{s["hits_h"]}"></canvas>'
              f'<div class="tip" id="tip"></div></div><p class="meta">{s["hits_help"]}</p></div>'
              f'<aside class="panel" id="detail" aria-live="polite"><p class="meta">{s["click"]}</p></aside></div>'
              f'<h2>{s["top_h"]}</h2><table><tr>' + "".join(f"<th>{h}</th>" for h in s["top_th"]) + '</tr><tbody id="top"></tbody></table>'
              f'<h2>{s["source_h"]}</h2><p>' + s["source_p"].format(
                  link=f'<a href="{up}data/{HITS}"><code>{HITS}</code></a>', sha=HITS_SHA) + '</p>')
        write(lang, "hits.html", page(lang, s["hits_title"], hp, "hits.html", here="hits.html", wide=True,
                                      extra=f'<script src="{up}assets/hits.js"></script>'))

    # Anciens liens /en/… : redirection vers la racine (l'anglais y est par défaut).
    for rel in ["index.html", "hits.html", "fiches.html"] + [f"fiches/{m['id']}.html" for m in metas]:
        target = "../" * (rel.count("/") + 1) + rel
        p_ = os.path.join(DOCS, "en", rel)
        os.makedirs(os.path.dirname(p_), exist_ok=True)
        open(p_, "w", encoding="utf-8").write(
            f'<!DOCTYPE html><meta charset="utf-8"><title>sorry-abc</title><link rel="canonical" href="{target}">'
            f'<meta http-equiv="refresh" content="0; url={target}"><script>location.replace("{target}"+location.hash)</script>'
            f'<a href="{target}">{target}</a>')

    for p in sorted(os.listdir(PLANS)):
        raw = open(os.path.join(PLANS, p), "rb").read()
        h = hashlib.sha256(raw).hexdigest()
        body = (f'<p class="meta">Plan scellé</p><h1 class="mono" style="font-size:1.4rem">{html.escape(p)}</h1>'
                f"<p>SHA-256 : <code>{h}</code></p><pre>{html.escape(raw.decode('utf-8'))}</pre>")
        write("en", f"plans/{p[:-3]}.html", page("en", p, body, f"plans/{p[:-3]}.html").replace(
            '<span class="langs">', '<span class="langs" hidden>'))

    json.dump({"cmax": CMAX, "source": f"data/{HITS}", "sha256": HITS_SHA, "h": hits},
              open(os.path.join(DOCS, "data", "hits.json"), "w"), separators=(",", ":"))
    shutil.copy(os.path.join(DATA, HITS), os.path.join(DOCS, "data", HITS))
    old = os.path.join(DOCS, "data", "atlas.json")
    if os.path.exists(old):
        os.remove(old)
    if stale:
        msg = (f"{len(stale)} traduction(s) en retard sur le français : {', '.join(stale)}. "
               "Mettre à jour fiches/<lang>/<ID>.md puis : python3 tools/build_site.py --stamp <ID>")
        print(("::warning title=Traductions en retard::" if os.environ.get("GITHUB_ACTIONS") else "AVERTISSEMENT : ") + msg)
    print(f"{len(fiches)} fiches × {len(LANGS)} langues, {len(os.listdir(PLANS))} plans, {len(hits)} hits, empreintes vérifiées")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--stamp"]:
        stamp(sys.argv[2:] or sorted(f[:-3] for f in os.listdir(FICHES) if f.endswith(".md")))
    else:
        main()
