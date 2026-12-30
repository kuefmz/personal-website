"""Run the small notebooks behind the blog pictures and write everything they produce.

    pip install pandas matplotlib nbformat rdflib pyshacl networkx pygments jinja2 pillow
    python notebooks/build.py [article-id ...]
    node notebooks/shoot.mjs

Each block in figures-*.txt starts with "@@ article-id | caption". Its cells are:
    %% md                 text
    %% code               code that is in the notebook but not in the picture
    %% show [csv=name]    code and result shown in the picture; csv=name also saves the last table
    %% article python 0   the code of the article itself, so the two cannot drift apart
    %% data name          copies notebooks/data/name.csv next to the notebook

An article with notebooks/translations/<article-id>.json is also made in German and Hungarian. The file
holds {"de": {"English piece of the block": "German"}, "hu": {...}}. Every piece must occur in the block,
so a changed sentence cannot stay untranslated unnoticed. Excel files have their own <article-id>.sheets.json.
"""
import ast, base64, contextlib, csv, html, io, json, os, re, shutil, sys, tempfile, time, traceback
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import nbformat.v4 as nb
import nbformat
import pandas as pd
from cycler import cycler
from markdown_it import MarkdownIt
from matplotlib import font_manager
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
WORK = Path(os.environ.get("NOTEBOOK_WORK", "/tmp/notebook-figures"))
DOWNLOADS = ROOT / "public/downloads"
NO_DOWNLOAD = {"orbis-recruitment-timeline"}
# Articles that read like a checklist also get a printable one, made from their own lists and tables.
CHECKLISTS = {"recurring-website-audit-monitoring-plan", "scraping-pipeline-missing-updates-recovery",
              "sqlite-postgresql-migration-project-checklist", "llamaindex-pdf-extraction-pilot-evaluation", "crm-accounting-api-integration-scope",
              "product-matching-service-pilot-brief", "github-pages-custom-domain-https-slap-ai", "frontend-backend-secrets-production-deployment",
              "debug-multilingual-sitemap-search-console", "search-console-content-opportunity-workflow",
              "python-pdf-ocr-layout-business-documents", "monitoring-web-scraping-data-quality"}
LIGHT = dict(ink="#231a26", muted="#5b4e58", line="#d9cfd6", paper="#ffffff", c0="#d6337c", c1="#5b3f8f", c2="#f6c3da", c3="#a99ba6")
DARK = dict(ink="#f7f1f5", muted="#c2b3bf", line="#4a3d50", paper="#17121b", c0="#f0559b", c1="#8478d8", c2="#6b2f50", c3="#7d6f7b")


def font():
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont
    target = WORK / "recursive.ttf"
    if not target.exists():
        f = TTFont(ROOT / "public/fonts/recursive-sans-latin.woff2"); f.flavor = None
        if "fvar" in f:
            f = instantiateVariableFont(f, {a.axisTag: (400 if a.axisTag == "wght" else a.defaultValue) for a in f["fvar"].axes})
        f.save(target)
    font_manager.fontManager.addfont(target)
    return font_manager.FontProperties(fname=target).get_name()


def style(name):
    c = LIGHT
    plt.rcParams.update({
        "font.family": [name, "DejaVu Sans"], "font.size": 11, "axes.prop_cycle": cycler(color=[c["c0"], c["c1"], c["c2"], c["c3"]]),
        "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": c["line"], "axes.labelcolor": c["muted"],
        "text.color": c["ink"], "xtick.color": c["muted"], "ytick.color": c["ink"], "axes.facecolor": c["paper"],
        "figure.facecolor": c["paper"], "legend.frameon": False, "figure.dpi": 110, "savefig.bbox": "tight", "axes.axisbelow": True,
        "ytick.major.size": 0, "xtick.major.size": 0, "lines.linewidth": 2.2, "axes.unicode_minus": False,
    })


