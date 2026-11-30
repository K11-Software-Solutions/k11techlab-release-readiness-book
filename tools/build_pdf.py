"""Build the PDF edition from the built site, so the website and the PDF always have the same content.

    mkdocs build
    python tools/build_pdf.py [path to the playwright package]     # writes pdf/release-readiness-agent.pdf

It reads the nav from mkdocs.yml, takes each built page's article, and makes one print-ready HTML file with a
copyright page, a table of contents, chapter page breaks and links rewritten to point inside the book. The cover is
printed separately (full bleed, no page number) and put in front. Needs Node with Playwright, and pymupdf.
"""

from __future__ import annotations

import html
import re
import subprocess
import sys
from pathlib import Path

import yaml
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
OUT = ROOT / "pdf"

COVER = """
<section class="cover">
  <div class="cover-brand">K11 SOFTWARE SOLUTIONS</div>
  <h1 class="cover-title">Release Readiness<br/>Agent</h1>
  <p class="cover-subtitle">Shipping with Evidence</p>
  <p class="cover-sub">The K11 QA manual: testing with AI agents and MCP servers,<br/>and release decisions you can defend</p>
  <div class="cover-verdicts"><span class="v ship">Ship</span><span class="v cond">Conditions</span>
    <span class="v human">Needs a person</span><span class="v block">Block</span></div>
  <p class="cover-author">Kavita Jadhav</p>
  <p class="cover-edition">First edition · November 2026</p>
</section>
"""


class _Loader(yaml.SafeLoader):
    pass


_Loader.add_multi_constructor("tag:yaml.org,2002:python/", lambda loader, suffix, node: None)
CONFIG = yaml.load((ROOT / "mkdocs.yml").read_text("utf-8"), Loader=_Loader)


def pages():
    """[(part title, page title, md path)] in nav order, skipping Home (the cover replaces it)."""
    out = []
    for entry in CONFIG["nav"]:
        (title, value), = entry.items()
        if isinstance(value, str):
            continue
        for sub in value:
            (ptitle, md), = sub.items()
            out.append((title, ptitle, md))
    return out


def page_id(md: str) -> str:
    return "p-" + re.sub(r"[^a-z0-9]+", "-", md.lower().removesuffix(".md")).strip("-")


def resolve(md: str, href: str) -> str:
    """A site-relative link from page md, as the target page's path ('part2/05-playwright/')."""
    parts = md.removesuffix(".md").split("/")  # the built page lives at <md without .md>/index.html
    for seg in href.split("/"):
        if seg == "..":
            if parts:
                parts.pop()
        elif seg and seg != ".":
            parts.append(seg)
    return "/".join(parts).removesuffix("index.html").rstrip("/") + "/"


def chapter_html(md: str, url_to_id: dict[str, str]) -> str:
    soup = BeautifulSoup((SITE / md.removesuffix(".md") / "index.html").read_text("utf-8"), "html.parser")
    art = soup.select_one("article.md-content__inner")
    for sel in ("a.headerlink", "a.md-content__button", ".md-source-file", "nav.md-tags"):
        for el in art.select(sel):
            el.decompose()
    for tabs in art.select(".tabbed-set"):  # print every tab, each under its own label
        labels = [lb.get_text(strip=True) for lb in tabs.select(".tabbed-labels > label")]
        for label, block in zip(labels, tabs.select(".tabbed-content > .tabbed-block")):
            tag = soup.new_tag("p", attrs={"class": "tab-label"})
            tag.string = label
            block.insert(0, tag)
    pid = page_id(md)
    for el in art.select("[id]"):  # heading ids must be unique across the whole book
        el["id"] = f"{pid}--{el['id']}"
    for a in art.select("a[href]"):
        href = a["href"]
        if href.startswith(("http://", "https://", "mailto:")):
            continue
        path, _, frag = href.partition("#")
        tid = pid if not path else url_to_id.get(resolve(md, path))
        if tid:
            a["href"] = f"#{tid}--{frag}" if frag else f"#{tid}"
        else:
            a["href"] = CONFIG["site_url"].rstrip("/") + "/" + resolve(md, href)
    h1 = art.find("h1")
    if h1:
        h1["id"] = pid
    return art.decode_contents()


def versions_table() -> str:
    text = (ROOT / "docs" / "index.md").read_text("utf-8")
    section = text.split("## The tools in this edition", 1)[1].split("\n## ", 1)[0]
    link = re.compile(r"\[([^]]+)\]\([^)]+\)")
    rows = []
    for line in section.splitlines():
        if line.startswith("| ["):
            cells = [c.strip() for c in line.strip("|").split("|")][:2]
            rows.append("<tr>" + "".join("<td>" + html.escape(link.sub(r"\1", c)) + "</td>" for c in cells) + "</tr>")
    return "".join(rows)


