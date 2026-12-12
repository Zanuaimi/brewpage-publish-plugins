"""Text rule of the Claude plugin directory for claude-directory/: no commands, addresses or settings files in its text.

The portal refuses such text everywhere; web addresses may stay in the README, license, changelog and manifest link fields,
and that exception ends once other text names one of those files or fields. Usage: directory_text.py [--ref REF]."""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FOLDER = 'claude-directory'
MANIFEST, SERVERS = '.claude-plugin/plugin.json', '.mcp.json'
ADDRESSES_ALLOWED = {'README.md', 'CHANGELOG.md', 'LICENSE'}
# Link fields of the manifest reference (code.claude.com/docs/en/plugins/manifest-reference).
LINKS = {MANIFEST: re.compile(r'homepage|repository|author\.url|(?:documentation|support|privacyPolicy|termsOfService)Url'),
         SERVERS: re.compile(r'mcpServers\.[\w-]+\.url')}
SVG_NAMESPACE = 'xmlns="http://www.w3.org/2000/svg"'
ADDRESS = re.compile(r'\b[a-z][a-z0-9+-]*://\S*|\bmailto:\S*|\bwww\.\S+|[\w.+-]+@[\w-]+\.\w+|\b[\w-]+(?:\.[\w-]+)*\.[a-z]{2,}\b', re.I)
FILE_NAME = re.compile(r'(?<![\w.])\.[a-z][\w-]*|\b[\w-]+\.(?:md|json|ya?ml|toml|env|lock|sh|m?js|ts|py|txt|html)\b', re.I)
EXEMPT_NAME = re.compile(r'\b(?:README|CHANGELOG|LICENSE)\b|\bhomepage\b|\burl\b|\bplugin\.json\b|\bmcp\.json\b')
COMMAND = re.compile(
    r'\b(?:npm|npx|pnpm|yarn|bunx?|pipx?|uvx?|brew|curl|wget|sudo|bash|zsh|git|docker|python3?|deno|chmod)\b'  # programs
    r'|(?<![\w.:/<])/[a-z][\w:-]*|(?<![\w-])--[a-z][\w-]*|```(?:ba|z)?sh'  # slash commands, options, shell blocks
    r'|\$\{?[A-Za-z_]\w*|&#?\w+;|\b(?:Session(?:Start|End)|(?:Pre|Post)ToolUse|UserPromptSubmit|SubagentStop)\b')  # variables, codes, hooks
ODD_LINK = re.compile(r'\]\([^)\s]*\s[^)]*\)|<https?://[^>]*>')


def leaves(value, path=''):
    """(dotted path, text) of every key and string of a JSON document."""
    if isinstance(value, dict):
        for key, item in value.items():
            yield f'{path}{key} (key)', key
            yield from leaves(item, f'{path}{key}.')
    elif isinstance(value, list):
        for item in value:
            yield from leaves(item, path)
    elif isinstance(value, str):
        yield path[:-1], value


def found(where, text, *rules):
    return [f'{where}: {kind} "{match.group()[:60]}"' for kind, rule in rules for match in rule.finditer(text)]


def findings(files):
    """Findings of the folder given as {relative path: bytes}."""
    result = []
    strict = (('address', ADDRESS), ('file name', FILE_NAME), ('command', COMMAND), ('exempt file or field', EXEMPT_NAME))
    for name, data in sorted(files.items()):
        text = data.decode('utf8')
        if name in ADDRESSES_ALLOWED:
            # Addresses may stay here; commands and file names may not, so look at the text without its addresses.
            bare = re.sub(r'\b(?:https?://|mailto:)[^\s)`>]*|[\w.+-]+@[\w-]+\.\w+', ' ', text)
            result += found(name, text, ('link form', ODD_LINK)) + found(name, bare, ('file name', FILE_NAME), ('command', COMMAND))
            if name == 'README.md':
                result += found(name, bare, ('exempt file or field', EXEMPT_NAME))
        elif name.endswith('.json'):
            for field, value in leaves(json.loads(text)):
                if field.endswith(' (key)'):
                    # The manifest must spell its own field names; only foreign files may not name them.
                    result += [] if name in LINKS else found(f'{name} {field}', value, *strict)
                elif name in LINKS and LINKS[name].fullmatch(field):
                    result += [] if value.startswith('https://') else [f'{name} {field}: link "{value[:60]}" is not https']
                    result += found(f'{name} {field}', value, ('exempt file or field', EXEMPT_NAME))
                elif (name, field) != (MANIFEST, 'icon'):
                    result += found(f'{name} {field}', value, *strict)
        else:
            result += found(name, text.replace(SVG_NAMESPACE, ''), *strict)
    return result


def committed(repo, ref):
    def git(*arguments):
        return subprocess.run(['git', '-C', str(repo), *arguments], check=True, capture_output=True).stdout
    names = git('ls-tree', '-rz', '--name-only', ref, '--', FOLDER).decode().split('\0')[:-1]
    return {name[len(FOLDER) + 1:]: git('show', f'{ref}:{name}') for name in names}


def working(repo):
    root = repo / FOLDER
    return {path.relative_to(root).as_posix(): path.read_bytes() for path in root.rglob('*') if path.is_file()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=ROOT)
    parser.add_argument('--ref', help='commit to read (default: the working tree)')
    args = parser.parse_args()
    files = committed(args.repo, args.ref) if args.ref else working(args.repo)
    if MANIFEST not in files:
        sys.exit(f'FAILED: {FOLDER} has no manifest')
    result = findings(files)
    print('\n'.join(result + [f'{len(result)} findings in {len(files)} files of {FOLDER}']))
    sys.exit(1 if result else 0)


if __name__ == '__main__':
    main()
