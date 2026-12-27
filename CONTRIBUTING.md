# Contributing

Use synthetic examples. Do not submit customer documents, production logs, credentials, or text copied from a standard you do not have permission to redistribute.

For a change to the skill, show the input, the expected behavior, and the material problem the change addresses. Preserve exact paths, commands, conditions, and the distinction between reported and independently verified results. Review mode must not edit the artifact.

Run `python3 -B -m unittest discover -s tests` and `python3 -B tools/verify.py`. If an export changes, use the repository's standards generator and include the resulting diff. A passing offline test does not establish live Codex behavior or comparative writing quality.

If you use outside material, name its author and link to the source. Include a license or notice when required. Do not copy rules or vocabulary from ASD-STE100.
