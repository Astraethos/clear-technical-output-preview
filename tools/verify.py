#!/usr/bin/env python3
"""Offline structure, link, export, syntax, and integrity checks.

This does not test model behavior, skill discovery, factual quality, or licensing.
The manifest is an integrity check, not a privacy or public-file audit.
"""
from __future__ import annotations
import ast
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from export_standards import render


def tracked_files(root: Path) -> list[Path]:
    ignored = {'.git','__pycache__','.venv','.private','artifacts'}
    return sorted(p for p in root.rglob('*')
                  if p.is_file() and not any(part in ignored for part in p.relative_to(root).parts))


def inspect(root: Path = ROOT) -> list[str]:
    errors=[]
    skill=root/'skills'/'clear-technical-output'
    required=[skill/'SKILL.md',skill/'agents'/'openai.yaml',
              *[skill/'references'/name for name in ('core-rules.md','document-modes.md','merge-records.md','final-quality-gates.md')],
              root/'README.md',root/'SOURCES.md',root/'LICENSE',root/'docs'/'VALIDATION.md',root/'release.json',root/'MANIFEST.json']
    for path in required:
        if not path.is_file():
            errors.append(f'Missing required file: {path.relative_to(root)}')
    if errors:
        return errors
    entry=(skill/'SKILL.md').read_text(encoding='utf-8')
    parts=entry.split('---',2)
    if len(parts)!=3 or parts[0].strip():
        errors.append('SKILL.md must begin with YAML frontmatter.')
    else:
        front=parts[1]
        if not re.search(r'^name: clear-technical-output$',front,re.M):
            errors.append('Missing or incorrect skill name.')
        match=re.search(r'^description: (".*")$',front,re.M)
        try:
            if match is None or not json.loads(match.group(1)).strip():
                errors.append('Expected a nonempty quoted description.')
        except ValueError:
            errors.append('Description is not a valid quoted string.')
    metadata=(skill/'agents'/'openai.yaml').read_text(encoding='utf-8')
    for key in ('display_name','short_description','default_prompt'):
        found=re.search(r'^  '+key+r': (".*")$',metadata,re.M)
        try:
            value=json.loads(found.group(1)) if found else ''
            if not value:
                errors.append(f'Missing UI metadata: {key}')
            if key=='short_description' and not 25<=len(value)<=64:
                errors.append('short_description must be 25-64 characters.')
            if key=='default_prompt' and '$clear-technical-output' not in value:
                errors.append('Default prompt must mention the skill.')
        except ValueError:
            errors.append(f'Invalid quoted metadata: {key}')
    if 'policy:\n  allow_implicit_invocation: false\n' not in metadata:
        errors.append('Explicit invocation policy is missing.')
    for path in tracked_files(root):
        relative=path.relative_to(root).as_posix()
        if path.is_symlink():
            errors.append('Symlink in package: '+relative); continue
        if path.suffix not in ('.md','.py','.json','.yaml'):
            continue
        try:
            text=path.read_text(encoding='utf-8')
            if '\x00' in text:
                errors.append('NUL byte: '+relative)
            for number,line in enumerate(text.splitlines(),1):
                if line.rstrip()!=line:
                    errors.append(f'Trailing whitespace: {relative}:{number}')
            if path.suffix=='.py':
                ast.parse(text,filename=relative)
            elif path.suffix=='.json':
                json.loads(text)
            elif path.suffix=='.md':
                fence=None
                for line in text.splitlines():
                    stripped=line.lstrip()
                    if stripped.startswith(('```','~~~')):
                        marker=stripped[:3]
                        if fence is None: fence=marker
                        elif fence==marker: fence=None
                        continue
                    if fence is not None: continue
                    for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)',line):
                        if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:',target) or target.startswith('#'):
                            continue
                        dest=(path.parent/target.split('#')[0]).resolve()
                        if not dest.is_relative_to(root.resolve()) or not dest.exists():
                            errors.append(f'Broken/nonlocal link in {relative}: {target}')
                if fence:
                    errors.append('Unclosed code fence: '+relative)
        except (UnicodeError,ValueError,SyntaxError) as exc:
            errors.append(f'Invalid {relative}: {exc}')
    for name,expected in render(root).items():
        path=root/'standards'/name
        if not path.is_file() or path.read_text(encoding='utf-8')!=expected:
            errors.append('Portable export differs: '+name)
    manifest=root/'MANIFEST.json'
    if manifest.is_file():
        expected=json.loads(manifest.read_text(encoding='utf-8'))['sha256']
        actual={p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
                for p in tracked_files(root) if p.name!='MANIFEST.json'}
        if expected!=actual:
            errors.append('Package manifest mismatch; inspect added, removed, or changed files.')
    return errors


def main() -> int:
    errors=inspect()
    if errors:
        print('\n'.join(errors)); return 1
    print('PASS: required metadata, internal links, syntax, whitespace, and generated standards.')
    print('PASS: file integrity.' if (ROOT/'MANIFEST.json').exists() else 'NOTE: manifest not present yet.')
    print('Not tested here: model output quality, Codex invocation, or comparison performance.')
    return 0


if __name__=='__main__':
    raise SystemExit(main())
