# Codex Economy

**Trace token usage across a Codex thread and its subagents, without counting inherited history twice.**

[![Offline checks](https://github.com/TheNayek/Codex-Economy/actions/workflows/ci.yml/badge.svg)](https://github.com/TheNayek/Codex-Economy/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[Español](README.es.md)

If you maintain a project with Codex, a worker’s log can include the parent’s earlier work. This local Python tool groups recorded responses by thread so you can see what delegation added.

## Try it in a minute

Download the source and open its folder. With Python 3.11 or newer, run the offline example. No account, API key or installation is required.

```sh
python observe.py --demo
```

```text
SYNTHETIC DEMO
Scope       Threads   Turns   Responses   Reported tokens
Root              1       2           2             1,200
Subagents         1       1           1             1,800
Observed tokens: 3,000
Recorded responses only. Missing data is unknown. No quota or savings estimate.
```

**Why 3,000 instead of 3,800?** The main thread recorded 800 tokens for setup and 400 for review. The worker’s log repeats the 800 and adds 1,800 of its own. Only the new responses count. [Inspect the root](examples/root.jsonl) · [Inspect the worker](examples/worker.jsonl) · [Counting rules](docs/MEASURING.md#inspect-a-local-task)

## Inspect your own thread

Copy the thread ID from your Codex session or its local rollout filename. Replace `THREAD_ID` below. If you use a custom Codex home, replace the path too.

```sh
python observe.py --home "$HOME/.codex" --root THREAD_ID --summary
```

This reads local session records for the entire thread tree, including retries. It makes no model calls and changes no profiles. The summary prints counts and fixed labels. Keep detailed `--json` diagnostics private.

A dash means no usable total. Missing records can go undetected. A partial report shows only the tokens we can attribute. Token counts alone cannot tell you whether delegation saved quota or improved quality.

## Compatibility and checks

The observer depends on local Codex data formats. [Check compatibility](docs/COMPATIBILITY.md) before relying on a report. You can run the offline test suite with Python alone.

```sh
python -m unittest discover -s tests -q
python economy.py self-test
```

## Optional profiles

Five model profiles and seven roles are available separately. Review the [installation and rollback guide](INSTALL.md) before changing your setup. The observer works without these profiles.

## Help improve attribution

Found a missing or duplicated response? [Share a synthetic example](CONTRIBUTING.md) with the client version, expected count and observed count. Keep real session logs private.

[Changelog](CHANGELOG.md) · [Security](SECURITY.md) · [MIT license](LICENSE)

Independent project. Unaffiliated with OpenAI.
