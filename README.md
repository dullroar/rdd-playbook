# rdd-playbook

**Regulation-driven development (RDD)** builds lending systems and compliance reviews from the text of the law. Requirements do not start as interview notes. This playbook says how to do RDD from the start. It also says what RDD proves and what it does not prove.

**Nothing here is legal advice.** No lawyer reviewed this playbook or the demonstrations that it describes.

## Why you are here

You probably have one of these jobs:

- **Business analyst.** You must write requirements for a loan system, and the regulations are most of the requirements.
- **Examiner or auditor.** You want to know whether a system can show *why* it made a decision, with the rule and the evidence.
- **Compliance officer or counsel.** You want the legal readings in a system to be visible, so that you can confirm or correct them.
- **Sponsor or executive.** You must decide whether this way of working is worth money.
- **Vendor.** You will answer a request for proposal, and you want to arrive prepared.

All five jobs have the same problem. The law is read too late, by too many people, in too many places. Each project pays again for "discovery". Then the examiner finds the gaps after go-live.

RDD changes the order of the work:

1. Read the law first, and pin the exact text with its date.
2. List each duty that the law puts on the lender. This list is the measure of "complete".
3. Write each requirement so that it points to one of three things: a sentence of law, a decision of the institution, or a value made up for a demonstration. The requirement says which.
4. Make the requirements executable. Code applies each rule to the facts of a loan file, and tests prove each outcome.
5. Let an independent reviewer try to break the readings, *before* anyone builds more.
6. Bring the open questions to the project kickoff, sorted by who must answer them: the institution, counsel or the vendor.

The result is not a finished product. It is a set of specifications, tests and open questions that a project team can start from. It saves the team from buying discovery again.

## Where to start

| If you are | Read first | Then |
| --- | --- | --- |
| A sponsor or an executive | [The white paper](./playbook/white-paper.md) | [What we learned](./playbook/history-and-lessons.md) |
| A business analyst | [The white paper](./playbook/white-paper.md) | [The method guide](./playbook/method.md), sections 1 and 2 |
| An examiner or an auditor | [What RDD proves and does not prove](./playbook/white-paper.md#what-rdd-does-not-prove) | [The result words](./playbook/templates/result-vocabulary.md) and [the audit brief](./playbook/templates/audit-brief.md) |
| Compliance staff or counsel | [The result words](./playbook/templates/result-vocabulary.md) | [The decision record](./playbook/templates/decision-record.md) |
| Planning another program (USDA, Farmer Mac, a bank) | [Adapt the playbook](./playbook/new-program.md) | [The charter worksheet](./playbook/templates/charter.md) |
| A project lead, or the lead of an AI agent team | [The method guide](./playbook/method.md) | [The lead brief](./playbook/lead-brief.md) |

Unfamiliar words are in the [glossary](./playbook/glossary.md). The [playbook index](./playbook/README.md) lists every document.

## Where this came from

This playbook comes from three public demonstrations. They were built for a fictional Farm Credit lender, "Demonstration Farm Credit, ACA", with fictional data:

- [compliance_poc](https://github.com/dullroar/compliance_poc) reviews a loan file against 18 regulatory domains and explains each result to a loan officer or an examiner.
- [reg-driven-los-poc](https://github.com/dullroar/reg-driven-los-poc) is a loan origination system built from a specification that comes from the regulations.
- [rdd-foundation](https://github.com/dullroar/rdd-foundation) (in progress, December 2026) gives the two systems one set of pinned sources and one set of lender decisions.

We built them in the wrong order. This playbook gives the order that we would use now.

## Status

Version 0, December 2026. Some parts of the method are proven by the demonstrations. Other parts are hypotheses that the rdd-foundation work will test. Each document labels which is which.

## For technical readers

The repository uses the layout of [repo-template](https://github.com/dullroar/repo-template). Rules for AI agents are in [AGENTS.md](./AGENTS.md). Repository tools are in [docs/](./docs/README.md).

```bash
python3 scripts/build_indexes.py   # rebuild the generated indexes
python3 scripts/check_context.py   # run all checks
```

## License

MIT. Copyright (c) 2026 Jim Lehmer. See [LICENSE](./LICENSE).

## Acknowledgement

Some ideas in the repository layout were taken from [Ponytail](https://github.com/DietrichGebert/ponytail) with great gratitude.