def parse():
    for file in sorted(HERE.glob("figures-*.txt")):
        for block in re.split(r"^@@ ", file.read_text(), flags=re.M)[1:]:
            head, body = block.split("\n", 1)
            slug, caption = (x.strip() for x in head.split("|", 1))
            cells = []
            for cell in re.split(r"^%% ", body, flags=re.M)[1:]:
                kind, text = cell.split("\n", 1)
                cells.append((kind.split(), text.strip("\n")))
            yield slug, caption, cells


# Articles about speed. The translations show the times measured for the English one, as (csv, runs per value, by row).
TIMED = {"advent-of-code-2026-day-1": ("day-1", 7, False), "advent-of-code-2026-day-3": ("day-3-lookup", 1, True)}
INTRO = {"en": "From the article {} by Jenifer Ciuciu-Kiss.", "de": "Aus dem Artikel {} von Jenifer Ciuciu-Kiss.",
         "hu": "Ciuciu-Kiss Jenifer cikkéből: {}."}


def translations(slug):
    file = HERE / "translations" / f"{slug}.json"
    return json.loads(file.read_text()) if file.exists() else {}


def translate(text, table, used):
    """Replace every known piece, the longest first, without translating a translation again."""
    if not table:
        return text
    pattern = "|".join(re.escape(k) for k in sorted(table, key=len, reverse=True))
    return re.sub(pattern, lambda m: used.add(m[0]) or table[m[0]], text)


@contextlib.contextmanager
def recorded_times(slug, lang):
    if lang == "en" or slug not in TIMED:
        yield; return
    name, runs, by_row = TIMED[slug]
    with open(DOWNLOADS / slug / f"{name}.csv") as file:
        rows = [[float(x) for x in row[1:]] for row in list(csv.reader(file))[1:]]
    values = [v for line in (rows if by_row else zip(*rows)) for v in line]
    clock = iter([t for v in values for _ in range(runs) for t in (0, v / 1000)])
    real = time.perf_counter
    # matplotlib reads the clock too, after the measurements are done.
    time.perf_counter = lambda: (lambda t: real() if t is None else t)(next(clock, None))
    try:
        yield
    finally:
        time.perf_counter = real


def article_code(slug, language, index):
    text = (ROOT / f"src/content/blog/{slug}.md").read_text()
    return re.findall(rf"```{language}\n(.*?)```", text, flags=re.S)[int(index)].rstrip()


def run(code, space):
    """Run one cell like Jupyter does: printed text, figures and the value of the last line."""
    outputs = []
    printed = io.StringIO()

    def show(*_, **__):
        flush()
        for number in plt.get_fignums():
            fig = plt.figure(number)
            svg, png = io.StringIO(), io.BytesIO()
            fig.savefig(svg, format="svg"); fig.savefig(png, format="png", dpi=130)
            outputs.append(("figure", svg.getvalue(), png.getvalue()))
        plt.close("all")

    def flush():
        if printed.getvalue():
            outputs.append(("text", printed.getvalue(), None))
            printed.seek(0); printed.truncate()

    plt.show = show
    tree = ast.parse(code)
    last = tree.body.pop() if tree.body and isinstance(tree.body[-1], ast.Expr) else None
    with contextlib.redirect_stdout(printed):
        exec(compile(tree, "cell", "exec"), space)
        value = eval(compile(ast.Expression(last.value), "cell", "eval"), space) if last else None
    flush()
    if value is not None:
        outputs.append(("table", value, None) if hasattr(value, "to_html") else ("text", repr(value) + "\n", None))
    return outputs


def table_of(space, code, outputs):
    """The table a cell is about: its last value, or else the last table it made."""
    for kind, value, _ in outputs:
        if kind == "table":
            return value.data if hasattr(value, "data") else value
    names = re.findall(r"^(\w+)\s*(?:\[[^\n]*\])?\s*=", code, flags=re.M)
    for name in reversed(names):
        if isinstance(space.get(name), (pd.DataFrame, pd.Series)):
            return space[name]


