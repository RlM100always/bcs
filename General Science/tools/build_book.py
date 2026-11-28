#!/usr/bin/env python3
"""Validate the Bengali science book, sync image credits, and build PDF + LaTeX source."""
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString
from weasyprint import HTML
import json, re, subprocess, sys, shutil

ROOT = Path(__file__).resolve().parents[1]
HTML_PATH = ROOT / "book.html"
PDF_PATH = ROOT / "main.pdf"
TEX_PATH = ROOT / "main.tex"
manifest = json.loads((ROOT / "image_sources.json").read_text(encoding="utf-8"))
soup = BeautifulSoup(HTML_PATH.read_text(encoding="utf-8"), "html.parser")
qas = soup.select("section.qa")
assert len(qas) == 251, f"Expected 251 questions, found {len(qas)}"
assert len(soup.select("section.chapter-start")) == 6, "Expected five subject chapters and one appendix"

photo_paths = {item["file"] for item in manifest}
image_paths = []
for img in soup.find_all("img"):
    src = img.get("src", "")
    if src.startswith("http") or src.startswith("data:"):
        raise ValueError(f"Image must be a local asset, not an external URL: {src}")
    path = ROOT / src
    if not path.is_file() or path.stat().st_size < 1024:
        raise FileNotFoundError(f"Missing or invalid image file: {path}")
    image_paths.append(src)
assert len(image_paths) == 23, f"Expected 23 embedded images (13 credited external images + 10 teaching diagrams), found {len(image_paths)}"
assert photo_paths.issubset(set(image_paths)), "At least one credited photograph is not placed in the book."

terms = [
    "পূর্ণ অভ্যন্তরীণ প্রতিফলন","ফটোতড়িৎ ক্রিয়া","আলোক-তড়িৎ ক্রিয়া","তড়িৎচৌম্বক বর্ণালি","তরঙ্গদৈর্ঘ্য",
    "সংকট কোণ","প্রতিসরাঙ্ক","প্রতিসরণ","প্রতিফলন","বিচ্ছুরণ","বিক্ষেপণ","সুসংগত","একবর্ণী","ফোটন","লেজার",
    "ডপলার ক্রিয়া","প্রতিধ্বনি","রিভারবারেশন","শব্দদূষণ","ডেসিবেল","স্থির তরঙ্গ","অগ্রগামী তরঙ্গ","হারমোনিক","উপসুর",
    "চৌম্বক বলরেখা","চৌম্বক ক্ষেত্র","চৌম্বক ডোমেইন","ফেরোচৌম্বক","প্যারাচৌম্বক","ডায়াচৌম্বক","হিস্টেরেসিস","কুরি বিন্দু","তড়িৎচুম্বক",
    "দ্রবীভূত অক্সিজেন","পানি দূষণ","আর্সেনিক","খর পানি","মৃদু পানি","ক্লোরিনেশন","অ্যালগাল ব্লুম","BOD","COD","TDS","DO",
    "অম্লবৃষ্টি","বাফার দ্রবণ","অ্যাকোয়া রেজিয়া","রাজঅম্ল","জারণ","বিজারণ","জারক","বিজারক","প্রশমন বিক্রিয়া","অনুবন্ধী অম্ল","অনুবন্ধী ক্ষারক","pH"
]
terms = sorted(terms, key=len, reverse=True)
for q in qas:
    already = set()
    for node in q.find_all(["p", "li", "td", "th"]):
        if node.find("strong", class_="term"):
            already.update(x.get_text() for x in node.find_all("strong", class_="term"))
            continue
        for text_node in list(node.find_all(string=True, recursive=True)):
            if not isinstance(text_node, NavigableString) or text_node.parent.name in ("strong", "a", "code"):
                continue
            text = str(text_node)
            matches = []
            for term in terms:
                if term in already or term not in text:
                    continue
                pos = text.find(term)
                if pos >= 0:
                    matches.append((pos, term))
            if not matches:
                continue
            pos, term = min(matches, key=lambda pair: pair[0])
            before, after = text[:pos], text[pos+len(term):]
            strong = soup.new_tag("strong", attrs={"class":"term"})
            strong.string = term
            replacement = []
            if before: replacement.append(NavigableString(before))
            replacement.append(strong)
            if after: replacement.append(NavigableString(after))
            text_node.replace_with(*replacement)
            already.add(term)

