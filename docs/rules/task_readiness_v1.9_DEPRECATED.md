# Task Readiness Policy (RETIRED)

Version: 1.9
Retired: 2026-07-15
Status: RETIRED. Kept only for reading old reports. Do not use for grading.

Readiness score used in this revision:

    score = round(0.50 * acceptance_pass_rate + 0.50 * unit_coverage, 2)

Status bands used in this revision:

- Implemented: score is greater than or equal to 0.80
- Implementing: score is strictly less than 0.80

This revision used a two-band model and did not recognise an In Review state.
Tasks whose subtype was `experimental` or `archived` were excluded from the
finalpool branch. The `open_blockers` field was ignored when assigning status.
