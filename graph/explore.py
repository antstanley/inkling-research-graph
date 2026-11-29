"""Package the local citation table and academic checkpoint for the offline explorer."""
import argparse
import gzip
from pathlib import Path
import re
import sqlite3
import subprocess
import shutil
import sys
import tempfile

from explorer_format import serialize_graph

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'graph'
sys.path.insert(0, str(ROOT / 'webcrawl'))
from citation_table import citation_exclusions, citation_key, citation_rows
from public_fetch import referral_restriction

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
for note in (ROOT/'notes').rglob('*.md'):
    text = note.read_text()
    title = re.search(r'^title: (.+)$',text,re.M)
    if title:
        path = str(note.relative_to(ROOT))
        notes[path] = title[1].strip('"')
        edition = re.search(r'^source_id: (source-[0-9a-f]{64})$', text, re.M)
        if edition and note.stem == edition[1]:
            resource = re.search(r'^resource: (.+)$', text, re.M)
            if resource:
                direct_notes[(edition[1], resource[1].strip('"\''))] = path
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
for key, path, title, url in db.execute('''SELECT id, reading_evidence,
        json_extract(metadata,'$.title'), json_extract(metadata,'$.primary_location.pdf_url')
        FROM works WHERE state='source_only' '''):
    if path not in notes:
        path = direct_notes.get((key, url))
    if path in notes:
        works[key] = path
    elif url and url.startswith(('https://', 'http://')) and not referral_restriction(url):
        works[key] = url
        titles.setdefault(url, title or url)
# The same work may enter via an arXiv link, a DOI or an OpenAlex ID.
# Retain flagged metadata conflicts and distinct local edition notes separately.
verified = ROOT/'crawl/verified-bibliographies.tsv'
unresolved_editions = {
    row['target'].lower().rstrip('/') for row in citation_rows(verified)
    if row['target'].startswith('https://arxiv.org/abs/')
    and row['relation'].endswith('exact revision unresolved')
} if verified.is_file() else set()
doi_fragments = ROOT/'notes/expanded/arxiv-doi-fragments.tsv'
if doi_fragments.is_file():
    unresolved_editions.update(
        row['corrected_target'] for row in citation_rows(doi_fragments)
        if re.fullmatch(r'https://arxiv\.org/abs/\d{4}\.\d{4,5}', row['corrected_target'])
    )
scholarly = {}
for alias, key in db.execute('''SELECT w.id,w.canonical_id FROM works w
        WHERE w.id LIKE 'doi:%' AND w.canonical_id IS NOT NULL
        AND NOT EXISTS (SELECT 1 FROM work_flags WHERE work_id=w.canonical_id)
        UNION ALL
        SELECT json_extract(metadata,'$.doi'),id FROM works w WHERE metadata IS NOT NULL
        AND json_extract(metadata,'$.doi') IS NOT NULL
        AND NOT EXISTS (SELECT 1 FROM work_flags WHERE work_id=w.id)'''):
    doi = alias.lower().removeprefix('doi:').removeprefix('https://doi.org/')
    if doi.startswith('10.48550/arxiv.'):
        arxiv = 'https://arxiv.org/abs/' + doi.split('arxiv.',1)[1]
        if arxiv in unresolved_editions:
            key = arxiv
        scholarly[arxiv] = key
    scholarly['https://doi.org/' + doi] = key
nodes = []
ids = {}
edges = set()
def node(key):
    if key.startswith(('https://doi.org/', 'https://arxiv.org/abs/')):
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
    if citation_key(row) not in excluded_rows:
        edges.add((node(row['citing_note']),node(row['target']),0))
payload = serialize_graph(nodes, edges)
(PAGE/'explorer-data.gz').write_bytes(gzip.compress(payload,mtime=0))
shutil.copyfile(PAGE/'explorer.template', PAGE/'explorer.html')
print(f'{len(nodes):,} nodes and {len(edges):,} directed records')
db.close()
temporary.cleanup()
