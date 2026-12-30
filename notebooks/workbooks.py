"""Excel files, example data and the sample report that readers get with an article.

    pip install openpyxl pymupdf
    python notebooks/workbooks.py      # needs LibreOffice and Chrome

LibreOffice opens and saves each workbook once, so the results of the formulas are stored in the file.

An article with notebooks/translations/<article-id>.sheets.json also gets its files in German and Hungarian.
The file holds {"de": {"English text": "German"}, "hu": {...}}, and common.sheets.json holds what all workbooks share.
Sheet names, cells, choices and the texts inside formulas are translated. A missing text stops the script.
"""
import json, re, subprocess, tempfile
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public/downloads"
INK, PINK, PALE, LINE = "231A26", "9C1A57", "FBE6F0", "D9CFD6"
RED, GREEN = PatternFill("solid", bgColor="F9D0D0"), PatternFill("solid", bgColor="D5EDDB")
thin = Side(style="thin", color=LINE)


def sheet(book, name, title, note, headers, widths, first=False):
    ws = book.active if first else book.create_sheet()
    ws.title = name
    ws.sheet_view.showGridLines = False
    ws["A1"], ws["A2"] = title, note
    ws["A1"].font = Font(size=16, bold=True, color=PINK)
    ws["A2"].font = Font(color="5B4E58")
    for i, width in enumerate(widths, 1):
        ws.column_dimensions[L(i)].width = width
    for i, text in enumerate(headers, 1):
        c = ws.cell(4, i, text)
        c.font, c.fill = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor=PINK)
        c.alignment = Alignment(wrap_text=True, vertical="center")
    if headers:
        ws.freeze_panes = "A5"
    ws.page_setup.orientation, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = "landscape", 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    return ws


def rows(ws, data, start=5, blank=0, columns=None):
    columns = columns or max(len(r) for r in data)
    for r in range(start, start + len(data) + blank):
        values = data[r - start] if r - start < len(data) else []
        for c in range(1, columns + 1):
            cell = ws.cell(r, c, values[c - 1] if c <= len(values) else None)
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            cell.border = Border(bottom=thin)
    return start + len(data) + blank - 1


def choices(ws, cells, options):
    rule = DataValidation(type="list", formula1='"' + ",".join(options) + '"', allow_blank=True)
    ws.add_data_validation(rule); rule.add(cells)


def calculated(ws, cells):
    for row in ws[cells]:
        for c in row:
            c.fill = PatternFill("solid", fgColor=PALE)


def colour(ws, cells, formula, fill):
    ws.conditional_formatting.add(cells, FormulaRule(formula=[formula], fill=fill))


def tables(slug):
    """The texts for each language: those of the article, plus those that every workbook uses."""
    folder = Path(__file__).resolve().parent / "translations"
    file = folder / f"{slug}.sheets.json"
    if not file.exists():
        return {}
    common = json.loads((folder / "common.sheets.json").read_text())
    return {lang: {**common[lang], **table} for lang, table in json.loads(file.read_text()).items()}


def translate(book, table, lang, slug):
    missing = set()

    def text(value):
        if value in table:
            return table[value]
        if value.startswith("From https://"):
            return table["From"] + f" https://jeniferciuciukiss.com/{lang}/blog/{slug}/"
        if re.search(r"[A-Za-z]{2}", value):
            missing.add(value)
        return value

    def formula(value):
        # Excel compares texts, so the words in a formula must match the translated cells. "<>Done" keeps its sign.
        value = re.sub(r'"([<>=]*)([^"]*)"', lambda m: f'"{m[1]}{text(m[2])}"', value)
        for old, new in names.items():
            value = value.replace(f"'{old}'!", f"'{new}'!") if " " in old else re.sub(rf"\b{old}!", f"'{new}'!", value)
        return value

    names = {ws.title: text(ws.title) for ws in book}
    for ws in book:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str):
                    c.value = formula(c.value) if c.value.startswith("=") else text(c.value)
        for rule in ws.data_validations.dataValidation:
            rule.formula1 = '"' + ",".join(text(x) for x in rule.formula1.strip('"').split(",")) + '"'
        for group in ws.conditional_formatting:
            for rule in group.rules:
                rule.formula = [formula(x) for x in rule.formula]
        ws.title = names[ws.title]
    if missing:
        raise ValueError(f"No {lang} translation in {slug}.sheets.json for: " + "\n".join(sorted(missing)))


