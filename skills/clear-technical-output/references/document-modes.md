# Document modes

Choose a structure for the reader's job. The categories below are guides, not mandatory file boundaries.

| Mode | Reader needs | Useful structure |
| --- | --- | --- |
| Tutorial | Complete a learning experience | Goal, prerequisites, guided actions, visible outcomes, next step |
| How-to / procedure | Accomplish a specific task | Preconditions, ordered actions, expected result, verification, failure handling |
| Reference | Look up exact facts | Definitions, interfaces, states, options, limits, errors, examples |
| Explanation | Understand a mechanism or decision | What, why, mechanism, trade-offs, boundaries, evidence |
| Product / marketing | Understand value and decide what to do | Audience need, relevant benefit, substantiated capability, limits, action |
| Research / historical record | Understand what an observation establishes | Question, baseline, method, observations, limits, decision status |
| Merge record | Reconstruct the final change | The separate merge-record format |

A README can combine an introduction, status, quick start, examples, limits, and links. Use clear sections rather than splitting it merely because it has several purposes.

## Repository description and README

Explain what the project does and for whom before its research history. Avoid unsupported promises. State the current stage without silently declaring a release. Distinguish an implementation foundation from a usable feature.

Give the shortest complete route to first use, including prerequisites, expected output, and verification. Explain installation side effects. Include update, removal, and recovery information where the project actually changes user state. Do not invent a command or claim that one component's uninstaller removes another.

## Procedures and operational guides

Put warnings and preconditions before affected steps. State one main action per step when order matters. Include observable outcomes and relevant exit statuses. Separate a non-mutating check from a repair that changes files or settings.

Keep working directory, shell, environment variables, permissions, and supported operating systems explicit where they affect correctness. Do not advise blind retries or disabling a safety control to make a check pass.

## Architecture, API, and reference

Distinguish current components from targets and deferred integration. Preserve exact interfaces, schemas, units, and guarantees. Document relevant side effects, failure states, retries, idempotency, and authorization boundaries. Do not convert intended design into executed behavior.

Technical references can state uncertainty explicitly. Completeness does not justify filling gaps with plausible facts.

## Product, strategy, and marketing

Preserve the appropriate voice and persuasion. Separate internal assumptions and decisions from public claims. A value proposition need not contain a capability matrix, but it must not contradict one.

Use future language for planned functionality. Do not convert local-first intent into a blanket privacy guarantee or a model name into a measured performance claim. Do not invent a testimonial, personal experience, or market statistic.

## Research and history

Keep the original date, revision, environment, and scope. Separate observations from interpretations and proposals. Preserve negative findings. Add a supersession note only with evidence of what replaced the record.

Do not rewrite an old audit to make its findings match current code. Do not label a research candidate approved or supported without the relevant decision.

## Human-facing interface text

Help text and errors should identify the action or failure, its effect, and an appropriate next step. Preserve literal output required by tests or interfaces. Changing executable strings is not authorized by a general documentation audit; report the recommended wording separately.

## Agent-readable handoffs

Where relevant, make the goal, current state, evidence, owner, requested action, constraints, success condition, and open questions recoverable. Use ordinary prose or the existing schema. This writing skill does not create a new agent protocol or grant action authority.
