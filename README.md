# Codex Economy

**Get more work done with the same Codex subscription.**

[![Offline checks](https://github.com/TheNayek/Codex-Economy/actions/workflows/ci.yml/badge.svg)](https://github.com/TheNayek/Codex-Economy/actions/workflows/ci.yml)
[![MIT license](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[Español](README.es.md)

Would you use the same model and reasoning effort to update ten links and to figure out why an app sometimes loses data on save?

Codex Economy helps you decide where to spend your quota. It installs five profiles for choosing a model and reasoning effort by task, plus guidance for Codex on when to delegate. The goal is to finish more work at the same quality, including the time and usage it takes to review and fix the result.

## Paste this into Codex

You'll need Git and Python 3.11 or newer. If you'd like to review the changes first, ask Codex for a plan only.

```text
Install Codex Economy using this guide:
https://github.com/TheNayek/Codex-Economy/blob/main/INSTALL.md

Check which models and reasoning levels I can use.
Adapt the five profiles to my account. Keep my default model,
permissions, integrations and other preferences intact.
Apply and verify the changes. Tell me which profile to use for my next
task, how to select it and how to undo the installation.
```

Installation leaves your current session's model in place. Start a new task to load the roles. In the CLI, try `codex --profile DIRECT`. In the desktop app, select the corresponding model and reasoning effort in the chat composer.

## Which profile should I use?

| What you're about to do | Profile | Example preset |
| --- | --- | --- |
| Update ten links and check that they work | **DIRECT** | Luna · high |
| Add a filter to a screen and write tests for it | **DEFAULT** | Sol 6.1 · high |
| Continue a migration with a clear plan already in place | **CONTINUITY** | Sol 6.1 · medium |
| Decide whether a small change breaks compatibility | **QUICK** | Astra · low |
| Track down an intermittent data loss bug | **DEEP** | Astra · high |

These are the [bundled presets](manifest.json). Your setup may differ depending on which models you can access. You pick the profile at the start. The [working guidelines](policy.md) guide Codex during the task.

For those ten links, one agent can make the changes and check them. For the data loss bug, it may be worth spending more reasoning up front. Three failed fixes eat into your quota too.

## Is it worth it for your workload?

[Compare similar tasks](docs/MEASURING.md#a-small-comparison-you-can-reproduce) against the same acceptance criteria. Include retries, review and fixes until the result works. Any savings depend on your workload and plan.

Curious how much of the recorded usage came from subagents? Run this optional demo from the project directory. It uses synthetic data and runs offline without installing profiles or calling a model.

```sh
python observe.py --demo
```

To inspect a real thread, replace `THREAD_ID` with its ID and adjust the path if needed.

```sh
python observe.py --home "$HOME/.codex" --root THREAD_ID --summary
```

The report covers the entire thread and its subagents. Records can be incomplete. Token counts alone can't tell you how much subscription quota you saved. Keep session logs and detailed diagnostics private.

[Install and roll back](INSTALL.md) · [Compatibility](docs/COMPATIBILITY.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md)

Independent project. Unaffiliated with OpenAI.
