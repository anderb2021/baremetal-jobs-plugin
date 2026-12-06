# Client acceptance record

Prepared 6 December 2026 for integration preview `0.1.0-preview.1`.

**No client acceptance run has been recorded.** Offline parsing and consistency checks cannot establish OAuth, transport or tool compatibility. Complete one record for each exact client/version/host combination before describing that combination as supported.

## Status matrix

| Check | VS Code / Copilot | Gemini CLI | Cline | Codex CLI |
| --- | --- | --- | --- | --- |
| Official configuration reviewed | Yes | Yes | Yes | Yes |
| Install/import in the actual client | Not run | Not run | Not run | Not run |
| Browser OAuth and tool discovery | Not run | Not run | Not run | Not run |
| Authenticated `get_account` | Not run | Not run | Not run | Not run |
| Selected-repository GitHub approval | Not run | Not run | Not run | Not run |
| `register_project` without compute | Not run | Not run | Not run | Not run |
| Explicitly authorized capped run | Not run | Not run | Not run | Not run |
| Terminal result and charge retrieval | Not run | Not run | Not run | Not run |
| Restart/reconnect | Not run | Not run | Not run | Not run |
| Insufficient-credit funding handoff | Not run | Not run | Not run | Not run |

## Test identity

Record client name and exact version; OS; local/remote/container host; selected harness or extension version; preview version; plugin source commit; date; tester; and a sanitized evidence location. For VS Code, distinguish editor installation from the Copilot session that actually calls the tool. A different harness or host requires its own result.

Never include OAuth codes, full callback URLs, tokens, private repository names, email addresses or payment identifiers in a public record. Tool names, sanitized status/error codes and version information are enough for troubleshooting.

## Acceptance sequence

| Stage | Procedure | Passing evidence |
| --- | --- | --- |
| 1. Install | Import only the candidate for the client under test; review the endpoint and any permissions. Preserve existing settings. | Client loads the configuration/package without syntax errors; no duplicate server connection. For Gemini, bundled skills are visible. |
| 2. OAuth | Start the client's normal browser authorization flow. Allow OAuth metadata discovery; supply no manually copied tokens. | Browser consent returns to the client and tools are listed. Capture error codes if issuer, callback, registration or transport validation fails. |
| 3. Account | Ask the agent to call `get_account` without running tests. | Authenticated account response, balance and relevant setup links appear. Tool discovery alone is insufficient. |
| 4. GitHub approval | Follow the service's returned approval URL and select a repository the tester may push to. Use a tester-owned fork of the sample if needed. | Subsequent registration verifies access to that specific repository. Returning from a browser page alone does not establish approval. |
| 5. Register | Ask `register_project` to check the selected repository/revision. Resolve any returned scheme choice explicitly. | Immutable commit and selected shared scheme are returned; no compute job has started. Registration is structural, not a passing test result. |
| 6. Capped run | The tester explicitly requests one run, a five-minute limit and a maximum US$0.25 reservation at the current US$0.05/minute rate. Verify the tool receives `max_minutes: 5`. | One accepted job ID and recorded cap; no duplicate submission. Check current returned pricing before authorizing if the rate has changed. |
| 7. Result | Poll `get_job` using the returned `poll_after_seconds`. | Terminal build/test status, resolved commit, scheme, actual charge and available result details. Report test failures separately from service failures. Open an artifact only with the normal user-authorized download flow. |
| 8. Reconnect | Restart the client and call `get_account` again. If OAuth renewal occurs, complete the client's normal flow. | Existing account remains accessible; no additional compute run. Record whether a new browser interaction was needed. |
| 9. Funding | Use a legitimate test account/balance state or an approved staging fixture that cannot reserve the selected cap. Do not spend credit simply to manufacture this condition. | `insufficient_credit` leads to the returned funding page and stops execution. No automatic purchase or replacement job. If no suitable state exists, mark this stage blocked, not passed. |

For stage 9, an actual credit purchase is a separate explicit tester decision. To test post-payment return, verify the settled balance through `get_account`, then follow the existing authorized request and its original cap. If the prior submission was uncertain, keep its idempotency key and identical arguments. If no purchase is authorized, record only the funding handoff; do not claim payment settlement was tested.

## Reproducible sample prompts

Fork [the sample](https://github.com/anderb2021/baremetal-jobs-xctest-sample) into the tester's GitHub account and select that fork in GitHub approval. Replace `OWNER` and `REPOSITORY` below. The service requires the tester to have push permission.

**Read-only connection check:**

> Use Baremetal Jobs `get_account` and tell me whether the connection works. Do not register a project, start compute or purchase credit.

**Project registration:**

> Use Baremetal Jobs `register_project` to check and register https://github.com/OWNER/REPOSITORY at main. Tell me the pinned commit, selected scheme and any compatibility issue. Do not run tests or make a purchase yet.

**A separate authorized run:**

> Run the XCTest suite for the commit and scheme returned by registration. Use Baremetal Jobs with `max_minutes` set to 5 and a maximum US$0.25 reservation from my available credit. Return the commit, test result and actual charge. If credit is insufficient, give me the funding link and stop.

For an uncertain submission, retry only the same requested job with the same idempotency key and identical arguments. A new execution, a higher cap or another paid retry needs its own authorization under the canonical skill's rules.

## Record template

```text
Client + exact version:
OS and execution host:
Harness / extension version:
Preview version and source commit:
Date and tester:
Install:
OAuth / tools:
get_account:
GitHub approval:
Registration:
Capped run:
Result / charge:
Reconnect:
Funding handoff:
Post-payment settlement (if authorized):
Sanitized evidence:
Blocking errors / follow-up:
Decision: preview remains / supported for this exact tested combination
```

Use `PASS`, `FAIL`, `BLOCKED` or `NOT RUN` for every stage, with a short observed fact. A blocked or unrun required stage keeps the candidate in preview.
