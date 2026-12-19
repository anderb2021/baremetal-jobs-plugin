# Baremetal Jobs for Claude

Run iOS tests without a Mac. Claude builds your Xcode project on a hosted Mac, runs its XCTest suite on an iOS Simulator and returns failing tests or compiler errors, from Linux, Windows or a cloud session.

The plugin and its documentation are in [`baremetal-jobs/`](baremetal-jobs/README.md): what it does, how to use it, the price, and how your code and data are handled.

## Install

In a Claude Code session, add the marketplace and install the plugin:

```
/plugin marketplace add anderb2021/baremetal-jobs-plugin
/plugin install baremetal-jobs@baremetal
```

On Claude Code 2.1.275 or later, one line does both: `/plugin install baremetal-jobs --marketplace anderb2021/baremetal-jobs-plugin`.

In Claude on the web or desktop, add the Baremetal Jobs connector with the address `https://jobs.baremetal.ch/mcp`.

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

## What is in this repository

| Path | What it is |
| --- | --- |
| [`baremetal-jobs/`](baremetal-jobs/) | The Claude plugin: its manifest, the connector address and three skills. This folder is what Claude installs. |
| [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) | The marketplace entry that the install commands above read |
| [`server.json`](server.json) | The record published to the official MCP Registry |
| [`integrations/`](integrations/README.md) | Preview configurations for other MCP clients. They are not verified yet. |
| [`docs/`](docs/) | Maintainer notes on registry publication and directory listings |

Documentation and support: https://baremetal.ch/jobs

## iOS starters

| Fork or copy | Try it |
| --- | --- |
| [QueueTicket](https://github.com/anderb2021/queue-ticket-ios) | SwiftUI state and a stepper |
| [MinuteMeter](https://github.com/anderb2021/minute-meter-ios) | AI-guided rounding and boundary tests |
| [XCTest sample](https://github.com/anderb2021/baremetal-jobs-xctest-sample) | Compare passing, failing and broken builds |
| [FocusCount](starters/FocusCount/) | Claude Code exercise with an interactive goal tracker |

## Other clients (preview)

- [Cursor](integrations/cursor/README.md)
- [Codex CLI](integrations/codex/README.md)
- [Gemini CLI](integrations/gemini/README.md)
- [VS Code with Copilot](integrations/copilot/README.md)
- [Windsurf](integrations/windsurf/README.md)

Start with a read-only account check. Full client builds are pending verification.
