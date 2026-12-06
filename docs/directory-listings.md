# Directory listings and submission copy

Maintainer record updated **6 December 2026**. A submitted listing is not an approved listing, and a registry record is not proof of compatibility with every client.

## Canonical details

| Field | Value |
| --- | --- |
| Name | Baremetal Jobs |
| Category | Developer tools / testing |
| Website and setup | https://baremetal.ch/jobs |
| Remote MCP endpoint | https://jobs.baremetal.ch/mcp |
| Transport | Streamable HTTP |
| Authentication | OAuth; each user connects their own account |
| Public client/plugin repository | https://github.com/anderb2021/baremetal-jobs-plugin |
| Sample Xcode project | https://github.com/anderb2021/baremetal-jobs-xctest-sample |
| Currently verified clients | Claude and Claude Code |
| Other client packages | [Preview integrations](../integrations/README.md); complete their acceptance checks before claiming support |
| Registry identity | `io.github.anderb2021/baremetal-jobs`; check the [publication guide](registry-publication.md) for the live record |

### Short description

Run Xcode builds and XCTest on hosted Apple Silicon Macs from Claude and Claude Code. Remote MCP with OAuth, spending caps, test results and build diagnostics.

### Longer description

Baremetal Jobs lets an agent build a pushed GitHub commit and run its XCTest suite on a hosted Mac with an iOS Simulator. The agent can check the account, register an authorized repository, submit a capped run, poll the result, and report test failures or build diagnostics in the conversation. Results identify the commit that ran and provide an Xcode result bundle when one is available.

The service uses OAuth and GitHub repository approval. Compute costs $0.05 per started minute from prepaid credit. A five-minute run reserves at most $0.25, and unused reserved credit is released. Eligible new accounts receive $2 of starter credit after their first GitHub approval. See the product page for current pricing, eligibility and limits.

The project needs an `.xcodeproj` with a shared scheme and must fit the documented snapshot and dependency limits. This service runs simulator tests; it does not produce signed App Store builds or run tests on physical iOS devices.

## Distribution status

| Destination | Status on 6 December 2026 | Next action |
| --- | --- | --- |
| Official MCP Registry | **Published and verified active**, version `1.0.1` | [Read the exact public record](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.anderb2021%2Fbaremetal-jobs/versions/1.0.1); use [registry publication](registry-publication.md) for future updates |
| [mcpservers.org](https://mcpservers.org/submit) | **Free submission confirmed** for Baremetal Jobs, Development category, remote endpoint and OAuth; site states review within two weeks | Wait for approval before calling the listing live; do not pay for an upgrade by default |
| [Glama hosted connectors](https://glama.ai/mcp/connectors) | Official Registry import route identified; no ownership claim or test profile configured by this change | Check for the imported endpoint after Registry publication, then claim it and follow Glama's documented test-profile process |
| [Claude directory](https://claude.ai/directory/manage) | Existing [Baremetal Jobs connector](https://claude.ai/directory/connectors/baremetal-jobs) is separate from the client plugin package | Check the owner dashboard for the plugin's status before creating a duplicate submission |
| [Cline marketplace](https://github.com/cline/mcp-marketplace) | Client integration is a preview; no marketplace submission made | Complete OAuth and a capped test run in Cline, then meet the marketplace's current installation, repository and icon requirements |
| [Gemini CLI extensions](https://geminicli.com/docs/extensions/releasing/) | Preview package is kept under `integrations/`; not submitted for automatic gallery discovery | Complete acceptance, then publish the tested extension with the required root manifest and discovery topic |

The initial Registry publication completed on 6 December 2026. [GitHub Actions run 1](https://github.com/anderb2021/baremetal-jobs-plugin/actions/runs/47634235901) passed validation, GitHub OIDC authentication, publication and exact-version readback. A separate public API request also returned `status: active` and `isLatest: true` for `1.0.1`.

Glama documents hourly imports of hosted Streamable HTTP endpoints from the official Registry. Import timing and ownership approval remain external to this repository. An OAuth-protected service may need a dedicated test profile for Glama's health checks. Do not provide a customer account, paid balance, private repository access, or a token in public metadata. The test account and access restrictions must be suitable for the directory's documented checks.

Claude's official plugin repository now directs third-party submissions to the owner dashboard above. A pull request to `anthropics/claude-plugins-official` is not a substitute for that submission.

## Confirm a listing before announcing it

Record the public listing URL, approved copy, supported client versions and any installation requirements. A successful form receipt establishes submission only. A successful authenticated end-to-end run establishes client compatibility; JSON validation does not.

For new clients, use the [acceptance record](../integrations/acceptance.md). First verify setup and account access, then run one user-authorized capped job on a repository the tester controls. Preserve the client version, commit, job result and actual charge without publishing credentials or private source code.

## Attribution for future placements

Keep the MCP endpoint canonical. Do not append campaign tags to the protocol endpoint or OAuth redirect URLs. Where a directory allows a website campaign URL, use non-personal labels such as `utm_source=glama`, `utm_medium=mcp_directory` and `utm_campaign=agent_launch`. Those labels alone do not implement analytics.

Evaluate a channel by completed own-project runs, a second useful run, confirmed credit purchases and later paid usage. Keep sample-project runs and starter-credit consumption distinguishable from paid customer usage. Do not report listing counts, clicks or installs as active users.

## Directory references

- [Official Registry remote-server requirements](https://github.com/modelcontextprotocol/registry/blob/main/docs/modelcontextprotocol-io/remote-servers.mdx)
- [Glama FAQ](https://glama.ai/mcp/faq) and [methodology](https://glama.ai/mcp/methodology)
- [Claude's current submission instructions](https://github.com/anthropics/claude-plugins-official#readme)
- [Cline submission requirements](https://github.com/cline/mcp-marketplace#readme)
- [Gemini CLI extension release instructions](https://geminicli.com/docs/extensions/releasing/)
