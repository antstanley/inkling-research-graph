"""Rebuild graph artifacts from one committed main revision in the shared jj workspace."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'webcrawl'))
from citation_table import PACK_THRESHOLD, manifest_path, write_citation_parts


def publish_artifact(source, destination):
    with tempfile.NamedTemporaryFile(dir=destination.parent, delete=False) as staging:
        staged = Path(staging.name)
        with source.open('rb') as contents:
            shutil.copyfileobj(contents, staging)
    staged.replace(destination)


store = ROOT / '.jj/repo/store/git'
git = ['git', '--git-dir', str(store)] if store.exists() else ['git','-C',str(ROOT)]
revision = subprocess.check_output([*git, 'rev-parse', 'main'], text=True).strip()
with tempfile.TemporaryDirectory(prefix='inkling-graph-') as directory:
    workspace = Path(directory)
    with tempfile.TemporaryFile() as archive:
        subprocess.run([*git, 'archive', revision], stdout=archive, check=True)
        archive.seek(0)
        subprocess.run(['tar', '-x', '-C', directory], stdin=archive, check=True)
    for script in ['graph/build.py','graph/explore.py']:
        subprocess.run([sys.executable, script], cwd=workspace, check=True)
    relative_table = Path('graph/citations.tsv')
    table = workspace / relative_table
    output = ROOT / relative_table
    manifest = manifest_path(output)
    index = workspace / 'index.md'
    sharded = manifest.is_file() or table.stat().st_size >= PACK_THRESHOLD
    if sharded:
        temporary_parts = workspace / 'citation-parts'
        parts = write_citation_parts(table, temporary_parts)
        manifest.parent.mkdir(exist_ok=True)
        for name in parts:
            publish_artifact(temporary_parts / name, manifest.parent / name)
        publish_artifact(temporary_parts / 'manifest.json', manifest)
        index.write_text(index.read_text().replace(
            '](graph/citations.tsv)', '](graph/citations/manifest.json)',
        ))
    else:
        publish_artifact(table, output)
    for relative in ['graph/explorer.html', 'graph/overview.svg', 'index.md']:
        publish_artifact(workspace / relative, ROOT / relative)
    if sharded:
        output.unlink(missing_ok=True)
        for obsolete in manifest.parent.glob('part-*.tsv.gz'):
            if obsolete.name not in parts:
                obsolete.unlink()
print('Graph source revision', revision)
