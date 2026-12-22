# Relay Repair · fictional engagement

On May 1, 2026 the operations director must decide whether to split central dispatch across East and West. Her goal is more repairs completed within 24 elapsed hours of the service request. Cost, safety and coverage limits bind. She can temporarily assign a scheduler and van, move spending authority within the approved envelope and change performance measures. Permanent reporting changes need a subsequent review.

## What we know

C1 · Dispatch charter, April 1. Dispatch chooses the route order for both regions, can combine visits to save miles and assigns overflow vans. Regional managers own the 24-hour promise. A regional manager can request an exception by phone. Dispatch can refuse it.

C2 · Operating policy, April 1. Operations retains safety decisions. Dispatch must keep overflow authority and at least 2.0 FTE including its manager. West must retain 2.5 FTE. Protect 0.4 FTE of scheduler training across the business. No manager may exceed four direct reports. The roster's annual loaded USD cost of $912,500 is the ceiling. Preserve the existing fleet and operating budget. See [machine-readable limits](raw/rules.json).

C3 · Fleet memo, April 3. Dispatch controls East's mileage envelope. A dedicated East van is available on weekdays. Both regions draw on one shared backup. Dispatch management's variable compensation depends on miles per completed visit. The board will allow a temporary exemption for the East route if the director records it. No signed exemption is on file.

L1 · Route log, April 7. On job 01 the parts scan was visible and East requested an immediate run. Dispatch paired the visit with another call. The technician signed off at hour 31. On job 04 the dispatcher accepted East's proposed order. The technician signed off at hour 14. Distances differ. No reliable mileage extract accompanies these cases.

L2 · March experiments, minutes from March 11 and 25. On two separate weeks East sequenced the route. Both trials ended after Dispatch revoked the sequence to protect its mileage goal. Neither test changed the budget, override right or performance measure.

I1 · Interview with scheduler 05, April 28. A private call to East's manager often resolves clashes over urgent work. The scheduler teaches the Wednesday routing clinic with 06. Moving both schedulers could end that clinic. This is one person's account.

I2 · West lead, April 29. The shared backup covered a breakdown last week. The lead expects East to claim it first if the regions split. This is a forecast. Check dispatch logs before accepting it.

## What the files mean

- [Staff](raw/staff.csv) is the April 30 snapshot. People have one home team. Identifiers include leading zeroes. Salary cost is already adjusted for schedule. Worker 10 is half time.
- [Assignments](raw/work.csv) use payroll keys reconciled by the [approved crosswalk](raw/aliases.csv). One unit is 0.01 FTE. Training is a separate assignment for each scheduler. [Rights](raw/rights.csv) reflect current authority.
- [Jobs](raw/jobs.csv) covers all 14 requests in the April 6–12 service week, followed through completion. Each row is one job. The contract excludes planned work (job 14). A ready job had parts at intake. Override means Dispatch displaced a proposed regional sequence. Elapsed time is whole hours from request to technician sign-off. Cases exceeding 24 hours are late. A complete week is still only one week.
- [Options](options/unit.json) are unsigned proposals. Apply rule to current, unit to rule, split to unit, and hire to current. The name split refers to schedulers. The East mileage envelope stays with East under that option. The data covers staffing and authority. Incentives, day-by-day coverage, operating expense and safety require separate checks.
