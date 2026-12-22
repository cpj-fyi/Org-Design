# Two readings of the same repair

Use [the packet](brief.md). Before looking at the proposed answer, ask a dispatcher and a regional lead separately to write the earliest moment when job 01 could have gone differently. Give each the same records. The following is an analyst's rehearsal. No employees were interviewed for it.

## Inside the shift

East asks for an immediate trip. Parts are ready. Dispatch combines the visit with another. The repair takes 31 hours. East can ask again, but has no right to prevent the combination. Nobody has supplied the planned drive time or the time at which Dispatch intervened. We cannot yet tell whether a different sequence would have saved the deadline.

**The question for the dispatcher** is which other promise an immediate trip would have displaced. **The question for East** is what evidence would have justified paying the extra miles. If neither can identify a displaced visit or an actual limit, look closely at the incentive.

## Before the shift

One organization gave East responsibility for a deadline and another team control of the inputs. It also rewards the second team for economizing. March's trials preserved that arrangement. The two teams have more than a communication problem.

One useful central decision survives. When both regions need the spare, neither can fairly allocate it alone. Dispatch knows the two outstanding promises and can bind both regions. It should settle that collision, publish the reason and leave ordinary local sequencing alone. Revisit this power if reliable capacity reservations make case-by-case arbitration unnecessary.

## Change one fact

Assume the director protects the scheduler's time, gives East control of the existing mileage envelope, removes the veto and confirms the change to the bonus. Leave the scheduler reporting to Dispatch. What would a reporting change now buy?

A comparison of current, rule, written and unit isolates those differences. Run after the [database demonstration](../../references/database.md) on a fresh database.

```sh
python3 scripts/fieldwork.py relay.sqlite branch rule written examples/field-service/options/written.json
python3 scripts/fieldwork.py relay.sqlite diff written unit
```

The two options have identical modeled authority, work allocation and cost. Only 05's home team and manager differ in the staff record. The database cannot confirm calendar protection or compensation changes. Verify those separately. Under the new assumptions keep the reporting line. Inspect whether another manager can still pull the scheduler away when the day gets busy.

## Improve the part that already fits

Keep the shared backup. Run a collision with 05 absent. Ask 06 to distinguish an ordinary trip from an overflow claim and apply the tie rule. Measure how long it takes to find the two deadlines and who calls the waiting customer. If the rule works but the record is slow, put the deadlines together in the existing dispatch view. Repeat with another operator before adding a meeting.

## Present it twice

For a sponsor, put the two feasible options on one page and highlight the one different row. Ask who will guarantee the protected time. For the operating teams, stop at the request for an immediate trip. Let them predict what each party may do, then reveal the actual dispatch record. The disagreement determines which clause to rewrite.