def recolour(svg, theme):
    for key, value in LIGHT.items():
        svg = svg.replace(value, theme[key])
    return svg[svg.index("<svg"):]


def table_html(value):
    text = value.to_html() if isinstance(value, pd.DataFrame) else value.to_html()
    text = re.sub(r"<style.*?</style>", "", text, flags=re.S)
    return re.sub(r' (id|class|border|style)="[^"]*"', "", text)


def picture(cells, theme, name):
    md = MarkdownIt()
    parts, number = [], 0
    for kind, source, outputs in cells:
        if kind == "md":
            parts.append(f'<div class="md">{md.render(source)}</div>')
            continue
        number += 1
        if kind != "show":
            continue
        code = highlight(source, PythonLexer(), HtmlFormatter(nowrap=True))
        parts.append(f'<div class="cell"><b>[{number}]</b><pre class="in">{code}</pre></div>')
        for what, value, _ in outputs:
            body = (f'<pre class="out">{html.escape(value)}</pre>' if what == "text"
                    else recolour(value, theme) if what == "figure" else table_html(value))
            parts.append(f'<div class="result {what}">{body}</div>')
    variables = ";".join(f"--{k}:{v}" for k, v in theme.items())
    extra = "--field:#f8f5f7;--string:#9c1a57;--word:#5b3f8f;" if name == "light" else "--field:#221a28;--string:#ff8fc3;--word:#a99ff0;"
    return f"""<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:S;src:url(file://{ROOT}/public/fonts/recursive-sans-latin.woff2);font-weight:300 900}}
@font-face{{font-family:M;src:url(file://{ROOT}/public/fonts/recursive-mono-latin.woff2);font-weight:300 900}}
:root{{{variables};{extra}}}*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);font:16px/1.5 S,DejaVu Sans}}
#sheet{{width:880px;padding:28px 28px 24px 16px}}.md{{padding-left:52px;color:var(--muted)}}.md h1,.md h2{{margin:0 0 4px;color:var(--ink);font-size:22px;line-height:1.25}}
.md h2{{margin-top:20px;font-size:19px}}.md p{{margin:0 0 14px}}.md a{{color:var(--string)}}code{{font-family:M,DejaVu Sans Mono;font-size:.92em}}
.cell{{display:grid;grid-template-columns:44px 1fr;gap:8px;margin-top:8px}}.cell b{{padding-top:13px;color:var(--c0);font:13px M;text-align:right}}
pre{{margin:0;font:14px/1.55 M,DejaVu Sans Mono;white-space:pre-wrap;overflow-wrap:anywhere}}.in{{padding:12px 16px;border:1px solid var(--line);border-radius:4px;background:var(--field)}}
.result{{padding:14px 0 4px 68px}}.out{{font-size:14.5px}}.figure svg{{width:100%;height:auto;max-width:740px}}
table{{border-collapse:collapse;font-size:15px}}td,th{{padding:6px 16px 6px 0;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}thead th{{color:var(--muted);font-weight:500}}tbody th{{font-weight:500}}
.k,.kn,.kc,.ow,.kd{{color:var(--word);font-weight:600}}.s1,.s2,.sa,.si,.se,.s,.sd{{color:var(--string)}}.c1{{color:var(--muted);font-style:italic}}.nf,.nc{{font-weight:600}}
</style><div id="sheet">{''.join(parts)}</div>"""


