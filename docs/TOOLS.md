# Choose tools for the operation

Economy's installed policy selects tools independently of model profiles. A
project can use CLI, MCP/connector tools and a browser within one task. Here CLI
means command-line programs such as Git or a test runner; MCP means the protocol
exposing tools and context. Codex CLI itself can use MCP servers.

## Selection criteria

Honor the user's requested tool and applicable skill/repository requirements.
For the remaining choices, first establish that the tool is available, permitted
and covers the operation. Then prefer the path that preserves the required state
and native structure, provides meaningful verification and minimizes total work:
discovery, calls, output/context, approval handling, retries and human corrections.
Use the existing working path when the alternatives offer no material advantage.

| Operation | Usual starting point | Verification or exception |
| --- | --- | --- |
| Local source search and edits | Dedicated file/edit tools or CLI; `rg` for search when available | Inspect the final diff and relevant behavior |
| Tests, builds, dependencies and reproducible batches | Project CLI commands | Inspect exit status and actual check results |
| GitHub local checkout, branches and diffs | Git CLI | Local status/diff; retain uncommitted changes |
| GitHub issues, PR metadata and remote checks | Available MCP/connector or authenticated `gh` | Use the one covering required fields/actions with compact output; local Git cannot establish remote state |
| Native Google Docs, Sheets or Slides | Native connector covering the operation | Re-read affected content/ranges and check structure; verify layout when relevant |
| Local DOCX, XLSX or PDF artifacts | Existing artifact skill and its file libraries | Recalculate/render/inspect as required by the artifact |
| OpenAI product documentation | Official documentation MCP when available | Fetch the relevant official page; official web sources if unavailable |
| Website interaction and appearance | Browser/UI tools | Inspect actual behavior and visual output |

These are starting points, not claims that a service's MCP is always better than
its CLI. A connected tool with missing functionality may be unsuitable. A CLI
with an established authenticated batch workflow may be the efficient choice.
Use APIs with structured fields instead of scraping UI where they cover the
operation; visual verification still needs rendered output.

Discover only relevant tools. Bound searches, fields, ranges, diffs and log
output. Batch independent reads where supported. Do not dump an entire tool
catalog, document or history to answer a narrow question. Do not install a new
integration merely because a different protocol might help.

## Recovery without changing authorization

| Failure evidence | Next step |
| --- | --- |
| Tool ran and reported an operation/test error | Diagnose inputs or behavior; retry only with new evidence or a changed approach |
| Required capability is unavailable | Use an available permitted tool covering the same operation |
| Commands share a failure before process startup | Diagnose the launcher/runtime once; continue independent file/service work using suitable available tools |
| A permission review denies an action | Respect the denial across tools; report the blocked operation |
| A required action needs a demonstrated boundary exception | Request the exact operation through existing approval controls; no persistent shell/interpreter allow rule |

A process-launch incompatibility is not evidence that code, dependencies or a
test failed. More timeout, a new output directory or another identical command
will not address a failure before the program starts. A working file API does
not establish that a test passed, and an approved execution outside the sandbox
does not establish that the sandbox works. Report these distinctions.

Changing tools does not expand authorization. Preserve sandbox settings,
approval/reviewer policy, protected paths, bounded writable roots and the scope
of external writes. Never use another tool to evade an access denial, or replace
blocked tests with weaker checks while claiming equivalent validation.

## Project exceptions and evidence

### Browser connector boundaries

Treat browser-origin approvals, a site's HTTP/authentication limits, connector
filesystem roots, and the command sandbox as separate controls. Diagnose the
exact operation and active connector before changing configuration. Fixing an
upload root does not repair a rate limit or a local process-launch failure.

Use canonical project paths for file tools, including after folder migrations
or renames. Prefer project-scoped connector settings when supported; a user-level
root also applies to other chats using that server. Add only required roots,
not a drive/home root or an unrestricted-path flag. Avoid sharing a persistent
browser profile between independently running account instances. Preserve
existing authenticated profiles; do not copy session secrets to a new profile.

Pin a connector version after validating the relevant behavior when unattended
`latest` upgrades would change the workflow. A stored edit or successful config
read is not activation: use a supported reload/restart and test the actual file
operation. Do not stop other chats or kill all browser processes to activate it.

For a Windows child-launch error, compare a harmless command's captured and
inherited stdio only when it materially diagnoses channel compatibility. An
owned workspace-local capture can be appropriate if it preserves the same
permissions, bounded output, error classification and cleanup. It must not
relax a denied filesystem/network action or hide failed validation. Keep local
connection recovery separate from per-site denials, with enough non-sensitive
operation evidence to explain what failed.

Record a short exception only when the project needs it, for example:

```text
Remote issue metadata: use the existing authenticated gh workflow because it
covers the fields needed by our triage script. Run local tests with the repository
runner; verify website interactions with the browser. All existing approvals apply.
```

No new registry, model route, permission profile, integration or mandatory tool
benchmark is needed. The marked policy uses the existing plan/sync/verify and
rollback mechanisms. Installer tests establish preservation and reversibility;
they do not prove that a model follows this policy or that one tool saves quota.

This is an instruction-only change, not a Codex executable modification. Do not
patch or rebuild the runtime, alter sandbox settings or schedule its activation
to implement tool preferences. A runtime defect is a separate task requiring an
explicit scope and an explanation of maintenance costs before implementation.
An unresolved runtime defect does not invalidate an installed tool policy, and
an installed tool policy does not establish that the runtime defect is fixed.

For a recurring workflow where the choice matters, compare alternatives on the
same operation and acceptance criteria. Use the existing [measurement protocol](MEASURING.md)
to count accepted outcomes, tool calls, available token/usage evidence, elapsed
time, retries and corrections. Missing usage telemetry stays unknown. Separate
an observed reliability benefit from measured savings; avoid benchmarking every
ordinary task.

Official references checked for this guide:

- [MCP](https://developers.openai.com/codex/mcp): tools/context and support in Codex clients.
- [Windows sandbox](https://learn.chatgpt.com/docs/windows/windows-sandbox): sandbox modes and runtime troubleshooting.
- [Rules](https://learn.chatgpt.com/docs/agent-configuration/rules): scoped approval decisions for commands.
