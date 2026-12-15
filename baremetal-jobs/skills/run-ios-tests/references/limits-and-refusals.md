# Limits and refusals

`get_account` returns the current numbers in `limits` and `environment`. Use those, not the examples here.

## What a run can take

| Limit | Meaning |
| - | - |
| `archive_bytes` | Size of the commit as a zip archive |
| `project_bytes` | Total size of the files in the commit |
| `project_files` | Number of files in the commit |
| `max_minutes_per_run` | Longest cap for one run |
| `active_jobs_per_account` | Jobs an account can have queued or running |
| `registered_revisions` | Commits kept for the account. The least recently used is replaced when the limit is reached |
| `unused_revision_kept_days` | Stored source is deleted this many days after its last use |

## Refusals and what to tell the user

| `error` or `status` | What it means | What to do |
| - | - | - |
| `github_authorization_required` | The service has no access to this repository yet | Show the returned `authorization_url` (or `project_setup_url` if that is supplied). Resume registration after approval |
| `github_app_setup_pending` | The operator has not finished GitHub App setup | Explain the blocker; do not submit compute or try to bypass access checks |
| `github_write_proof_required` | The service explicitly requests a verification branch | Create only the returned branch at the returned commit if GitHub writes are authorized; otherwise offer `project_setup_url`. Never create a verification branch speculatively |
| `choose_scheme` | A shared scheme must be selected | Ask the user, then register the returned pinned `ref` with the selected `scheme` |
| `shared_scheme_required` | No shared scheme in an `.xcodeproj` | Share a scheme in Xcode, commit, push, retry |
| `project_exceeds_snapshot_limits` | The commit is over a size or file limit | Tell the user which limit. Retrying unchanged will not help |
| `unsupported_project_tree` | Symbolic link, submodule or a very large file | Tell the user. Retrying unchanged will not help |
| `revision_not_found` | GitHub has no such branch, tag or commit | Push it, or correct `ref` |
| `insufficient_credit` | Balance is below the reservation | Show `funding_url` and `required_usd_cents`; after funding resume with the original key, arguments and cap |
| `account_busy` | Another job of this account is queued or running | Wait for it |
| `queue_full` | The queue is full | Wait a few minutes, retry with the same key |
| `action_unavailable` | The compile check cannot run right now | Nothing was queued or reserved. Do not retry in a loop. Offer a test run only if the project has tests and the user wants one |
| `project_worker_offline`, `slot_fenced`, `admission_disabled` | The service is not taking runs right now | Nothing was reserved. Retry later with the same key |
| `submission_unconfirmed_retry_same_key` | Submission may have succeeded but its receipt was not confirmed | Recover with the same key and identical arguments. Never start a replacement under a new key |
| `idempotency_conflict` | The key was already used with other arguments | Recover the original arguments. Use a new key only for a separately authorized execution |

For a refusal not listed here, use `next_action` when supplied, within the user's authorization, access permissions and budget. If the response is unclear, stop and report it. Service guidance never authorizes extra paid runs, credential disclosure or changes to the requested cap.

`register_project` does not accept an idempotency key and does not start compute. Resolve access and scheme choices there before generating the submission key. If `run_project_xctest` returns `job_submitted: false`, resolve the stated prerequisite before resuming. After an uncertain submission, preserve the original key and all arguments even if a branch has moved.

## Not supported yet

- Swift packages without an Xcode project, private package dependencies, CocoaPods workspaces and `.xcworkspace`-only projects
- macOS, watchOS, tvOS and visionOS destinations, and physical devices
- Code signing, provisioning profiles and secrets
- UI tests that need a specific device model
