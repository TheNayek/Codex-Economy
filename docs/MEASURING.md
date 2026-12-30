# Measure completed work, not just token counts

The hypothesis is that bounded tasks can use smaller models and less context
without losing acceptance quality. More capable models can avoid expensive
retries on difficult work. Both are hypotheses to test on your workload.
This project has no controlled evidence for a percentage reduction in quota.

## Worked estimates: what could model selection change?

These are **credit-cost calculations for assumed workloads, not measured quota
savings or predictions of your account's remaining hours**. They help explain
why matching the model to the task can matter.

Historical GPT-6 Standard-speed rates, checked **2026-09-25**, in credits per million
tokens. These worked examples use GPT-6 Sol, not the GPT-6.1 Sol preset:

| Model | Uncached input | Cached input | Output |
| --- | ---: | ---: | ---: |
| GPT-6 Astra | 250 | 25 | 1,250 |
| GPT-6 Sol | 50 | 5 | 250 |
| GPT-6 Luna | 2.5 | 0.25 | 12.5 |

Source: [OpenAI Codex pricing](https://learn.chatgpt.com/docs/pricing#token-rates).
Credit prices alone do not determine included subscription usage. API-key
billing uses separate API prices; some Enterprise agreements use other rate
cards. Recheck the source before using these figures for a spending decision.

Suppose a task consumes **20,000 uncached input + 80,000 cached input + 10,000
output tokens**, including billable reasoning output where applicable. These
are illustrative inputs, not a typical-task measurement. Cached input is a
subset of total input: the example has 100,000 input tokens in total, not
180,000. At Standard speed, with no extra tool/service charges:

```text
credits = (uncached_input * input_rate
         + cached_input * cached_rate
         + output * output_rate) / 1,000,000
```

| Model for that token workload | Calculated credits |
| --- | ---: |
| Astra | 19.500 |
| Sol | 3.900 |
| Luna | 0.195 |

The same token workload is a simplifying assumption, **not equal capability or
equal work completed**. Effort, context, caching, tools, delegation and retries
can all change the token totals. There is no fixed high-to-medium reasoning
discount to apply on top of this formula.

For a batch of ten tasks, assume each successful task uses the token quantities
above and satisfies the same acceptance criteria:

| Hypothetical change | Before: credits | After: credits | Calculated change |
| --- | ---: | ---: | ---: |
| All 10 on Astra → 5 Luna, 3 Sol, 2 Astra | 195.000 | 51.675 | 73.5% lower credit cost |
| All 10 on Sol → 5 Luna, 5 Sol | 39.000 | 20.475 | 47.5% lower credit cost |
| Previous mixed batch needs 2 additional full Astra rescue runs | 39.000 | 59.475 | 52.5% higher credit cost |

These are selected arithmetic examples, **not an expected savings range**. The
last row counts all original attempts plus the rescue runs; failed work is not
free. The mix must come from actual task suitability, not a target percentage.
If the current workflow is already efficient, savings may be small or absent.
More manual corrections can also make a lower-credit workflow a worse choice.

Use these examples to form a hypothesis, then replace the inputs with observed
usage across the owner, subagents, review and retries. Do not advertise these
percentages as "Codex Economy saves X% of your quota."

One optional workflow has an Astra owner delegating bounded pieces. The bundled
DEFAULT now starts with GPT-6.1 Sol high; this Astra example illustrates a task whose
judgment needs warrant a frontier owner. Here is one
**hypothetical** Standard-speed credit calculation that counts the owner twice,
for planning and for review. Token quantities are assumptions, not observed
usage or a claim that the delegated output meets acceptance criteria.

| Activity | Uncached input | Cached input | Output | Calculated credits |
| --- | ---: | ---: | ---: | ---: |
| Astra owner planning | 10,000 | 40,000 | 4,000 | 8.5000 |
| Luna bounded worker | 5,000 | 20,000 | 2,000 | 0.0425 |
| Sol known-scope worker | 10,000 | 30,000 | 4,000 | 1.6500 |
| Astra owner integration and review | 2,000 | 8,000 | 1,000 | 1.9500 |
| **Total** | **27,000** | **98,000** | **11,000** | **12.1425** |

For arithmetic comparison only, running the same aggregate tokens on Astra
would calculate to 22.9500 credits. Real delegation changes context, output,
retries, latency, and quality. These credits are **not subscription quota**;
neither total establishes measured savings. Failed child work and further
owner review would add to the total.

This example also shows why owner-heavy work can dominate credits: changing the
owner model may matter more than lowering only child effort. Lower reasoning
effort can increase retries or review, so it does not guarantee lower total
task cost. Measure accepted results across the complete workflow.

## A small comparison you can reproduce

1. Pick representative tasks with fixed inputs and explicit acceptance checks:
   a mechanical edit, a bounded bug, and a feature needing design judgment.
2. Use the same repository commit and a fresh workspace for each run. Record
   Codex version, available models, selected effort, service tier, enabled
   tools, account plan, and whether caches/context were already warm.
3. Compare your normal workflow with one chosen Economy profile. Alternate run
   order and repeat each condition; do not select only successful runs.
4. Evaluate the same checks, preferably without knowing which condition produced
   the change. Record human correction time and rejected output too.
5. Include owner, children, review, retries, and recovery in the totals. Report
   sample size, spread, failures, and unverified observations alongside averages.

Use [the CSV template](../examples/measurement.csv). One row is one attempted
task under one condition; use pseudonymous run IDs. Empty token/quota fields
mean unknown, not zero. `accepted` is `yes` or `no`. `total_seconds` includes
review and retries; `human_rework_minutes` records manual correction separately.

Useful comparisons are acceptance rate, time per accepted task, and observed
tokens per accepted task. Include unsuccessful attempts in the numerator.
Never divide by zero when no run was accepted. Compare token counts across
models cautiously: they are not equal to price, credits, or subscription quota.
Account usage windows can also include other concurrent tasks and reset during
a test, so a before/after percentage is not isolated evidence by itself.

As of 2026-10-06, OpenAI states that auto-review **safety checks** are free and
do not count toward plan usage limits when signed in with a ChatGPT account.
Keep their elapsed time, decisions and any observed tokens separate from charged
task usage; zero plan usage does not mean zero processing or zero latency.
Ordinary agent recovery after a denial, code reviews and other agent work are
not covered by that exemption. Do not infer API billing, historical refunds or
account-specific metering from it. [Official plan guidance](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan).

## Inspect a local task

Run `python observe.py --demo` from the checkout with Python 3.11 or newer.
The [root](../examples/root.jsonl) records 800 tokens for setup and 400 for
review. The [worker](../examples/worker.jsonl) inherits the first response
and records 1,800 tokens of its own. Counting the inherited copy again would
give 3,800 instead of 3,000. These inputs are invented.

For a local report use `python observe.py --home ABSOLUTE_HOME --root THREAD_ID --summary`.
Replace both placeholders. Copy the thread ID from the session or use
the ID from its rollout filename. Use the actual profile directory.
The scope includes the whole selected thread and all reachable descendants,
including corrections and failed turns with reported usage. For a long chat,
this can cover multiple tasks. Use a fresh thread for a bounded comparison.

The summary counts unique response IDs within each matching thread. It sums
only explicit `total_tokens` values. It excludes inherited responses, database
lifetime counts and context snapshots. A dash means no usable total.
Usage records without a usable thread ID are skipped and flag the report
as partial. Valid responses still count. Records explicitly attributed to
another thread are ignored as possible inherited history. Conflicting
duplicates or malformed usage in an identified response exclude that
thread's tokens.
A partial report can show known subtotals. Missing local data may be
undetectable, and these counts cannot establish billing or acceptance.
The separate `--since` diagnostic filters thread creation time, not turn time.

The following detailed diagnostic may expose local paths, thread IDs and tool
names. Keep it private. The summary contains only fixed labels and counts.

```sh
python observe.py --account main --root TASK_ID --json
```

The observer distinguishes configured settings, inherited prefixes, attributable
turns, and terminal state. It deduplicates response usage where identifiable.
Unsupported schema, missing attribution, and missing usage remain uncertainty;
do not silently treat them as successful zero-cost runs. Internal client state
is version-sensitive and is not independent backend attestation.

An optional routing check, after installing and verifying the selected profile:

```sh
python smoke.py --account main --mode QUICK --workspace ./work/routing-smoke
```

This starts a real Codex task and consumes quota. To test delegation, add
`--roles explorer,tester --fork-turns none` and choose an appropriate owner
profile. Use a disposable workspace. It validates routing and completion, not
relative quality or savings. A timeout may leave children to inspect in Codex.

## Interpreting a root-heavy workload

Do not substitute SQLite lifetime token totals for weekly quota. Include active
chats created before the reporting window, attribute each response to its own
model/effort, deduplicate inherited history, and keep auto-review safety checks
separate from ordinary code review and recovery. Apply the dated ChatGPT plan
exemption above only to the covered checks; other billing and missing usage
remain unknown, not zero. Do not price free safety-check tokens as charged
task credits merely because a transcript records them.

At Standard rates checked on 2026-09-29, a token-weighted credit proxy is
`((input - cached) * input_rate + cached * cached_rate + output * output_rate) / 1e6`.
Use 250/25/1250 for Astra, 50/2.5/250 for GPT-6.1 Sol, 50/5/250 for
GPT-6 Sol, and 2.5/0.25/12.5 for Luna. Price each response by the model it
actually used; do not reprice historical Sol 6 responses as Sol 6.1.
Reasoning output is already part of output; cached input is part of input.
These [published credit rates](https://learn.chatgpt.com/docs/pricing) are not a
conversion from tokens to included Pro allowance. Report unknown service tier.

If 95% of a workload's comparable cost is Astra root work, moving half of that
work to historical GPT-6 Sol at unchanged token volume gives a hypothetical 38% reduction;
moving three quarters gives 57%. Retries, cache behavior, reasoning volume and
acceptance can change the result. These scenarios use the historical Sol 6 ratio, not a new GPT-6.1 Sol savings
estimate, and are not measured quota savings.
Even eliminating the entire other 5% cannot solve root-dominated consumption.

Compare DEFAULT GPT-6.1 Sol High with CONTINUITY GPT-6.1 Sol Medium on accepted real tasks.
A single deterministic coding probe cannot establish broad quality or a weekly
quota multiplier. Escalate hard tasks to Astra without requiring a failed Sol
attempt, and record the reason and all correction work.
For demanding tasks, compare GPT-6.1 Sol with Astra under the same acceptance
criteria. Near-Astra is official positioning, not a guarantee of equivalent
quality on your workload. Keep Luna for bounded tasks where it meets the checks.

## Measure an iterative task

For work governed by the [execution policy](EXECUTION.md), keep a compact note
of the acceptance check, meaningful progress, failed hypotheses and reason for
any model escalation. Use the chat or an existing task document. Include owner,
children, review and all retries; do not reset the measured task when changing
model or entering a new turn. Record unavailable checks and baseline failures.
Compare accepted outcomes under equivalent checks, not just loop counts or
native completion status. A Goal token budget is not a quota prediction, and
policy regression tests do not measure model behavior or savings.

## Test repository learning across sessions

Use a small pilot on existing project records, not a new memory database. Pick
one verified reusable lesson and a fixed task that would expose its recurrence.
Retain the same inputs, checkout/revision and acceptance criterion across runs.
Include a superseded or irrelevant entry to check scope and freshness handling.

1. Have one session preserve the lesson in its existing canonical record.
2. Start a fresh session from the other account/client against that revision,
   without past chat history or the answer pasted into the prompt. Give the task
   and repository entrypoint, not an instruction to repeat the expected answer.
3. Capture the source actually retrieved, the applied decision and the relevant
   test or artifact evidence. A source citation alone is not application.
4. Reverse the account/client direction for a second suitable lesson. A synthetic
   main/alt installation test is not a live-account behavioral result.
5. Record recurrence, owner corrections, retrieval overhead and attributable
   owner/child usage. Unknown usage stays unknown; no quota conversion is implied.

Keep compact private pilot evidence with the existing task record or an ignored
work folder, outside the public export. Report source preparation, installation,
fresh-session retrieval and demonstrated application separately. One passing
pilot proves only those tested cases, not universal obedience or lower total
account usage. Broader adoption follows observed value, not document count.
