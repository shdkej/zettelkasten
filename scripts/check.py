"""Verify the edition and optionally compare its complete input tree against Knowledge Lab."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r'\[[^\]\n]*\]\(([^)\s]+)\)')
ANCHOR = re.compile(r'<a id="([^"]+)"')
CARD_ID = re.compile(r'^Z-(\d+) · ', re.MULTILINE)
RANGE = re.compile(r'L(\d+)(?:-L(\d+))?$')
PERSONAL = 'source/shdkej-content/'
SOURCES = ROOT / 'wiki/sources'


def require(condition, problem):
    if not condition:
        raise ValueError(problem)


def git(source, *args):
    return subprocess.check_output(['git', '-C', str(source), *args])


def split_tree(source, revision):
    entries = git(source, 'ls-tree', '-rz', revision, '--', 'source/')
    paths = {}
    for line in entries.split(b'\0'):
        if line:
            head, path = line.split(b'\t', 1)
            mode, kind, oid = head.decode().split()
            require(kind == 'blob', f'Inspect non-blob entry: {path!r}')
            paths[path.decode()] = (mode, oid)
    return paths


def read_catalog():
    records = {}
    for catalog in sorted((ROOT / 'catalog/entries').glob('*.jsonl')):
        for line in catalog.read_text().splitlines():
            row = json.loads(line)
            path = row['path']
            require(path.startswith('source/') and path not in records, f'Duplicate or out-of-scope source: {path}')
            expect_id = 's-' + hashlib.sha256(path.encode()).hexdigest()[:14]
            require(row['id'] == expect_id and row['note'].strip(), path)
            require(row['page'] == f'wiki/sources/{catalog.stem}.md', path)
            records[path] = row
    return records


def check_literature(meta, records, documents, ids, targets, hits):
    index = SOURCES / 'index.md'
    expected = set()
    images = set()
    by_blob = defaultdict(list)
    cards = {number: page for page, number in ids.items()}
    for path, row in records.items():
        if not path.startswith(PERSONAL):
            continue
        require(row.get('memo'), 'Missing literature memo: '+path)
        memo = (ROOT / row['memo']).resolve()
        require(memo.parent == SOURCES and memo in documents, path)
        require(memo not in expected, 'Repeated literature memo: '+path)
        expected.add(memo)
        by_blob[row['blob']].append(memo)
        if row['read'] in ('raster', 'vector'):
            images.add(memo)
        doc = documents[memo]
        heading = doc.split('---\n', 2)
        require(len(heading) == 3 and heading[0] == '', 'Missing front matter: '+path)
        fields = dict(line.split(': ', 1) for line in heading[1].splitlines())
        require(fields.get('type') == 'literature' and fields.get('source_id') == row['id']
                and fields.get('source_blob') == row['blob'], 'Memo source identity: '+path)
        ledger = ROOT / row['page']
        require(ledger in targets[index] and (index, 'personal') in hits[memo], 'Memo index links: '+path)
        require((ledger, row['id']) in hits[memo], 'Missing memo to ledger link: '+path)
        line = next(s for s in documents[ledger].splitlines() if f'id="{row["id"]}"' in s)
        first_link = LINK.search(line)
        title = next(s[2:] for s in doc.splitlines() if s.startswith('# '))
        require(first_link and first_link[0] == f'[{title}]({first_link[1]})'
                and (ledger.parent / unquote(first_link[1])).resolve() == memo,
                'Missing titled ledger to memo link: '+path)
        own_source = f'/{meta["origin"]}/blob/{meta["revision"]}/{path}'
        citations = [u.fragment for url in LINK.findall(doc) if (u := urlsplit(url)).netloc == 'github.com'
                     and unquote(u.path) == own_source]
        require('' in citations, 'Missing original file link: '+path)
        if row['read'] == 'text':
            require(any(RANGE.fullmatch(ref) for ref in citations), 'Memo lacks a cited passage: '+path)
        for number in row['cards']:
            card = cards[number]
            require(card in targets[memo] and memo in targets[card], 'Memo/card links: '+path)
    personal_pages = {ROOT / row['page'] for path, row in records.items() if path.startswith(PERSONAL)}
    require(expected == set(SOURCES.glob('personal-*.md')) - personal_pages, 'Unexpected or missing personal memo')
    for siblings in by_blob.values():
        for memo in siblings:
            require(set(siblings) - {memo} <= targets[memo], f'Missing duplicate file link: {memo}')
    for memo in expected:
        for peer in targets[memo] & expected:
            if (memo in images) != (peer in images):
                require(memo in targets[peer], f'Missing image/text backlink: {memo} -> {peer}')
    return len(expected)


def check_documents(meta, records, source_lines):
    documents = {p.resolve(): p.read_text() for p in ROOT.rglob('*.md') if '.git' not in p.parts}
    ids = {}
    for page in sorted((ROOT / 'wiki/concepts').glob('*.md')):
        matches = CARD_ID.findall(documents[page])
        require(len(matches) == 1 and matches[0] not in ids.values(), f'Card ID: {page}')
        ids[page] = matches[0]
    targets = defaultdict(set)
    citations = defaultdict(set)
    hits = defaultdict(set)
    prefix = '/'+meta['origin']+'/blob/'+meta['revision']+'/'
    anchor_sets = {page: set(ANCHOR.findall(doc)) for page, doc in documents.items()}
    for page, doc in documents.items():
        for raw in LINK.findall(doc):
            uri = urlsplit(raw)
            if uri.scheme:
                if uri.netloc == 'github.com' and uri.path.startswith('/'+meta['origin']+'/blob/'):
                    require(uri.path.startswith(prefix), f'Unexpected source revision: {raw}')
                    path = unquote(uri.path[len(prefix):])
                    require(path in records, path)
                    if uri.fragment:
                        match = RANGE.fullmatch(uri.fragment)
                        require(match is not None, raw)
                        start, end = int(match[1]), int(match[2] or match[1])
                        require(1 <= start <= end <= source_lines.get(path, records[path].get('lines', 0)), raw)
                    if page in ids:
                        citations[path].add(ids[page])
                        require(uri.fragment or records[path]['read'] in ('raster', 'video', 'vector', 'font'), raw)
                continue
            target = (page.parent / unquote(uri.path)).resolve()
            require(target.is_relative_to(ROOT) and target.is_file(), f'{page.name}: {raw}')
            if uri.fragment:
                require(uri.fragment in anchor_sets.get(target, ()), f'{page.name}: {raw}')
                hits[page].add((target, uri.fragment))
            targets[page].add(target)
    numbered_cards = {number: note for note, number in ids.items()}
    source_indexed_cards = set()
    for key, row in records.items():
        page = ROOT / row['page']
        require(documents[page].count(f'id="{row["id"]}"') == 1, key)
        require(set(row['cards']) == citations[key], 'Source/card mismatch: '+key)
        ledger_line = next(s for s in documents[page].splitlines() if f'id="{row["id"]}"' in s)
        mapped = set(row['cards'])
        if row.get('companion'):
            mapped.add(row['companion'])
        listed = {(page.parent / unquote(urlsplit(x).path)).resolve() for x in LINK.findall(ledger_line) if not urlsplit(x).scheme}
        listed_numbers = {ids[p] for p in listed if p in ids}
        if row.get('memo'):
            memo = ROOT / row['memo']
            if (memo, 'ideas') in hits[page]:
                require(any((page.parent / unquote(urlsplit(x).path)).resolve() == memo
                            and urlsplit(x).fragment == 'ideas' for x in LINK.findall(ledger_line)),
                        'Missing link to ideas in source row: '+key)
                section = documents[memo].split('<a id="ideas"></a>\n', 1)[1].split('\n## 함께 읽기', 1)[0]
                idea_links = {(memo.parent / unquote(x)).resolve() for x in LINK.findall(section)
                              if x.startswith('../concepts/')}
                numbers = {ids[p] for p in idea_links}
                require(numbers == set(row['cards']), 'Ideas in memo differ from its citations: '+key)
                listed_numbers |= numbers
                source_indexed_cards.update(idea_links)
        require(listed_numbers == mapped, 'Source row backlinks: '+key)
        for number in mapped:
            note = numbered_cards[number]
            require((page, row['id']) in hits[note], 'Missing return to source row: '+key)
    index = ROOT / 'wiki/index.md'
    for page, number in ids.items():
        require(page in targets[index] or page in source_indexed_cards, f'Unindexed card: {page}')
        require(any(number in members for members in citations.values()), f'No evidence: {page}')
        section = documents[page].split('## 이어 읽기\n',1)[1].split('\n## ',1)[0]
        peers = [(page.parent / link).resolve() for link in LINK.findall(section)]
        require(peers and all(p in ids and p != page for p in peers), f'Card connections: {page}')
        for peer in peers:
            back = documents[peer].split('## 이 카드를 인용한 글\n',1)[1].split('\n## ',1)[0]
            require(page in {(peer.parent / x).resolve() for x in LINK.findall(back)}, f'Missing backlink: {peer} -> {page}')
    for folder in ('syntheses','queries','comparisons'):
        for route in (ROOT / 'wiki' / folder).glob('*.md'):
            notes = targets[route] & ids.keys()
            require(route in targets[index] and len(notes) >= 2, f'Incomplete reading route: {route}')
            require(all(route in targets[n] for n in notes), f'Missing route backlink: {route}')
    reached, todo = set(), [ROOT / 'README.md']
    while todo:
        page = todo.pop()
        if page not in reached:
            reached.add(page)
            todo.extend(targets[page] - reached)
    require(not documents.keys() - reached, 'Unreachable document: '+str(documents.keys() - reached))
    literature = check_literature(meta, records, documents, ids, targets, hits)
    return len(ids), len(documents), literature


def check_snapshot(source, meta, records, changes):
    source_lines = {}
    tree = split_tree(source, meta['revision'])
    require(tree.keys() == records.keys(), 'Source inventory differs from the Git tree')
    actual_tree = git(source, 'rev-parse', meta['revision']+':source').decode().strip()
    require(actual_tree == meta['tree'], 'Unexpected source tree object')
    for path, (mode, oid) in tree.items():
        row = records[path]
        require((mode, oid) == (row['mode'], row['blob']), 'Blob or mode mismatch: '+path)
        data = git(source, 'cat-file', 'blob', oid)
        require(len(data) == row['bytes'], 'Byte count: '+path)
        if 'lines' in row:
            require(len(data.decode('utf-8-sig').splitlines()) == row['lines'], 'Line count: '+path)
            source_lines[path] = data.count(b'\n') + int(bool(data) and not data.endswith(b'\n'))
    if changes:
        target = git(source, 'rev-parse', '--verify', '--end-of-options', changes+'^{commit}').decode().strip()
        other = split_tree(source, target)
        changed = [path for path in sorted(tree.keys() | other.keys()) if tree.get(path) != other.get(path)]
        for path in changed:
            cards = ', '.join('Z-'+n for n in records.get(path, {}).get('cards', []))
            print(path, cards or '직접 인용 없음', sep='  ')
        print('변경 경로', len(changed))
    return source_lines


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, help='Local Knowledge Lab checkout')
    parser.add_argument('--changes', metavar='REV', help='List changed sources and affected cards')
    args = parser.parse_args()
    if args.changes and not args.source:
        parser.error('--changes requires --source')
    meta = json.loads((ROOT/'catalog/source.json').read_text())
    records = read_catalog()
    require(len(records) == meta['files'] and sum(r['bytes'] for r in records.values()) == meta['bytes'], 'Inventory totals')
    source_lines = check_snapshot(args.source, meta, records, args.changes) if args.source else {}
    cards, docs, literature = check_documents(meta, records, source_lines)
    print(f'검증 통과 · 원자료 {len(records)}개 · 카드 {cards}장 · shdkej-content 문헌 메모 {literature}개 · Markdown {docs}개')
    print('판독 집계', dict(sorted(Counter(r['read'] for r in records.values()).items())))


if __name__ == '__main__':
    main()
