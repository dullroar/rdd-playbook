# Regulation-Driven Development (RDD) Playbook

**Regulation-Driven Development (RDD)** builds regulated systems and compliance reviews from the text of the law first—not as a late reporting bolt-on after months of "happy-path" interviews. This playbook documents the working method, templates, standardized result language, and hard-won lessons from proving RDD end-to-end.

**Nothing here is legal advice.** No lawyer reviewed this playbook or the fictional demonstrations it describes.

## Why we are here

Every large system migration in banking, lending, or insurance runs into the same trap: teams design the happy golden path first, push regulatory edge cases down the road, and arrive near go-live "80% complete with 80% left to go." Worse, every project pays vendors again to rediscover the same federal regulations—only for examiners to uncover the gaps after launch.

RDD flips the sequence. **Don't say "Regulations" anymore. Say "Requirements."** Start with pinned regulatory text and past exam findings (MRAs), turn them into executable rules and tests, and walk into project kickoff with open questions already sorted for the Institution, Counsel, and Vendor.

This playbook and its three companion repositories grew out of two LinkedIn articles and an initial 225-item requirements inventory:

- **Article 1:** [Why I Have Learned to Love "The Regs"](https://www.linkedin.com/pulse/why-i-have-learned-love-regs-jim-lehmer-t6qhc/) — *"Don't say 'Regulations' anymore. Say 'Requirements.'"*
- **Article 2:** [Getting Specs From "The Regs"](https://www.linkedin.com/pulse/getting-specs-from-regs-jim-lehmer-lenjc/) — Deriving 225 initial LOS requirements across 15 business capabilities before kickoff.
- **Origin Gist:** [Initial 225-Item Regulatory Requirements Inventory](https://gist.github.com/dullroar/52eb08c42e9eead4e39e08e4fe37d2dd)

## The four-repository RDD suite

All demonstrations use fictional data for one fictional Farm Credit lender, **Demonstration Farm Credit, ACA**. We built the pieces in the wrong order—this playbook captures the order we would use next time.

| Repository | Role in the Suite | Start Here If You Want To… |
| --- | --- | --- |
| **[reg-driven-los-poc](https://github.com/dullroar/reg-driven-los-poc)** *(Primary Showcase)* | Working Loan Origination System built from regulatory requirements | See RDD working end-to-end across 11 lending roles, screens, hard-stop controls, and audit trails |
| **[rdd-playbook](https://github.com/dullroar/rdd-playbook)** *(You are here)* | The methodology, templates, and lessons learned | Understand the business case, build order, result vocabulary, and how to run RDD on a real program |
| **[rdd-foundation](https://github.com/dullroar/rdd-foundation)** | Shared library of pinned regulatory texts and lender policy decisions | See how law, official interpretations, and institution policy stay separated and dated |
| **[compliance_poc](https://github.com/dullroar/compliance_poc)** | Independent compliance reviewer across 18 regulatory domains | See how deterministic rules, adversarial audits, and two-audience reports catch silent compliance gaps |

## How RDD changes the order of work

1. **Pin the law first:** Save exact regulatory, statutory, and official interpretation texts with effective dates.
2. **Inventory every duty:** Define the real denominator of "Done" before anyone counts percent complete.
3. **Separate law, policy, and demo assumptions:** Mark every requirement so counsel and leadership know what the law mandates versus what the institution chose.
4. **Make rules executable:** Deterministic code applies each rule to the facts of a loan file and tests prove each outcome. AI assists with drafting and plain-language summaries inside strict guardrails, never deciding compliance.
5. **Audit early and compare independent builds:** Probe rules against the law *before* scaling—and use discrepancies between origination and independent review as a test instrument.
6. **Bring sorted open questions to kickoff:** Route unresolved items to the Institution, Counsel, or Vendor on Day 1.

The result is not a finished product. It is a set of specifications, tests, and open questions that a project team can start from—saving the institution from buying regulatory discovery all over again.

## Where to start

| If you are… | Read first | Then |
| --- | --- | --- |
| **A sponsor or executive** | [The RDD white paper](./playbook/white-paper.md) | [History and lessons learned](./playbook/history-and-lessons.md) |
| **A business analyst or product lead** | [The RDD white paper](./playbook/white-paper.md) | [The method guide](./playbook/method.md), sections 1 and 2 |
| **An examiner or auditor** | [What RDD proves and does not prove](./playbook/white-paper.md#what-rdd-does-not-prove) | [Result vocabulary](./playbook/templates/result-vocabulary.md) and [the audit brief](./playbook/templates/audit-brief.md) |
| **Compliance staff or counsel** | [Result vocabulary](./playbook/templates/result-vocabulary.md) | [The decision record](./playbook/templates/decision-record.md) |
| **Planning another program (USDA, Farmer Mac, a bank)** | [Adapt the playbook](./playbook/new-program.md) | [The charter worksheet](./playbook/templates/charter.md) |
| **A project or technical delivery lead** | [The method guide](./playbook/method.md) | [The lead brief](./playbook/lead-brief.md) and [repository tools](./docs/README.md) |

Unfamiliar words are in the [glossary](./playbook/glossary.md). The [playbook index](./playbook/README.md) lists every document.

## Status

Version 0, December 2026. Proven lessons and open hypotheses are labeled explicitly in each document.

## License

MIT. Copyright (c) 2026 Jim Lehmer. See [LICENSE](./LICENSE).
