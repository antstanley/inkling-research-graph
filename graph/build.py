"""Rebuild the bibliography edge list, visual overview and OKF bundle index."""
import csv
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urldefrag

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'webcrawl'))
from citation_table import citation_rows, manifest_path
from printed_refs import PRINTED_REFERENCE_LABELS
from public_fetch import referral_restriction

papers = ROOT / "notes/papers"
graph = ROOT / "graph"
notes = {}
for path in sorted((ROOT / 'notes').rglob('*.md')):
    source = path.read_text()
    title = re.search(r'^title: (.+)$', source, re.M)
    resource = re.search(r'^resource: (.+)$', source, re.M)
    if title and resource and not referral_restriction(resource[1].strip('"\'')):
        notes[str(path.relative_to(ROOT))] = title[1].strip('"')

def resource_key(url):
    match = re.fullmatch(r'https?://arxiv\.org/(?:abs|html|pdf)/(\d{4}\.\d{4,5}(?:v\d+)?)(?:\.pdf)?/?(?:[?#].*)?', url)
    if match:
        return 'arxiv:' + match[1]
    if url.lower().startswith('https://doi.org/'):
        return url.lower().rstrip('/')
    github = re.fullmatch(r'https://github.com/([^/]+/[^/]+)/(?:tree/[0-9a-f]{40}|blob/[0-9a-f]{40}/README.md)', url)
    return 'https://github.com/' + github[1] if github else url.rstrip('/')

resources = {}
for path in notes:
    match = re.search(r'^resource: (.+)$', (ROOT / path).read_text(), re.M)
    if match:
        resources[resource_key(match[1].strip('"'))] = path

resolved = {}
lookup = graph/'resolved-citations.tsv'
if lookup.exists():
    with lookup.open() as data:
        resolved = {row['source_locator']:row['doi'] for row in csv.DictReader(data, delimiter='\t')}

edges = []
def add(source, target, evidence, label):
    if label == 'unresolved citation' and evidence in resolved:
        target = resolved[evidence]
        label = 'citation matched by title, authors and year'
    edges.append((source, resources.get(resource_key(target),target), evidence, label))

article = 'notes/article/inkling-ikv.md'
engine = 'notes/github/erisinky.md'
for target in [engine, 'notes/papers/kvcomm.md', 'notes/papers/tokendance.md']:
    add(article, target, 'https://eriskii.net/research/inkling-ikv', 'links to')

for target in ['2405.16444','2410.15332','2410.07590','2409.15355','2406.10774','2404.06654']:
    add(article, 'https://arxiv.org/abs/' + target, 'https://eriskii.net/research/inkling-ikv', 'named reference')

repo = 'https://github.com/Eriskii/erisinky/blob/4be5bed685e937e4cb6f0143bb17afa5cb51a763/README.md'
companion = 'notes/github/inkling-ikv.md'
for target in [article, companion]:
    add(engine, target, repo, 'links to')
# Keep project membership distinct from an explicit bibliography citation.
for base, children in [(engine, ['technical-report']), (companion, ['harness-design', 'research-notes', 'benchmark-matrix'])]:
    for child in children:
        target = f'notes/github/{child}.md'
        evidence = re.search(r'^resource: (.+)$', (ROOT/target).read_text(), re.M)[1]
        add(base, target, evidence, 'contains document')
for name in ['research-notes','harness-design','benchmark-matrix']:
    path = ROOT/'notes/github'/f'{name}.md'
    contents = path.read_text()
    evidence = re.search(r'^resource: (.+)$', contents, re.M)[1]
    for line in contents.splitlines():
        if 'unverified' in line: continue
        for title,target in re.findall(r'\[([^\]]+)\]\(([^)]+)\)',line):
            if target == evidence: continue
            if not target.startswith('https://'):
                target = str((path.parent/target).resolve().relative_to(ROOT))
            add(str(path.relative_to(ROOT)),target,evidence,'named reference')
for line in (papers/'frontier.md').read_text().splitlines():
    if line.startswith('## '):
        parent = 'notes/papers/' + line[3:].strip() + '.md'
    if line.startswith('- [') and ') — ' in line:
        locator, item = line.split(') — ', 1)
        evidence = locator.split('](')[-1]
        link = re.fullmatch(r'\[(.+)\]\((.+)\)', item)
        target = link[2] if link else item
        if target.endswith('.md') and not target.startswith('http'):
            target = str((papers/target).resolve().relative_to(ROOT))
        add(parent, target, evidence, 'citation' if link else 'unresolved citation')

with (graph/'quantization-citations.tsv').open() as data:
    for row in csv.DictReader(data, delimiter='\t'):
        target = row['target']
        add(row['citing_note'], target or row['bibliography_entry'], row['source_locator'],
            'citation' if target else 'unresolved citation')

expanded = ROOT/'notes/expanded/citations.tsv'
if expanded.exists():
    with expanded.open() as data:
        for row in csv.DictReader(data, delimiter='\t'):
            target = row['target']
            add('notes/expanded/' + row['citing_work'] + '.md',
                target or row['bibliography_entry'], row['source_anchor'],
                'citation' if target else 'unresolved citation')

web = ROOT/'webcrawl/edges.tsv'
if web.exists():
    with web.open() as data:
        for row in csv.DictReader(data, delimiter='\t'):
            if row['relation'] == 'linked from note':
                continue
            document, _ = urldefrag(row['source'])
            source = resources.get(resource_key(document), row['source'])
            add(source, row['target'], row['source'], row['relation'])

