# Release checklist

## Maintain the source copies

The private development source and public repository share the implementation
and community docs. The private source's examples/manifest.template.json and
examples/policy.template.md define the public preset; its personal manifest.json
and policy.md remain installation-specific. The public manifest/policy use those
reviewed templates, with no accounts and runtime_defaults={}. Personal Launch.ps1
and economy.ps1 wrappers, PRIVATE-* docs and verification evidence stay private.

From the private source, compare the existing public checkout before release:

```sh
python build_public.py --check-mirror products/codex-economy
```

This reports drift; it does not overwrite files, commit or publish. Reconcile
changes deliberately, preserving unrelated work and historical release records.
The existing public repository keeps its own Git history. Never copy private
exports, evidence or Git history into it. A new export is a staging artifact for
review, not an instruction to replace the public checkout.

## Validate the release

Run offline checks from the intended source checkout:

```sh
python -m unittest discover -s tests -v
python economy.py self-test
python build_public.py --check
python build_public.py --output dist/release
```

The exporter uses a reviewed file allowlist, replaces local configuration with
empty-account public templates, and writes PUBLIC-EXPORT.json with SHA-256
hashes. It refuses existing destinations. Use a fresh destination for each build.
It includes no Git history, local manifest, credentials, or runtime evidence.

Before tagging:

1. Confirm the public template and policy match the intended release.
2. Review every distributed file. The path/email/token scan is heuristic, not
   a comprehensive secret audit. Use synthetic fixtures, never raw user reports.
3. Confirm CI passes on Windows, Linux and macOS for the exact commit being tagged.
4. Verify the agent runbook and plan/sync/verify/rollback flow in a disposable home.
5. Publish source only, with the MIT license and honest validation scope.

Use a prerelease while client compatibility and live routing coverage are
limited. Offline installation tests, live routing, and measured quota savings
are three different claims. Never label one as proof of another.

Set a public Git author/committer identity before committing. For the first
public repository originating from a private workspace, use a reviewed clean
export with new history. Keep the existing public repository's history on
subsequent releases; never push private source history. Ignore rules do not
remove personal information from earlier commits.

Keep local manifests and economy-backups out of archives. Perform verification
in a disposable copy when preparing a pristine source ZIP, so generated caches
and temporary test files do not enter the archive.
