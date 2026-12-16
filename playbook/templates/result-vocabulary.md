# Result words

Agree on these words before anyone writes a rule. Every result that a rule can give maps to exactly one word. Every screen and report uses the same words. There is no single "compliant" banner.

The list generalizes the suite conventions S-1 to S-4 of the review demonstration ([regime conventions](https://github.com/dullroar/compliance_poc/blob/master/docs/regimes.md)). The two program results at the end are a hypothesis for guarantee and investor programs.

## Results for one duty

| Word | Meaning | Example |
| --- | --- | --- |
| Not applicable | The record shows that the duty does not apply to this loan. | A business-purpose loan and a consumer disclosure duty. |
| Coverage not known | The record does not show whether the duty applies. | The purpose of the loan is not recorded. |
| Not yet due | The duty applies, the act is not recorded, and the last day has not passed. Give the last day. | A notice due in three business days, on day one. |
| Evidence missing | The last day has passed, or there is no time limit, and the record lacks proof of the act. The act may still have happened. | No receipt for a delivered disclosure. |
| Satisfied | The record proves the act, in time, under the pinned text. | A recorded delivery inside the time limit. |
| Policy exception | Only an institution policy failed. No rule of law failed. Name the policy. | A decision sent one day after the lender's own target. |
| Regulatory failure | The record shows that the duty applies and that a rule of law was not met. | A disclosure delivered after the legal time limit. |
| Review required | The rule cannot decide: the text is unclear, a source is not pinned, or a value is outside its dated window. | A yearly amount for a year that is not pinned. |
| Not run | The check did not run, for example because a needed system was not available. It is never a pass. | The reviewer did not answer in time. |

## Results for a guarantee or a sale (hypothesis)

| Word | Meaning |
| --- | --- |
| Guarantee at risk | A condition of the guarantee is not met or not proven. The guarantor can reduce or deny a claim. |
| Not eligible for sale | A condition of the investor is not met or not proven. The loan cannot be sold, or the buyer can require a repurchase. |

These are not regulatory failures. Keep them separate.

## Results for a comparison of two systems

| Word | Meaning |
| --- | --- |
| Match | The same duty, party, document, time and source version, and the same result. |
| Conflict | The same duty and facts, and different results. One system is wrong. |
| Missing | One system has the result and the other does not. |
| Different scope | The two systems answer different questions, for example a different stage or a different source version. This is not a conflict. |
| Not run | The comparison could not run. Give the reason. |

## Rules for using the words

1. A failure with "coverage not known" is reported as a potential issue, not as a regulatory failure. Show the failed rule.
2. A missing act before the last day is "not yet due", never a failure.
3. A failed policy is a "policy exception", never a "regulatory failure".
4. A value printed in a regulation or its official interpretation is reference data. A value that the institution chose is policy.
5. The words describe the record. They do not prove what happened outside the record.

## Cross-suite label mapping (current demonstrations)

The two working demonstrations were built before this nine-word vocabulary was standardized. Until a dedicated UI and report-label update harmonizes the strings across both codebases, use the mapping below when reading screens in [reg-driven-los-poc](https://github.com/dullroar/reg-driven-los-poc) alongside reports from [compliance_poc](https://github.com/dullroar/compliance_poc):

| Canonical RDD word | `reg-driven-los-poc` (LOS screens) | `compliance_poc` (Reviewer reports) |
| --- | --- | --- |
| **Not applicable** | `Does not apply` | `Not Applicable` |
| **Coverage not known** | `Attention` (`Not determined`) | `Potential Issue` (`Unable To Determine`) |
| **Not yet due** | `Attention` (open legal deadline not past due) | `Unable To Determine` (with due date; convention S-2) |
| **Evidence missing** | `Attention` (`Not determined` / missing facts) | `Potential Issue` / `Unable To Determine` (missing facts listed) |
| **Satisfied** | `In compliance` *(covers demonstration checks performed)* | `Compliant` *(no open findings on recorded facts)* |
| **Policy exception** | `Attention` (internal warning / policy target missed) | `Potential Issue` or `Policy Exception` (convention S-3) |
| **Regulatory failure** | `Out of compliance` (missed legal deadline or bypassed gate) | `Non-Compliant` (`not_satisfied` regulatory rule) |
| **Review required** | `Attention` (requires compliance/legal review) | `Review Required` / `Potential Issue` |
| **Not run** | `Checks not run` / `Independent review is unavailable` | `no result` / missing agent flagged by Cross-Domain Policy Audit |
