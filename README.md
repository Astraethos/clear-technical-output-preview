# Clear Technical Output

Clear Technical Output is a local, instruction-only Codex skill for reviewing and writing evidence-grounded technical documentation, factual product copy, and GitHub squash-merge records. It preserves technical meaning, exact commands, uncertainty, and approval boundaries.

**Version:** 0.1.0-rc.3 (preview). Three bounded native smoke cases passed using the same six skill files on GPT-6.2 Sol at High effort. This is not a stable release, a comparative superiority claim, or formal ASD-STE100 compliance. See [validation](docs/VALIDATION.md).

## Operations

| Operation | Result |
| --- | --- |
| Review | Prioritized findings; no file edits |
| Write | Requested content or scoped revisions |
| Merge | Draft squash title and extended description, or body alone; no merge |

## Install locally

Use a Codex client that supports local skills. The optional tools require Python 3.10 or newer and use its standard library. The instruction files themselves require no Python packages, API key, or background process. Verification is offline; running Codex tasks is subject to the host's normal model and tool settings.

From the extracted repository root, use an appropriate Python 3 interpreter:

```sh
python3 --version
python3 -B tools/verify.py
python3 -B tools/install_skill.py
python3 -B tools/install_skill.py --check
```

The installer copies the six skill files to `$HOME/.agents/skills/clear-technical-output/`. It refuses conflicting files and symlinked paths; an exact existing installation is accepted without changes. Use `--target-dir <exact-skill-directory>` to select a different trusted user-owned directory with no concurrent writers. It does not alter Codex settings or repository instructions. The check verifies file equality, not native discovery.

If the skill is not listed, refresh or restart the client as appropriate; select the skill explicitly. Do not enable implicit invocation to bypass a failed discovery check. See [synthetic smoke prompts](evaluation/SMOKE.md).

## Use

```text
Use $clear-technical-output to review this README. Do not edit files.
```

```text
Use $clear-technical-output to revise this installation guide against the supplied implementation evidence. Preserve commands and safety constraints.
```

```text
Use $clear-technical-output to draft the squash title and description from the final PR diff and verification evidence. Do not merge.
```

The skill does not grant permissions to commit, push, merge, publish, deploy, or execute example commands. Review does not authorize changes. See the [synthetic example](examples/reported-results.md).

## Update or remove

Back up an existing installation outside skill-discovery directories before replacing it. Inspect the new version, remove only the exact old skill directory when authorized, and install and check the new version. Do not keep duplicate skill names in discovery paths. To uninstall, remove only the installed `clear-technical-output` directory and refresh the client. The installer has no overwrite or uninstall command.

## Verify and contribute

```sh
python3 -B -m unittest discover -s tests -v
python3 -B tools/verify.py
python3 -B tools/export_standards.py --check
```

The [portable standards](standards/) are generated from the maintained skill references. They are candidate exports, not historical copies or an automatic repository policy change. See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution boundaries.

## Files and license

- `skills/clear-technical-output/`: Six installable files, including the entrypoint, UI metadata, and four references.
- `standards/`: Optional portable exports.
- `evaluation/`: Synthetic smoke prompts and a blank result template.
- `examples/`: Synthetic example.
- `tools/` and `tests/`: Offline verification, installation, export, and tests.
- [Validation](docs/VALIDATION.md) and [sources and attribution](SOURCES.md).

Original project material is available under the [MIT license](LICENSE). Third-party references are credited; those source materials are not redistributed here. Private comparison tooling and records are excluded.
