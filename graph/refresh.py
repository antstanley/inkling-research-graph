"""Rebuild graph artifacts from one committed main revision in the shared jj workspace."""
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'webcrawl'))
from citation_table import publish_artifact, publish_table


store = ROOT / '.jj/repo/store/git'
git = ['git', '--git-dir', str(store)] if store.exists() else ['git','-C',str(ROOT)]
scratch = ROOT / '.jj' if store.exists() else None
revision = subprocess.check_output([*git, 'rev-parse', 'main'], text=True).strip()
with tempfile.TemporaryDirectory(prefix='inkling-graph-', dir=scratch) as directory:
    workspace = Path(directory)
    with tempfile.TemporaryFile(dir=workspace) as archive:
        subprocess.run([*git, 'archive', revision], stdout=archive, check=True)
        archive.seek(0)
        subprocess.run(['tar', '-x', '-C', directory], stdin=archive, check=True)
    subprocess.run([sys.executable, 'graph/build.py'], cwd=workspace, check=True)
    subprocess.run([sys.executable, 'graph/explore.py', '--scratch', directory], cwd=workspace, check=True)
    relative_table = Path('graph/citations.tsv')
    published = publish_table(workspace / relative_table, ROOT / relative_table).relative_to(ROOT)
    index = workspace / 'index.md'
    if published != relative_table:
        index.write_text(index.read_text().replace(
            f']({relative_table})', f']({published})',
        ))
    for relative in ['graph/explorer-data.gz', 'graph/explorer.html', 'graph/overview.svg', 'index.md']:
        publish_artifact(workspace / relative, ROOT / relative)
print('Graph source revision', revision)