def notebook(slug, caption, cells, lang="en"):
    article = ROOT / (f"src/content/blog/{slug}.md" if lang == "en" else f"src/content/blogTranslations/{lang}/{slug}.md")
    title = re.search(r'^title: "?(.*?)"?$', article.read_text(), flags=re.M)[1]
    book = nb.new_notebook(metadata={"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"},
                                     "language_info": {"name": "python"}})
    link = f"https://jeniferciuciukiss.com{'' if lang == 'en' else '/' + lang}/blog/{slug}/"
    book.cells.append(nb.new_markdown_cell(f"*{INTRO[lang].format(f'[{title}]({link})')}*\n\n{caption}", id="intro"))
    number = 0
    for i, (kind, source, outputs) in enumerate(cells):
        if kind == "md":
            book.cells.append(nb.new_markdown_cell(source, id=f"cell-{i}")); continue
        number += 1
        cell = nb.new_code_cell(source, execution_count=number, id=f"cell-{i}")
        for what, value, png in outputs:
            if what == "text":
                cell.outputs.append(nb.new_output("stream", name="stdout", text=value))
            elif what == "figure":
                cell.outputs.append(nb.new_output("display_data", data={"image/png": base64.b64encode(png).decode(), "text/plain": "<Figure>"}))
            else:
                frame = value.data if hasattr(value, "data") else value
                cell.outputs.append(nb.new_output("execute_result", execution_count=number,
                                                  data={"text/html": table_html(value), "text/plain": frame.to_string()}))
        book.cells.append(cell)
    nbformat.validate(book)
    return nbformat.writes(book)


