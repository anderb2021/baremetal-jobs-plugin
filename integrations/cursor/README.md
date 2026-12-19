# Cursor preview

Merge the server entry below into `.cursor/mcp.json` without replacing other settings.

```json
{
  "mcpServers": {
    "baremetal-jobs": {
      "url": "https://jobs.baremetal.ch/mcp"
    }
  }
}
```

Open MCP settings, enable baremetal-jobs and choose Connect. Use browser OAuth and leave tool confirmations enabled. Never paste an access token into chat.

Ask: “Use Baremetal Jobs to show my balance. Do not run a job.” If authentication fails, stop and use the [Claude setup](../../README.md). GitHub access needs separate approval. This client has not completed an end-to-end verification.
