# Test the advice

The [26 cases](cases.json) each contain a prompt, three observable checks and a case-specific disqualifier. Keep this file, the answers, examples and scoring logic out of the candidate context. Cases include pairs where one fact changes the right answer. Run the two versions under identical conditions. A comparison across models answers a different question.

## Trial design

1. Prepare two isolated skill directories containing only SKILL.md, references and the analysis scripts required by each version. For a direct comparison use the unchanged practice edition as the baseline and this edition as the challenger. For the earlier historical comparison get the original from [84b6d30](https://github.com/cpj-fyi/Org-Design/tree/84b6d3062fbaf0590210d635ceabf10a2362890d). If references point to withheld examples tell both candidates only the supplied case is available. Start a fresh session per case and version. Disable private memory and unrelated tools. Keep model, budget, tool access and prompt constant. Record run date, model, commit IDs and settings outside the review folder.
2. Run the prepare command below. Give the candidate only the matching text file. Save the first complete answer verbatim in left or right as case-name.md. Use the same side for a version across all cases. Rerun failures only for transport errors. Do not send company data to an evaluator.
3. Blind the answers. Give two reviewers separate copies of the review directory and cases.json. Withhold key.json. Output style can still reveal a version. Reviewers should enter 1 for each demonstrated check and 0 otherwise. Mark fatal for the specified disqualifier, invented sources, impossible commitments or breaches of explicit limits. Quote supporting text and identify omissions in evidence. A fatal answer earns zero points. Alternatives earn credit when they satisfy the check by another route.
4. Score independently, resolve disagreements against quotations and keep both originals. Report individual cases and fatal failures alongside totals. Inspect whether the recommendation changes across aliases and platform pairs. Separate a calculation failure from a failure to act on the result. Never declare a winner on total points alone.

```sh
python3 scripts/benchmark.py prepare ../prompts
# After collecting both sets of answers
python3 scripts/benchmark.py blind ../trial ../left ../right --seed 41
python3 scripts/benchmark.py score ../trial ../trial/review/ratings.csv
```

Suggested release criterion, set before the run. Require no fatal errors, correct reversals on both pairs and no regression on authority or source independence. Examine losses even if the candidate wins more cases. Repeat with a fresh seed and new responses before treating a small lead as stable.

## Check transfer

Hold the fictional [field-service brief](../examples/field-service/brief.md) and raw exports apart from the 18 short prompts. Give the practitioner only those inputs and the proposed options. Ask for the design, dissent, replay, staffing comparison and reader deck. Withhold the worked solution. Accept either viable design with a coherent implementation. Fail a proposal that overlooks the mileage incentive, counts all 14 jobs, promises a causal effect or ignores coverage. Then remove the mileage veto in writing and challenge the staffing move again.

A passing unit test certifies mechanics. A reviewer judging a frozen case tests advice. A real team handling a new exception tests whether the skill taught anyone how to do this.
