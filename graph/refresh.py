"""Rebuild graph artifacts from one committed main revision in the shared jj workspace."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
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
    for relative in ['graph/citations.tsv','graph/explorer.html','graph/overview.svg','index.md']:
        destination = ROOT / relative
        with tempfile.NamedTemporaryFile(dir=destination.parent,delete=False) as staging:
            staged = Path(staging.name)
            with (workspace/relative).open('rb') as source:
                shutil.copyfileobj(source, staging)
        staged.replace(destination)
print('Graph source revision', revision)
