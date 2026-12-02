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
| `github_authorization_required` | The service has no access to this repository yet | Show `authorization_url`, then retry with the same key |
| `choose_scheme` | The project has several shared schemes | Ask the user, then retry with `scheme` |
| `shared_scheme_required` | No shared scheme in an `.xcodeproj` | Share a scheme in Xcode, commit, push, retry |
| `project_exceeds_snapshot_limits` | The commit is over a size or file limit | Tell the user which limit. Retrying unchanged will not help |
| `unsupported_project_tree` | Symbolic link, submodule or a very large file | Tell the user. Retrying unchanged will not help |
| `revision_not_found` | GitHub has no such branch, tag or commit | Push it, or correct `ref` |
| `insufficient_credit` | Balance is below the reservation | Show `funding_url` and `required_usd_cents` |
| `account_busy` | Another job of this account is queued or running | Wait for it |
| `queue_full` | The queue is full | Wait a few minutes, retry with the same key |
| `project_worker_offline`, `slot_fenced`, `admission_disabled` | The service is not taking runs right now | Nothing was reserved. Retry later with the same key |
| `submission_unconfirmed_retry_same_key` | The reply was lost | Retry with the same key and arguments. It will not start a second job |
| `idempotency_conflict` | The key was already used with other arguments | Use the original arguments, or a new key for a new run |

Every refusal carries `next_action`. When this table and `next_action` differ, follow `next_action`.

## Not supported yet

- Swift packages without an Xcode project, and `.xcworkspace`-only projects
- macOS, watchOS, tvOS and visionOS destinations, and physical devices
- Code signing, provisioning profiles and secrets
- UI tests that need a specific device model
