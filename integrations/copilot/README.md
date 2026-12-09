# VS Code / Copilot preview

This is a candidate configuration for integration preview `0.1.0-preview.1`. Installation and a real Baremetal Jobs tool call in the intended Copilot session remain unverified. Complete the [acceptance matrix](../acceptance.md) before publishing a compatibility claim.

## Reviewable installation

[Open the Baremetal Jobs configuration in VS Code](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522baremetal-jobs%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fjobs.baremetal.ch%252Fmcp%2522%257D)

The link contains only the name, HTTP transport and `https://jobs.baremetal.ch/mcp` endpoint. It opens a configuration review; it does not prove installation or connection. With Copilot selected, the manual route is **Chat: Open Customizations → MCP Servers → Add Server → HTTP**. Enter the endpoint, use `baremetal-jobs` as the ID, and choose **Global → Copilot Global** for personal setup.

Review the trust prompt and complete the browser OAuth flow when requested. Then ask:

> Use Baremetal Jobs `get_account` to check the connection. Do not register a project, start compute or purchase credit.

## Native configuration

Merge the `baremetal-jobs` entry in [mcp-config.json](mcp-config.json) into the existing `mcpServers` object at one destination:

- Personal: `$COPILOT_HOME/mcp-config.json`, or `~/.copilot/mcp-config.json` if unset.
- Workspace: `.mcp.json` at the workspace root.

Preserve other entries. The included `tools: ["*"]` exposes the service's tools; it does not grant authorization for every action. Keep the client's normal tool approvals. No bearer token, shared secret or local command is needed in this candidate.

The current native format uses `mcpServers`. Legacy editor `servers` configuration has different forwarding behavior. If Copilot Global is absent, check the installed client/harness requirements before proceeding. A visible server in the editor is not evidence that the actual Copilot session can call it.

## Workflow

After the connection check, follow registration and explicit capped-run prompts in the acceptance guide. The repository's [run skill](../../baremetal-jobs/skills/run-ios-tests/SKILL.md) describes the product workflow; this configuration alone does not install that skill into Copilot.

## Primary sources

Reviewed 6 December 2026:

- [Microsoft: Add and use MCP servers](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
- [Microsoft: Integrate MCP servers with Copilot](https://code.visualstudio.com/api/extension-guides/ai/mcp)
