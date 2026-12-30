# Compatibility

Python **3.11+**, standard library only. Offline CI exercises Windows, Linux and
macOS on Python 3.11 and 3.13. See the actual workflow runs for passing revisions.

The client must support standalone NAME.config.toml profiles and
agents/NAME.toml roles, with the [agents] settings used by the installer.
No minimum version is claimed across all surfaces. Managed configuration can
restrict these options. The initializer does not test account entitlements.

The public preset preserves sandbox, approvals, web search, and MCP configuration.
For backwards compatibility only, an explicitly customized runtime_defaults may
opt into windows_sandbox=unelevated and/or web_search=live. Those fields are
empty in the distributed template. They are not necessary for quota management.

## Choosing models

Confirm available models and supported efforts before installation. Custom
init choices map light to DIRECT and Luna roles, balanced to DEFAULT
at high effort, CONTINUITY at the chosen balanced effort, and Sol workers.
Deep maps to QUICK at low effort and DEEP at the chosen deep effort. Thus
selecting deep xhigh never moves DEFAULT to the frontier model or changes its
high effort. Optional sol-worker-high remains high. The bundled template uses
medium for tester/mechanical. Inspect manifest.local.json for the actual values
and confirm every resulting model/effort pair is supported, especially balanced
high for DEFAULT and any deep xhigh choice. DEFAULT's GPT-6.1 Sol high is a
conservative daily choice, not a proven optimum over medium. Official guidance
starts from the client's default effort; the GPT-6.1 Sol API default is medium.
Astra medium or xhigh may be chosen manually for a
specific need. A difficult task may start on Astra without a failed Sol attempt.
Existing manifest.local.json choices are never overwritten by init or silently
merged from a new public template. Compare and edit local choices deliberately.
The new public manifest retires the previous implementer agent file only when
it carries the Economy marker and matches the latest ownership snapshot;
otherwise migration stops with a collision. New roles are not silently merged
into an existing local manifest.

Codex role files can take precedence over explicit spawn arguments. Start new
tasks after updates. Current [subagent rules](https://learn.chatgpt.com/docs/agent-configuration/subagents)
keep the parent sandbox and root service tier in effect. The read-only
instructions for explorer and researcher describe expected behavior.
For enforced isolation use a read-only parent session. Legacy role fields
in the preset cannot guarantee isolation or Standard speed.

On 2026-12-30 the bundled catalog in Codex CLI 0.180.0-alpha.5.1 on Windows
listed all three preset model IDs with their configured efforts. Check with
`codex debug models --bundled` where available. This offline check does not
verify account access, actual routing or compatibility with every client.

GPT-6.1 Sol replaces GPT-6 Sol in DEFAULT, CONTINUITY, sol-worker and
sol-worker-high; Luna routes and Astra exceptions retain their model/effort pairs.
OpenAI describes near-Astra performance for complex work at lower cost. Compare
accepted tasks before assuming equivalent quality or subscription savings.
Account availability, configured routes, and attributable execution are separate
checks. Starting a new task and inspecting execution is required before claiming
an installed role actually used GPT-6.1 Sol.

## Troubleshooting

| Symptom | Action |
| --- | --- |
| No accounts configured | Run init with the intended absolute home, or pass --home to an installer command. |
| Local manifest exists | Edit deliberately; init never overwrites it. |
| Unowned collision | Preserve the named file; choose appropriate names or reconcile configuration. |
| Pending transaction | Run recover, inspect the result, then plan again. |
| Root preferences differ | Expected after sync; use set-defaults only if desired. |
| Unexpected child model | Inspect role precedence and attributable execution in a fresh task. |
| Observer database absent/schema unsupported | Keep results unverified; supported installation does not imply observer compatibility. |
| Permission denial | Diagnose the boundary. Do not disable protection or infer a need for elevation from a timeout. |

The observer depends on internal state_5.sqlite / rollout formats. A successful
offline test validates supported fixtures, not every client version.

Official references:

- [Configuration](https://learn.chatgpt.com/docs/config-file/config-reference),
  [precedence](https://learn.chatgpt.com/docs/config-file/config-basic), and
  [subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents).
- [Codex models](https://learn.chatgpt.com/docs/models#gpt-61-sol): account/client
  availability and starting from the client's default effort.
- [GPT-6.1 Sol API specifications](https://developers.openai.com/api/docs/models/gpt-6.1-sol):
  medium API default and low/medium/high/xhigh/max support; client controls can differ.
- [Codex pricing](https://learn.chatgpt.com/docs/pricing#token-rates):
  Standard credit rates and included-plan usage caveats.

Model, pricing and configuration pages were rechecked on 2026-10-04. Earlier
worked arithmetic retains its original model and historical source-check dates.

No controlled savings benchmark is included. See [the protocol](MEASURING.md).

## Native execution and Goals

The execution guidance in policy.md is installed by ordinary plan/sync/verify;
no manifest migration or feature flag change is needed. Keep a user's disabled
Goals setting disabled. Actual `/goal`, `/plan`, model selection and lifecycle
support depend on the active client/tool contract; ordinary work/check/repair
still applies when persistent Goals are unavailable. See [execution](EXECUTION.md).
