#!/usr/bin/env python3
"""Offline consistency checks for the reviewed, minimal client configurations.

No client, OAuth flow, network request, job or marketplace is invoked. These are
checks of the candidate subset, not formal certification against client schemas.
"""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import tomllib
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parent.parent
# The Claude plugin is one folder of this repository, so the directory reads only plugin files.
PLUGIN = ROOT / "baremetal-jobs"
INTEGRATIONS = ROOT / "integrations"
ENDPOINT = "https://jobs.baremetal.ch/mcp"
SERVER = "baremetal-jobs"
GEMINI_NAME = "baremetal-jobs-preview"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def bundle_sources():
    """Map package-relative paths to canonical source paths."""
    sources = {
        "gemini-extension.json": INTEGRATIONS / "gemini/gemini-extension.json",
        "GEMINI.md": INTEGRATIONS / "gemini/GEMINI.md",
        "LICENSE": ROOT / "LICENSE",
    }
    skill_root = PLUGIN / "skills"
    require(skill_root.is_dir(), "Missing canonical skills directory")
    for path in sorted(skill_root.rglob("*")):
        require(not path.is_symlink(), f"Symlinks cannot enter preview package: {path}")
        if path.is_file():
            sources[path.relative_to(PLUGIN).as_posix()] = path
    for name in ("run-ios-tests", "verify-pushed-branch", "jobs-account"):
        require(f"skills/{name}/SKILL.md" in sources, f"Missing canonical skill: {name}")
    for relative, source in sources.items():
        require(source.is_file() and not source.is_symlink(), f"Missing/linked source: {relative}")
    return sources


def validate_sources():
    version = (INTEGRATIONS / "VERSION").read_text(encoding="utf-8").strip()
    require(re.fullmatch(r"\d+\.\d+\.\d+-preview\.\d+", version), "Expected a preview version")

    canonical = read_json(PLUGIN / ".mcp.json")
    require(canonical["mcpServers"][SERVER]["url"] == ENDPOINT, "Canonical MCP endpoint drift")

    for path, key in (("cursor/mcp.json", "url"), ("windsurf/mcp_config.json", "serverUrl")):
        require(read_json(INTEGRATIONS / path) == {"mcpServers": {SERVER: {key: ENDPOINT}}},
                f"Unexpected configuration in {path}")
    copilot = read_json(INTEGRATIONS / "copilot/mcp-config.json")
    require(copilot == {"mcpServers": {SERVER: {
        "type": "http", "url": ENDPOINT, "tools": ["*"]
    }}}, "Copilot configuration differs from the reviewed native subset")

    cline = read_json(INTEGRATIONS / "cline/cline_mcp_settings.json")
    require(cline == {"mcpServers": {SERVER: {
        "type": "streamableHttp", "url": ENDPOINT, "disabled": False, "autoApprove": []
    }}}, "Cline configuration differs from the reviewed HTTP/OAuth subset")

    codex = tomllib.loads((INTEGRATIONS / "codex/config.toml").read_text(encoding="utf-8"))
    require(codex == {"mcp_servers": {SERVER: {
        "url": ENDPOINT, "default_tools_approval_mode": "prompt"
    }}}, "Codex configuration differs from the reviewed URL/prompt subset")

    gemini = read_json(INTEGRATIONS / "gemini/gemini-extension.json")
    require(set(gemini) == {"name", "version", "description", "mcpServers", "contextFileName"},
            "Unexpected Gemini manifest properties")
    require(gemini["name"] == GEMINI_NAME and gemini["version"] == version,
            "Gemini preview name/version drift")
    require(isinstance(gemini["description"], str) and "preview" in gemini["description"].lower(),
            "Gemini description must disclose preview status")
    require(gemini["mcpServers"] == {SERVER: {"httpUrl": ENDPOINT}},
            "Gemini configuration differs from the reviewed HTTP/OAuth subset")
    require(gemini["contextFileName"] == "GEMINI.md", "Gemini context path drift")
    require(not (ROOT / "gemini-extension.json").exists(),
            "Preview must not add a root Gemini discovery manifest")

    readme = (INTEGRATIONS / "copilot/README.md").read_text(encoding="utf-8")
    links = re.findall(r"\]\((https://vscode\.dev/redirect\?url=[^)]+)\)", readme)
    require(len(links) == 1, "Expected one reviewable VS Code install link")
    install_uri = unquote(links[0].split("?url=", 1)[1])
    require(install_uri.startswith("vscode:mcp/install?"), "Unexpected VS Code URL action")
    payload = json.loads(unquote(install_uri.split("?", 1)[1]), object_pairs_hook=unique_object)
    require(payload == {"name": SERVER, "type": "http", "url": ENDPOINT},
            "VS Code install link differs from candidate endpoint")

    sources = bundle_sources()
    return version, sources


def validate_package(package, version, sources):
    package = package.resolve()
    require(package.is_dir(), f"Package directory does not exist: {package}")
    require(package.name == GEMINI_NAME, "Package folder must match the Gemini manifest name")
    metadata = read_json(package / "PREVIEW_BUILD.json")
    require(isinstance(metadata, dict), "Package metadata must be an object")
    require(metadata.get("preview_version") == version, "Package version drift; rebuild it")
    require(metadata.get("end_to_end_verified") is False, "Package must retain unverified status")
    require(metadata.get("source_files") == {
        relative: digest(source) for relative, source in sorted(sources.items())
    }, "Canonical files changed; rebuild the package")
    expected = set(sources) | {"README.md", "PREVIEW_BUILD.json"}
    actual = set()
    for path in package.rglob("*"):
        require(not path.is_symlink(), f"Unexpected symlink in package: {path}")
        if path.is_file():
            actual.add(path.relative_to(package).as_posix())
    require(actual == expected, "Package files are missing or unexpected")
    for relative, source in sources.items():
        require(digest(package / relative) == digest(source), f"Packaged source mismatch: {relative}")
        if source.suffix == ".md":
            for link in re.findall(r"\[[^\]]*\]\(([^)]+)\)", source.read_text(encoding="utf-8")):
                if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", link) or link.startswith("#"):
                    continue
                target = ((package / relative).parent / link.split("#", 1)[0]).resolve()
                require(package in target.parents and target.exists(),
                        f"Broken/escaping bundled Markdown link: {relative} -> {link}")
    require(metadata.get("package_files") == {
        relative: digest(package / relative)
        for relative in sorted(expected - {"PREVIEW_BUILD.json"})
    }, "Package integrity mismatch")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", type=Path, help="Also check a generated Gemini preview directory")
    args = parser.parse_args()
    try:
        version, sources = validate_sources()
        if args.package:
            validate_package(args.package, version, sources)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(f"PASS: {version} candidate JSON/TOML, endpoint consistency, review link and canonical skills")
    if args.package:
        print("PASS: Gemini completeness, copied-source hashes, sibling skill links and package integrity")
    print("STATIC ONLY: no client installation, OAuth, account change, job or publication was performed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