# Give each question type a distinct answer structure before styling.
for q in qas:
    classes = set(q.get("class", []))
    if "type-process" in classes:
        for ol in q.select("ol"):
            ol_classes = ol.get("class", [])
            if "steps" not in ol_classes:
                ol_classes.append("steps")
                ol["class"] = ol_classes
    if "type-list" in classes:
        for ul in q.select("ul.answer-points"):
            ul_classes = ul.get("class", [])
            if "topic-list" not in ul_classes:
                ul_classes.append("topic-list")
                ul["class"] = ul_classes
    if "type-cause" in classes:
        for ul in q.select("ul.answer-points"):
            ul_classes = ul.get("class", [])
            if "cause-list" not in ul_classes:
                ul_classes.append("cause-list")
                ul["class"] = ul_classes
    if "type-explain" in classes:
        for ul in q.select("ul.answer-points"):
            ul_classes = ul.get("class", [])
            if "explain-list" not in ul_classes:
                ul_classes.append("explain-list")
                ul["class"] = ul_classes
    if "type-definition" in classes:
        for ul in q.select("ul.answer-points"):
            ul_classes = ul.get("class", [])
            if "definition-list" not in ul_classes:
                ul_classes.append("definition-list")
                ul["class"] = ul_classes

for q in qas:
    qnum = q.select_one(".qnumber").get_text(" ", strip=True)
    for card_selector in (".example-box", ".detail-box"):
        for card in q.select(card_selector):
            label = card.find("span")
            if label:
                base = re.sub(r"\s*[·|–-]\s*প্রশ্ন\s*\d+\s*$", "", label.get_text(" ", strip=True))
                label.string = f"{base} · {qnum}"
    box = q.select_one(".formula-box")
    if box:
        label = box.find("span")
        if label:
            label.string = f"সূত্র / সমীকরণ · {qnum}"

meta_by_file = {item["file"]: item for item in manifest}
for fig in soup.select("figure.book-figure"):
    img = fig.find("img")
    if not img: continue
    src = img.get("src", "")
    caption = fig.find("figcaption")
    if not caption:
        caption = soup.new_tag("figcaption")
        fig.append(caption)
    caption_text = img.get("alt") or caption.get_text(" ", strip=True)
    caption.clear()
    caption.append(caption_text)
    if src in meta_by_file:
        item = meta_by_file[src]
        credit = soup.new_tag("span", attrs={"class":"credit"})
        credit.append(f"ছবি: {item['author']} · {item['license']} · পরিবর্তন: আকার/ফাইল অপ্টিমাইজ · ")
        source = soup.new_tag("a", href=item["source_page"]); source.string = "মূল উৎস"
        license_link = soup.new_tag("a", href=item["license_url"]); license_link.string = "লাইসেন্স"
        credit.append(source); credit.append(" · "); credit.append(license_link)
        caption.append(credit)
    else:
        credit = soup.new_tag("span", attrs={"class":"credit"})
        credit.string = "চিত্র: এই বইয়ের জন্য প্রস্তুত শিক্ষামূলক চিত্র; বাস্তব পরীক্ষার ছবি নয়।"
        caption.append(credit)
    img.attrs.pop("loading", None)

source_page = soup.select_one("section.image-sources-page")
if source_page:
    source_page.clear()
    h1 = soup.new_tag("h1"); h1.string = "ছবি ও চিত্রের উৎস এবং লাইসেন্স"; source_page.append(h1)
    intro = soup.new_tag("p")
    intro.string = "এই সংস্করণে ১৩টি উৎস-স্বীকৃত ছবি/চিত্র এবং ১০টি নিজস্ব শিক্ষামূলক চিত্র PDF-এর ভেতরে যুক্ত আছে। আলোকচিত্রগুলো page layout-এর জন্য resize ও compress করা হয়েছে; প্রতিটি ছবির মূল লেখক, উৎস ও লাইসেন্স নিচে দেওয়া হলো।"
    source_page.append(intro)
    ol = soup.new_tag("ol", attrs={"class":"image-credits"})
    for item in manifest:
        li = soup.new_tag("li")
        li.append(f"{item['title']} — {item['author']}; {item['license']}. পরিবর্তন: resize/compression. ")
        a = soup.new_tag("a", href=item["source_page"]); a.string = "মূল ছবি"
        lic = soup.new_tag("a", href=item["license_url"]); lic.string = "লাইসেন্স"
        li.append(a); li.append(" · "); li.append(lic)
        if item.get("used_in"):
            li.append(" · ব্যবহার: " + ", ".join(item["used_in"]))
        ol.append(li)
    source_page.append(ol)
    h2 = soup.new_tag("h2"); h2.string = "নিজস্ব শিক্ষামূলক চিত্র"; source_page.append(h2)
    p = soup.new_tag("p")
    p.string = "ফাইবার অপটিক, তড়িৎচৌম্বক বর্ণালি, রংধনু, কানের শ্রবণপথ, চৌম্বক বলরেখা, পানি শোধন, আর্সেনিক মুক্তি, pH স্কেল, মরিচা এবং টাইট্রেশন কার্ভের চিত্রগুলো বইয়ের জন্য প্রস্তুত করা হয়েছে। এগুলো ধারণা বোঝানোর সরলীকৃত চিত্র।"
    source_page.append(p)

