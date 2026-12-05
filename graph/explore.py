"""Package the local citation table and academic checkpoint for the offline explorer."""
import argparse
import gzip
from hashlib import sha256
from pathlib import Path
import re
import sqlite3
import subprocess
import shutil
import sys
import tempfile
from collections import defaultdict
from urllib.parse import unquote, urldefrag, urlsplit

from explorer_format import note_label, serialize_graph

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'graph'
sys.path.insert(0, str(ROOT / 'webcrawl'))
from citation_table import citation_exclusions, citation_key, citation_rows
from public_fetch import referral_restriction

DOI_PROXY = 'https://doi.org/'
DOI_NAME = re.compile(r'10\.[0-9]+(?:\.[0-9]+)*/[^?#\s]+')
DOI_ASCII_CASE = str.maketrans('ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz')
PINNED_ARXIV = re.compile(r'https://arxiv\.org/(?:abs|html|pdf)/(\d{4}\.\d{4,5}v\d+)(?:\.pdf)?')

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--scratch', type=Path)
temporary = tempfile.TemporaryDirectory(prefix='inkling-explorer-', dir=parser.parse_args().scratch)
database = Path(temporary.name) / 'graph.sqlite'
manifest = ROOT/'crawl/checkpoint/manifest.json'
snapshot = ROOT/'crawl/citations-snapshot.sqlite.zst'
if manifest.exists():
    subprocess.run([sys.executable, str(ROOT/'crawl/citations.py'), 'restore',
                    str(manifest), str(database)], check=True)
elif snapshot.exists():
    with database.open('wb') as destination:
        subprocess.run(['zstd','-qdc',str(snapshot)],stdout=destination,check=True)
else:
    with gzip.open(ROOT/'crawl/citations-snapshot.sqlite.gz','rb') as source, database.open('wb') as destination:
        shutil.copyfileobj(source,destination)
db = sqlite3.connect(database)
notes = {}
direct_notes = {}
note_resources = {}
reviewed_editions = {}
for note in (ROOT/'notes').rglob('*.md'):
    text = note.read_text()
    title = note_label(text)
    if title:
        path = str(note.relative_to(ROOT))
        notes[path] = title
        resource = re.search(r'^resource: (.+)$', text, re.M)
        if resource:
            url = resource[1].strip('"\'')
            note_resources[path] = url
            digest = re.search(r'^source_sha256: ([0-9a-f]{64})$', text, re.M)
            if digest:
                reviewed_editions[(url, digest[1])] = path
            edition = re.search(r'^source_id: (source-[0-9a-f]{64})$', text, re.M)
            # Some partial notes record coverage and a digest without a source_id field.
            source_id = edition[1] if edition else None
            if not source_id and digest and note.stem.startswith('source-'):
                source_id = 'source-' + sha256(url.encode()).hexdigest()
            if source_id == note.stem:
                direct_notes[(source_id, url)] = path
works = {}
titles = dict(notes)
for key, title in db.execute("SELECT id, json_extract(metadata,'$.title') FROM works WHERE id LIKE 'W%'"):
    works[key] = key
    titles[key] = title or key
for path, key in db.execute('''SELECT n.path,coalesce(w.canonical_id,w.id)
        FROM note_links n JOIN works w ON w.id=n.work_id
        WHERE NOT EXISTS (SELECT 1 FROM work_flags WHERE work_id=coalesce(w.canonical_id,w.id))'''):
    if path in notes:
        works[key] = path
for key, path in db.execute('''SELECT id, reading_evidence FROM works w
        WHERE id LIKE 'W%' AND reading_state='summarized'
        AND NOT EXISTS (SELECT 1 FROM work_flags WHERE work_id=w.id)'''):
    if path in notes:
        works[key] = path
source_only_resources = {}
for key, path, title, url in db.execute('''SELECT id, reading_evidence,
        json_extract(metadata,'$.title'),
        coalesce(nullif(json_extract(metadata,'$.primary_location.pdf_url'), ''),
                 json_extract(metadata,'$.primary_location.landing_page_url'))
        FROM works WHERE state='source_only' '''):
    if path not in notes:
        path = direct_notes.get((key, url))
    if path in notes:
        works[key] = path
    elif url and url.startswith(('https://', 'http://')) and not referral_restriction(url):
        works[key] = url
        titles.setdefault(url, title or url)
    if key in works:
        source_only_resources[key] = note_resources.get(works[key], works[key])