def save(book, slug, name):
    with tempfile.TemporaryDirectory() as tmp:
        book.save(f"{tmp}/{name}")
        store(book, OUT / slug, name)
        for lang, table in tables(slug).items():
            copy = load_workbook(f"{tmp}/{name}")
            translate(copy, table, lang, slug)
            store(copy, OUT / slug / lang, name)
    print("ok ", slug, name)


def store(book, folder, name):
    folder.mkdir(parents=True, exist_ok=True)
    book.properties.creator = "Jenifer Ciuciu-Kiss"
    with tempfile.TemporaryDirectory() as tmp:
        book.save(f"{tmp}/{name}")
        subprocess.run(["soffice", "--headless", "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", str(folder), f"{tmp}/{name}"],
                       check=True, capture_output=True)


def about(book, slug, lines):
    ws = sheet(book, "Read me", "How to use this file", f"From https://jeniferciuciukiss.com/blog/{slug}/", [], [100])
    for i, line in enumerate(lines, 4):
        ws.cell(i, 1, line).alignment = Alignment(wrap_text=True, vertical="top")
    ws.cell(len(lines) + 5, 1, "Pink cells are calculated. Example rows are invented: overwrite them with your own.").font = Font(italic=True)


def audit():
    slug, book = "website-audit-deliverables-action-plan", Workbook()
    ws = sheet(book, "Action plan", "Website action plan", "One row per problem. Sort by priority, highest first.",
               ["ID", "Finding", "Page", "Evidence", "Effort 1-5", "Effect 1-5", "Priority", "Owner", "Status", "Done when", "Checked again on"],
               [7, 34, 26, 36, 9, 9, 10, 15, 14, 40, 16], first=True)
    data = [
        ["F-01", "Enquiry button opens a missing page", "/services/", "404 on 12 Jan, screenshot 01", 1, 5, None, "Maintainer", "Open", "The button opens the contact page on phone and desktop"],
        ["F-02", "Main image on the home page is 4.2 MB", "/", "Network tab, screenshot 02", 1, 3, None, "Maintainer", "In progress", "The image is under 300 KB and still looks sharp"],
        ["F-03", "Opening hours are missing", "/contact/", "Screenshot 03", 1, 2, None, "Owner", "Done", "Hours are on the page and match Google Maps"],
        ["F-04", "Eight pages share one title", "/services/*", "List in sheet Coverage", 2, 3, None, "Marketing", "Open", "Every page has its own title"],
        ["F-05", "Navigation hides the price page", "All pages", "Clicks needed: 4", 5, 4, None, "Agency", "Open", "The price page is one click from the home page"],
    ]
    last = rows(ws, data, blank=45, columns=11)
    for r in range(5, last + 1):
        ws[f"G{r}"] = f'=IF(OR(E{r}="",F{r}=""),"",ROUND(F{r}/E{r},1))'
    calculated(ws, f"G5:G{last}")
    choices(ws, f"E5:F{last}", "12345"); choices(ws, f"I5:I{last}", ["Open", "In progress", "Done", "Will not fix"])
    colour(ws, f"G5:G{last}", 'AND(G5<>"",G5>=3)', RED); colour(ws, f"I5:I{last}", 'I5="Done"', GREEN)
    ws.auto_filter.ref = f"A4:K{last}"
    cov = sheet(book, "Coverage", "What was checked, and what was not", "An unchecked page is not a good page. Write down why it was left out.",
                ["Page", "Phone", "Desktop", "Form tested", "Note"], [36, 14, 14, 14, 60])
    end = rows(cov, [["/", "Checked", "Checked", "No form", ""], ["/services/", "Checked", "Checked", "No form", ""],
                     ["/contact/", "Checked", "Checked", "Checked", "Test message arrived"],
                     ["/booking/", "Not checked", "Not checked", "Not checked", "Runs on another company's system, no access"]], blank=30, columns=5)
    choices(cov, f"B5:D{end}", ["Checked", "Not checked", "No form"])
    colour(cov, f"B5:D{end}", 'B5="Not checked"', RED)
    s = sheet(book, "Summary", "Summary for the first page of your report", "Fills itself from the other two sheets.", ["What", "Number"], [46, 16])
    P, C = f"'Action plan'!", "Coverage!"
    rows(s, [["Problems found", f"=COUNTA({P}B5:B{last})"], ["Still open", f'=COUNTIF({P}I5:I{last},"Open")+COUNTIF({P}I5:I{last},"In progress")'],
             ["Done", f'=COUNTIF({P}I5:I{last},"Done")'], ["Priority 3 or higher and not done", f'=COUNTIFS({P}G5:G{last},">=3",{P}I5:I{last},"<>Done")'],
             ["Problems without an owner", f'=SUMPRODUCT(({P}B5:B{last}<>"")*({P}H5:H{last}=""))'],
             ["Pages checked on a phone", f'=COUNTIF({C}B5:B{end},"Checked")'], ["Pages not checked on a phone", f'=COUNTIF({C}B5:B{end},"Not checked")']])
    calculated(s, "B5:B11")
    about(book, slug, ["1. Write each problem in Action plan, with the page and your evidence.", "2. Score effort and effect from 1 to 5 together with the website owner.",
                       "3. Give every row one owner and one sentence that says when it is done.", "4. List the pages in Coverage, also the ones you could not check.", "5. Copy the numbers from Summary into your report."])
    save(book, slug, "website-action-plan.xlsx")


