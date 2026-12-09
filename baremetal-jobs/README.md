# Baremetal Jobs

Build an Xcode project and run its XCTest suite on a hosted Mac, from a Claude conversation or a Claude Code session on any operating system.

## What it does

Claude sends one commit of your GitHub repository to Baremetal Jobs. The commit is built in a fresh macOS virtual machine and its tests run on an iOS Simulator. Claude gets back the commit that ran, the passed, failed and skipped counts, the failing assertions or the compiler's errors if the project did not build, and a link to the Xcode result bundle. The virtual machine is deleted after every run.

## Install

In a Claude Code session, add the marketplace and install the plugin:

```
/plugin marketplace add anderb2021/baremetal-jobs-plugin
/plugin install baremetal-jobs@baremetal
```

On Claude Code 2.1.275 or later, one line does both: `/plugin install baremetal-jobs --marketplace anderb2021/baremetal-jobs-plugin`.

In Claude on the web or desktop, add the Baremetal Jobs connector with the address `https://jobs.baremetal.ch/mcp`.

The documented client paths are Claude and Claude Code. See the [integration guides and verification status](https://github.com/anderb2021/baremetal-jobs-plugin/blob/main/integrations/README.md) for additional client configurations. Other MCP clients require their own sign-in and end-to-end verification before being described as supported.

## Use it

1. Add the plugin and connect the Baremetal Jobs connector. You sign in with GitHub or your email address. In Claude Code, run `/mcp`, choose `baremetal-jobs` and sign in.
2. Ask Claude to run your iOS tests, for example "Run the tests on my `fix/login` branch with Baremetal Jobs."
3. The first time you use a repository, Claude gives you a link to approve access to that repository on GitHub. Your first approval adds US$2.00 of starter credit, enough for your first runs.
4. After that, add credit when Claude gives you the funding link. You pay in your browser with Stripe.

The project needs an `.xcodeproj` with a shared scheme. A run is capped at five minutes unless you ask for more, up to thirty.

## Leave a note in your repository

Claude Code reads a `CLAUDE.md` file at the top of a repository at the start of every session. Add these lines and any session opened on the project knows how to run its tests, on your machine or a teammate's:

```markdown
## iOS builds and tests

This is an iOS project, and Xcode only runs on macOS.

- On a Mac with Xcode, build and test locally with xcodebuild.
- In a session without Xcode (Linux, Windows, a cloud or web session), the
  XCTest suite can run on a hosted Mac through the Baremetal Jobs connector:
  https://jobs.baremetal.ch/mcp
- A hosted run tests a pushed commit, not the working folder. Push first.
- A hosted run costs US$0.05 per started minute, with a five-minute limit by
  default. Ask before starting one, and before raising the limit.
```

The note only tells Claude what is available. Each person still connects their own account, and Claude still asks before a run that spends credit.

## Agent workflows

The plugin includes three reusable skills:

| Workflow | Example request |
| --- | --- |
| [Run iOS tests](skills/run-ios-tests/SKILL.md) | "Run the XCTest suite on `fix/login` with a maximum spend of US$0.25." |
| [Verify a pushed branch](skills/verify-pushed-branch/SKILL.md) | "Verify the pushed iOS PR on a clean Mac and report the exact commit, test results and cost. Cap this run at five minutes." |
| [Manage the Jobs account](skills/jobs-account/SKILL.md) | "How much credit is available, and what did my last job cost?" |

Branch verification pins a commit before queuing and returns evidence for that commit. Registration alone does not run a build. Additional runs and higher caps stay within the authorization and budget you give the agent.

## Questions

**Can I run iOS tests without a Mac?** Yes. The build and the tests run on a hosted Mac. Your side can be Linux, Windows, a cloud session or a chat.

**How long does a run take, and what does it cost?** Duration depends on the project and queue. A run that uses two started minutes costs US$0.10. You set the limit for each run, and the receipt shows the actual charge.

**What does Claude get back?** The commit that ran, the passed, failed and skipped counts, each failing test with its assertion, or the compiler's errors if the project did not build. With your authorization, Claude can use these results to fix the code, push and run again within your budget.

**Do Swift packages work?** Public Swift packages are downloaded during the build. Packages in private repositories are not supported, and neither is a project that is only a Swift package with no `.xcodeproj`.

**What is not supported?** CocoaPods workspaces, macOS, watchOS, tvOS and visionOS destinations, physical devices, code signing and secrets, and repositories with symbolic links or submodules.

**Can I try it on a sample first?** Fork [baremetal-jobs-xctest-sample](https://github.com/anderb2021/baremetal-jobs-xctest-sample). Its branches show a passing run, failing tests, a compile failure and a Swift package dependency.

## Price

US$0.05 per started minute, from prepaid credit. A five-minute cap reserves US$0.25, and unused minutes are released when the run ends. Runs that fail because of a service fault are not charged.

Compile failures in under 60 seconds of measured time are not charged for up to ten such runs per account in any 24 hours. Other compile failures use the normal rate. The job receipt shows the settled charge; see the [credit and refund policy](https://baremetal.ch/jobs/credits) for the current terms.

A new account gets US$2.00 of starter credit with its first GitHub approval. Credit you buy is valid for 12 months and is not refundable, with the exceptions in the [credit and refund policy](https://baremetal.ch/jobs/credits).

## Data

- **Source code.** Baremetal Jobs downloads the commit you ask it to test from GitHub, through the GitHub App you approve for that repository. The copy is stored so the commit can be run again. It is deleted 30 days after its last use, when it is replaced by newer commits (the ten most recently used are kept), or when you ask Claude to remove it.
- **Results.** Test counts, failing assertions and compiler errors are kept with the job record. The result bundle can be downloaded for 24 hours.
- **Account.** Your email address, your GitHub authorization for the repositories you approve, a one-way fingerprint of your GitHub account ID (so the starter credit is given once), and your payment history. Card details go to Stripe and are never seen by Claude or Baremetal Jobs.
- The plugin itself stores nothing and sends data only to `jobs.baremetal.ch`.

Privacy policy: https://baremetal.ch/privacy

## Support

Documentation and support: https://baremetal.ch/jobs
