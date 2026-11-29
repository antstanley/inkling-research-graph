"""Package the local citation table and academic checkpoint into a standalone HTML view."""
import base64
import csv
import gzip
import json
from pathlib import Path
import re
import sqlite3
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'graph'
db = sqlite3.connect(':memory:')
snapshot = ROOT/'crawl/citations-snapshot.sqlite.zst'
if snapshot.is_file():
    db.deserialize(subprocess.check_output(['zstd', '-qdc', str(snapshot)]))
else:
    db.deserialize(gzip.decompress((ROOT/'crawl/citations-snapshot.sqlite.gz').read_bytes()))
notes = {}
for note in (ROOT/'notes').rglob('*.md'):
    text = note.read_text()
    title = re.search(r'^title: (.+)$',text,re.M)
    if title:
        notes[str(note.relative_to(ROOT))] = title[1].strip('"')
works = {}
titles = dict(notes)
for key, title in db.execute("SELECT id, json_extract(metadata,'$.title') FROM works WHERE id LIKE 'W%'"):
    works[key] = key
    titles[key] = title or key
for path, key in db.execute('SELECT n.path,coalesce(w.canonical_id,w.id) FROM note_links n JOIN works w ON w.id=n.work_id'):
    if path in notes:
        works[key] = path
nodes = []
ids = {}
edges = set()
def node(key):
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
with (PAGE/'citations.tsv').open() as file:
    for row in csv.DictReader(file,delimiter='\t'):
        edges.add((node(row['citing_note']),node(row['target']),0))
payload = json.dumps([nodes,sorted(edges)],ensure_ascii=False,separators=(',',':')).encode()
encoded = base64.b64encode(gzip.compress(payload,mtime=0)).decode()
template = (PAGE/'explorer.template').read_text()
(PAGE/'explorer.html').write_text(template.replace('__DATA__',encoded))
print(f'{len(nodes):,} nodes and {len(edges):,} directed records')