def main() -> None:
    entries = pages()
    url_to_id = {md.removesuffix(".md") + "/": page_id(md) for _, _, md in entries}
    body, toc, last_part = [], [], None
    for part, title, md in entries:
        if part != last_part:
            part_id = "part-" + re.sub(r"[^a-z0-9]+", "-", part.lower()).strip("-")
            body.append(f'<section class="part" id="{part_id}"><h1>{html.escape(part)}</h1></section>')
            toc.append(f'<li class="toc-part"><a href="#{part_id}">{html.escape(part)}</a></li>')
            last_part = part
        toc.append(f'<li><a href="#{page_id(md)}">{html.escape(title)}</a></li>')
        body.append(f'<section class="chapter">{chapter_html(md, url_to_id)}</section>')

    style = (ROOT / "tools" / "pdf.css").read_text("utf-8")
    site_url = html.escape(CONFIG["site_url"])
    book = (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        f"<title>{html.escape(CONFIG['site_name'])}</title><style>{style}</style>"
        '<script src="https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.min.js"></script></head><body>'
        '<section class="copyright"><p><strong>Release Readiness Agent</strong><br/>Shipping with Evidence<br/>The K11 QA manual</p>'
        "<p>© 2026 Kavita Jadhav, K11 Software Solutions.</p>"
        "<p>This edition is licensed under Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International "
        "(CC BY-NC-SA 4.0): creativecommons.org/licenses/by-nc-sa/4.0. The tools it describes are MIT licensed.</p>"
        f"<p>The free online edition, updated with the tools: {site_url}</p>"
        f'<p>This edition describes:</p><table class="versions"><tbody>{versions_table()}</tbody></table>'
        "<p>Every command, option, rule and tool listed in this book was taken from the released versions above; "
        "the reference appendices were generated from the installed packages.</p>"
        "<p>K11 Software Solutions · k11softwaresolutions.com</p></section>"
        f'<section class="toc"><h1>Contents</h1><ol>{"".join(toc)}</ol></section>'
        + "".join(body)
        + "<script>document.querySelectorAll('pre.mermaid code').forEach(c => { c.parentElement.textContent = c.textContent; });"
        "mermaid.initialize({ startOnLoad: false, theme: 'neutral', securityLevel: 'strict' });"
        "mermaid.run({ querySelector: '.mermaid' }).then(() => document.body.setAttribute('data-ready', '1'))"
        ".catch(() => document.body.setAttribute('data-ready', 'error'));</script></body></html>"
    )
    cover = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
             f"<style>{style}\n@page {{ margin: 0; }}</style></head><body>{COVER}</body></html>")
    OUT.mkdir(exist_ok=True)
    (OUT / "book.html").write_text(book, "utf-8")
    (OUT / "cover.html").write_text(cover, "utf-8")
    print(f"pdf/book.html: {len(entries)} chapters, {len(book) // 1024} KB")

    playwright = sys.argv[1] if len(sys.argv) > 1 else "playwright"
    subprocess.run(["node", str(ROOT / "tools" / "print_pdf.cjs"), playwright], check=True)

    import pymupdf

    pdf = pymupdf.open(OUT / "cover.pdf")
    body_pdf = pymupdf.open(OUT / "body.pdf")
    offset = pdf.page_count
    pdf.insert_pdf(body_pdf)
    # inserting drops Chromium's internal links: re-create them, shifted past the cover
    for i, page in enumerate(body_pdf):
        for link in page.get_links():
            if link["kind"] in (pymupdf.LINK_NAMED, pymupdf.LINK_GOTO) and link.get("page", -1) >= 0:
                pdf[i + offset].insert_link({"kind": pymupdf.LINK_GOTO, "from": link["from"],
                                             "page": link["page"] + offset, "to": link.get("to", pymupdf.Point(0, 0))})
    # bookmarks: the parts and chapters, from the table of contents' own links
    toc_page = next(p for p in body_pdf if "Contents" in p.get_text())
    toc_index = toc_page.number
    outline = []
    for link in toc_page.get_links():
        if link.get("page", -1) < 0:
            continue
        title = toc_page.get_textbox(link["from"]).strip()
        level = 1 if title.startswith(("Part ", "Appendices")) else 2
        outline.append([level, title, link["page"] + offset + 1])
    pdf.set_toc([[1, "Cover", 1], [1, "Contents", toc_index + offset + 1]] + outline)
    pdf.set_metadata({"title": "Release Readiness Agent: Shipping with Evidence", "author": "Kavita Jadhav",
                      "subject": "The K11 QA manual", "creator": "K11 Software Solutions"})
    pdf.save(OUT / "release-readiness-agent.pdf", garbage=3, deflate=True)
    print(f"pdf/release-readiness-agent.pdf: {pdf.page_count} pages")


if __name__ == "__main__":
    main()
