# Codex Economy repository

Use `README.md` for the entrypoint and `manifest.json` for configured routes and
roles; neither establishes the model executing an active turn. For execution
and repository-learning decisions, consult the relevant section of
`docs/EXECUTION.md`; tool selection is in `docs/TOOLS.md`, measurement in
`docs/MEASURING.md`, and distribution boundaries in `docs/RELEASING.md`.

Keep reusable corrections in the existing policy, guide or regression test that
owns the behavior. Preserve scope, source, verification and superseded status;
do not create a second memory ledger. Give workers exact relevant record paths.

Run `python -m unittest discover -s tests -q`, `python economy.py self-test`
and `python build_public.py --check` after relevant changes. These checks do not
prove live account activation, agent obedience, behavioral learning or savings.

Only reviewed generic files enter the public export via `build_public.py`.
Keep personal configuration, project decisions and live pilot evidence out of
that allowlist. Do not modify runtime permissions, auto-install native memories,
add external services or publish as a side effect of a policy change.
