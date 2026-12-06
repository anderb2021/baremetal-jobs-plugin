---
name: jobs-account
description: Check Baremetal Jobs credit and past charges, add credit, list the commits registered for test runs, or remove stored source code. Use when the user asks about their Baremetal Jobs balance, what a test run cost, how to top up, which revisions are registered, or wants their code removed from Baremetal Jobs.
---

# Baremetal Jobs account

All amounts are US dollar cents. The tools come from the `baremetal-jobs` connector.

## Balance and price

Call `get_account`. Report `balance.available_usd_cents` as dollars, and mention `held_usd_cents` only if it is above zero (credit reserved for a queued or running job). The price is `usd_cents_per_minute` per started minute.

## Add credit

Give the user `funding_url`. They choose the amount and pay in their browser. Do not ask for card details and do not open the checkout for them. After they say they have paid, call `get_account` again to confirm the new balance. A full statement is on the same page.

A new account gets US$2.00 of starter credit the first time the user approves GitHub access, so a first run usually needs no payment. Credit the user buys is valid for 12 months and is not refundable, with the exceptions in the credit and refund policy at https://baremetal.ch/jobs/credits. Point the user to that page for refund questions. Do not promise a refund.

## What a run cost

Call `get_job` with the job ID. `charge.charged_usd_cents` is what was charged and `charge.released_usd_cents` is what was returned from the reservation. If a charge is still pending, say so; a missing amount is not a zero charge.

A job that ended as `platform_error` is not charged. A compile failure in under 60 seconds of measured time is not charged for up to ten such runs per account in any 24 hours; other compile failures use the normal rate. Use the actual receipt for the job's charge, and the [credit and refund policy](https://baremetal.ch/jobs/credits) for the current terms. Checking a charge does not authorize a new test run.

## Registered commits

`get_account` lists them in `projects` as repository, commit and scheme. There is nothing to maintain: a run registers the commit it needs, and the oldest unused commit is replaced when `limits.registered_revisions` is reached.

## Remove stored code

Use `remove_project` only when the user asks to remove a repository or a commit. Confirm what will be removed first: with only `repo`, every registered commit of that repository and the source stored for it are deleted. With `ref`, only that commit. GitHub is not changed, and job history and charges are kept. If the reply is `project_in_use`, a job is still using it. Wait for the job or cancel it with `cancel_job` if the user wants that.
