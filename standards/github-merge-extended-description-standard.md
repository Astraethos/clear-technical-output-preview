# GitHub Merge Extended Description Standard

Candidate export from Clear Technical Output 0.1.0-rc.3, build `public-preview-2026-12-27-rc3`. This is not an archived copy of an earlier repository standard. Review before adopting it in another repository.

## Squash-merge records

### Purpose and precedence

A merge record describes the final change and preserves its reason, verification, and important constraints. The PR body remains working and review context.

Read the repository's committed `github-merge-extended-description-standard.md` when available, including a documented alternative path. Follow its format within the user's scope. Use the fallback below when there is no applicable local format. Do not install, relocate, or overwrite a standard just to draft a message.

### Evidence at the merge boundary

Inspect the final PR head, diff, relevant reviews, and recorded checks. Record which revision a check covers. Distinguish checks before and after a material change; unchanged documentation after a tested code revision can be described accurately without implying that every later commit was tested.

Resolve implementation claims from the final code and diff, verification claims from results, and approval claims from their own records. An author report alone is reported evidence. A merged flag proves the merge state, not that every required test ran or no protection was bypassed.

Before a merge, describe the proposed resulting state, not an already completed merge. In a retrospective review, confirm the actual merge commit and resulting files. Never claim a merge happened because a command was attempted.

### Title

Use a concise statement of the final change and any required repository convention. Generate it separately from the body. Do not repeat the title in the extended description.

### Fallback extended description

```markdown
## What changed
- Specific completed change.

## Why
- Reason this change is needed.

## Verification
- Actual check and outcome, including material limitations.

## Important context
- Compatibility, migration, approval, safety, or unresolved context that affects future work.
```

Keep the first three headings. Omit `Important context` when it adds nothing. When no verification ran, say so under `Verification`; do not leave it empty or imply success.

Most records can be 75 to 200 words. Shorter is appropriate for a small change. Use more when omitting a caveat would mislead the next reader. Do not enforce a word-count target at the expense of meaning.

### Preserve validation nuance

Separate local tests, CI, manual review, and deployment checks. Preserve material failures, skips, missing evidence, and reruns. Do not infer that a timeout was caused by contention, a sandbox, or a flaky test without evidence.

A useful description is: "The first run timed out. A later isolated run passed. The cause of the timeout was not established." A failure that no longer matters can remain in linked detailed evidence; do not omit a failure that changes the interpretation of the final verification.

Before finalizing, compare the record with the source for material prerequisites, exceptions, warnings, and authorization boundaries. Retain any omitted condition that could change what a later reader may do, including the receiving repository's controlling instructions and stricter local rules. A pinned governance revision does not replace receiving-repository precedence. Preserve material limits on what was reported, independently verified, or not checked.

### Exclude noise

Do not copy the entire PR body, enumerate every file, include raw logs or secrets, preserve obsolete implementation plans, or add speculative backlog items. Use exact identifiers where they improve traceability, not as decoration.

### Output and permissions

If asked only for an extended description, return only the formatted body. If asked for both title and description, label them separately so they can be pasted into the two fields. Do not include those outer labels in the stored commit body.

Preparing either field is not authorization to merge, change protection rules, approve a PR, or amend history. A publishing task must independently satisfy the user's authorization and repository requirements.

## Repository integration

Store this standard at the repository's established standards path. A concise `AGENTS.md` pointer makes it discoverable. Adding that pointer requires an authorized repository change; this file does not install itself or grant merge permission.
