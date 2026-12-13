# Adapt the playbook to another program

**Version 0, December 2026.** For a team that likes the RDD approach but works with other programs: USDA loan guarantees, USDA rural housing, Farmer Mac, or a lender that is not in the Farm Credit System. This is strategy, not a plan of steps. Nothing here is legal advice.

**About the citations.** The citations below come from general knowledge. **None is pinned.** By the rules of this playbook, a source agent must find and pin each one before anyone relies on it.

## The first decision: what kind of lender, and which program?

The answer sets which rules form the base of the work.

### The lender

- **A Farm Credit association** keeps the 18 domains of our demonstrations and adds a program layer.
- **A bank or a credit union** replaces the domains that come from the Farm Credit Administration: eligibility, chartered territory, lending limit, borrower rights, young/beginning/small farmers, collateral evaluation, and the Farm Credit form of high volatility commercial real estate. It uses the rules of its own regulator. It keeps the federal consumer and fair-lending domains, which are about 11 of the 18.

### The program

| Program | What it is | Fit with our work |
| --- | --- | --- |
| USDA Farm Service Agency guaranteed farm loans (7 CFR part 762, not pinned) | A commercial lender, which can be a Farm Credit association, makes a farm loan. The agency guarantees most of the loss. | Closest to our farm domains. Agency eligibility tests are like our eligibility and young/beginning/small farmer work. |
| USDA Rural Development single family housing, guaranteed (7 CFR part 3555 and handbook HB-1-3555, not pinned) | A lender makes a rural home loan with a USDA guarantee. | Reuses the whole consumer mortgage group: integrated disclosures, ability to repay, higher-priced loans, mortgage reporting, flood, fair lending. USDA defines its own qualified mortgage (not pinned). |
| Farmer Mac (Federal Agricultural Mortgage Corporation) | A secondary market. A lender sells eligible loans, or the guaranteed part of a USDA loan, to Farmer Mac. | The lender's duties are mostly contract: eligibility, underwriting standards, documents, representations and warranties. |

Farmer Mac itself is regulated by the Farm Credit Administration (12 CFR parts 650 to 655, not pinned). That is a different project. Keep it out unless the charter is about Farmer Mac as an institution.

## Strategy, most important first

### 1. Build in three layers

```mermaid
flowchart TB
  P["Program or investor layer<br/>USDA guarantee, Farmer Mac eligibility"]
  C["Product layer<br/>federal consumer and fair-lending rules"]
  I["Institution layer<br/>rules of the prudential regulator"]
  P --> C --> I
```

- **Institution layer.** The rules of the lender's prudential regulator. This layer changes when the lender type changes.
- **Product layer.** The federal consumer and fair-lending rules for the product. This layer gives the most reuse. Make it a separate release that more than one suite imports, not a copy. *(Inference.)*
- **Program layer.** The guarantee or investor rules.

### 2. Guidance can be a condition here

In our Farm Credit work, agency guidance was not law, so a rule that follows guidance became institution policy. **That rule is wrong for guarantee programs.** A USDA handbook, an administrative notice or a lender agreement can be a condition of the guarantee. Farmer Mac's guide is a contract. Breaking it can cost the lender its guarantee or force a repurchase. *(Inference. Confirm for each program from the pinned program rules.)*

Add two authority classes: **agency procedure** and **contract**. Add two results that differ from a regulatory failure: **guarantee at risk** and **not eligible for sale**. See the [result words](./templates/result-vocabulary.md).

### 3. Solve the source problems first

- **PDF sources.** USDA handbooks and notices are mostly PDF, and they change often. Our tools could not pin a PDF. Pin the original bytes, a fixed text extractor and the hash of the extracted text. Check quotes against the extracted text. *(Hypothesis.)*
- **Licensed or gated text.** A seller guide may be behind a login or under license. The operator supplies the bytes, the archive records the rights decision, and the release does not publish the text by default. The foundation contract already allows this. *(Hypothesis.)*
- **Large reference data.** County income limits and maps of eligible property areas are large published datasets. Keep each version as it was published, with a hash and its effective dates. The settings file selects the version. Do not copy a value from it by hand.
- **Frequent change.** Program notices change more often than regulations. Plan the release and replay rules (method, "After the first release") from the start.

### 4. Lead with the reviewer, not a new origination system

A guarantee is worth money only if the loss claim pays, often years later. A loan sold to Farmer Mac is worth money only if it does not come back. Both depend on a review of the file. So the first persona is a **claim or purchase reviewer**: "Will this file hold up when the guarantor or the buyer examines it?" That question is also the business case: guarantee value protected, not percent of rules covered. *(Inference.)*

### 5. Extend; do not rebuild

- **For a Farm Credit association,** add the program layer to the existing origination system: the guarantee request, the conditional commitment, the guarantee fee and the findings of the agency's automated underwriting system as a recorded fact.
- **For a bank,** build a new institution layer. Build a new origination system only after the reviewer and the audit, and only if the charter needs one.

### 6. Keep servicing out at first, and say what that costs

Guarantee programs reach into servicing, liquidation and the loss claim. Start with origination evidence, judged as a claim reviewer would see it. Write in the charter that servicing duties are out, and list the claim risks that this leaves open.

### 7. One case that joins all three

A good first story: a Farm Credit association makes a farm loan with a Farm Service Agency guarantee, then sells the guaranteed part to Farmer Mac. One file passes through three layers and three reviewers. Find one real difference between them, and resolve it with evidence.

### 8. People

- A strong model with web access leads the charter, the source pinning and the audits. Offline workers do the steps, as in the [method guide](./method.md).
- We acted as the institution and as counsel, decided from primary sources and labeled each answer "counsel must confirm". Do the same here.
- Program practice is less written down than consumer regulation. **Ask a practitioner of the program to review the charter early.** Ask the same person to review the first duty cards.

## Where to start

1. Fill the [charter](./templates/charter.md). Answer the first decision above.
2. Copy the domain-neutral parts of the foundation: the archive tools, the schemas, the result words and the audit brief. Do not copy the Farm Credit content. *(This copy is possible only after the rdd-foundation work ends.)*
3. Pin the program sources (phase 1 of the [method guide](./method.md)), including the PDF and licensed cases.
4. Write the duty cards for the program layer first. Reuse the product layer.
5. Build and audit the claim reviewer for the program layer before anything else.
