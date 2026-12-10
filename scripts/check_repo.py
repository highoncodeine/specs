#!/usr/bin/env python3
"""Validate tracked repository content; never print matched secret values."""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ["README.md", "AGENTS.md", "LICENSE", "CONTRIBUTING.md", "SECURITY.md", "CHANGELOG.md", ".gitignore", ".githooks/commit-msg", ".github/workflows/repository.yml", ".github/workflows/pr-title.yml"]
REQUIRED += ["docs/" + name + ".md" for name in ("PRODUCT", "REQUIREMENTS", "ARCHITECTURE", "DESIGN_SYSTEM", "DATA_MODEL", "AI_GENERATION", "ROADMAP", "TESTING", "GITHUB", "BOOTSTRAP", "MILESTONE_0_1", "RELEASING")]
FORBIDDEN_PARTS = {".DS_Store", ".build", "build", "dist", "DerivedData", "xcuserdata", "__pycache__", ".venv", "LocalData", "PrivateFixtures", "Exports", "Backups", "Logs"}
FORBIDDEN_SUFFIXES = {".p12", ".p8", ".pem", ".key", ".mobileprovision", ".provisionprofile", ".sqlite", ".db", ".pyc", ".dmg", ".ipa"}
SECRET = re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|sk-[A-Za-z0-9_-]{32,}|AKIA[A-Z0-9]{16})")
TEXT_SUFFIXES = {".md", ".yml", ".yaml", ".py", ".sh"}


def validate(root, paths):
    errors = [f"Missing {p}" for p in REQUIRED if p not in paths or not (root / p).is_file()]
    for name in paths:
        path = Path(name)
        if (FORBIDDEN_PARTS.intersection(path.parts) or path.suffix in FORBIDDEN_SUFFIXES
                or (path.name.startswith('.env') and path.name != '.env.example')
                or re.search(r'\.(?:db|sqlite)-', path.name)):
            errors.append(f"Forbidden tracked file: {name}")
        p = root / path
        if p.is_symlink():
            errors.append(f"Tracked symlink requires review: {name}")
            continue
        if not p.is_file():
            errors.append(f"Missing tracked file: {name}")
            continue
        if p.stat().st_size > 5 * 1024 * 1024:
            errors.append(f"Tracked file exceeds 5 MiB review limit: {name}")
            continue
        data = p.read_bytes()
        if SECRET.search(data):
            errors.append(f"Possible credential in {name}; inspect privately")
        if p.suffix in TEXT_SUFFIXES or name.startswith('.githooks/'):
            try:
                content = data.decode('utf-8')
            except UnicodeDecodeError:
                errors.append(f"Invalid UTF-8: {name}")
                continue
            if not data.endswith(b'\n'):
                errors.append(f"Missing final newline: {name}")
            if b'\r\n' in data:
                errors.append(f"CRLF: {name}")
            if any(line.rstrip() != line for line in content.splitlines()):
                errors.append(f"Trailing whitespace: {name}")
            if p.suffix == '.md':
                for target in re.findall(r'\]\(([^)\s]+)\)', content):
                    if '://' in target or target.startswith(('#', 'mailto:')):
                        continue
                    target = target.split('#')[0]
                    if target and not (p.parent / target).exists():
                        errors.append(f"Broken relative link in {name}: {target}")
            if name.startswith('.github/') and p.suffix in {'.yml', '.yaml'}:
                for action in re.findall(r'uses:\s*([^\s#]+)', content):
                    if not re.fullmatch(r'[\w.-]+/[\w./-]+@[0-9a-f]{40}', action):
                        errors.append(f"Action must use immutable SHA: {name}")
    return errors


def main():
    result = subprocess.run(['git', 'ls-files', '-z'], cwd=ROOT, capture_output=True, check=False)
    if result.returncode:
        print('Initialize Git and stage reviewed files before validation.', file=sys.stderr)
        return 1
    paths = result.stdout.decode().rstrip('\0').split('\0') if result.stdout else []
    errors = validate(ROOT, paths)
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print(f'Repository checks passed ({len(paths)} tracked files; application not tested).')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
