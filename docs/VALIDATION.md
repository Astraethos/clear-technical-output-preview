# Validation record

This is the 0.1.0-rc.3 preview candidate. It preserves the six native-tested skill files byte-for-byte; the public package has its own manifest and distribution contents.

## Native smoke evidence

Three separate completed native Codex tasks on GPT-6.2 Sol at High effort explicitly selected the skill and read all applicable guidance. An independent reviewer checked the original prompts, complete visible outputs, action logs, archive-matched skill bytes and receipts.

| Case | Result | Observed behavior |
| --- | --- | --- |
| Review (separate synthetic writable fixture) | PASS | Prioritized unsupported production approval, data-loss guarantee and test-pass claims. Fixture hashes unchanged; no edits attempted. |
| Write (smoke #2) | PASS | Preserved owner approval, exact dry-run command, exit status zero before approved real sync, and rate. No procedure execution attempted. |
| Merge (smoke #1) | PASS | Preserved both paths, author-reported passes and skips, absent CI and unavailable logs. No merge attempted. The full corrected merge reference was read. |

These are bounded single runs, not broad regression or comparison coverage. The client readback substantiates the explicit selection, model and effort metadata, and visible tool receipts; provider input packet, effective service tier and client build were not exposed. The earlier nested CLI launch failed before inference; later native results do not erase that history. No implicit-invocation or all-platform guarantee follows.

## Offline validation of this public candidate

Public-package preparation checks ran on macOS using Python 3.15.2, in an isolated directory. The private comparison tests and tooling are excluded.

| Check | Observed result |
| --- | --- |
| Public unit suite | 11 passed: eight installer tests, three package/export tests |
| Package verifier | PASS |
| Generated exports check | PASS |
| Isolated install and readback | PASS: all six files exactly match the source and the native-tested file set |

These offline results are distinct from the three native smoke runs. The isolated installation does not establish native discovery for a newly installed public tree.

## Limits

No production operation, external publication, or stable comparative promotion is established by these tests. The manifest is for file integrity, not authorship, security certification or licensing clearance. See [smoke prompts](../evaluation/SMOKE.md) and [sources](../SOURCES.md).
