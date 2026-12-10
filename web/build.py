"""Export a self-contained reader from the wiki's authored links and source ledger."""
from layout import overview

import argparse
import base64
import json
import posixpath
import re
import shutil
from pathlib import Path
from urllib.parse import unquote, urlsplit

LINK = re.compile(r'!?\[([^\]\n]*)\]\(([^)\s]+)\)')
CARD = re.compile(r'^Z-(\d+) · (.+)$', re.M)
TEXT = re.compile(r'^# (.+)$', re.M)
ORIGIN = 'https://github.com/shdkej/'
ESSAYS = {'comparisons': '비교', 'queries': '탐구', 'syntheses': '종합'}


def plain(line):
    return LINK.sub(lambda m: m[1], line).strip().strip('|').strip()


def build_graph(root):
    rows = [json.loads(line) for f in sorted((root/'catalog/entries').glob('*.jsonl'))
            for line in f.read_text().splitlines()]
    memos = {r['memo']: r for r in rows if r.get('memo')}
    paths = [root / p for p in memos]
    for group in ['concepts', *ESSAYS]:
        paths.extend(sorted((root / 'wiki' / group).glob('*.md')))
    notes, by_path, documents = {}, {}, {}
    for path in paths:
        rel = path.relative_to(root).as_posix()
        doc = path.read_text()
        header = TEXT.search(doc)
        body = doc[header.end():].strip().splitlines()
        card = CARD.search(doc)
        source = memos.get(rel)
        if source:
            key, kind, group = source['id'], '문헌', source['path'].removeprefix('source/shdkej-content/')
        elif path.parent.name == 'concepts':
            key = 'Z-' + card[1]
            kind = card[2] if card[2] in ('판단', '사례', '질문') else '개념'
            group = card[2] if kind == '개념' else ''
        else:
            key, kind, group = path.stem, ESSAYS[path.parent.name], ''
        paragraphs = []
        refs = {}
        for line in body:
            for label, url in LINK.findall(line):
                if url.startswith(ORIGIN+'knowledge-lab/blob/'):
                    refs[url] = (unquote(urlsplit(url).path).rsplit('/',1)[-1] + (' · '+urlsplit(url).fragment if '#' in url else ''))
        for line in body:
            if line.startswith(('## ', '<a ')):
                break
            if not line.strip() or line.startswith(('Z-', '![')):
                continue
            stripped = LINK.sub('', line).strip()
            if stripped:
                paragraphs.append(stripped if not line.startswith('|') else plain(line))
        if key in notes:
            raise ValueError('Duplicate note ID: '+key)
        notes[key] = dict(id=key, type=kind, title=header[1], body=paragraphs, group=group,
                          refs=[[label, url] for url,label in refs.items()], path=rel)
        by_path[rel] = key
        documents[key] = body
    edges = {}

    def connect(start, end, relation, reason=''):
        if end and start != end:
            edges.setdefault((start, end, relation), reason)

    for key, lines in documents.items():
        note = notes[key]
        section = ''
        for line in lines:
            if line.startswith('## '):
                section = line[3:].strip()
                continue
            for match in LINK.finditer(line):
                href = urlsplit(match[2])
                if href.scheme or href.netloc or not href.path:
                    continue
                target = posixpath.normpath(posixpath.join(posixpath.dirname(note['path']), unquote(href.path)))
                end = by_path.get(target)
                if not end or '이 카드를 인용한 글' in section:
                    continue
                reason = line[match.end():].lstrip(' ·—-').strip()
                if note['type'] in ESSAYS.values():
                    connect(key, end, '인용', LINK.sub('', line).strip())
                elif notes[end]['type'] == '문헌' and note['type'] == '문헌':
                    connect(key, end, '관련 문헌', reason)
                elif key.startswith('Z-') and end.startswith('Z-') and section != '근거':
                    connect(key, end, '이어 읽기', reason)
    for path, row in memos.items():
        companion = row.get('companion')
        if companion and companion not in row['cards']:
            connect(by_path[path], 'Z-'+companion, '관련 카드')
        for number in row['cards']:
            key = 'Z-'+number
            connect(key, by_path[path], '출처')
            if not notes[key]['group']:
                notes[key]['group'] = notes[by_path[path]]['group']
    return {'notes': list(notes.values()), 'edges': [[*edge, reason] for edge, reason in edges.items()]}


def build(output, revision, *, pages=False):
    root = Path(__file__).resolve().parents[1]
    output.mkdir(parents=True, exist_ok=True)
    graph = build_graph(root)
    graph['revision'] = revision
    graph['regions'] = overview(graph)
    if pages:
        from public_notes import write_note_pages
        write_note_pages(root, output, graph)
        graph['notePages'] = True
        (output/'.nojekyll').touch()
    (output/'graph.json').write_text(json.dumps(graph, ensure_ascii=False, separators=(',', ':')))
    for name in ('index.html', 'style.css', 'views.js', 'app.js'):
        shutil.copyfile(root/'web'/name, output/name)
    shutil.copytree(root/'web/fonts', output/'fonts', dirs_exist_ok=True)
    print(f"{len(graph['notes']):,} notes, {len(graph['edges']):,} directed links")


def offline_html(dist, target):
    """Package exactly the web bundle for offline use, including its pinned graph."""
    html = (dist/'index.html').read_text()
    sheet = '<link rel="stylesheet" href="./style.css" />'
    if sheet not in html:
        raise ValueError('Stylesheet entry point not found')
    css = (dist/'style.css').read_text()
    font = base64.b64encode((dist/'fonts/PretendardVariable.woff2').read_bytes()).decode('ascii')
    css = css.replace('./fonts/PretendardVariable.woff2', 'data:font/woff2;base64,'+font)
    license_text = (dist/'fonts/OFL.txt').read_text()
    html = html.replace(sheet, '<style>/* '+license_text+' */\n'+css+'</style>')
    # Use data, not executable JS, for note text. A literal '<' can close an HTML script element.
    graph = (dist/'graph.json').read_text().replace('<', r'\u003c')
    parts = ['<script type="application/json" id="embedded-graph">'+graph+'</script>']
    for name in ('views.js', 'app.js'):
        tag = '<script defer src="./'+name+'"></script>'
        if tag not in html:
            raise ValueError('Missing web script '+name)
        html = html.replace(tag, '')
        code = (dist/name).read_text()
        if '</script' in code.lower():
            raise ValueError('Embedded script terminator in '+name)
        parts.append('<script>'+code+'</script>')
    target.write_text(html.replace('</body>', '\n'.join(parts)+'</body>'))



if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--revision', required=True)
    parser.add_argument('--pages', action='store_true', help='Include public full-text pages for the notes shown on the map')
    parser.add_argument('--offline-html', type=Path, help='Also write the private single-file reader here')
    args = parser.parse_args()
    if args.pages and args.offline_html:
        parser.error('Choose either the hosted Pages edition or the single offline file')
    build(args.output, args.revision, pages=args.pages)
    if args.offline_html:
        offline_html(args.output,args.offline_html)
