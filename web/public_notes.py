"""Render full text only for the notes included in the public map."""
from html import escape
import posixpath
import re
from urllib.parse import quote, unquote, urlsplit

from markdown_it import MarkdownIt
from markdown_it.token import Token

PRIVATE_BLOB = "https://github.com/shdkej/zettelkasten/blob/"


def note_link(href, path, by_path, ids, revision):
    url = urlsplit(href)
    if url.netloc or url.scheme:
        restricted = url.hostname == "github.com" and url.path.startswith(("/shdkej/knowledge-lab/", "/shdkej/zettelkasten/"))
        return href, restricted
    target = posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(url.path))) if url.path else path
    if target in by_path:
        return by_path[target] + ".html", False
    if target.startswith("wiki/sources/") and url.fragment in ids:
        return url.fragment + ".html", False
    if target == "wiki/sources/index.md":
        return "../#map=sources", False
    if target == "wiki/index.md":
        return "../#map=all", False
    dest = PRIVATE_BLOB + revision + "/" + quote(target)
    return dest + ("#" + url.fragment if url.fragment else ""), True


def write_note_pages(root, output, graph):
    md = MarkdownIt("commonmark", {"html": False}).enable("table")
    by_path = {n["path"]: n["id"] for n in graph["notes"]}
    ids = set(by_path.values())
    articles = output / "notes"
    articles.mkdir(exist_ok=True)
    for path, key in by_path.items():
        source = root / path
        if not re.fullmatch(r"[A-Za-z0-9-]+", key) or not source.resolve().is_relative_to((root / "wiki").resolve()):
            raise ValueError("Invalid note path or ID")
        doc = source.read_text()
        heading = re.search(r"^# (.+)$", doc, re.M)
        tokens = md.parse(doc[heading.start():])
        for block in tokens:
            if block.type != "inline":
                continue
            children = []
            restricted = False
            for token in block.children:
                if token.type == "link_open":
                    href, restricted = note_link(token.attrGet("href"), path, by_path, ids, graph["revision"])
                    token.attrSet("href", href)
                elif token.type == "link_close" and restricted:
                    label = Token("text", "", 0)
                    label.content = " (저장소 권한 필요)"
                    children.append(label)
                    restricted = False
                children.append(token)
            block.children = children
        article = md.renderer.render(tokens, md.options, {})
        page = f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="referrer" content="no-referrer"><title>{escape(heading[1])} · 제텔카스텐</title>
<link rel="stylesheet" href="../style.css"></head><body class="note-page">
<header class="mast"><a class="brand" href="../"><span class="mark" aria-hidden="true"></span> 제텔카스텐</a></header>
<main class="note-article"><nav><a href="../#note={key}">← 이 노트를 지도에서 보기</a></nav>
<article>{article}</article></main></body></html>"""
        (articles / (key + ".html")).write_text(page)
