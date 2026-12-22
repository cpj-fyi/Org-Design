# Org design

Help people get better at organizing themselves. Understand what they’re trying to accomplish, how they’ve arranged their work, and what they might want to do that they can’t do today. Leave them better equipped to recognize when those arrangements need to change, and able to change them.

This skill helps a team lead or an org designer investigate how work moves, compare ways to organize it and make the case for a change. It works with a conversation, a folder of research or company exports. No database, paid data service or multi-agent setup required.

## Learn the method

Use the [field guide](references/field-guide.md) to study a success, a setback or a proposed service. Read [the replay](examples/field-service/replay.md) to see how a recommendation changes when a single assumption changes. Use [Show the work](references/show-the-work.md) to present the same evidence to a sponsor or a team. The [writing index](references/writing-index.md) links back to the published archive.

## Follow a design decision from evidence to the meeting

Start with [Relay Repair](examples/field-service/brief.md). Two regions promise repairs within 24 hours. Dispatch gets paid to save miles. Before reading the answer, decide who should control tomorrow’s van.

1. Examine the raw exports and the [ten design opinions](references/judgment.md). Which opinion favors a common service? Which would put a scheduler in the region?
2. Follow the [database guide](references/database.md) to compare four proposals against one April roster. Try removing a constraint and rerun the comparison.
3. Read the [recommendation](examples/field-service/recommendation.md) and open [decision.html](examples/field-service/decision.html) locally. Choose Present to reduce detail. The arrow keys advance and Escape returns to reading.
4. Change the premise. Suppose Dispatch gives East a binding right to schedule its van, protects the scheduler’s time and drops the mileage veto. What would moving the reporting line still accomplish?

The [evaluation kit](evals/README.md) sets up a blind, paired comparison across 26 short cases. The [project record](references/project.md) shows how to handle changing evidence and decisions.

## Try it in ten minutes

Give your assistant [the skill](SKILL.md) and [this fictional case](examples/returns/evidence.md). For a blind run, keep the worked answer outside the assistant's context.

> Our director wants to move an analyst to Service. Reconstruct the last two refunds. Tell me what the move would fix, what it would break and what you'd do on Monday.

Compare the answer with [the recommendation](examples/returns/recommendation.md). Look especially at why one ticket could be closed while the customer was still waiting, and what happened to audit capacity. Then try changing the audit floor. Which part of the argument survives?

## Use it on your own work

Keep real work in a separate, approved workspace. The examples here are fictional. Remove identifying details before sharing examples. Never commit employee records, client material or generated recommendations.

### ChatGPT and Claude

For a quick start in either chat, attach [SKILL.md](SKILL.md) or paste its contents. Try this prompt.

> Use the attached org-design instructions. We can now deliver every weekday and want to add Saturdays. Help us decide what has to change. Work from this message alone, label assumptions and answer here.

For the full method, use the same skill folder in both products. From a clean checkout, run `python3 scripts/package.py` to build `dist/org-design.zip` and `dist/org-design-chat.md`. The ZIP keeps the skill, supporting references, two calculators and fictional examples together. The Markdown edition gathers the instructions and guidance into one file for chats without skill installation. Review the files before uploading.

- **[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)** — If uploads are enabled, open Skills, choose Add and upload the skill from your computer. Otherwise attach the Markdown edition to a chat and ask ChatGPT to use it.
- **[Claude](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)** — If custom skills are enabled, upload the ZIP in Skills and enable it. Otherwise attach the same Markdown edition and ask Claude to use it.
- **Local agents** — Extract the folder into the agent’s skills directory. The entry point is `org-design/SKILL.md`. Keep resources beside it. A GitHub source archive uses a different folder name.

Test both with the prompt above. Look for a concrete Saturday job, an assumption to check and a way for the weekend crew to revise the arrangement. No incident report, code execution or disk access should be necessary.

### Other prompts

- **Start small.** “My team needs three approvals to change a price. Help me investigate the last one. Ask one question at a time.”
- **Compare designs.** “Use this roster, roadmap and decision log. What changes if each region owns its targets but pricing stays central? Show me which numbers you can't reconcile.”
- **Redesign for AI.** “If a model drafts every claim response, who handles exceptions, what do we stop doing and how do junior staff learn?”
- **Make the case.** “Build the reader deck for the COO, then the live version for a ten-minute decision. Show the strongest argument against us.”

Existing workspaces with outputs/, outcomes-data/, interview-notes/, role-definitions/, identified-problems/, solutions/ and benchmarks/ still work. Ask for a full analysis to get recommendation.md. Every folder is optional.

## Check the numbers

From this repository, with Python 3.9+ and no dependencies, run

```sh
python3 scripts/compare.py examples/returns/model.json
python3 -m unittest discover -s tests -v
```

The [company model guide](references/company-model.md) explains reconciliation and the limits of the fixed-roster calculator. The [design guide](references/design-moves.md) covers decision rights, competing priorities and transition rehearsals. The [deck guide](references/executive-argument.md) includes a worked storyline. Use the [practice cases](tests/practice.md) to evaluate judgment separately from arithmetic.

## License

MIT
