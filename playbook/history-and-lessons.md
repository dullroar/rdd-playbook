# History and lessons

**Version 0, December 2026.** This document tells what we did, in the order we did it, and what each stage taught us. Each lesson links to its evidence in a public repository. Nothing here is legal advice.

The two demonstrations are [reg-driven-los-poc](https://github.com/dullroar/reg-driven-los-poc) (primary showcase: loan origination) and [compliance_poc](https://github.com/dullroar/compliance_poc) (independent second-line review). The third repository, [rdd-foundation](https://github.com/dullroar/rdd-foundation), supplies the shared dated sources, 18-domain directory, and lender policy decisions (D01–D25) verified in joined synthetic runs (with full duty-level crosswalk and counsel review still open).

## Timeline

| When (2026) | What we did | What it taught us |
| --- | --- | --- |
| June | The review started as AI agents that decided compliance from long prompts. | A model that decides is not reliable. Its answers were truncated, invented evidence or changed from run to run. |
| September to October | Code took over each decision: one deterministic evaluator per domain. Models only narrate. Guards check each narrative, and code replaces a narrative that fails. | **Code decides. The model explains.** |
| 3 to 4 December | An AI model read the regulations and wrote the origination specification: an inventory of 225 items, then a full specification with marks for checked text, unchecked text and institution policy. | A specification from the law can be written in days. It must say which statements were checked against the text. |
| 4 to 8 December | AI agents built the origination system from that specification in loops of small steps. Every screen action is also an API operation. Pilots added job roles, a system test and job aids. | The specification can run. Breadth came quickly. Correctness was a separate question. |
| 9 to 11 December | The review was rebuilt on pinned sources. Each requirement quotes the pinned text, and a script checks each quote. The domains grew from 8 to 18. | Pinning and quote checks make the source of each rule provable. |
| 11 December | An independent audit by a frontier AI model read the pinned law first, then probed each domain with small test cases. | **No domain passed.** 65 wrong answers, 65 gaps, 146 wording or citation faults, 70 notes. All checks had been green. |
| 11 to 13 December | Agents decided the open legal questions from primary sources, labeled "counsel must confirm". A plan for each domain fixed the findings. The audit was transferred into the origination system. | Decisions with sources move the work. The statute often answers what the regulation leaves open. |
| 13 December | An independent planning review compared the two systems on the same loan facts. | **The two systems disagreed.** They also used different domain lists, and the same values had different sources in each. This led to rdd-foundation. |

## Lessons

### 1. Code decides. A model explains.

The first review let a model decide compliance. The answers were not repeatable. The deterministic evaluators replaced it. Later work went further. Code now writes each finding line. A model writes at most one short narrative for an examiner, and a guard checks the narrative against the decision record.

**Status:** proven. **Evidence:** [the review design](https://github.com/dullroar/compliance_poc/tree/master/docs/design) and [the regime conventions](https://github.com/dullroar/compliance_poc/blob/master/docs/regimes.md).

### 2. Checks prove form, not meaning

A quote check proves that the words are in the pinned text. A trace check proves that each outcome has a test. Neither proves that the rule reads the paragraph correctly, that the specification has each duty, or that a deferred issue is harmless. Five deferred issues in one domain were wrong answers.

**Status:** proven. **Evidence:** [the audit of December 2026](https://github.com/dullroar/compliance_poc/blob/master/docs/audit-2026-12.md) and [the audit lessons](https://github.com/dullroar/compliance_poc/blob/master/memory/regulation-audit-lessons.md).

### 3. The same defects repeat. Look for them first.

The audit found the same eight kinds of defect in many domains:

1. A duty whose time limit has not passed is reported as a failure.
2. A recorded failure gives "Non-Compliant" when the domain does not know that it covers the loan.
3. The pinned text has a condition or an exception, and no rule reads it.
4. The text that changes the reading is not pinned: a definitions section, the statute, or the official interpretation.
5. A number is the base amount in the regulation, but an official interpretation adjusts it each year.
6. A failed institution policy is reported as a breach of the law.
7. Each rule has one fixed message. The message repeats the requirement and does not say what the record shows.
8. Two domains hold the same fact, and nothing checks that they agree.

**Status:** proven. **Evidence:** [the audit lessons](https://github.com/dullroar/compliance_poc/blob/master/memory/regulation-audit-lessons.md). The [audit brief template](./templates/audit-brief.md) turns this list into a checklist.

### 4. Results need more than two words

The audit led to four suite conventions. A failure with unknown coverage is a potential issue, not a violation. A duty whose time has not passed is not yet failed. A failed policy is not a failed law. A value printed in a regulation is reference data, not policy.

**Status:** proven in the review. **Evidence:** "Suite conventions" in [the regime conventions](https://github.com/dullroar/compliance_poc/blob/master/docs/regimes.md). The [result words](./templates/result-vocabulary.md) generalize them.

### 5. Decide open questions from primary sources

The owner first answered open questions alone. Later, one agent for each domain read primary sources and wrote a decision with the sources, a confidence and the words "counsel must confirm". Nine earlier owner decisions were replaced, most because the text that decides them had not been pinned. What made the decisions usable:

- Agency guidance is not regulation. A rule that follows guidance is institution policy. (See [Adapt the playbook](./new-program.md) for programs where this is not true.)
- The statute often answers what the regulation leaves open. Pin the statute section.
- When the sources are silent, use the more protective reading or "review required". Never use a pass.

**Status:** proven as a working method. The readings themselves are not confirmed by counsel. **Evidence:** [the audit lessons](https://github.com/dullroar/compliance_poc/blob/master/memory/regulation-audit-lessons.md).

### 6. Two independent builds find what one build cannot

The planning review ran the same small cases through both systems. It found, for example:

- The origination system chose the wrong pricing threshold for a large first-lien loan. The threshold depends on a loan limit that applies on the rate-set date.
- The review printed "350000, which meets the limit 350000" for a total of $349,999.99, because it rounded the cents.
- The policy auditor flagged a legitimate reduced approval and two legitimate application dates as conflicts, because it did not know why the values differed.

Local tests in each system passed. The difference appeared only when the two systems met.

**Status:** the differences are proven. The cure, a shared foundation and a joined review, is a hypothesis. **Evidence:** [the baseline assessment](https://github.com/dullroar/rdd-foundation/blob/main/plans/archive/rdd-foundation/reference/assessment.md).

### 7. A count needs a denominator

"How many of the regulations does it cover?" has no answer without a charter: the institution, the products, the period, the jurisdiction and the duty inventory. The two systems also counted different things (15 domains in one, 18 in the other, and 17 rows in a report directory). Choose one directory of domains at the start, and keep it.

**Status:** proven as a problem. **Evidence:** [the catalog alignment](https://github.com/dullroar/rdd-foundation/blob/main/plans/archive/rdd-foundation/reference/alignment.md).

### 8. A configuration value is not evidence

A lender can choose its practices. It cannot choose whether a historical event happened. Keep the lender's choices in one dated, reviewed file. Keep the facts of each loan as evidence with its own dates.

**Status:** a design rule of the foundation. It is a hypothesis until the foundation work ends. **Evidence:** [the foundation contract](https://github.com/dullroar/rdd-foundation/blob/main/plans/archive/rdd-foundation/reference/contract.md).

### 9. The agents need the text in front of them

The agents that do each step have no web access. They must not quote the law from memory. A person or a lead agent pins the text before the steps that need it. A step that needs text that is not pinned records an issue and builds the more protective reading.

**Status:** proven. **Evidence:** [the plan-run lessons](https://github.com/dullroar/compliance_poc/blob/master/memory/plan-run-lessons.md).

### 10. We built in the wrong order

We built the applications first, pinned the sources second, audited third, compared the two systems fourth, and designed the shared foundation last. Each stage found faults that an earlier stage could have prevented. The [method guide](./method.md) puts the stages in the order we would use now.

**Status:** inference from lessons 1 to 9.
