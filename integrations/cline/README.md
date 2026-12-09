# Cline manual configuration preview

This is a candidate for integration preview `0.1.0-preview.1`. No Cline installation, OAuth exchange or hosted XCTest run has been verified. Complete the [acceptance matrix](../acceptance.md) before claiming support or submitting to a directory.

## Configure

In the Cline IDE panel, open **MCP Servers → Configure → Configure MCP Servers**. Merge the `baremetal-jobs` entry from [cline_mcp_settings.json](cline_mcp_settings.json) under the existing `mcpServers` object. Preserve other entries.

For Cline CLI, the documented default is `~/.cline/data/settings/cline_mcp_settings.json`, unless `CLINE_MCP_SETTINGS_PATH` overrides it. The CLI's `cline mcp` wizard can add a server and run **Authorize OAuth**.

Use `https://jobs.baremetal.ch/mcp` with `type: "streamableHttp"`. The exact camel-case transport matters: an omitted type falls back to legacy SSE. Keep the empty `autoApprove` list in this candidate so the normal tool approval flow remains available. Do not add a bearer token header.

Complete the client's browser OAuth flow. If the installed IDE version offers no working authorization route for this server, record that version as blocked; do not copy credentials into its settings to bypass the issue.

## Verify

Ask:

> Use Baremetal Jobs `get_account` to check the connection. Do not register a project, start compute or purchase credit.

Then follow the acceptance sequence. Consult the canonical [run skill](../../baremetal-jobs/skills/run-ios-tests/SKILL.md) for product limits and capped execution; this JSON configuration does not install the skill into Cline.

## Primary source

Reviewed 6 December 2026: [Cline's maintained MCP documentation](https://github.com/cline/cline/blob/main/docs/mcp/mcp-overview.mdx).
