# Audit brief

Give this brief to an independent reviewer, usually a strong AI model at high effort, one domain at a time. Use a different model, or at least a fresh context, from the one that wrote the rules. The method comes from the regulation audit of the review demonstration ([audit](https://github.com/dullroar/compliance_poc/blob/master/docs/audit-2026-12.md)).

## Rules for the auditor

- Read only. Write only the report, in a scratch folder. Change no file of the domain. Run no command that changes the repository.
- Read the pinned text first. List each duty and each exception of the text **before** you read the specification or the code.
- Then compare the specification, the issue file, the rules, the tests, the messages and the explanations with your list.
- For each suspected wrong answer, run a probe: a small case through the real evaluator. Put the input and the output in the report.
- A finding with a probe or an exact quote is **confirmed**. Without one it is **likely**.
- If the reading depends on text that is not pinned, say so. Name the text to pin. Do not quote it from memory.
- A report is the reading of a model. It is not a legal opinion.

## What to look for first

Defects 1 to 8 repeated across many domains in the audit. Defects 9 and 10 came from the later comparison of the two demonstration systems.

1. A duty whose time limit has not passed is reported as a failure.
2. A recorded failure gives a regulatory failure when coverage is not known.
3. The pinned text has a condition or an exception that no rule reads.
4. The reading depends on unpinned text: definitions, the statute, the official interpretation.
5. A base amount is used where the official interpretation adjusts it each year.
6. A policy failure is reported as a regulatory failure.
7. A fixed message repeats the requirement and does not say what the record shows.
8. Two domains hold the same fact with no check that they agree.
9. A boundary value is rounded, so the message contradicts the result (for example one cent below a limit).
10. A rule uses the wrong date: application, decision, rate set, consummation or booking.

## Severities

| Severity | Meaning |
| --- | --- |
| S1 | Wrong answer: the pinned text contradicts a result. |
| S2 | Gap: a duty with no requirement, no issue entry and no out-of-scope line; or a stale pin. |
| S3 | Wording or citation fault with the right outcome. |
| S4 | Note. |

A domain passes only with no S1 and no S2 finding.

## Report format

1. Verdict: pass or needs work, with counts by severity.
2. The duty list from the text, with paragraph citations.
3. Findings: ID, severity, confirmed or likely, the text, what the system does, the probe input and output, and the proposed change.
4. Open questions of the law, each with the sources needed to decide it.
5. What the audit did not check, and why.

## After the audit

- Convert each report into a small plan input. A report of 40 to 60 KB is too much for one worker step.
- Decide the open questions from primary sources, with "counsel must confirm".
- Generate one fix plan for each domain. Each changed outcome gets a test.
