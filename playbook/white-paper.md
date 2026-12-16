# Regulation-driven development: build from the law, prove what you can, say what you cannot

**Version 0, December 2026.** For sponsors, business analysts, examiners and compliance staff. Nothing here is legal advice.

## The problem

A regulated lender that buys or builds a loan system usually starts with interviews. Business analysts ask staff how they work. A vendor proposes a paid "discovery" phase to find the requirements. The regulations enter late, through checklists, through the memory of experienced staff and through the vendor's earlier customers.

This has three costs:

- **The lender pays for discovery again on each project.** Much of that discovery is the same reading of the same regulations.
- **The legal readings are hidden.** A reading of the law becomes a field, a screen or a rule in code. No one can see it, so no one can confirm it.
- **Gaps appear late.** An examiner, an internal auditor or a failed test after go-live finds them. By then each change is expensive.

## The idea

Regulation-driven development (RDD) starts from the text of the law. A trained team, with help from AI models, does these things:

1. **Pin the sources.** Save the exact text of each regulation, statute and official interpretation, with its date and a fingerprint (a hash). Later, anyone can prove which words a rule came from.
2. **List the duties.** For each regulation, list each thing that the lender must do, record or decide. This list is the denominator. Without it, "90 percent complete" means nothing.
3. **Mark each requirement with its kind of authority.** A requirement comes from the law, from a decision of the institution, or from a value made up for a demonstration. Each requirement says which. A reader can then separate "the law says" from "we chose" and from "we guessed".
4. **Make the requirements executable.** Code applies each rule to the facts of a loan file. Tests prove each outcome. The code decides. An AI model may explain a result, but it never decides one.
5. **Attack the readings early.** An independent reviewer reads the law first, then tries to make the rules give a wrong answer with small test cases.
6. **Decide the open questions, and label the decisions.** Each decision cites its sources and carries the words "counsel must confirm".

## What RDD produces

The product of RDD is not mainly software. It is the material that a project needs at its first meeting:

| Item | What it is for |
| --- | --- |
| Duty inventory | The list of duties in scope. It defines "complete". |
| Specifications | What each rule decides, from which text, with which result. |
| Executable tests | Examples of each outcome. A new system must give the same answers, or explain why not. |
| Traceability | A path from a sentence of law to a requirement, a data field, a rule, a test and a screen. |
| Open questions | Each question sorted by who must answer it: the institution, counsel or the vendor. |
| Demonstration systems | Proof that the specification can run. They are not products. |

A vendor that receives this material can arrive prepared. The first meeting can start with the open questions, not with discovery.

## What we built

This playbook and its companion repositories grew out of two LinkedIn articles—[*Why I Have Learned to Love "The Regs"*](https://www.linkedin.com/pulse/why-i-have-learned-love-regs-jim-lehmer-t6qhc/) and [*Getting Specs From "The Regs"*](https://www.linkedin.com/pulse/getting-specs-from-regs-jim-lehmer-lenjc/)—and the [initial 225-item requirements Gist](https://gist.github.com/dullroar/52eb08c42e9eead4e39e08e4fe37d2dd).

We built three public demonstrations for one fictional Farm Credit lender, **Demonstration Farm Credit, ACA**, with fictional data only:

| Demonstration | What it does | Evidence |
| --- | --- | --- |
| [reg-driven-los-poc](https://github.com/dullroar/reg-driven-los-poc) *(Primary Showcase)* | A working loan origination system for the same lender, from first contact to booked loan or denial. Every screen action is also an API call. | 240 requirements (expanded from the initial 225): 213 built and 27 deferred; 214 API operations; 70 of 70 system test cases pass; 7 browser-verified job aids ([what this proves](https://github.com/dullroar/reg-driven-los-poc/blob/main/docs/what-this-proves.md)). |
| [compliance_poc](https://github.com/dullroar/compliance_poc) *(Independent Reviewer)* | Reviews a loan file independently against 18 regulatory domains and a separate cross-domain policy auditor. Code decides each result; AI only explains inside guardrails. | 387 traced requirements: 340 with quotes checked against pinned text, 9 institution policy, 38 demonstration assumptions; 150 pre-sorted kickoff questions ([traceability](https://github.com/dullroar/compliance_poc/blob/master/docs/traceability.md)). |
| [rdd-foundation](https://github.com/dullroar/rdd-foundation) *(Shared Baseline)* | One dated library of pinned sources, 18-domain authority directory, and 25 fictional lender policy decisions (D01–D25) shared by both systems. | Verified local release bundles (1.1/1.3) and joined synthetic review runs returning all 18 domains and D01–D25 witnesses; full duty crosswalk and counsel review remain open ([coverage](https://github.com/dullroar/rdd-foundation/blob/main/docs/coverage.md)). |

AI agents did most of the reading, design, coding and testing. A person set the goals, made the owner decisions and reviewed the results. The plan driver recorded the agent cost of each run. For example, one origination plan of 61 steps cost about USD 95 of agent use and about 30 hours of elapsed time. The plan that rebuilt the review on pinned sources had 76 steps and cost about USD 89 at list price. These figures do not include human time.

## What we learned

These five lessons matter most to a business reader. [History and lessons](./history-and-lessons.md) gives the evidence for each one.

1. **Passing checks do not prove a correct reading.** Every review domain passed its quote check and its trace check. Then an independent AI audit read the law first and probed the rules. No domain passed. The audit found 65 wrong answers ([the audit](https://github.com/dullroar/compliance_poc/blob/master/docs/audit-2026-12.md)). Budget an independent audit from the start.
2. **Two independent builds of the same law disagree, and that is useful.** The origination system and the review system gave different answers on the same loan facts. One example: a pricing threshold depends on a loan limit that applies on one specific date. Each difference shows a misreading, a missing fact or a different scope. The strongest demonstration is a real difference that a user resolves by adding evidence.
3. **"Compliant" is the wrong word.** A review must keep these results apart: coverage not known, deadline not passed, evidence missing, policy exception, regulatory failure, not applicable, and check not run. A single green light hides all of them. See [the result words](./templates/result-vocabulary.md).
4. **Errors hide in time.** Many wrong answers came from the wrong date: a deadline reported as missed before it had passed, an annual amount from the wrong year, or a rule text from the wrong version.
5. **Decide the open questions. Do not park them.** A parked question blocks the work and teaches no one anything. A decision that cites its sources and says "counsel must confirm" can be reviewed, tested and reversed.

## What RDD does not prove

- **It does not prove that a legal reading is correct.** A verified quote proves only that the words are in the pinned text. No lawyer reviewed our demonstrations. Counsel must review each reading before real use.
- **It does not prove completeness beyond its charter.** The duty inventory covers the institution, products, period and jurisdiction that the charter names, and nothing else.
- **It does not prove production readiness.** The demonstrations have no real authentication, no real data, no load test and no connections to real vendors.
- **It does not replace people.** The institution makes the policy decisions. Counsel confirms the readings. Examiners examine.

## How to use this playbook

- **To start a project:** use the [charter worksheet](./templates/charter.md), then the [method guide](./method.md).
- **To prepare a request for proposal:** attach the specifications, tests and open questions. Ask each vendor to answer the open questions and to run the tests.
- **To prepare for an examination:** use the [result words](./templates/result-vocabulary.md) and the traceability to show why each decision was made.
- **To work with another program, such as USDA guarantees or Farmer Mac:** read [Adapt the playbook](./new-program.md).
