#!/usr/bin/env python3
"""Render portable candidate standards from the skill's maintained references."""
from __future__ import annotations
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REFS = ROOT / 'skills' / 'clear-technical-output' / 'references'


def subordinate(text: str) -> str:
    """Shift headings one level except inside fenced examples."""
    lines = []
    fence = None
    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith(('```', '~~~')):
            marker = stripped[:3]
            if fence is None:
                fence = marker
            elif marker == fence:
                fence = None
        elif fence is None and line.startswith('#'):
            line = '#' + line
        lines.append(line)
    return '\n'.join(lines)


def render(root: Path = ROOT) -> dict[str, str]:
    refs = root / 'skills' / 'clear-technical-output' / 'references'
    note = ('\n\nCandidate export from Clear Technical Output 0.1.0-rc.3, build '
            '`public-preview-2026-12-27-rc3`. This is not an archived copy of an earlier '
            'repository standard. Review before adopting it in another repository.\n\n')
    broad = '# Clear Technical Documentation Standard' + note
    broad += ('Apply these rules when creating or materially revising documentation within '
              'the authorized task. Do not rewrite all files, modify agent instructions, '
              'or change repository policy merely because this standard is present. '
              'The separate merge-description standard controls squash-merge formatting.\n\n')
    broad += '\n\n---\n\n'.join(subordinate((refs / name).read_text(encoding='utf-8'))
                                 for name in ('core-rules.md', 'document-modes.md', 'final-quality-gates.md'))
    merge = '# GitHub Merge Extended Description Standard' + note
    merge += subordinate((refs / 'merge-records.md').read_text(encoding='utf-8'))
    merge += ('\n\n## Repository integration\n\nStore this standard at the repository\'s '
              'established standards path. A concise `AGENTS.md` pointer makes it discoverable. '
              'Adding that pointer requires an authorized repository change; this file does '
              'not install itself or grant merge permission.\n')
    return {'clear-technical-documentation-standard.md': broad.rstrip()+'\n',
            'github-merge-extended-description-standard.md': merge.rstrip()+'\n'}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='compare only; do not write')
    args = parser.parse_args()
    failures = []
    for name, expected in render().items():
        path = ROOT / 'standards' / name
        if args.check:
            if not path.is_file() or path.read_text(encoding='utf-8') != expected:
                failures.append(name)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(expected, encoding='utf-8')
    if failures:
        print('Export mismatch: ' + ', '.join(failures))
        return 1
    print('Standard exports match.' if args.check else 'Wrote candidate standard exports.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
