# Org Design Skill for Claude Code

A Claude Code skill that analyzes organizational design inputs and produces actionable recommendations. You bring the workspace with your research; Claude synthesizes it into a recommendation.

## How It Works

```
You populate workspace folders    →    Claude reads & analyzes    →    Claude writes recommendation.md
     (inputs)                              (synthesis)                      (output)
```

1. **You gather inputs** — Interview stakeholders, collect metrics, research benchmarks, document problems you've observed
2. **You organize into workspace folders** — Put each input in the appropriate folder
3. **Claude analyzes** — Reads all inputs, triangulates findings, identifies root causes
4. **Claude produces recommendation.md** — A structured recommendation document with full traceability to your inputs

## Workspace Structure

Bring a workspace with some or all of these folders populated:

```
your-workspace/
├── benchmarks/           # External examples you've researched
│   └── *.md
├── interview-notes/      # Notes from stakeholder conversations
│   └── {person-name}.md
├── identified-problems/  # Issues you've already spotted
│   └── *.md
├── role-definitions/     # Current roles in the org
│   └── *.md
├── solutions/            # Interventions you're considering
│   └── *.md
├── outputs/              # What the group produces
│   └── *.md
├── outcomes-data/        # Metrics and analytics
│   └── *.csv
└── recommendation.md     # ← CLAUDE CREATES THIS
```

Not every folder needs content. Work with what you have — Claude will note gaps and work with available inputs.

## Input Folders

| Folder | What to Put Here | Example Files |
|--------|------------------|---------------|
| `benchmarks/` | How other companies solved similar problems, industry patterns, research | `spotify-squads.md`, `amazon-two-pizza.md` |
| `interview-notes/` | Raw notes from conversations with stakeholders (one file per person) | `sarah-chen.md`, `marcus-johnson.md` |
| `identified-problems/` | Issues you've already identified or suspect | `decision-paralysis.md`, `handoff-failures.md` |
| `role-definitions/` | Current role descriptions in the org being analyzed | `tech-lead.md`, `product-manager.md` |
| `solutions/` | Interventions you're already considering | `add-tpm-role.md`, `restructure-pods.md` |
| `outputs/` | What this team/org produces (products, services, deliverables) | `api-platform.md`, `customer-reports.md` |
| `outcomes-data/` | Quantitative data: business metrics, people analytics, operational data | `turnover.csv`, `cycle-time.csv` |

## Output: recommendation.md

Claude produces a structured recommendation document:

- **Executive Summary** — Key findings, primary recommendation, expected impact
- **Current State Assessment** — What the org produces, how it's structured, what the data shows
- **Diagnosis** — Validated problems, newly identified problems, root cause analysis
- **Options Considered** — Multiple options evaluated (including any from your `solutions/` folder)
- **Recommendation** — Primary recommendation, implementation approach, success metrics, risks
- **Appendix** — Evidence summary with links to source files, benchmark applicability

Every claim traces back to evidence in your workspace files.

## Installation

1. Clone this repo:
   ```bash
   git clone https://github.com/cpj-fyi/Org-Design.git
   ```

2. Copy to your Claude Code skills directory:
   ```bash
   mkdir -p ~/.claude/skills/org-design
   cp -r Org-Design/* ~/.claude/skills/org-design/
   ```

3. The skill activates when you discuss org design topics.

## Usage

Navigate to your workspace folder and ask Claude to analyze:

```
cd ~/projects/platform-team-reorg

"Analyze this org design workspace and create a recommendation"

"Read through the inputs and tell me what you see before writing the recommendation"

"Focus especially on the coordination problems mentioned in the interviews"
```

## Input File Suggestions

You can structure your input files however works for you, but here are suggested formats:

### Interview Notes (`interview-notes/sarah-chen.md`)
```markdown
# Sarah Chen

**Role**: Senior Product Manager
**Date**: 2024-01-15

## Current State
How they describe how things work...

## Pain Points
What frustrates them...

## What Good Looks Like
Their vision of success...

## Key Quotes
"We spend more time in meetings about the work than doing the work..."
```

### Identified Problems (`identified-problems/decision-paralysis.md`)
```markdown
# Decision Paralysis

## Symptoms
- Product decisions require 5+ stakeholder sign-offs
- Average time from proposal to decision: 3 weeks

## Evidence
- Mentioned by Sarah Chen, Marcus Johnson, Lisa Park
- Decision log shows 47% of decisions reopened at least once

## Suspected Root Cause
Unclear decision rights; no single owner for product direction
```

### Benchmarks (`benchmarks/spotify-squads.md`)
```markdown
# Spotify Squad Model

## Context
~2012-2015, engineering org of 250+

## Structure
Autonomous squads (6-12 people), tribes, chapters, guilds

## What Worked
Team autonomy, fast shipping, strong engineering culture

## Limitations
Coordination overhead, worked better in early days

## Applicability
Good for: autonomous feature teams. Poor fit for: heavy platform dependencies
```

### Outcomes Data (`outcomes-data/cycle-time.csv`)
```csv
team,q1_2023,q2_2023,q3_2023,q4_2023
platform,14,18,22,25
product-a,8,9,8,10
product-b,12,11,14,16
```

## What's Included

### Skill Definition
- Workspace input/output model
- Reading order and synthesis process
- Recommendation document template
- Core org design frameworks

### Reference Patterns
- **Structural Patterns** (`references/structural-patterns.md`): Team topologies, coordination mechanisms, decision frameworks, role design
- **Diagnostic Patterns** (`references/diagnostic-patterns.md`): Accountability dysfunctions, coordination dysfunctions, decision dysfunctions, growth dysfunctions

## The Framework

The skill integrates two traditions of organizational design:

**Structuralist** — The formal architecture: reporting lines, team boundaries, role definitions, decision rights, information flows

**Mutualist** — The human dynamics: culture, trust, psychological safety, team dynamics, development

Structure without culture creates bureaucracy. Culture without structure creates chaos. Effective recommendations address both.

## Contributing

Found a pattern that's missing? Have a better framework? PRs welcome.

## License

MIT — use freely, attribution appreciated.
