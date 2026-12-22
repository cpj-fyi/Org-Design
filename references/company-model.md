# Build a company model for one decision

An ontology is an agreement about what things mean and how they relate. Start with the join that could change the answer. If Finance counts paid refunds and Service counts closed tickets, one refund can have several tickets and a closed ticket can have no payment. Count at the grain of the promise.

## From exports to evidence

1. Inventory authorized sources. Record owner, extract date, effective period, row meaning, key, coverage and exclusions. Freeze a read-only snapshot. Use dated local tables for repeated work. Keep identifiers and raw notes out of distributable output.
2. Write the glossary in the company's words. For each term give its definition, an example, a near miss and who can settle a dispute. Keep source IDs alongside stable local IDs. Record alias candidates as same, related, different or unresolved with basis, reviewer and date. A language model may propose a match. Confirm with an authoritative key or a human. Keep unresolved rows in an exceptions table.
3. Map only the objects needed. A small case can use the table below on paper. For larger cases import CSVs into a local database with one table per relation, effective dates and source locators on each row. Keep a repeatable import and the queries with the brief.
4. Check uniqueness, missing keys, dates, overlapping assignments, vacant roles, reporting cycles and cross-boundary managers. Count rows, distinct IDs, money and allocation before and after each join. Aggregate many-side tables first. Reconcile totals to their owners. Report unmatched records and whether they could reverse the finding.
5. Freeze an as-of version and change it through explicit proposals. Apply each option to the same baseline. Log accepted changes with date, approver, scope and superseded rule. Verify subsequent activity and effects separately. Rerun affected comparisons when the baseline changes.

| Relationship | Evidence to prefer | Common mistake |
|---|---|---|
| Person fills role on team for period | Staffing record plus local confirmation | Counting three roles as three people |
| Person reports to manager, belongs to job family, allocates time to roadmap work | Dated roster and assignments | Assuming a reporting move changes the work |
| Team promises output to customer and depends on another team | Charter, case history, service agreement | Substituting a department name for a service |
| Role or team holds a recurring decision right under conditions | Current authorized rule | Treating a past exception as permission |
| Someone chose, someone executed, a result followed | Decision log, transaction, measure | Equating approval with delivery or causal impact |
| People rely on a relationship to get exceptions through | Corroborated accounts or observed cases | Inferring influence from message volume |

For a disputed claim, retain both readings, sources, date, confidence rationale, discriminating check and affected option. Show the range under each interpretation when possible.

## A join worth checking

Suppose tickets and payments both carry return_id. First check duplicate ticket and payment IDs, null keys, unmatched returns on both sides and payment reversals. For a cohort of distinct eligible returns, this counts how many have at least one settled payment.

```sql
WITH cohort AS (
  SELECT DISTINCT return_id FROM tickets WHERE eligible = 1 AND return_id IS NOT NULL
), paid AS (
  SELECT DISTINCT return_id FROM payments WHERE status = 'settled'
)
SELECT COUNT(*) AS eligible_returns, COUNT(p.return_id) AS ever_settled
FROM cohort c LEFT JOIN paid p ON c.return_id = p.return_id;
```

An ever-settled payment could have been reversed. For net refunds reconcile the signed ledger through the cutoff. For cycle time specify both event timestamps and how still-open cases enter the denominator.

## Optional fixed-roster calculator

From the skill directory run `python3 scripts/compare.py examples/returns/model.json`. Use Python 3.9+ and a private copy of the [example input](../examples/returns/model.json) for your own data. Output includes individual IDs and changes. Restrict access.

- One record per full-time person, one home team, one direct manager ID or null for each in-scope root. Root depth is one. Review all roots. Direct reports omit zeroes. Work is a complete allocation in positive whole percentages. Use explicit unallocated time where known. Annual loaded costs are whole units in one currency. A null cost makes the total unknown.
- Each right has one deciding team represented on the roster. Keep the precise scope, exceptions and other DICE assignments in the accompanying charter. Source and proposal IDs point into the evidence log. Validate them there. Check team names against the glossary.
- Options replace team, manager, entire work allocation or deciding team. Costs and headcount stay fixed by construction. Check local constraints against results. Do not infer speed, savings or feasibility from a reporting change.
- For mixed schedules, vacancies, hiring, shared authority or external deciders use the richer tables above. Sum contracted FTE times allocation by work item. Count distinct active people separately. Never force unresolved data into the calculator. Without a runtime, show the formulas and mark any unverified results.