def matching():
    slug, book = "ecommerce-product-matching-across-stores-languages", Workbook()
    ws = sheet(book, "Pairs", "Test your product matching", "Fill in what your system decided and what a person says. Start with 50 pairs, and choose difficult ones.",
               ["Offer A", "Offer B", "System says", "Person says", "Result", "Why it is difficult"], [38, 38, 15, 15, 22, 40], first=True)
    data = [["Nora desk lamp 40 cm", "Schreibtischlampe Nora", "Same", "Same", None, "Other language"], ["Nora desk lamp 40 cm", "Nora desk lamp 60 cm", "Same", "Different", None, "Only the size differs"],
            ["Tavo mug blue", "Tavo mug blue, set of 4", "Different", "Different", None, "Pack size"], ["Lumi night light", "Veilleuse Lumi", "Ask a person", "Same", None, "No barcode"]]
    last = rows(ws, data, blank=96, columns=6)
    for r in range(5, last + 1):
        ws[f"E{r}"] = (f'=IF(OR(C{r}="",D{r}=""),"",IF(C{r}="Ask a person","Sent to a person",IF(C{r}=D{r},"Correct",'
                       f'IF(C{r}="Same","WRONG PRICE SHOWN","Missed match"))))')
    calculated(ws, f"E5:E{last}")
    choices(ws, f"C5:C{last}", ["Same", "Different", "Ask a person"]); choices(ws, f"D5:D{last}", ["Same", "Different"])
    colour(ws, f"E5:E{last}", 'E5="WRONG PRICE SHOWN"', RED); colour(ws, f"E5:E{last}", 'E5="Correct"', GREEN)
    s = sheet(book, "Summary", "How safe is your matching?", "Fills itself from the pairs.", ["What", "Number"], [58, 14])
    E = f"Pairs!E5:E{last}"
    rows(s, [["Pairs tested", f'=COUNTIF({E},"?*")'], ["Correct", f'=COUNTIF({E},"Correct")'], ["Wrong price shown (merged two different products)", f'=COUNTIF({E},"WRONG PRICE SHOWN")'],
             ["Missed match", f'=COUNTIF({E},"Missed match")'], ["Sent to a person", f'=COUNTIF({E},"Sent to a person")'],
             ["Of the pairs merged by the system, share that is wrong", f'=IF(COUNTIF(Pairs!C5:C{last},"Same")=0,"",B7/COUNTIF(Pairs!C5:C{last},"Same"))']])
    s["B10"].number_format = "0%"; calculated(s, "B5:B10")
    about(book, slug, ["1. Collect pairs that look alike: other sizes, sets, other languages, similar brands.", "2. Let a person decide first, without seeing what the system said.",
                       "3. Enter the decision of your system.", "4. Look at the red rows first. Each one is a price comparison that would be wrong."])
    save(book, slug, "product-matching-test.xlsx")


