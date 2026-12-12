# Write a lesson the learner can use

Open with a real choice and a small input. Put the first meaningful action near the start. Use the following moves where useful, without turning every one into a heading.

## Make thinking observable

1. **Predict.** Give enough context to write down an output, trace, bound or choice before the result is visible. If the learner lacks a model, work through a smaller instance first.
2. **Show the mechanism.** Explain only the rule needed for the next decision. Label steps by purpose. Use the same values, units and names through a complete trace. Label pseudocode clearly. Supply every import and initialization for runnable examples. Identify the assumption under which the rule fails.
3. **Remove help.** Offer a partial trace or one missing decision, then fresh inputs without the recipe. For an experienced learner, start at the first uncertain step. Let demonstrated skill replace redundant walkthroughs.
4. **Make a mistake informative.** Change one condition. Ask for the symptom, competing explanations, smallest discriminating observation, repair and regression check. In a design lesson, an invalid assumption and a counterexample can play this role.
5. **Test transfer.** Change a constraint that can change the decision. Ask what survives, what breaks and what evidence justifies the revised choice. Include a pass condition. Give a later closed-notes question and a way to check it.

## Choose a medium

| Task | Give the learner | Ask for evidence |
| --- | --- | --- |
| Code | Runnable minimal example, environment, command, inputs and editable boundary | Trace, change, test that fails before the fix and passes after |
| Systems or operations | Isolated fixture, baseline, bounded workload, units, stop and cleanup steps | Before/after measurements, confounder, rollback decision |
| Architecture | Workload, objective, constraints and two plausible choices | Estimate, trade-off, rejection reason and a threshold that reverses it |
| Algorithms, math or signals | Small explicit data, conventions, units and a boundary case | Intermediate states, sanity check and explanation of a counterexample |
| Applied AI | Small fixed evaluation set plus unseen cases, baseline and error costs | Inspect a failure, compare an alternative and check for leakage |

Choose a paper simulation when the actual environment is unavailable. Mark modeled outputs and what real deployment would still need to verify. Keep commands local, bounded and reversible. Avoid live credentials, shared infrastructure and surprise costs.

## Respond to actual work

Separate an exercise, optional hints and the key. For static material, make the key reachable after the attempt, with reasoning, likely mistakes and a retry. Respect requests to omit answers. For interactive coaching, offer one attainable action and wait when the learner asks for a turn. Provide the solution directly if requested.

| Evidence | Next move |
| --- | --- |
| No attempt or a missing prerequisite | Show a smaller case and ask for one prediction |
| Incorrect trace | Name the first divergence, explain the applicable rule and retry one step |
| Correct result with help or weak reasoning | Remove a cue and vary one value |
| Independent success | Change a material constraint or ask for a competing design |
| Earlier success lost after a delay | Retrieve the missing rule, fix one missed step and retest on a different case |

Assess the artifact, reasoning and independence separately. Distinguish help from evidence of unaided performance. Keep any optional progress note short and within the work the user requested. For example, record “Boundary case passed with a hint. Next time derive the condition unaided.”
