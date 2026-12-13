# Method guide: regulation-driven development from the start

**Version 0, December 2026.** For project leads, business analysts and the lead of an AI agent team. Nothing here is legal advice.

Each rule below has a status:

- **Proven:** a demonstration did it, and the link shows the evidence.
- **Hypothesis:** we believe it, and work in progress will test it. The main test is the joined review of the [rdd-foundation](https://github.com/dullroar/rdd-foundation) suite.
- **Inference:** it follows from proven lessons, but no one has done it this way yet.

[History and lessons](./history-and-lessons.md) gives the evidence in more detail.

## 1. Principles

1. **The law leads.** The pinned text decides the specification. The specification decides the code. When the code and the text differ, fix the specification from the text, then fix the code. Never change the specification to match the code. *(Proven.)*
2. **Code decides. A model explains.** No model output is a decision. *(Proven.)*
3. **Every value has one kind of authority.** It comes from law, official interpretation, guidance, institution policy, a value made up for a demonstration, or an unresolved reading. Each value says which. *(Proven in the review.)*
4. **Facts are collected once.** A fact that many regulations need, such as the purpose of a loan or the date of an application, has one record with its source and dates. Each regulation derives its classification from those facts. *(Proven in origination.)*
5. **"Compliant" is not a result.** Use the [result words](./templates/result-vocabulary.md). *(Proven.)*
6. **Time is a type of its own.** Keep the recorded date, the effective date, the event instant and the review cutoff apart. *(Proven by the audit findings.)*
7. **No unknown becomes a pass.** A missing fact, an unpinned source or an unclear reading gives "review required", never "compliant". *(Proven.)*
8. **Decide, do not park.** Decide an open question from primary sources, record the sources and write "counsel must confirm". *(Proven as a method.)*
9. **Two independent builds are a test instrument.** Where they disagree on the same facts, one of them is wrong or they differ in scope. *(The differences are proven. Using this on purpose from the start is an inference.)*
10. **Specification over breadth.** When a step must choose between a wider product and a clearer specification, it chooses the specification. *(Owner decision for the demonstrations.)*

## 2. The order of work

```mermaid
flowchart LR
  C[0. Charter] --> S[1. Sources]
  S --> D[2. Duties and directory]
  D --> R[3. Decisions and result words]
  R --> V[4. Reviewer]
  V --> A[5. Audit and decide]
  A --> O[6. Origination]
  O --> K[7. Kickoff package]
  A -. findings .-> V
  O -. differences .-> V
```

The order is the main change from what we did. We built origination first and the shared foundation last. Each phase below has a purpose, its outputs and an exit test. Do not start a phase before the exit test of the earlier phase passes.

### Phase 0. Charter: name the denominator

**Purpose.** Decide what "complete" means before anyone counts.

**Outputs.** A filled [charter](./templates/charter.md):

- the institution type and its prudential regulator;
- the products and programs;
- the period and the jurisdictions;
- the roles that use the system (for example loan officer, examiner);
- what is out of scope, and why;
- the fictional institution and its first decisions;
- the audience of the final package.

**Exit test.** A person who did not write the charter can say, for any regulation, whether it is in scope.

**Traps.** Starting with screens. Counting "regulations" instead of duties. Leaving "out of scope" unwritten, so that each agent decides it again.

### Phase 1. Sources: build the archive of authorities

**Purpose.** Make every later quote provable.

**Outputs.** One archive of [authority records](./templates/authority-record.yaml). Each record has the exact bytes, a hash, the issuer, the URL, the retrieval date, the legal effective dates and the reuse rights. Pin the regulation, its definitions section, the official interpretation, the statute, and each yearly adjusted amount with its own release.

**Exit test.** Each later step can find its text in the archive without web access.

**Traps.**

- Pinning only the main section. The definitions, the statute and the official interpretation often change the reading.
- Pinning the current text only. A loan is judged by the text in force on a specific date.
- Taking a failed fetch as proof that a source is gone. Government sites often refuse or time out. Retry later and record what was not confirmed.
- PDFs. Our first tools could not pin a PDF. Some programs publish their rules only as PDF. Pin the original bytes, a fixed text extractor and the hash of the extracted text. *(Hypothesis. See [Adapt the playbook](./new-program.md).)*

### Phase 2. Duties and the domain directory

**Purpose.** Build the denominator and one shared list of domains.

**Outputs.**

- One [duty card](./templates/duty-card.md) for each duty: who must act, the trigger, the act, the time limit, the evidence, the exceptions and the citation to the paragraph.
- One directory of domains with keys, names, expansions and links. Every document and every system uses it.
- A crosswalk from duties to the facts they need. Facts that many duties share become the core of the data model.

**Exit test.** An independent reader takes one pinned section and finds no duty that is missing from the cards.

**Traps.** Two systems with two domain lists. We had 15 domains in one system and 18 in the other, and it took a planning review to reconcile them.

### Phase 3. Decisions and result words

**Purpose.** Separate what the lender chooses from what the law says, and fix how results are reported.

**Outputs.**

- One file of institution settings, each with its type, unit, dated value, authority class, owner, reason and tests. *(Hypothesis: one file for all settings. The foundation tests it.)*
- One [decision record](./templates/decision-record.md) for each choice of the fictional institution.
- The [result words](./templates/result-vocabulary.md), agreed before any rule is written.

**Exit test.** Each setting has a decision or a source. Each result that a rule can give maps to one result word.

**Traps.** Hiding a policy choice in code. Letting a configuration switch turn off a control that the law requires.

### Phase 4. The reviewer: executable specifications

**Purpose.** Turn the duties into rules that run on a loan file. Build the reviewer before the origination system, because it is smaller and it is the executable form of the specification.

**Outputs.** For each domain:

- a specification with a requirement ID, basis, mark, authority quote and outcomes for each rule;
- an evaluator that emits the requirement ID with each result;
- tests for each outcome, at the boundaries, with dates on both sides of each deadline;
- an issue file for each duty or question that is not built yet. Never delete an entry.

A script checks that each quote is in the pinned text. A second script checks that the specification, the code and the tests agree.

**Exit test.** Both scripts pass. Then go to phase 5. Passing scripts do not end the work.

**Traps.** Believing the checks. See phase 5.

### Phase 5. Audit and decide

**Purpose.** Find the wrong readings before anyone builds on them.

**Outputs.**

- One audit report for each domain, from an independent reviewer that follows the [audit brief](./templates/audit-brief.md). The reviewer reads the law first and lists the duties. Then it reads the specification and runs probes. A probe is a small case through the real evaluator, with its input and output in the report.
- A decision for each open question, from primary sources, labeled "counsel must confirm".
- A fix plan for each domain, generated from the report.

**Exit test.** Each wrong answer has a fix with a test, or an issue entry that says why it stays. Each decision has its sources.

**Traps.** Using the same model that wrote the rules to audit them. Letting the audit change files. The auditor only reads and writes its report.

### Phase 6. Origination on the same foundation

**Purpose.** Prove that the specification can run a loan from intake to booking or denial, and use the reviewer to test it.

**Outputs.**

- An origination system that reads the same sources, settings and domain directory as the reviewer.
- A headless layer: each operation is an API call, and the screens use only that layer. *(Proven in origination.)*
- A review request from origination to the reviewer, on one selected credit request, from day one. Classify each comparison as match, conflict, missing, not run or different scope. *(Hypothesis.)*
- A system test of whole loan files through the API.

**Exit test.** No unexplained difference between the two systems on comparable facts.

**Traps.** A reviewer that quietly reviews a sample loan when the real one fails. A fixed placeholder date added only to pass validation.

### Phase 7. The kickoff package

**Purpose.** Give a project team and its vendors what they need at the first meeting.

**Outputs.** The duty inventory, specifications, tests, traceability, open questions sorted by who decides, the result words, a short demonstration story and a plain statement of what is not proven.

**Exit test.** A vendor could answer the open questions and run the tests without a discovery phase.

### After the first release: change control

A new source version, a new decision or a new domain makes a new release. Old loans keep the rules and settings that applied to them. Never rewrite a past decision, a locked report or a booked snapshot. *(Hypothesis: the foundation tests replay of old releases.)*

## 3. How the work is run with AI agents

This part is for the lead of an agent team. The tools are [ralph-looper](https://github.com/dullroar/ralph-looper) and [repo-template](https://github.com/dullroar/repo-template). Other tools can do the same.

### Roles

| Role | Who | Does |
| --- | --- | --- |
| Owner | A person | Sets the charter, accepts or reverses decisions, authorizes publication and spending. |
| Lead | A strong model with web access, or a person | Pins sources, writes and repairs plans, reads logs, decides routine questions, runs audits. |
| Worker | A mid-size model, offline | Does one small step inside its listed files and runs its gate. |
| Operator | The lead or a person | Does steps that need a network, a secret or a judgment, such as pinning sources or publishing. |

### Rules that saved time

- **A plan is a folder of small steps.** Each step lists the files it may change and an exact test command (its gate). The step is done only when the gate passes and the evidence is recorded. *(Proven.)*
- **Workers have no web access.** Pin text before the steps that need it. *(Proven.)*
- **Steps that run at the same time do not share files.** Shared files belong to a later join step. When a check counts all items in a folder, give each parallel step its own fragment file. *(Proven.)*
- **Generate plans from inputs.** When a plan has one part for each domain, write a small generator. Edit the input, not the step files. The generator must also remove steps it no longer makes. *(Proven.)*
- **Keep gates fast.** A slow gate is a defect. Profile it and fix the cause in the code. Our review suite went from about 35 minutes to about 75 seconds. *(Proven.)*
- **Plans are model-neutral.** A step names no model, so a different provider can continue when one reaches a usage limit. *(Proven.)*
- **The specification leads.** Each plan ends with a revision of the specification. *(Proven.)*
- **Progress lives in files.** Any agent can stop at any time. Another agent continues from the files alone. *(Proven.)*

### Models

A mid-size model did nearly all worker steps with few repeats. A stronger model led, audited and repaired plans. A very small local model was not good enough to narrate results for a live check. *(Proven for the models of December 2026. Choose again when models change.)*

The [lead brief](./lead-brief.md) is the one-page instruction for the lead.

## 4. Anti-patterns

| We did this | Do this instead |
| --- | --- |
| Let a model decide compliance | Code decides. A model explains, and a guard checks it. |
| Built the application before pinning sources | Pin sources and list duties first. |
| Trusted green checks | Audit each domain independently, with probes. |
| Two systems, two domain lists, two copies of each value | One directory, one settings file, one archive. |
| Reported "Non-Compliant" before a deadline had passed | Use "not yet due" with the last day. |
| Parked open questions for the owner | Decide from primary sources and label the decision. |
| Treated agency guidance as law | Mark it as policy, unless the program makes it a condition (see [Adapt the playbook](./new-program.md)). |
| Quoted annual amounts from memory | Pin each yearly release with its dates. |
| Added the comparison of the two systems at the end | Compare them from the first loan. |

## 5. Open hypotheses

These parts of the method are not proven yet. The rdd-foundation suite will test them.

- One settings file can hold every choice of the institution, and one change in it changes both systems.
- One release bundle with hashes can feed two systems with different technology.
- A one-shot local review request from origination to the reviewer is fast and safe enough for a demonstration.
- A shared directory of 18 domains can replace the two older lists without loss.
- Every one of the 386 open and deferred issues can be routed and reconciled without losing its history.
