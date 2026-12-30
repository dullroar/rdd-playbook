# Templates

Copy these files into a project. They are starting points. Change them when the charter needs it, and record why.

| File | What it is for | Method phase |
| --- | --- | --- |
| [charter.md](./charter.md) | Defines scope, roles, out of scope and owner decisions. | 0 |
| [authority-record.yaml](./authority-record.yaml) | One record for each pinned source. | 1 |
| [duty-card.md](./duty-card.md) | One card for each duty. The cards are the denominator. | 2 |
| [decision-record.md](./decision-record.md) | One record for each institution choice or reading of the law. | 3 and 5 |
| [result-vocabulary.md](./result-vocabulary.md) | The words that every rule, screen and report uses. | 3 |
| [audit-brief.md](./audit-brief.md) | The brief for the independent audit of one domain. | 5 |
| [issue-ledger.csv](./issue-ledger.csv) | One row for each open or deferred issue. Count each original issue once. Never delete a row. | 4 to 7 |

## Issue ledger columns

| Column | Meaning |
| --- | --- |
| issue_id | A stable ID. Never reuse one. |
| domain | The key from the domain directory. |
| repository | Where the issue lives. |
| source_link | A link to the original issue entry. |
| status | open, deferred, applied, rejected or out of scope. |
| first_action | Proof (reproduce first), Decision (needs a lender choice), Trace (links only), Build (new facts or workflow), Authority (pin or reconcile text) or Boundary (record the exclusion). |
| decision_id | The decision record, if one applies. |
| setting_keys | The settings the decision changes. |
| reading | The current reading, in one sentence. |
| authority_or_decision | The source ID or decision that supports the reading. |
| regression_test | The test that proves the behavior. |
| remaining_gap | What stays open after the action. |

The first-action labels come from the [foundation's issue rules](https://github.com/dullroar/rdd-foundation/blob/main/plans/archive/rdd-foundation/reference/alignment.md). The example rows use fake links.
