# Gemini CLI extension preview

This is a candidate for integration preview `0.1.0-preview.1`. No Gemini CLI installation, OAuth exchange or hosted XCTest run has been verified. Complete the [acceptance matrix](../acceptance.md) before promoting it.

## Build the local package

From the repository root, with Python 3.11 or newer:

```sh
python3 integrations/build_gemini_preview.py --output /tmp/baremetal-jobs-preview
python3 integrations/validate.py --package /tmp/baremetal-jobs-preview
```

Choose a new directory outside the repository. Its final component must be `baremetal-jobs-preview`, matching the manifest name. The builder copies the canonical `baremetal-jobs/skills/` tree, manifest, context and license into one self-contained directory. It does not install or run Gemini.

## Install for acceptance testing

In a terminal with Gemini CLI already installed:

```sh
gemini extensions install /tmp/baremetal-jobs-preview
```

Review the extension details in the confirmation prompt. Restart the CLI, then check `/extensions list`. This is a local-path install: installing the public repository URL would look for a manifest at its root, where this preview intentionally has none.

The manifest uses `httpUrl` for Streamable HTTP. OAuth metadata is discovered by the client. If authentication is required, use:

```text
/mcp auth baremetal-jobs
```

Use a local browser-capable session that can receive the OAuth callback. Complete normal consent, then ask for `get_account` without compute. Confirm that the bundled `run-ios-tests`, `verify-pushed-branch` and `jobs-account` skills are available before running the acceptance sequence.

## Preview boundary

The extension name is `baremetal-jobs-preview`; remove this preview before testing a later differently named package to avoid duplicate MCP connections. To remove it:

```sh
gemini extensions uninstall baremetal-jobs-preview
```

No gallery topic, root manifest or extension-gallery submission is part of this package. Client installation success and static package checks do not prove OAuth or job compatibility.

## Primary sources

Reviewed 6 December 2026:

- [Gemini CLI: Extension reference](https://geminicli.com/docs/extensions/reference/)
- [Gemini CLI: MCP servers and OAuth](https://geminicli.com/docs/tools/mcp-server/)
