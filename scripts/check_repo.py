"""Repo checks for CI. Standard library only.

usage: python scripts/check_repo.py            manifests, mcp.json, JSON validity, dashes
       python scripts/check_repo.py --shared   also compare data/ with the maatsii-mcp repository

Fails (exit 1) when:
  1. plugin.json or .cursor-plugin/plugin.json does not parse, or the two differ
  2. a manifest has a field outside Cursor's plugin schema, or a bad name or version
  3. the MCP URL differs between the manifests and mcp.json
  4. the manifest version is not the newest version in CHANGELOG.md
  5. assets/logo.svg is missing (the registry icon points at it)
  6. any text file has an em dash or en dash, or a .json file is invalid
"""
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MCP_URL = "https://mcp.maatsii.com/mcp"
SHARED = "https://raw.githubusercontent.com/BL3IP/maatsii-mcp/main/data/"
# Fields of https://github.com/cursor/plugins/blob/main/schemas/plugin.schema.json
ALLOWED = {"name", "displayName", "description", "version", "minClientVersions", "author", "publisher",
           "homepage", "repository", "license", "logo", "keywords", "category", "tags", "commands",
           "agents", "skills", "rules", "hooks", "variables", "mcpServers"}
NAME = re.compile(r"^[a-z0-9]([a-z0-9.-]*[a-z0-9])?$")
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
DASH = re.compile("|".join([chr(0x2014), chr(0x2013), "&" + "mdash;", "&" + "ndash;", "&#" + "8212;", "&#" + "8211;"]))
BINARY = {".png", ".jpg", ".jpeg", ".gif", ".ico", ".pdf", ".zip"}


def manifests(problems: list[str]) -> None:
    docs = {}
    for rel in ("plugin.json", ".cursor-plugin/plugin.json", "mcp.json"):
        try:
            docs[rel] = json.loads((ROOT / rel).read_text("utf-8"))
        except (OSError, ValueError) as e:
            problems.append(f"{rel}: {e}")
    if len(docs) < 3:
        return
    a, b = docs["plugin.json"], docs[".cursor-plugin/plugin.json"]
    if a != b:
        problems.append("plugin.json and .cursor-plugin/plugin.json differ")
    for key in sorted(set(a) - ALLOWED):
        problems.append(f"plugin.json: field not in Cursor's schema: {key}")
    if not NAME.match(str(a.get("name", ""))):
        problems.append("plugin.json: bad name")
    if not SEMVER.match(str(a.get("version", ""))):
        problems.append("plugin.json: version is not MAJOR.MINOR.PATCH")
    urls = {a.get("mcpServers", {}).get("maatsii", {}).get("url"),
            docs["mcp.json"].get("mcpServers", {}).get("maatsii", {}).get("url")}
    if urls != {MCP_URL}:
        problems.append(f"MCP URL mismatch: {sorted(str(u) for u in urls)}")
    logo = a.get("logo", "")
    if not (ROOT / logo).is_file() or not (ROOT / "assets/logo.svg").is_file():
        problems.append("logo file missing")
    newest = re.search(r"^## (\d+\.\d+\.\d+)", (ROOT / "CHANGELOG.md").read_text("utf-8"), re.M)
    if not newest or newest.group(1) != a.get("version"):
        problems.append("manifest version is not the newest version in CHANGELOG.md")


def text_files(problems: list[str]) -> int:
    n = 0
    for f in sorted(ROOT.rglob("*")):
        if not f.is_file() or ".git" in f.parts or f.suffix.lower() in BINARY:
            continue
        try:
            text = f.read_text("utf-8")
        except UnicodeDecodeError:
            continue
        n += 1
        rel = f.relative_to(ROOT)
        for i, line in enumerate(text.splitlines(), 1):
            if DASH.search(line):
                problems.append(f"{rel}:{i}: dash")
        if f.suffix.lower() == ".json":
            try:
                json.loads(text)
            except ValueError as e:
                problems.append(f"{rel}: invalid JSON: {e}")
    return n


def shared(problems: list[str]) -> None:
    for name in ("facts.json", "links.json"):
        with urllib.request.urlopen(SHARED + name, timeout=60) as r:
            if r.read() != (ROOT / "data" / name).read_bytes():
                problems.append(f"data/{name} differs from the maatsii-mcp repository")


def main() -> int:
    problems: list[str] = []
    manifests(problems)
    n = text_files(problems)
    if "--shared" in sys.argv[1:]:
        shared(problems)
    for p in problems:
        print(p)
    print(f"check: {len(problems)} problem(s), {n} text file(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