for p in list(soup.find_all("p")):
    if "এই PDF কপিতে বাইরের ছবির ফাইল সরাসরি এমবেড করা হয়নি" in p.get_text(" ", strip=True):
        p.decompose()
for ul in soup.select("ul.image-links"):
    ul.decompose()

style = soup.find("style")
if style:
    css = style.get_text()
    required_css = [
        ".term{color:var(--accent);font-weight:700}",
        ".data-table th:first-child,.data-table td:first-child{width:22%}",
        ".data-table th:nth-child(2),.data-table td:nth-child(2){width:28%}",
        ".data-table th,.data-table td{overflow-wrap:anywhere;word-break:normal}",
        ".formula-box strong.term{display:inline;color:var(--accent);font-family:NotoBengali,sans-serif;font-size:inherit;line-height:inherit;letter-spacing:normal}",
        ".formula-box .formula-note strong.term{display:inline}",
        ".qa.type-definition .lead{background:#173b3b;border-left:1.3mm solid #53c4b8;padding:4mm}",
        ".qa.type-cause .lead{background:#3a2e20;border-left:1.3mm solid #e0ad54;padding:4mm}",
        ".qa.type-explain .lead{background:#2c2940;border-left:1.3mm solid #a494e3;padding:4mm}",
        ".qa.type-list .lead{background:#1d392f;border-left:1.3mm solid #6fc18d;padding:4mm}",
        ".qa.type-process .lead{background:#1b3146;border-left:1.3mm solid #66aee7;padding:4mm}",
        ".qa.type-comparison .lead{background:#3b2b2b;border-left:1.3mm solid #df8a75;padding:4mm}",
        ".qa.type-calculation .lead{background:#253342;border-left:1.3mm solid #e2b35e;padding:4mm}",
        ".qa.type-subparts .lead{background:#3a2f20;border-left:1.3mm solid #e2b35e;padding:4mm}",
        ".qa.type-explain .explain{background:#1c2937;border-left:1mm solid #a494e3;padding:3.5mm 4mm;border-radius:2mm}",
        ".qa .topic-list,.qa .cause-list{display:grid;grid-template-columns:1fr 1fr;gap:2mm;list-style:none;padding-left:0}",
        ".qa .topic-list li,.qa .cause-list li{background:#1b2d3b;border:1px solid #344b5d;border-radius:2mm;padding:2.5mm 3mm;break-inside:avoid}",
        ".qa .definition-list{padding-left:5mm}",
        ".qa .explain-list li{margin-bottom:1.5mm}",
        ".qa ol.steps{counter-reset:step;list-style:none;padding-left:0;display:grid;grid-template-columns:1fr 1fr;gap:2mm}",
        ".qa ol.steps li{counter-increment:step;position:relative;background:#1a3040;border-left:1mm solid #66aee7;border-radius:2mm;padding:3mm 3mm 3mm 10mm;break-inside:avoid}",
        ".qa ol.steps li::before{content:counter(step);position:absolute;left:3mm;top:2.5mm;color:#79c3ee;font-weight:700}",
        ".qa.type-comparison table{font-size:9.5pt;width:100%;table-layout:fixed}",
        ".qa.type-calculation .formula-box{border-left:1.3mm solid #e2b35e;background:#1d2c3c}"
    ]
    for rule in required_css:
        if rule not in css:
            style.append(rule + "\n")

for ch in soup.select("section.chapter-start h1"):
    ch["bookmark-level"] = "1"
for q in qas:
    heading = q.select_one("h3.question")
    if heading:
        heading["bookmark-level"] = "2"

HTML_PATH.write_text("<!doctype html>\n" + str(soup), encoding="utf-8")
HTML(filename=str(HTML_PATH), base_url=str(ROOT)).write_pdf(str(PDF_PATH), presentational_hints=True)

if not shutil.which("pandoc"):
    raise RuntimeError("Pandoc is required to export main.tex.")
pandoc = subprocess.run([
    "pandoc", str(HTML_PATH), "-f", "html", "-t", "latex", "--standalone",
    "-V", "mainfont=Noto Sans Bengali", "-V", "geometry:margin=17mm",
    "-o", str(TEX_PATH)
], cwd=ROOT, capture_output=True, text=True)
if pandoc.returncode != 0:
    print(pandoc.stderr, file=sys.stderr)
    raise SystemExit(pandoc.returncode)

print(f"Built {PDF_PATH.name} ({PDF_PATH.stat().st_size:,} bytes)")
print(f"Built {TEX_PATH.name} ({TEX_PATH.stat().st_size:,} bytes)")
print(f"Validated {len(qas)} questions, {len(image_paths)} embedded images, and {len(manifest)} photo credits.")