def migration():
    slug, book = "sqlite-to-postgresql-production-migration", Workbook()
    ws = sheet(book, "Cutover", "The day you switch", "Rehearse this once on a copy and write down the real minutes.",
               ["Step", "What", "Who", "Minutes in rehearsal", "Minutes for real", "Done", "Stop if"], [7, 50, 16, 13, 13, 9, 54], first=True)
    steps = [("Tell users when the app will be read-only", ""), ("Stop all writes: app, scheduled jobs, admin pages", "Anything still writes to SQLite"),
             ("Copy the SQLite file and keep the copy untouched", "The copy does not open"), ("Run the preflight check on the copy", "A column has types you did not expect"),
             ("Export and import into an empty PostgreSQL database", "Any error. Fix the script, never the data by hand"), ("Repair the ID sequences", "A test insert gets an ID that exists"),
             ("Compare both databases in sheet Compare", "Any row says CHECK"), ("Point the app to PostgreSQL and deploy", "The app does not start"),
             ("Test: sign in, create, change and delete one record", "Any of them fails"), ("Decide: stay or go back", "This is the last moment to go back without losing data"),
             ("Allow writes again", ""), ("Take the first PostgreSQL backup and restore it somewhere", "The restore fails")]
    last = rows(ws, [[i, a, None, None, None, None, b] for i, (a, b) in enumerate(steps, 1)], columns=7)
    ws.cell(last + 1, 2, "Total minutes").font = Font(bold=True)
    for c in "DE":
        ws[f"{c}{last + 1}"] = f"=SUM({c}5:{c}{last})"
    calculated(ws, f"D{last + 1}:E{last + 1}"); choices(ws, f"F5:F{last}", ["Yes"]); colour(ws, f"F5:F{last}", 'F5="Yes"', GREEN)
    c = sheet(book, "Compare", "Same data on both sides?", "Run the same query on SQLite and on PostgreSQL and paste both answers.",
              ["Table", "Question", "SQLite", "PostgreSQL", "Result"], [22, 46, 18, 18, 12])
    end = rows(c, [["accounts", "SELECT COUNT(*)", 1250, 1250], ["accounts", "SELECT MIN(id)", 1, 1], ["accounts", "SELECT MAX(id)", 1312, 1312], ["accounts", "COUNT(*) WHERE active is true", 1100, 1098],
                   ["invoices", "SELECT COUNT(*)"], ["invoices", "SELECT SUM(amount)"], ["invoices", "COUNT(*) without a matching account"]], blank=30, columns=5)
    for r in range(5, end + 1):
        c[f"E{r}"] = f'=IF(OR(C{r}="",D{r}=""),"",IF(C{r}=D{r},"OK","CHECK"))'
    calculated(c, f"E5:E{end}"); colour(c, f"E5:E{end}", 'E5="CHECK"', RED); colour(c, f"E5:E{end}", 'E5="OK"', GREEN)
    about(book, slug, ["1. Go through Cutover with a copy of your database. Write down the minutes.", "2. Fill Compare with your own tables. Counts are not enough, so add sums and missing links.",
                       "3. Agree who decides to go back, before the day itself.", "4. On the day, tick off each step. If a stop condition is true, stop."])
    save(book, slug, "sqlite-to-postgresql-cutover-plan.xlsx")


