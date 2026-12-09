# Codex CLI manual configuration preview

This is a candidate for integration preview `0.1.0-preview.1`. No Codex installation, OAuth exchange or hosted XCTest run has been verified. Complete the [acceptance matrix](../acceptance.md) before claiming compatibility.

## Configure

Merge [config.toml](config.toml) into your existing `~/.codex/config.toml`. A trusted project's `.codex/config.toml` is another documented destination. Preserve existing settings and avoid defining the same table twice.

The candidate sets the endpoint and leaves tool actions in prompt mode. After saving, run:

```sh
codex mcp login baremetal-jobs
codex mcp list
```

Complete browser OAuth in the client. A command-based alternative to editing TOML is:

```sh
codex mcp add baremetal-jobs --url https://jobs.baremetal.ch/mcp
codex mcp login baremetal-jobs
```

Use one configuration route. Review the resulting tool-approval settings. Neither route needs a copied bearer token, client secret or manually chosen OAuth client ID for this candidate; let the service metadata and client handle registration.

## Verify

Ask:

> Use Baremetal Jobs `get_account` to check the connection. Do not register a project, start compute or purchase credit.

Then follow registration and capped execution in the acceptance guide. Consult the canonical [run skill](../../baremetal-jobs/skills/run-ios-tests/SKILL.md) for supported project scope; this TOML setup does not install the skill into Codex.

This is a manual MCP integration candidate. It is not a public OpenAI plugin submission or marketplace approval.

## Primary source

Reviewed 6 December 2026: [OpenAI's MCP configuration documentation](https://developers.openai.com/codex/mcp), currently redirected to [ChatGPT Learn's CLI surface](https://learn.chatgpt.com/docs/extend/mcp?surface=cli).
