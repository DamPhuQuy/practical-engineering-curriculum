# Practical Engineering Curriculum

Turn a learning goal into a sequence of engineering decisions that a learner can make, test and explain independently. This is one self-contained [Agent Skill](skills/practical-engineering-curriculum/SKILL.md). It works with existing notes, a codebase or just a goal and a time limit.

**Try the [55-minute retry lab](skills/practical-engineering-curriculum/assets/deadline-lab.md)** to see what a lesson looks like. The learner draws a timeline, exposes a bug that passes the baseline test, repairs it, then changes the rule to leave time for a reply. The exercise runs locally with Python and has a paper option.

## Install

Use the [skills CLI](https://github.com/vercel-labs/skills) from your project.

```sh
npx skills add DamPhuQuy/practical-engineering-curriculum --skill practical-engineering-curriculum
```

Alternatively, copy the entire [skill directory](skills/practical-engineering-curriculum) into your agent's skills folder. Keep the references, assets and script alongside `SKILL.md`. No other skills, hosted services or API keys are required. Python 3.9+ is optional for the plan checker and the runnable example.

## Ask for an outcome

**Roadmap**

> Use $practical-engineering-curriculum to plan three 45-minute sessions on diagnosing a growing job queue. I know Java. Reserve 15 minutes inside the first session for setup. Use a hand simulation and show me which topics can wait.

**Bài học tiếng Việt**

> Dùng $practical-engineering-curriculum viết một bài lab 45 phút bằng tiếng Việt về timeout trong Go cho người đã biết Java. Chạy offline, có một lỗi để tự tìm, một tình huống đổi yêu cầu và đáp án ở cuối.

**Audit**

> Use $practical-engineering-curriculum to audit this guide. Find the first prerequisite gap, recount practice minutes and show which outcomes lack an independent check. Keep the original intact.

**Coaching**

> Use $practical-engineering-curriculum to inspect my attempt. Point out the first incorrect assumption, give me one hint and let me retry before showing a solution.

## How it works

A short exercise can use the entry file alone. A larger task loads details for the work in progress.

| Goal | Guide | Result |
| --- | --- | --- |
| Choose what to learn | [Course design](skills/practical-engineering-curriculum/references/course.md) | A short path from entry task to independent performance |
| Learn by doing | [Practice design](skills/practical-engineering-curriculum/references/practice.md) | A worked example, fading support and changed conditions |
| Improve a guide | [Review](skills/practical-engineering-curriculum/references/review.md) | Specific errors, gaps and ways to verify repairs |
| Inspect the rationale | [Research and precedents](skills/practical-engineering-curriculum/references/evidence.md) | Findings, design choices and limitations |

The skill applies **80/20** in two ways. Select the small set of ideas that unlock the task, prevent expensive mistakes or transfer to related work. Then aim to spend 80% of learning time on active practice. The ratio is adjustable. In the sample lab, 40 minutes of practice and 10 minutes of instruction make up 50 learning minutes. Setup adds 5 minutes to the schedule.

## Check a plan

From the repository root, try the bundled [example plan](skills/practical-engineering-curriculum/assets/plan.json).

```sh
skill=skills/practical-engineering-curriculum
python3 "$skill/scripts/check_plan.py" "$skill/assets/plan.json"
python3 -m unittest discover -s tests -v
```

The checker accepts a JSON file or `-` for standard input. Use integer minutes. Each module names prerequisites in `needs`, taught outcome IDs in `teaches` and pass criteria in `checks`. Include `practice`, `theory` and `overhead` for each module. Set the overall `budget`, list the `outcomes` and optionally set a practice percentage in `target` (default 80).

Invalid ordering, unassessed outcomes and overspending produce errors. A different practice share produces a warning. The checker cannot establish whether a lab teaches the right concept, whether its estimates are realistic or whether a learner has mastered it.

For behavior beyond the mechanical checks, use the [example evaluation prompts](tests/scenarios.md).