def extraction():
    slug, book = "evaluate-pdf-extraction-accuracy-python", Workbook()
    ws = sheet(book, "Values", "Expected and extracted values", "One row per document and field. Leave a cell empty if the value is not there.",
               ["Document", "Field", "Expected (typed by a person)", "Extracted (from your tool)", "Result", "Kind of mistake"], [18, 18, 32, 32, 16, 26], first=True)
    data = [["invoice-01", "number", "'001", "'001"], ["invoice-01", "total", "12.50", "12.50"], ["invoice-01", "due date", "2026-10-01", "2026-10-01"],
            ["invoice-02", "number", "'002", "'002"], ["invoice-02", "total", "20.00", "21.00", None, "Misread digit"], ["invoice-02", "due date", "2026-10-01", None, None, "Not found"],
            ["invoice-03", "number", "'003", "'003"], ["invoice-03", "total", "30.00", "30.00"], ["invoice-03", "due date", None, "2026-01-10", None, "Made up"]]
    data = [[v.lstrip("'") if isinstance(v, str) else v for v in row] for row in data]
    last = rows(ws, data, blank=291, columns=6)
    for r in range(5, last + 1):
        ws[f"C{r}"].number_format = ws[f"D{r}"].number_format = "@"
        ws[f"E{r}"] = (f'=IF(B{r}="","",IF(AND(C{r}="",D{r}=""),"Correct, empty",IF(EXACT(TRIM(C{r}),TRIM(D{r})),"Correct",'
                       f'IF(D{r}="","Missed",IF(C{r}="","Made up","Wrong")))))')
    calculated(ws, f"E5:E{last}")
    colour(ws, f"E5:E{last}", 'OR(E5="Wrong",E5="Made up")', RED); colour(ws, f"E5:E{last}", 'LEFT(E5,LEN("Correct"))="Correct"', GREEN)
    choices(ws, f"F5:F{last}", ["Misread digit", "Not found", "Wrong column", "Wrong page", "Made up", "Date format"])
    f = sheet(book, "By field", "Which field fails?", "Type your field names in column A.", ["Field", "Values", "Correct", "Wrong", "Missed", "Made up", "Correct in %"], [22, 11, 11, 11, 11, 11, 13])
    rows(f, [["number"], ["total"], ["due date"]], blank=9, columns=7)
    for r in range(5, 17):
        base = f"Values!$B$5:$B${last},$A{r},Values!$E$5:$E${last}"
        f[f"B{r}"] = f'=IF($A{r}="","",COUNTIF(Values!$B$5:$B${last},$A{r}))'
        for col, what in zip("CDEF", ["Correct*", "Wrong", "Missed", "Made up"]):
            f[f"{col}{r}"] = f'=IF($A{r}="","",COUNTIFS({base},"{what}"))'
        f[f"G{r}"] = f'=IF(OR($A{r}="",B{r}=0),"",C{r}/B{r})'; f[f"G{r}"].number_format = "0%"
    calculated(f, "B5:G16")
    d = sheet(book, "By document", "How many documents need no person?", "Type your document names in column A.", ["Document", "Fields", "Not correct", "Ready to use"], [24, 11, 13, 15])
    rows(d, [["invoice-01"], ["invoice-02"], ["invoice-03"]], blank=97, columns=4)
    for r in range(5, 105):
        d[f"B{r}"] = f'=IF($A{r}="","",COUNTIF(Values!$A$5:$A${last},$A{r}))'
        d[f"C{r}"] = f'=IF($A{r}="","",B{r}-COUNTIFS(Values!$A$5:$A${last},$A{r},Values!$E$5:$E${last},"Correct*"))'
        d[f"D{r}"] = f'=IF($A{r}="","",IF(B{r}=0,"no values",IF(C{r}=0,"Yes","No")))'
    d["F4"], d["F5"] = "Documents ready", '=COUNTIF(D5:D104,"Yes")/MAX(1,COUNTIF(D5:D104,"Yes")+COUNTIF(D5:D104,"No"))'
    d["F4"].font, d["F5"].number_format, d.column_dimensions["F"].width = Font(bold=True), "0%", 18
    calculated(d, "B5:D104"); calculated(d, "F5:F5"); colour(d, "D5:D104", 'D5="No"', RED); colour(d, "D5:D104", 'D5="Yes"', GREEN)
    about(book, slug, ["1. Pick 20 to 30 real documents, also the ugly ones.", "2. A person types the correct values in Values, before looking at the tool.", "3. Paste what your tool extracted next to them. Use the same date and number format on both sides.",
                       "4. Read By field to see what to repair, and By document to see how much work is left for people."])
    save(book, slug, "pdf-extraction-scorecard.xlsx")


