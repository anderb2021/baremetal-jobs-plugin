# Candidate agent integrations

**Preview `0.1.0-preview.1` · documentation checked 6 December 2026.** These packages are ready for a maintainer to install and test. They have not completed a Baremetal Jobs end-to-end run in the named clients. Existing Claude support does not establish support in another client.

| Client | Candidate deliverable | Current evidence |
| --- | --- | --- |
| VS Code / Copilot | [Native configuration and reviewable install link](copilot/README.md) | Current official format reviewed; offline checks available |
| Gemini CLI | [Locally built extension with shared skills](gemini/README.md) | Current official format reviewed; offline build checks available |
| Cursor | [Project configuration](cursor/README.md) | Preview |
| Windsurf | [Cascade configuration](windsurf/README.md) | Preview |
| Cline | [Manual HTTP configuration and OAuth guide](cline/README.md) | Current official format reviewed; offline checks available |
| Codex CLI | [Manual TOML configuration and OAuth guide](codex/README.md) | Current official format reviewed; offline checks available |

The endpoint is `https://jobs.baremetal.ch/mcp`. These files contain no credentials, local server command or dependency installer. OAuth runs through the client and the service's browser flow. GitHub repository approval is a separate step. A user's console session token is not an MCP credential.

Baremetal Jobs runs supported GitHub `.xcodeproj` projects with shared iOS Simulator XCTest schemes on hosted macOS. Registration checks the selected revision and project structure before compute. See the [product README](../baremetal-jobs/README.md) and [canonical skills](../baremetal-jobs/skills/) for the current supported scope and workflow.

## Verify and build

Run from the repository root with Python 3.11 or newer:

```sh
python3 integrations/validate.py
python3 integrations/build_gemini_preview.py --output /tmp/baremetal-jobs-preview
python3 integrations/validate.py --package /tmp/baremetal-jobs-preview
```

The output directory must be new, outside this repository, and named `baremetal-jobs-preview`. The builder copies the canonical `baremetal-jobs/skills/` tree and license, and records file hashes. It does not install a client, connect to the service, authorize an account, submit a job or publish anything. Choose another parent directory if `/tmp/baremetal-jobs-preview` already exists.

The validator checks this deliberately small configuration subset, consistent endpoints and versions, absence of stored credentials or automatic tool approval, shared-skill packaging and bundle hashes. This is static validation against the reviewed documentation, **not validation by the client applications**.

## Before expanding distribution

Record the exact client version, operating system, session host and observed outcomes in the [acceptance matrix](acceptance.md). Every client still needs installation, OAuth, account access, GitHub approval, registration, a user-authorized capped run, result retrieval, reconnection and funding-handoff checks.

Keep the Gemini manifest inside `integrations/gemini/` until that client passes acceptance. The generated package is for local preview installation. A root `gemini-extension.json`, a discovery topic, a registry entry or a submitted directory listing would imply a different distribution stage; none is created by these scripts. A source package is also not proof of marketplace review or listing acceptance.

## Source review

Each client guide links the primary documentation used for its configuration. Record the installed client version during testing: documentation can describe features that have not yet reached every installed release.
