# Windsurf preview

Merge the server entry below into `~/.codeium/windsurf/mcp_config.json` without replacing other settings.

```json
{
  "mcpServers": {
    "baremetal-jobs": {
      "serverUrl": "https://jobs.baremetal.ch/mcp"
    }
  }
}
```

Refresh the MCP panel in Cascade and select baremetal-jobs. If your version cannot sign in, stop and use Claude. Use browser OAuth and leave tool confirmations enabled. Never paste an access token into chat.

Ask: “Use Baremetal Jobs to show my balance. Do not run a job.” If authentication fails, stop and use the [Claude setup](../../README.md). GitHub access needs separate approval. This client has not completed an end-to-end verification.