def graph():
    slug, book = "knowledge-graph-vs-relational-product-data", Workbook()
    ws = sheet(book, "Decision", "Tables or a knowledge graph?", "Answer each question from 0 (no) to 3 (very much). Think of your data today, not in five years.",
               ["Question", "Answer 0-3", "Speaks for"], [84, 13, 16], first=True)
    g = ["Do you combine sources that use different words for the same thing?", "Do other teams or organisations need to understand your data without asking you?",
         "Do you need to keep it when two sources disagree, and say who said what?", "Do new kinds of relationships appear every few months?", "Do your questions follow long chains of relationships?"]
    t = ["Do you mostly read and write one record at a time?", "Has the structure stayed the same for a year?", "Do you need strict transactions, for example for orders or payments?",
         "Does your team know SQL, but not SPARQL or RDF?", "Would one mapping table solve the problem with different words?"]
    last = rows(ws, [[q, a, "Graph"] for q, a in zip(g, [3, 1, 2, 1, 1])] + [[q, a, "Tables"] for q, a in zip(t, [3, 2, 3, 3, 1])])
    choices(ws, f"B5:B{last}", "0123")
    ws["A16"], ws["B16"] = "Points for a graph (of 15)", f'=SUMIF(C5:C{last},"Graph",B5:B{last})'
    ws["A17"], ws["B17"] = "Points for tables (of 15)", f'=SUMIF(C5:C{last},"Tables",B5:B{last})'
    ws["A19"] = '=IF(AND(B16>=8,B17>=8),"Keep your tables and add a small graph on top, for the meaning only.",IF(B16>=B17+3,"A graph is worth a small test. Try it with one real question.","Stay with tables. Look again when a new source arrives."))'
    ws["A19"].font = Font(size=13, bold=True, color=PINK); ws["A19"].alignment = Alignment(wrap_text=True)
    calculated(ws, "B16:B17"); calculated(ws, "A19:A19")
    ws["A21"] = "This is a starting point for a discussion in your team. The limits (8 points and 3 points) are my own rule of thumb, not a scientific result."
    ws["A21"].alignment = Alignment(wrap_text=True); ws["A21"].font = Font(italic=True, color="5B4E58")
    save(book, slug, "graph-or-tables-scorecard.xlsx")


