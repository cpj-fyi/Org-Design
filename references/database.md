# Compare designs against a versioned company model

Use Python 3.9+ with SQLite JSON functions. No packages or network calls. Run from the repository root. Use a new database in a private project directory. IDs are pseudonyms, not anonymization. The database includes compensation and every earlier version. Restrict access to the whole file, its journal and backups.

## Reproduce the example

```sh
python3 scripts/fieldwork.py relay.sqlite demo examples/field-service
python3 scripts/fieldwork.py relay.sqlite list
python3 scripts/fieldwork.py relay.sqlite show current
python3 scripts/fieldwork.py relay.sqlite diff current unit
```

The demonstration creates five versions. Use a fresh filename on each run. A failed constraint is a result to discuss. A bad join or cycle is an invalid model and blocks that version. Inspect the direction of every change in the diff. For a proposal built on another proposal, compare both with the original and with its immediate parent.

## Use a new company

1. Follow [Company model](company-model.md) to resolve vocabulary and permissions. Preserve raw extracts and source locators privately. Transform approved data into the exact [CSV headers and rules](../examples/field-service/raw/staff.csv) with a repeatable local mapping. Document scope and omissions. The input contract is deliberately narrow. Do not fabricate jobs to fit it. Omit jobs.csv to use the full workforce model alone. An empty service result means no service evidence. For another kind of work adapt the service view or analyze outcomes separately.
2. Staff has one primary reporting line, one root and one home per active person. Use one currency, positive FTE in hundredths up to 100 and whole annual loaded cost already adjusted for time. Unknown costs stop import. Worker aliases need the basis of a reviewed match. Every person's work must sum to contracted units. Split roles across work items. Rights use one named team each. Validate team spelling and source references against the glossary.
3. Jobs are a closed cohort, one row per job through completion with integer elapsed hours and binary eligible, ready and override indicators. The supplied view defines lateness as over 24 hours. Keep live, censored cases in a separate register. Never infer an effect from an unchanged historical view under a new design.
4. Rules specify minimum work and team units, fixed decision rights, maximum USD cost and direct reports. Use the local currency consistently if adapting the example. Encode other constraints as separate checks and name their reviewers. A clear result covers the encoded checks only.
5. Example commands for a new snapshot and two alternative designs follow. Use your own paths and version labels.

```sh
python3 scripts/fieldwork.py private.sqlite load april 2026-04-30 private/raw
python3 scripts/fieldwork.py private.sqlite branch april local private/local.json
python3 scripts/fieldwork.py private.sqlite branch april pool private/pool.json
python3 scripts/fieldwork.py private.sqlite diff local pool
```

A branch takes a reason and any of staff (partial edits keyed by person), rights (choice to team), work (replace a person's entire distribution), add (new person with all staff fields plus a separate work entry) or remove (list of IDs). Reassign reports and rights explicitly. A new hire is a planning assumption. Vacancies, matrix reporting, incentive rules and day-level schedules require separate evidence.

Use load with a fresh ID for later observations. A branch inherits its parent's as-of date. Never use a proposal as proof of implementation. A cross-date diff includes changes in jobs and constraints. Separate these from design changes.

## Inspect and audit

The CLI inserts versions without overwriting them. SQLite itself is writable. Preserve originals independently. The versions table records parent, as_of, reason, delta, snapshot and summary. The records table contains one row per version, object type and key with a JSON payload. Use a read-only connection for analysis.

```sql
SELECT version, region, SUM(late) AS misses, SUM(jobs) AS eligible
FROM service WHERE version='current' GROUP BY version,region;

SELECT object_id, json_extract(payload,'$.team') AS team
FROM records WHERE kind='rights' AND version='unit';
```

Before releasing an exhibit, reconcile roster headcount, FTE and actual payroll, then tie the service denominator back to the contract. Suppress individual rows. If the model passes and the roster cannot cover Wednesday, the option still fails.