def checklist(slug):
    text = (ROOT / f"src/content/blog/{slug}.md").read_text()
    title = re.search(r'^title: "?(.*?)"?$', text, flags=re.M)[1]
    text = re.sub(r"```.*?```", "", text.split("---", 2)[2], flags=re.S)
    inline = lambda x: re.sub(r"</?p>", "", MarkdownIt().render(re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", x))).strip()
    sections = []
    for part in re.split(r"^##+ ", text, flags=re.M)[1:]:
        heading, body = part.split("\n", 1)
        groups, lead = "", ""
        for block in re.split(r"\n\s*\n", body.strip()):
            if re.match(r"- |\d+\. ", block):
                rows = [inline(x.rstrip(";.").strip()) for x in re.findall(r"^(?:- |\d+\. )(.*)", block, flags=re.M)]
            elif block.startswith("|"):
                rows = []
                for line in block.strip().split("\n")[2:]:
                    first, *rest = [inline(c.strip()) for c in line.strip().strip("|").split("|")]
                    rows.append(f"<strong>{first}</strong>: {'. '.join(rest)}")
            else:
                lead = block
                continue
            # The sentence before a list says what it is a list of ("keep these private"), so it stays with it.
            groups += (f"<p>{inline(lead)}</p>" if lead else "") + "<ul>" + "".join(f"<li><i></i><span>{r}</span></li>" for r in rows) + "</ul>"
            lead = ""
        if groups:
            sections.append(f"<section><h2>{inline(re.sub(r'^[0-9]+[.] ', '', heading))}</h2>{groups}</section>")
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><title>{html.escape(title)}: checklist</title><style>
@font-face{{font-family:S;src:url(file://{ROOT}/public/fonts/recursive-sans-latin.woff2);font-weight:300 900}}
@page{{size:A4;margin:16mm 17mm}}body{{margin:0;font:10.5pt/1.45 S,sans-serif;color:#231a26}}h1{{margin:0 0 2mm;font-size:20pt;line-height:1.15;text-wrap:balance}}
.from{{margin:0 0 6mm;color:#5b4e58}}a{{color:#9c1a57}}main{{columns:2;column-gap:9mm}}h2,section p{{break-after:avoid}}section{{margin:0 0 5mm}}h2{{margin:0 0 1.5mm;font-size:11.5pt;line-height:1.25;color:#9c1a57}}
p{{margin:0 0 1.5mm}}ul{{margin:0 0 2.5mm;padding:0;list-style:none}}li{{display:grid;grid-template-columns:4mm 1fr;gap:2.5mm;margin-bottom:1.3mm;break-inside:avoid}}i{{width:3.6mm;height:3.6mm;margin-top:.8mm;border:.35mm solid #c2256f;border-radius:.6mm}}code{{font-size:.95em}}
</style><h1>{html.escape(title)}</h1><p class="from">Checklist from the article by Jenifer Ciuciu-Kiss, <a href="https://jeniferciuciukiss.com/blog/{slug}/">jeniferciuciukiss.com/blog/{slug}</a></p><main>{''.join(sections)}</main></html>"""


def main(only):
    WORK.mkdir(parents=True, exist_ok=True)
    style(font())
    manifest_file = ROOT / "src/data/articleFigures.json"
    manifest = json.loads(manifest_file.read_text()) if manifest_file.exists() else {}
    failed = 0
    jobs = []
    for slug, caption, cells in parse():
        if not only or slug in only:
            tables = translations(slug)
            jobs += [(slug, lang, table, caption, cells) for lang, table in [("en", {}), *tables.items()]]
    if os.environ.get("ONLY_TRANSLATIONS"):
        jobs = [job for job in jobs if job[1] != "en"]
    for slug, lang, table, caption, cells in jobs:
        english, used = lang == "en", set()
        sub = "" if english else f"{lang}/"
        folder = DOWNLOADS / slug / sub
        caption = translate(caption, table, used)
        before, scratch = Path.cwd(), tempfile.mkdtemp()
        os.chdir(scratch)
        try:
            space, done, files = {"__name__": "__main__"}, [], []
            for (kind, *options), source in cells:
                source = translate(source, table, used)
                if kind == "md":
                    done.append(("md", source, [])); continue
                if kind == "data":
                    shutil.copy(HERE / "data" / f"{options[0]}.csv", scratch); continue
                if kind == "article":
                    source, kind = article_code(slug, *options), "code"
                if "methods.json" in source:
                    shutil.copy(os.environ["PWC_METHODS"], "methods.json")
                with recorded_times(slug, lang) if "perf_counter" in source or "milliseconds(" in source else contextlib.nullcontext():
                    outputs = run(source, space)
                done.append((kind, source, outputs))
                for option in options:
                    if option.startswith("csv="):
                        frame = table_of(space, source, outputs)
                        folder.mkdir(parents=True, exist_ok=True)
                        keep = not isinstance(frame.index, pd.RangeIndex)
                        frame.to_csv(folder / f"{option[4:]}.csv", index=keep)
                        files.append(f"{sub}{option[4:]}.csv")
            if slug in NO_DOWNLOAD:
                files = []
            else:
                folder.mkdir(parents=True, exist_ok=True)
                (folder / f"{slug}.ipynb").write_text(notebook(slug, caption, done, lang))
                files.insert(0, f"{sub}{slug}.ipynb")
            if slug in CHECKLISTS and english:
                (WORK / f"{slug}.checklist.html").write_text(checklist(slug))
                files.append(f"{slug}-checklist.pdf")
            for name, theme in (("light", LIGHT), ("dark", DARK)):
                (WORK / f"{slug}.{'' if english else lang + '-'}{name}.html").write_text(picture(done, theme, name))
            entry = manifest.setdefault(slug, {})
            (entry if english else entry.setdefault(lang, {})).update(caption=caption, files=files,
                                                kind="plot" if any(w == "figure" for *_, o in done for w, *_ in o) else "notebook")
            print("ok ", slug, lang, files)
            if unused := set(table) - used:
                raise ValueError(f"{lang} translations that do not occur in the block: {sorted(unused)}")
        except Exception:
            failed += 1
            print("BAD", slug); traceback.print_exc(limit=-3)
        finally:
            plt.close("all")  # a failed article must not leave its plot in the next one
            os.chdir(before); shutil.rmtree(scratch)
    manifest_file.write_text(json.dumps(dict(sorted(manifest.items())), ensure_ascii=False, indent=2) + "\n")
    return failed


if __name__ == "__main__":
    sys.exit(main(set(sys.argv[1:])))
