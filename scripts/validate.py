#!/usr/bin/env python3
"""Dependency-free package checks, not a business quality or security audit."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


def inside(path, root):
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except ValueError:
        return False


def markdown_errors(path, boundary):
    errors, marker, length = [], None, 0
    for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
        fence = re.match(r'^\s*([\x60]{3,}|~{3,})(.*)$', line)
        if fence:
            chars, suffix = fence.groups()
            if marker is None:
                marker, length = chars[0], len(chars)
            elif chars[0] == marker and len(chars) >= length and not suffix.strip():
                marker = None
            continue
        if marker:
            continue
        # Inline file links only; anchors and reference-style links are excluded.
        for target in re.findall(r'!?\[[^\]\n]*\]\(([^)\n]+)\)', line):
            target = target.strip().removeprefix('<').removesuffix('>')
            parts = urlsplit(target)
            if parts.scheme or parts.netloc or not parts.path:
                continue
            resolved = path.parent / unquote(parts.path)
            if not inside(resolved, boundary):
                errors.append(f'{path}:{number}: link escapes package: {target}')
            elif not resolved.is_file():
                errors.append(f'{path}:{number}: missing file: {target}')
    if marker:
        errors.append(f'{path}: unclosed Markdown fence')
    return errors


def quoted_value(text, key):
    match = re.search(r'^\s+' + re.escape(key) + r':\s*(".*")\s*$', text, re.MULTILINE)
    if match:
        try:
            value = json.loads(match.group(1))
            return value if isinstance(value, str) else None
        except json.JSONDecodeError:
            pass
    return None


def validate_skill(skill):
    skill = Path(skill)
    errors = []
    entry = skill / 'SKILL.md'
    if not entry.is_file():
        return [f'{skill}: missing SKILL.md']
    front = re.match(r'\A---\n(.*?)\n---(?:\n|$)', entry.read_text(encoding='utf-8'), re.DOTALL)
    if not front:
        errors.append(f'{entry}: invalid frontmatter')
    else:
        # Repo convention: plain one-line name and description, not arbitrary YAML.
        fields = {}
        for line in front.group(1).splitlines():
            if line.startswith(('name:', 'description:')):
                key, value = line.split(':', 1)
                fields[key] = value.strip()
        name, desc = fields.get('name', ''), fields.get('description', '')
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name) or len(name) > 64 or name != skill.name:
            errors.append(f'{entry}: name must match directory and use lowercase hyphens (max 64)')
        if not desc or len(desc) > 1024 or '<' in desc or '>' in desc:
            errors.append(f'{entry}: invalid description')
    ui = skill / 'agents' / 'openai.yaml'
    if not ui.is_file():
        errors.append(f'{skill}: missing agents/openai.yaml')
    else:
        text = ui.read_text(encoding='utf-8')
        if not quoted_value(text, 'display_name'):
            errors.append(f'{ui}: missing quoted display_name')
        short = quoted_value(text, 'short_description')
        if not short or not 25 <= len(short) <= 64:
            errors.append(f'{ui}: short_description must have 25-64 characters')
        prompt = quoted_value(text, 'default_prompt')
        if not prompt or not re.search(re.escape('$' + skill.name) + r'(?![a-z0-9-])', prompt):
            errors.append(f'{ui}: default_prompt must invoke actual skill')
    for path in sorted(skill.rglob('*.md')):
        errors.extend(markdown_errors(path, skill))
    return errors


def validate_repository(root):
    root = Path(root)
    errors = []
    for filename in ('README.md', 'LICENSE'):
        if not (root / filename).is_file():
            errors.append(f'{root}: missing {filename}')
    entries = sorted((root / 'skills').glob('*/SKILL.md'))
    if not entries:
        errors.append(f'{root}: no discoverable skills')
    for entry in entries:
        errors.extend(validate_skill(entry.parent))
    for path in root.rglob('*'):
        relative = path.relative_to(root)
        if '.git' in relative.parts or '__pycache__' in relative.parts:
            continue
        if path.is_file() and ((path.name.startswith('.env') and path.name != '.env.example') or path.suffix.lower() in ('.pem', '.key', '.pfx')):
            errors.append(f'{path}: local environment or key file must not be packaged')
        if path.is_file() and path.suffix == '.md' and relative.parts[0] != 'skills':
            errors.extend(markdown_errors(path, root))
    return errors


if __name__ == '__main__':
    if len(sys.argv) > 2:
        print('Usage: python scripts/validate.py [repository-root]', file=sys.stderr)
        sys.exit(2)
    root = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parents[1]
    errors = validate_repository(root)
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        print(f'Validation failed: {len(errors)} error(s)', file=sys.stderr)
        sys.exit(1)
    print('Package checks passed (metadata, inline file links, fences, local-file exclusions).')
