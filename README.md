# Baremetal Jobs

Build an Xcode project and run its XCTest suite on a hosted Mac, from a Claude conversation or a Claude Code session on any operating system.

## What it does

Claude sends one commit of your GitHub repository to Baremetal Jobs. The commit is built in a fresh macOS virtual machine and its tests run on an iOS Simulator. Claude gets back the commit that ran, the passed, failed and skipped counts, the failing assertions or the compiler's errors if the project did not build, and a link to the Xcode result bundle. The virtual machine is deleted after every run.

## Install

In Claude Code:

```
/plugin install baremetal-jobs --marketplace anderb2021/baremetal-jobs-plugin
```

In Claude on the web or desktop, add the Baremetal Jobs connector with the address `https://jobs.baremetal.ch/mcp`.

## Use it

1. Add the plugin and connect the Baremetal Jobs connector. You sign in with your email. In Claude Code, run `/mcp`, choose `baremetal-jobs` and sign in.
2. Ask Claude to run your iOS tests, for example "Run the tests on my `fix/login` branch with Baremetal Jobs."
3. The first time you use a repository, Claude gives you a link to approve access to that repository on GitHub. Your first approval adds US$0.50 of starter credit, enough for a first run.
4. After that, add credit when Claude gives you the funding link. You pay in your browser with Stripe.

The project needs an `.xcodeproj` with a shared scheme. A run is capped at five minutes unless you ask for more, up to thirty.

## Price

US$0.05 per started minute, from prepaid credit. A five-minute cap reserves US$0.25, and unused minutes are released when the run ends. Runs that fail because of a service fault are not charged.

A new account gets US$0.50 of starter credit with its first GitHub approval. Credit you buy is valid for 12 months and is not refundable, with the exceptions in the [credit and refund policy](https://baremetal.ch/jobs/credits).

## Data

- **Source code.** Baremetal Jobs downloads the commit you ask it to test from GitHub, through the GitHub App you approve for that repository. The copy is stored so the commit can be run again. It is deleted 30 days after its last use, when it is replaced by newer commits (the ten most recently used are kept), or when you ask Claude to remove it.
- **Results.** Test counts, failing assertions and compiler errors are kept with the job record. The result bundle can be downloaded for 24 hours.
- **Account.** Your email address, your GitHub authorization for the repositories you approve, a one-way fingerprint of your GitHub account ID (so the starter credit is given once), and your payment history. Card details go to Stripe and are never seen by Claude or Baremetal Jobs.
- The plugin itself stores nothing and sends data only to `jobs.baremetal.ch`.

Privacy policy: https://baremetal.ch/privacy

## Support

Documentation and support: https://baremetal.ch/jobs
