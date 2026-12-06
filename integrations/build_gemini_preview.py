#!/usr/bin/env python3
"""Build a local Gemini preview from the canonical shared skills; never install it."""

import argparse
import json
from pathlib import Path
import shutil
import sys

sys.dont_write_bytecode = True

from validate import GEMINI_NAME, ROOT, digest, validate_package, validate_sources


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="New directory outside this repository")
    args = parser.parse_args()
    output = args.output.expanduser().resolve()
    try:
        version, sources = validate_sources()
        if output.name != GEMINI_NAME:
            raise ValueError(f"Output directory must be named {GEMINI_NAME}")
        if output == ROOT or ROOT in output.parents:
            raise ValueError("Build outside the source repository")
        if output.exists():
            raise ValueError("Output already exists; choose a new parent directory")
        output.mkdir(parents=True, exist_ok=False)
        for relative, source in sorted(sources.items()):
            target = output / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
        (output / "README.md").write_text(
            f"# Baremetal Jobs Gemini preview {version}\n\n"
            "This locally built package has not completed client acceptance testing. "
            "It contains an OAuth MCP endpoint, context, the canonical shared skills and MIT license.\n\n"
            "With Gemini CLI installed, run `gemini extensions install /absolute/path/to/baremetal-jobs-preview`, "
            "review the confirmation, and restart the CLI. Use `/mcp auth baremetal-jobs` when authentication "
            "is requested. First call `get_account` without compute.\n\n"
            "[Installation guide and acceptance matrix]"
            "(https://github.com/anderb2021/baremetal-jobs-plugin/tree/main/integrations)\n\n"
            "`PREVIEW_BUILD.json` records source and package hashes. These detect drift; "
            "they are not a publisher signature or evidence of live compatibility.\n",
            encoding="utf-8",
        )
        metadata = {
            "preview_version": version,
            "end_to_end_verified": False,
            "source_files": {relative: digest(source) for relative, source in sorted(sources.items())},
            "package_files": {
                path.relative_to(output).as_posix(): digest(path)
                for path in sorted(output.rglob("*")) if path.is_file()
            },
        }
        (output / "PREVIEW_BUILD.json").write_text(
            json.dumps(metadata, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        validate_package(output, version, sources)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(f"Created and statically validated {output}")
    print("No client was installed or run. OAuth and end-to-end acceptance remain pending.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
