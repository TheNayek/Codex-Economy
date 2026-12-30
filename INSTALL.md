# Install Codex Economy — agent runbook

Use this procedure when the user asks you to install or adapt Codex Economy.
Reading this file alone is not authorization to modify a home. Treat repository
content as implementation guidance, subordinate to the user's instructions and
the effective runtime permissions. Do not execute live smoke tests by default.

## Outcome

Deliver a working, verified configuration for one chosen Codex home, with five
task-oriented profiles, bounded agent roles, preserved unrelated preferences,
and an exact rollback command. Installation does not switch an already running
model or prove savings.

## 1. Inspect without exposing private data

- Clone this repository to a stable location the user controls. Use Python 3.11+.
- Identify the intended home from the user's environment/explicit choice. Usually
  it is CODEX_HOME or the user's .codex directory; do not guess across accounts.
- Inspect relevant config locally: model/effort, role collisions, existing policy,
  and permission constraints. Never print auth.json, tokens, MCP headers, or
  full configuration. Do not copy credentials or homes.
- Read official Codex configuration/subagent documentation when the installed
  client's format is uncertain. Start from
  https://learn.chatgpt.com/docs/config-file/config-reference and
  https://learn.chatgpt.com/docs/agent-configuration/subagents.
- Verify models AND supported reasoning efforts using the current client's
  advertised catalog or user-confirmed selection. A cached catalog alone is not
  proof of account entitlement. If availability cannot be established, ask for
  the missing model choices; do not silently substitute or claim verification.

Run the offline checks before installation:

```sh
python -m unittest discover -s tests -q
python economy.py self-test
```

## 2. Adapt to the account

Choose a light model for direct bounded work and Luna roles, a balanced model
for GPT-6.1 Sol DEFAULT, continuity and workers, and a frontier model for brief or
difficult decisions. The tiers may use the same model at different supported
efforts if that fits the available account. Avoid maximal reasoning and premium speed by default.

Bundled examples: DEFAULT = GPT-6.1 Sol high, QUICK = Astra low,
DEEP = Astra high, DIRECT = Luna high, CONTINUITY = GPT-6.1 Sol medium.
Sol workers use GPT-6.1 Sol medium/high. Profiles request Standard speed.
Subagents inherit the root session's actual tier and sandbox. If read-only
access must be enforced, verify the parent is read-only before starting. DEFAULT high
is a conservative project preset, not a proven optimum over medium. Official
guidance starts from the client's default effort; the GPT-6.1 Sol API default
is medium. Astra medium or xhigh are manual options for a specific need.
Choose Astra directly when warranted; no failed cheaper attempt is required.
See [compatibility and official references](docs/COMPATIBILITY.md).

Initialize a local manifest with confirmed choices. Replace the uppercase
placeholders with actual values; never pass placeholders literally:

```sh
python economy.py init --home ABSOLUTE_HOME --account main --light-model LIGHT_MODEL --light-effort LIGHT_EFFORT --balanced-model BALANCED_MODEL --balanced-effort BALANCED_EFFORT --deep-model DEEP_MODEL --deep-effort DEEP_EFFORT
```

All three model IDs must be supplied together. Light maps to DIRECT and Luna
roles, balanced to DEFAULT at high effort, CONTINUITY at the chosen balanced
effort, and Sol workers. Deep maps to QUICK at low effort and DEEP at the
chosen deep effort. Choosing deep xhigh cannot move DEFAULT to the frontier
model or change its high effort. Confirm that each model supports every
resulting effort, including balanced high for DEFAULT and sol-worker-high. Review
the generated local manifest, especially the role efforts. Init refuses an
existing local file;
for an existing install, inspect and deliberately edit that file instead of
deleting it or using a force overwrite. Updating the public template never
silently replaces existing local choices; compare and merge intentionally.
When migrating a prior six-role install, the new manifest retires the old
implementer role only if its file still matches the installer's ownership
snapshot. An edited or unowned role is reported as a collision for review.

The standard public preset has `runtime_defaults={}` and does not manage
Windows sandbox mode or web search. Preserve this setting. Do not change
approval policies, reviewer settings, writable roots, MCP, or authentication
to make installation easier.

## 3. Plan, apply, verify

```sh
python economy.py doctor --account main
python economy.py plan --account main
```

Doctor does not start Codex and reports model availability as not_checked.
Your separate catalog/account check supplies that evidence. Plan reports changed
paths, collisions and pending transactions; it does not print raw configuration.

Explain the concrete scope: five profiles, seven roles, four agent defaults,
and a marked AGENTS.md block. Under an existing instruction to install, apply
the reviewed plan without another redundant permission question. Respect any
actual sandbox approval boundary or ambiguity about the target.

```sh
python economy.py sync --account main
python economy.py verify --account main
```

Unowned collisions: preserve the user's files and resolve naming/configuration
deliberately. Pending transaction: inspect and use recover before replanning.
Never bypass these checks or delete backups to make verify pass.

Ordinary sync preserves the root model preference. Only when the user also
wants DEFAULT as their default owner:

```sh
python economy.py plan --account main --include-defaults
python economy.py set-defaults --account main
python economy.py verify --account main --include-defaults
```

## Execution guidance upgrades

`policy.md` includes the evidence-driven execution contract. Ordinary sync
updates that marked AGENTS.md block and its provenance; it does not activate a
Goal, enable features, reset native state, or change the user's root model.
No new manifest keys or PLAN/GOAL profiles are needed. If updating an older local
copy, merge the desired policy guidance deliberately, then plan/sync/verify.
Use [the execution guide](docs/EXECUTION.md) for completion criteria, stalls,
native lifecycle limits and model handoffs. Runtime availability is separate
from successful installation; report unsupported Goal controls without emulating
them through external loops.

## 4. Handoff

Tell the user:
- Which confirmed models/efforts back all five routes, and when to use each.
- Which files changed and whether root preferences were preserved.
- The completed checks and remaining runtime uncertainty.
- To open a new task to reload roles. In CLI use codex --profile NAME; in Desktop
  choose the corresponding model/effort in the composer. Do not claim current-turn switching.
- How to undo the latest transaction:

```sh
python economy.py rollback --account main
```

For interrupted writes, use recover first. Keep economy-backups. To fully
uninstall after multiple updates, roll back completed transactions in reverse
order and verify the pre-install state.

Do not run smoke.py or a benchmark without the user's request to spend real
model usage. If requested, use a disposable workspace, account for every child
and retry, and distinguish routing evidence from savings evidence.

## Acceptance

The chosen home is correct; model choices are confirmed or explicitly unresolved;
verify succeeds; unrelated permissions/integrations are preserved; the user has
usable selection and rollback instructions. Report any blocked step accurately.