def report():
    """A sample of the finished report, as a PDF, and its translations in report.<language>.html."""
    slug = "website-audit-deliverables-action-plan"
    head = f"""<style>
@font-face{{font-family:S;src:url(file://{ROOT}/public/fonts/recursive-sans-latin.woff2);font-weight:300 900}}
@page{{size:A4;margin:17mm}}body{{margin:0;font:10.5pt/1.5 S,sans-serif;color:#231a26}}h1{{margin:0;font-size:23pt;line-height:1.15}}h2{{margin:8mm 0 2mm;font-size:14pt;color:#9c1a57;break-after:avoid}}
p{{margin:0 0 3mm}}.m{{color:#5b4e58}}table{{width:100%;border-collapse:collapse;font-size:9.5pt}}th{{text-align:left;color:#5b4e58;font-weight:500}}td,th{{padding:2mm 3mm 2mm 0;border-bottom:.3mm solid #d9cfd6;vertical-align:top}}tr{{break-inside:avoid}}
.f{{break-inside:avoid;margin-top:5mm;padding:4mm 5mm;border:.3mm solid #d9cfd6;border-radius:1.5mm}}.f h3{{margin:0 0 2mm;font-size:11.5pt}}.f p{{margin:0 0 1.2mm}}a{{color:#9c1a57}}</style>"""
    english = f"""<!doctype html><html lang="en"><meta charset="utf-8"><title>Sample website audit report</title>
<h1>Website audit: Example Bakery</h1><p class="m">Sample report. The bakery and every finding are invented. Made by Jenifer Ciuciu-Kiss, <a href="https://jeniferciuciukiss.com/blog/{slug}/">jeniferciuciukiss.com</a></p>
<h2>The short version</h2><p>I checked 12 of 13 pages on a phone and on a desktop. <strong>One problem needs repair today: the enquiry button opens a missing page.</strong> Two more take less than an hour each. The new navigation can wait until the next larger change.</p>
<table><tr><th>Order</th><th>What to do</th><th>Who</th><th>Effort</th><th>Effect</th></tr>
<tr><td>1</td><td>Repair the enquiry button</td><td>Maintainer</td><td>1</td><td>5</td></tr><tr><td>2</td><td>Make the main image smaller</td><td>Maintainer</td><td>1</td><td>3</td></tr>
<tr><td>3</td><td>Add the opening hours</td><td>Owner</td><td>1</td><td>2</td></tr><tr><td>4</td><td>Give eight pages their own title</td><td>Marketing</td><td>2</td><td>3</td></tr><tr><td>5</td><td>Show the price page in the navigation</td><td>Agency</td><td>5</td><td>4</td></tr></table>
<h2>The findings</h2>
<div class="f"><h3>F-01: The enquiry button opens a missing page</h3><p><strong>Where:</strong> all three service pages, phone and desktop</p><p><strong>Evidence:</strong> the button points to /contact-us/, which answers "404 not found". The page is now called /contact/.</p><p><strong>Why it matters:</strong> a visitor who wants to order cannot reach you this way.</p><p><strong>Repair:</strong> point the button to /contact/ and redirect the old address.</p><p><strong>Done when:</strong> the button opens the contact page on a phone and on a desktop, and the old address does too.</p></div>
<div class="f"><h3>F-02: The main image is 4.2 MB</h3><p><strong>Where:</strong> home page</p><p><strong>Evidence:</strong> file size in the network tab of the browser. The image is 6,000 pixels wide and shown at 1,200.</p><p><strong>Why it matters:</strong> on a slow connection visitors look at an empty box first.</p><p><strong>Repair:</strong> save it at 1,600 pixels as WebP.</p><p><strong>Done when:</strong> the file is under 300 KB and still looks sharp.</p></div>
<div class="f"><h3>F-03: The opening hours are missing</h3><p><strong>Where:</strong> contact page</p><p><strong>Evidence:</strong> no hours on the page. Google Maps shows them.</p><p><strong>Why it matters:</strong> people have to leave the website to find out if you are open.</p><p><strong>Done when:</strong> the hours are on the page and match Google Maps.</p></div>
<h2>What I could not check</h2><p>The booking page runs on another company's system and I had no access. It is <strong>not</strong> confirmed to work. Please book one test appointment yourself.</p>
<p>I also did not look at sales or visitor numbers, so this report does not say how much money any problem costs.</p>
<h2>What happens next</h2><p>The maintainer repairs numbers 1 and 2. After that I open the same pages again and mark each finding as done or still open, with the date.</p></html>"""
    versions = {"": english}
    for lang in ("de", "hu"):
        versions[lang] = (Path(__file__).resolve().parent / f"translations/report.{lang}.html").read_text()
    for lang, text in versions.items():
        folder = OUT / slug / lang
        folder.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "report.html"; page.write_text(text.replace("<h1>", head + "<h1>", 1))
            subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={folder / 'sample-audit-report.pdf'}", page.as_uri()], check=True, capture_output=True)
    print("ok ", slug, "sample-audit-report.pdf")


def turtle():
    """The two files of the SHACL article, exactly as they are printed in it."""
    import re
    slug = "shacl-validation-python-rdf-data"
    blocks = re.findall(r"```turtle\n(.*?)```", (ROOT / f"src/content/blog/{slug}.md").read_text(), flags=re.S)
    for name, text in zip(("shapes.ttl", "data.ttl"), blocks):
        (OUT / slug / name).write_text(text)
    print("ok ", slug, "shapes.ttl, data.ttl")


def invoices():
    """The example PDF, made by the code in the notebook."""
    import json
    slug = "pdf-document-processing-python-pipeline"
    book = json.loads((OUT / slug / f"{slug}.ipynb").read_text())
    code = next("".join(c["source"]) for c in book["cells"] if c["cell_type"] == "code")
    with tempfile.TemporaryDirectory() as tmp:
        exec(code.replace("example-invoices.pdf", f"{tmp}/example-invoices.pdf"), {})
        (OUT / slug / "example-invoices.pdf").write_bytes(Path(tmp, "example-invoices.pdf").read_bytes())
    print("ok ", slug, "example-invoices.pdf")


if __name__ == "__main__":
    for make in (audit, matching, migration, extraction, graph, report, turtle, invoices):
        make()
