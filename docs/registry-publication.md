# Publishing Baremetal Jobs to the MCP Registry

`server.json` describes the hosted Baremetal Jobs MCP endpoint for the [official MCP Registry](https://registry.modelcontextprotocol.io/). The workflow publishes that metadata from this repository using GitHub Actions OIDC.

| Field | Value |
| --- | --- |
| Registry name | `io.github.anderb2021/baremetal-jobs` |
| Initial registry version | `1.0.1` |
| Display name | Baremetal Jobs — iOS XCTest on hosted Macs |
| Transport | Streamable HTTP |
| MCP endpoint | `https://jobs.baremetal.ch/mcp` |
| Product and setup page | `https://baremetal.ch/jobs` |
| Publishing repository | `anderb2021/baremetal-jobs-plugin` |

## What this listing publishes

The Registry explicitly supports a remote-only `remotes` entry without a `packages` entry. There is no npm package to release, no local proxy to install, and no requirement to publish the hosted service's implementation. The `repository` field is omitted because the schema defines it as server source code; this repository contains the client plugin and integration instructions.

The GitHub namespace proves control of the `anderb2021` GitHub owner. It does not certify ownership of `baremetal.ch`, and a registry entry is not an endorsement or a client compatibility certification. Domain-based naming is a separate option if Baremetal later chooses to publish under a domain-verified namespace.

The listing makes no claim that every MCP client is supported. Claude apps and Claude Code are the currently verified clients. Other clients must complete OAuth, register an authorized GitHub project, run a capped XCTest job, poll its result, and retrieve an artifact before being described as verified.

## Publish

1. Review `server.json` and the publishing workflow in a pull request. Confirm the namespace, version, endpoint, and product copy.
2. Merge the manifest change into `main`. A push to `main` that changes `server.json` starts **Publish MCP Registry listing**. Changes to other files do not publish the listing.
3. Check the workflow's result under [GitHub Actions](https://github.com/anderb2021/baremetal-jobs-plugin/actions/workflows/publish-mcp-registry.yml). The final step reads the exact version back from the public Registry, checks all manifest fields and its active status, and adds a verification link to the run summary.

Maintainers can also choose **Run workflow** on `main`. The job is restricted to this repository and the `main` branch. It cannot publish from a fork or a pull request branch.

GitHub Actions must be enabled and allow `id-token: write`. OIDC uses an ephemeral GitHub identity; no Registry token, GitHub personal access token, npm token, or Baremetal customer credential is required. The job has `contents: read` and `id-token: write` permissions and runs on a GitHub-hosted Ubuntu runner. The checkout does not retain GitHub credentials.

The workflow downloads official `mcp-publisher` **v1.8.21**, verifies the archive against the SHA-256 published in that release's metadata, and runs its `validate` command before authenticating. `actions/checkout` is pinned to the full commit for v5.0.0. When upgrading either dependency, review the official release and update the version and checksum or commit together.

Creating this manifest or merging a pull request into this repository is not, on its own, evidence that the listing is live. A successful publish and a successful Registry readback establish publication.

## Check the live record

[View the latest Baremetal Jobs registry record](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.anderb2021%2Fbaremetal-jobs/versions/latest).

For a reproducible check of the first published version:

```bash
curl --fail --silent --show-error \
  'https://registry.modelcontextprotocol.io/v0.1/servers/io.github.anderb2021%2Fbaremetal-jobs/versions/1.0.1'
```

Check `server.name`, `server.version`, `server.remotes`, and `_meta["io.modelcontextprotocol.registry/official"].status`. The status must be `active`. The `latest` endpoint alone does not guarantee an active entry.

A `404` means that version has not been published or is not visible through this endpoint. A valid local manifest does not prove that an authenticated publication succeeded.

## Updates and retries

Registry version metadata is immutable. When changing the listing, increment `server.json`'s version and review the new metadata before merging. Keep the version aligned with the plugin release where practical.

If the publish step succeeds but the subsequent verification step fails, inspect the exact-version endpoint before retrying. Do not create another version merely to repeat a verification check. Publishing an already registered version can be rejected as a duplicate.

For authentication failures, check that the run is on this repository's `main` branch and that GitHub allows the job to request an OIDC token. The CLI must authenticate as `github-oidc`, not with a customer account or the interactive GitHub device flow.

## Client authentication and paid runs

The remote server uses its existing OAuth flow. No shared API key or funded customer token belongs in `server.json`. The Registry transports the canonical endpoint; the client handles authorization with Baremetal.

Compute is billed at **$0.05 per started minute**. A five-minute run reserves a maximum of **$0.25**. The account flow must show the available balance, and the user must approve a spending cap before a paid run. The listing itself does not launch a job or spend account credit. Current pricing and product limits remain documented on the [Baremetal Jobs product page](https://baremetal.ch/jobs) and in this repository's usage instructions.

## Official references

- [Publishing remote servers](https://github.com/modelcontextprotocol/registry/blob/main/docs/modelcontextprotocol-io/remote-servers.mdx): remote-only manifests, transport, and ownership boundaries.
- [GitHub Actions publishing](https://github.com/modelcontextprotocol/registry/blob/main/docs/modelcontextprotocol-io/github-actions.mdx): `github-oidc`, permissions, and release verification.
- [Registry quickstart](https://github.com/modelcontextprotocol/registry/blob/main/docs/modelcontextprotocol-io/quickstart.mdx): manifest validation and publication.
- [Registry schema](https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json): supported fields and the 100-character description limit.
- [Registry API](https://github.com/modelcontextprotocol/registry/blob/main/docs/reference/api/official-registry-api.md): exact-version lookup and lifecycle status.
- [Registry FAQ](https://github.com/modelcontextprotocol/registry/blob/main/docs/modelcontextprotocol-io/faq.mdx): immutable version metadata.
- [Official publisher v1.8.21](https://github.com/modelcontextprotocol/registry/releases/tag/v1.8.21): pinned publisher release and asset checksums.

The official Registry remains in preview and its maintainers warn that breaking changes or data resets may occur. Retain the manifest and verify the live record after publication or a Registry migration.