# The same work may enter via an arXiv link, a DOI or an OpenAlex ID.
# Retain flagged metadata conflicts and distinct local edition notes separately.
verified = ROOT/'crawl/verified-bibliographies.tsv'
verified_rows = list(citation_rows(verified)) if verified.is_file() else []
correction_file = ROOT/'notes/expanded/source-target-corrections.tsv'
source_corrections = list(citation_rows(correction_file)) if correction_file.is_file() else []
arxiv_families = {
    row['target'].lower().rstrip('/') for row in verified_rows
    if row['target'].startswith('https://arxiv.org/abs/')
    and (
        row['relation'].casefold().rstrip('.').endswith(('revision unresolved', 'revision remains unresolved'))
        or row['relation'].casefold().startswith(('arxiv family verified', 'unpinned arxiv family.'))
        or row['relation'] == 'family verified; citation does not specify a revision'
    )
}
for row in verified_rows:
    locator = row['source_locator']
    family = re.fullmatch(r'https://arxiv\.org/abs/(\d{4}\.\d{4,5})(v\d+)?', locator)
    if not family or row['citing_note'].casefold() != 'doi:10.48550/arxiv.' + family[1]:
        continue
    target = works.get(row['target'], row['target'])
    resource = note_resources.get(target, target)
    edition = re.fullmatch(r'https://arxiv\.org/(?:abs|html|pdf)/(\d{4}\.\d{4,5})(v\d+)(?:\.pdf)?', resource)
    if edition and edition[1] == family[1] and family[2] in (None, edition[2]):
        arxiv_families.add('https://arxiv.org/abs/' + family[1])

# Preserve the original citation URL in the edge table. The explorer can open a
# specific rendition when that exact citation has a verified source binding.
source_citations = {}
for citing_note, target, locator, relation, work, landing, pdf in db.execute('''
        SELECT e.citing_note, e.target, e.source_locator, e.relation, w.id,
               json_extract(w.metadata,'$.primary_location.landing_page_url'),
               json_extract(w.metadata,'$.primary_location.pdf_url')
        FROM graph_edges e JOIN works w ON w.id=e.cited_work
        WHERE e.state='enqueued' AND w.state='source_only'
          AND e.target GLOB 'https://*'
          AND NOT EXISTS (SELECT 1 FROM work_flags WHERE work_id=w.id)'''):
    resource = note_resources.get(works.get(work), '')
    edition = PINNED_ARXIV.fullmatch(resource)
    publisher_landing = False
    if target == landing and pdf and resource == pdf:
        host = urlsplit(resource).hostname or ''
        publisher_landing = host == urlsplit(target).hostname and not re.search(r'(^|\.)arxiv\.org$', host)
    if target == resource or publisher_landing or (edition and target == 'https://arxiv.org/abs/' + edition[1]):
        source_citations[(citing_note, target, locator, relation)] = work

index_occurrences = ROOT/'crawl/omitted-openalex-reference-crosswalk.tsv'
if index_occurrences.is_file():
    arxiv_families.update(
        row['verified_target'] for row in citation_rows(index_occurrences)
        if re.fullmatch(r'https://arxiv\.org/abs/\d{4}\.\d{4,5}', row['verified_target'])
    )
arxiv_families.update(
    row['verified_target'] for row in source_corrections
    if row['edition_scope'] == 'arXiv family, cited revision unresolved'
)
doi_fragments = ROOT/'notes/expanded/arxiv-doi-fragments.tsv'
if doi_fragments.is_file():
    arxiv_families.update(
        row['corrected_target'] for row in citation_rows(doi_fragments)
        if re.fullmatch(r'https://arxiv\.org/abs/\d{4}\.\d{4,5}', row['corrected_target'])
    )
scholarly = {
    DOI_PROXY + '10.48550/arxiv.' + family.rsplit('/', 1)[1]: family
    for family in arxiv_families
    if re.fullmatch(r'https://arxiv\.org/abs/\d{4}\.\d{4,5}', family)
}
for alias, key, explicit in db.execute('''SELECT w.id,w.canonical_id,1 FROM works w
        WHERE w.id LIKE 'doi:%' AND w.canonical_id IS NOT NULL
        AND NOT EXISTS (SELECT 1 FROM work_flags WHERE work_id=w.canonical_id)
        UNION ALL
        SELECT json_extract(metadata,'$.doi'),id,0 FROM works w WHERE metadata IS NOT NULL
        AND json_extract(metadata,'$.doi') IS NOT NULL
        AND NOT EXISTS (SELECT 1 FROM work_flags WHERE work_id=w.id)'''):
    doi = alias.translate(DOI_ASCII_CASE).removeprefix('doi:').removeprefix(DOI_PROXY)
    if doi.startswith('10.48550/arxiv.'):
        family = doi.split('arxiv.', 1)[1]
        arxiv = 'https://arxiv.org/abs/' + family
        edition = PINNED_ARXIV.fullmatch(source_only_resources.get(key, ''))
        if arxiv in arxiv_families:
            key = arxiv
        elif not explicit and edition and edition[1].split('v', 1)[0] == family:
            # A bare DOI in versioned rendition metadata cannot create an exact binding.
            key = scholarly.get(arxiv, arxiv)
        scholarly[arxiv] = key
    scholarly[DOI_PROXY + doi] = key


