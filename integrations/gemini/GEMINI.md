# Baremetal Jobs preview

This extension connects to Baremetal Jobs over MCP. Gemini CLI compatibility is pending a recorded end-to-end acceptance run; a successful extension installation alone does not establish compatibility.

For a user-requested XCTest task, use the relevant bundled skill under `skills/`. It describes repository compatibility, GitHub approval, registration, explicit run caps, result interpretation, and recovery. The canonical skill files are copied from the repository during packaging.

Connecting the extension does not request a compute job. A registration checks structural compatibility; only a terminal job result establishes the actual build/test outcome. Keep OAuth, GitHub approval and any credit purchase in their normal user-facing browser flows.
