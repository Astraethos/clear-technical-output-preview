#!/usr/bin/env python3
"""Copy the skill to a new directory, or check an exact existing installation.

No network requests, settings changes, uninstall, or force-overwrite operation.
Use only in a trusted user-owned directory with no concurrent writers.
"""
from __future__ import annotations
import argparse
import shutil
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / 'skills' / 'clear-technical-output'
NAME = 'clear-technical-output'


def reject_links(path: Path) -> None:
    absolute = path.expanduser().absolute()
    for part in (absolute, *absolute.parents):
        if part.is_symlink():
            raise ValueError(f'Symlinked path refused: {part}')


def snapshot(path: Path) -> dict[str, bytes]:
    reject_links(path)
    if not path.is_dir():
        raise ValueError(f'Not a directory: {path}')
    result = {}
    for entry in sorted(path.rglob('*')):
        if entry.is_symlink():
            raise ValueError(f'Symlink refused: {entry}')
        if entry.is_file():
            result[entry.relative_to(path).as_posix()] = entry.read_bytes()
        elif not entry.is_dir():
            raise ValueError(f'Unsupported filesystem entry: {entry}')
    if 'SKILL.md' not in result:
        raise ValueError('SKILL.md is missing.')
    return result


def check(source: Path, target: Path) -> None:
    if snapshot(source) != snapshot(target):
        raise ValueError('Installed files differ; inspect and back up before replacing them.')


def install(source: Path, target: Path) -> str:
    expected = snapshot(source)
    target = target.expanduser().absolute()
    reject_links(target)
    if target.exists():
        check(source, target)
        return 'Already installed; exact files verified.'
    target.parent.mkdir(parents=True, exist_ok=True)
    # mkdir refuses a destination created concurrently; never merge into it.
    target.mkdir(exist_ok=False)
    try:
        for relative, data in expected.items():
            dest = target / relative
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open('xb') as handle:
                handle.write(data)
        check(source, target)
    except Exception:
        # This process created this directory. A private, non-concurrent destination
        # is a documented precondition; cleanup removes only the new partial copy.
        shutil.rmtree(target)
        raise
    return 'Installed and verified.'


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--target-dir', type=Path,
                        default=Path.home() / '.agents' / 'skills' / NAME,
                        help='exact skill directory, not its parent')
    parser.add_argument('--check', action='store_true', help='read-only equality check')
    args = parser.parse_args()
    try:
        if args.check:
            check(SOURCE, args.target_dir.expanduser().absolute())
            print('Installed skill files match the package. Codex discovery is not tested by this command.')
        else:
            print(install(SOURCE, args.target_dir))
        print(args.target_dir.expanduser().absolute())
        return 0
    except (OSError, ValueError) as exc:
        print(f'Installation stopped: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
