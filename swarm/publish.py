"""Serialize path-scoped jj checkpoints in the shared research workspace."""
import argparse
import fcntl
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def jj(*args):
    return subprocess.check_output(['jj', *args], cwd=ROOT, text=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-m', '--message', required=True)
    parser.add_argument('paths', nargs='+', help='Files or directories owned by this worker')
    args = parser.parse_args()
    for path in args.paths:
        resolved = (ROOT / path).resolve()
        if not resolved.is_relative_to(ROOT) or resolved == ROOT or '.jj' in resolved.parts:
            parser.error('Specify owned paths within the working copy')
    with (ROOT/'.jj/inkling-publication.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if not jj('log', '-r', 'main & ::@-', '--no-graph', '-T', 'commit_id').strip():
            raise SystemExit('main diverged from the working parent; inspect jj log before publishing')
        if jj('diff', '--summary', '--', *args.paths).strip():
            jj('commit', '-m', args.message, '--', *args.paths)
        jj('bookmark', 'set', 'main', '-r', '@-')
        jj('git', 'export')
        print(jj('log', '-r', 'main', '--no-graph', '-T', 'commit_id').strip())


if __name__ == '__main__':
    main()