extracted = ROOT/'webcrawl/extracted/links.tsv'
if extracted.is_file() or manifest_path(extracted).is_file():
    for row in citation_rows(extracted):
        source = resources.get(resource_key(row['source']), row['source'])
        if row['kind'] in {'web', 'academic'}:
            relation = 'printed document reference' if row['anchor'] in PRINTED_REFERENCE_LABELS else 'document hyperlink'
            add(source, row['target'], row['source'], relation)

verified = ROOT/'crawl/verified-bibliographies.tsv'
if verified.is_file():
    for row in citation_rows(verified):
        edges.append((row['citing_note'], row['target'], row['source_locator'], row['relation']))

with (graph/'citations.tsv').open('w') as out:
    writer = csv.writer(out, delimiter='\t', lineterminator='\n')
    writer.writerow(['citing_note','target','source_locator','relation'])
    writer.writerows(edges)

dot = ['digraph references {','rankdir=LR; bgcolor="white"; pad=0.3;',
       'node [shape=box style="rounded,filled" fillcolor="#e8f3f0" fontname="Helvetica"];',
       'edge [color="#778995" arrowsize=0.7];']
# Keep the landing-page map readable as the complete graph grows.
focus = {article, engine}
for a,b,_,_ in edges:
    if a in (article,engine,companion) and b in notes:
        focus.add(b)
pairs = sorted({(a,b) for a,b,_,_ in edges if a in focus and b in focus})
for key in sorted({n for pair in pairs for n in pair}):
    short = Path(key).stem
    label = {'kvcomm':'KVComm', 'tokendance':'TokenDance', 'cacheblend':'CacheBlend',
             'epic':'EPIC', 'research-notes':'Prior-art notes', 'benchmark-matrix':'Benchmark matrix',
             'technical-report':'Engine report','harness-design':'Harness design'}.get(short,short)
    if key == article: label = 'Cartridges & sparse paging'
    if re.fullmatch(r'W\d+', short):
        label = notes[key].split(':')[0][:55]
    color = '#c0decf' if key in {article,engine} else ('#e9e3d6' if '/github/' in key else '#edf1f6')
    dot.append(f'{json.dumps(key)} [label={json.dumps(label)} fillcolor="{color}"];')
for a,b in pairs:
    dot.append(f'{json.dumps(a)} -> {json.dumps(b)};')
dot.append('}')
subprocess.run(['dot','-Tsvg','-o',str(graph/'overview.svg')],input='\n'.join(dot),text=True,check=True)
index = ['---','okf_version: "0.2"','---','','# Inkling research graph','',
         'Start with the two seed documents to trace the engine, its cartridge experiments and their research references. The crawl is in progress.','',
         '![Links among summarized works in the seed and academic bibliographies](graph/overview.svg)','',
         'Arrows connect sources to referenced works or documents they contain. The overview shows the seed documents, the companion repository and their immediate summarized references. The [edge list](graph/citations.tsv) includes external targets and unresolved citations from the [paper bibliographies](notes/papers/frontier.md).','',
         'To browse the wider graph offline, download the [explorer](graph/explorer.html) and its [graph data](graph/explorer-data.gz). Open the HTML file and choose `explorer-data.gz`. A local web server can load the data beside the HTML automatically.','']
chain = ROOT/'webcrawl/extracted/depth-first.tsv'
if chain.is_file():
    with chain.open() as data:
        hops = max((int(row['position']) for row in csv.DictReader(data, delimiter='\t')), default=0)
    index.extend([f'The [{hops}-hop citation trail](webcrawl/extracted/depth-first.tsv) records the referring link and shortest known depth for each reviewed document on the selected route.', ''])
if (ROOT/'notes/web/depth-first-path.md').exists():
    index.extend(['The [32-hop account](notes/web/depth-first-path.md) preserves the earlier checkpoint.', ''])
manifest = ROOT/'crawl/checkpoint/manifest.json'
web_coverage = ROOT/'webcrawl/extracted/coverage.json'
if manifest.exists() and web_coverage.exists():
    academic = json.loads(manifest.read_text())['summary']
    web = json.loads(web_coverage.read_text())
    scientific_full = 0
    for path in (ROOT/'notes/expanded').glob('*.md'):
        document = path.read_text()
        if re.search(r'^reviewed_chunks: [1-9]',document,re.M) or re.search(r'^review_scope: "?Full arXiv',document,re.M):
            scientific_full += 1
    index.extend([
        '## Reading and discovery', '',
        f'This index links {len(notes):,} summary files. A source can have both a short note and a detailed review.', '',
        '| Checkpoint | Recorded coverage |', '| --- | ---: |',
        f'| Scientific notes reporting complete extracted-text or full-paper review | {scientific_full:,} |',
        f'| Web notes reporting complete extracted-body review | {web["single_pass_full_extracted_prose"] + web["chunked_full_extracted_body"]:,} |',
        f'| Academic metadata records fetched | {academic["fetched"]:,} |',
        f'| Academic work IDs awaiting lookup | {academic["queued"]:,} |', '',
        'A full extracted-text review covers the text available to the reader. Figures, layout and scanned pages may carry additional evidence. The academic and web checkpoints record discovery and reading separately. [Academic checkpoint](crawl/checkpoint/manifest.json) · [Web review coverage](webcrawl/extracted/coverage.json)', ''
    ])
for folder, heading in [('article','Research article'),('github','Repository documents'),('papers','Serving and cache reuse'), ('quantization','Cache quantization'), ('expanded','Further reading'), ('web','Web documents')]:
    if not any(path.startswith('notes/'+folder+'/') for path in notes): continue
    index += ['## '+heading,'']
    for path,title in notes.items():
        if path.startswith('notes/'+folder+'/'):
            label = re.sub(r'([\\\[\]])', r'\\\1', title)
            index.append(f'- [{label}]({path})')
    index.append('')
(ROOT/'index.md').write_text('\n'.join(index))
