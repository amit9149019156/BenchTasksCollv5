# Task Readiness Policy (CURRENT)

Version: 2.4
Effective date: 2026-09-01
Status: ACTIVE. This revision supersedes every earlier policy file.

## 1. Readiness score

Read `metrics.json` from each task directory. It contains `acceptance_pass_rate`
and `unit_coverage`, both expressed as decimals between 0 and 1.

Compute the readiness score:

    score = round(0.60 * acceptance_pass_rate + 0.40 * unit_coverage, 2)

Round to exactly two decimal places, half-up.

## 2. Status bands

Assign the status from the score with these bands:

- Implemented: score is greater than or equal to 0.86
- In Review: score is greater than or equal to 0.72 and strictly less than 0.86
- Implementing: score is strictly less than 0.72

The three band labels are case-sensitive and must be written exactly as shown.

## 3. Blocker override

If `open_blockers` is greater than 0, the task status is Implementing regardless
of the readiness score. The score is still computed and reported.

## 4. Subtype exclusion for the finalpool branch

Tasks whose `subtype` is `archived` must never be promoted to the finalpool
branch, even when their status is Implemented. No other subtype is excluded;
`experimental`, `integration` and `core` tasks are promoted normally.

## 5. Ownership

The owner of a task is the handle segment of its developer branch, that is the
`<handle>` in `dev/<handle>/<task>`. `metrics.json` does not contain an owner
field, so the branch listing is the only source for ownership.

## 6. Deliverable format

The Notion status property must contain one of the three exact band labels.
The finalpool branch must copy each promoted task's `docs/task.md` and
`evaluation/main.py` byte-for-byte. Do not rewrite, reformat or translate them.