def correction_target(key):
    resource = works.get(key, key)
    resource = note_resources.get(resource, resource)
    arxiv = re.fullmatch(r'https://arxiv\.org/(?:abs|html|pdf)/(\d{4}\.\d{4,5})(?:v\d+)?(?:\.pdf)?/?', resource)
    if arxiv:
        return 'https://arxiv.org/abs/' + arxiv[1]
    return resource.lower() if resource.lower().startswith('https://doi.org/') else resource


# HTML and PDF locators can refer to the same immutable arXiv edition.
reviewed_corrections = defaultdict(set)
for row in source_corrections:
    resource, _ = urldefrag(row['source_anchor'])
    path = reviewed_editions.get((resource, row['source_sha256']))
    if path:
        reviewed_corrections[(row['citing_work'], resource)].add(path)

citing_editions = {}
editions_by_work = defaultdict(set)
for row in source_corrections:
    locator = row['source_anchor']
    resource, _ = urldefrag(locator)
    path = reviewed_editions.get((resource, row['source_sha256']))
    html_edition = re.fullmatch(r'https://arxiv\.org/html/(\d{4}\.\d{4,5}v\d+)', resource)
    if not path and html_edition:
        pdf = 'https://arxiv.org/pdf/' + html_edition[1]
        matching = reviewed_corrections.get((row['citing_work'], pdf), ())
        if len(matching) == 1:
            path = next(iter(matching))
    if path:
        work = row['citing_work']
        citing_editions[(work, locator, correction_target(row['verified_target']))] = path
        editions_by_work[work].add(path)
corrected_locators = {locator for _, locator, _ in citing_editions}
for editions in editions_by_work.values():
    if len(editions) > 1:
        for path in editions:
            resource = urlsplit(note_resources[path])
            identifier = resource.path.rsplit('/', 1)[-1]
            label = f'arXiv {identifier}' if resource.hostname == 'arxiv.org' else resource.hostname
            titles[path] = f'{notes[path]} · {label}'

nodes = []
ids = {}
edges = set()
def node(key):
    if key.startswith('doi:') and DOI_NAME.fullmatch(key[4:]):
        key = DOI_PROXY + key[4:]
    if key.startswith(DOI_PROXY):
        normalized = key.translate(DOI_ASCII_CASE)
        if DOI_NAME.fullmatch(normalized.removeprefix(DOI_PROXY)):
            key = normalized
        locator = normalized.rstrip('/')
        if locator not in scholarly:
            locator = unquote(locator).translate(DOI_ASCII_CASE)
        key = scholarly.get(locator, key)
    elif key.startswith('https://arxiv.org/abs/'):
        key = scholarly.get(key.lower().rstrip('/'), key)
    key = works.get(key,key)
    if key not in ids:
        ids[key] = len(nodes)
        nodes.append([key,titles.get(key,key)])
    return ids[key]

for source,target in db.execute('''SELECT DISTINCT coalesce(a.canonical_id,a.id), coalesce(b.canonical_id,b.id)
    FROM citations c JOIN sources s ON s.id=c.source_id
    JOIN works a ON a.id=c.citing JOIN works b ON b.id=c.cited
    WHERE s.url LIKE 'https://api.openalex.org/%' '''):
    edges.add((node(source),node(target),1))
excluded_rows = citation_exclusions(ROOT/'crawl/excluded-citations.tsv')
for row in citation_rows(PAGE/'citations.tsv'):
    key = citation_key(row)
    if key not in excluded_rows:
        source, target, locator, _ = key
        if locator in corrected_locators:
            work = Path(source).stem if source.startswith('notes/') else source
            source = citing_editions.get((work, locator, correction_target(target)), source)
        target = source_citations.get(key, target)
        edges.add((node(source),node(target),0))
payload = serialize_graph(nodes, edges)
(PAGE/'explorer-data.gz').write_bytes(gzip.compress(payload,mtime=0))
shutil.copyfile(PAGE/'explorer.template', PAGE/'explorer.html')
print(f'{len(nodes):,} nodes and {len(edges):,} directed records')
db.close()
temporary.cleanup()
