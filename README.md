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

## What is in this repository

| Path | What it is |
| --- | --- |
| [`baremetal-jobs/`](baremetal-jobs/) | The Claude plugin: its manifest, the connector address and three skills. This folder is what Claude installs. |
| [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) | The marketplace entry that the install commands above read |
| [`server.json`](server.json) | The record published to the official MCP Registry |
| [`integrations/`](integrations/README.md) | Preview configurations for other MCP clients. They are not verified yet. |
| [`docs/`](docs/) | Maintainer notes on registry publication and directory listings |

Documentation and support: https://baremetal.ch/jobs
