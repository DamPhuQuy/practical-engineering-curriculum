# Design a path from the final task

## Work backward

Define the artifact, conditions, decision and evidence. A useful goal might be “given a slow downstream service and a 300 ms deadline, choose a retry policy and demonstrate that the model stays within budget.” Define what the model cannot establish. A production claim needs production evidence.

Use one small entry task that lets an experienced learner skip material. State what constitutes a pass and where to resume if they miss it. Example for someone moving from Java to Go: ask them to trace who can still be working after a caller returns. Familiarity with Java does not establish the answer for Go.

Sort candidate topics by asking what goes wrong if each one disappears.

| Tier | Keep when | Treatment |
| --- | --- | --- |
| Core | A missing step blocks the artifact, hides a serious failure or invalidates a decision | Teach and check independently |
| Transfer | One changed assumption alters a decision or exposes a useful limit | Short contrasting case using the same mechanism |
| Later | No present task depends on it | Give a concrete return trigger, or omit |

If several topics compete, prefer the one reused in more decisions, then the one that reduces the cost of mistakes. Avoid invented frequency estimates. Keep essential foundations even when they take longer than expected. For an impossible deadline, narrow the claim of competence, identify deferred work and offer a viable first milestone.

## Lay out a sequence

- Put required prerequisites before use. Break a cycle by teaching a simpler model first, then returning to the harder constraint. Give each idea a primary home.
- Produce a small working result early. Extend the same artifact through diagnosis, a justified choice and an independent task. Each stage should leave usable evidence for the next.
- For each module give its time, prerequisite, learner action, concrete deliverable and observable pass rule. Mention the relevant mechanism next to the decision. Use realistic inputs. Skip administrative scaffolding the reader will never use.
- Revisit an earlier concept from memory in a later session. Mix cases that look similar but need different actions. Make the learner choose which technique fits and why. Put this time inside the plan.
- End with a fresh scenario. Specify allowed aids, acceptance tests, one boundary or failure and what evidence would change the choice. A passing demo alone cannot establish diagnostic ability.

For a long manuscript, carry forward a compact record of the outcome IDs, terminology, assumptions, versions, current artifact and unresolved checks. For the next chapter read only the relevant record, neighboring interfaces and evidence. Keep the learner's requested structure. If only a plan is requested, give the first actionable exercise along with the milestones and stop.

## Account for time

List each supplied time constraint before allocating minutes. Distinguish a stated setup duration from an upper bound. If ambiguous, reserve the stated time and say whether it sits inside the session. Check every session separately as well as the course total. Estimate active minutes per activity. Split mixed steps at the point where the learner takes over. Preparing a service is incidental setup unless configuring it is the skill being assessed. Count an informed prediction or a reasoned explanation as practice. Passive observation belongs to instruction. Do not count one minute twice.

For a 60-minute slot with 10 minutes of setup, 40 minutes of practice and 10 minutes of teaching yield 80% of 50 learning minutes. Across sessions sum minutes before dividing. If the user defines a different denominator, use it explicitly.

For optional mechanical checks use the JSON example linked from the main instructions. Use whole minutes, unique outcome and module IDs, earlier module IDs in `needs`, outcome IDs in `teaches` and a map from outcome ID to independent pass criterion in `checks`. Empty lists and empty check maps are allowed per module. Take the target as a percentage. Read any warning and decide whether to revise the plan. Confirm actual task quality by inspection.
