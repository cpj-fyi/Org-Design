# Org Design Skill for Claude Code

A Claude Code skill for organizational design analysis, diagnosis, and intervention planning. Works with a structured workspace to help you systematically analyze team structures, diagnose dysfunction, and design interventions.

## What This Skill Does

When activated, this skill helps Claude analyze and advise on:

- **Team structures** — reporting relationships, team boundaries, span of control
- **Coordination mechanisms** — how teams work together, handoff design, dependency management
- **Decision rights** — who decides what, RACI frameworks, escalation paths
- **Role clarity** — accountability gaps/overlaps, authority matching
- **Organizational dysfunction** — diagnosing root causes of common problems

The skill integrates two complementary traditions:
- **Structuralist**: The formal architecture (boxes, lines, decision rights)
- **Mutualist**: The human dynamics (culture, trust, relationships, development)

## The Workspace Approach

This skill is designed to work with a structured folder system that organizes your org design work. Think of it as a case file for your organizational analysis.

### Workspace Structure

```
your-project/
├── benchmarks/           # External examples and case studies
│   └── *.md             # Each benchmark in its own file
├── interview-notes/      # Stakeholder interviews
│   └── {person-name}.md # One file per person interviewed
├── identified-problems/  # Diagnosed issues
│   └── *.md             # Each problem in its own file
├── role-definitions/     # Current or proposed roles
│   └── *.md             # Each role in its own file
├── solutions/            # Interventions under consideration
│   └── *.md             # Each solution in its own file
├── outputs/              # What the group produces
│   └── *.md             # Deliverables, artifacts, services
└── outcomes-data/        # Quantitative data
    └── *.csv            # Business metrics, people analytics
```

### Why This Structure?

**Separation of concerns.** Interview notes are raw data. Identified problems are synthesized insights. Solutions are proposed interventions. Keeping them separate lets Claude (and you) reason clearly about what you know vs. what you've concluded vs. what you're considering.

**Traceability.** Solutions link back to problems. Problems link back to interview evidence. This creates an audit trail for your recommendations.

**Iteration.** As you learn more, you add files. Problems get refined. Solutions evolve. The workspace grows with your understanding.

**Collaboration.** Share the workspace with others. They can see your evidence, challenge your diagnoses, propose alternatives.

### Folder Details

| Folder | Purpose | Example Files |
|--------|---------|---------------|
| `benchmarks/` | External patterns and case studies to draw from | `spotify-squad-model.md`, `amazon-two-pizza-teams.md` |
| `interview-notes/` | Raw notes from stakeholder conversations | `sarah-chen-pm.md`, `marcus-johnson-eng-lead.md` |
| `identified-problems/` | Synthesized issues with evidence and root causes | `unclear-decision-rights.md`, `handoff-failures.md` |
| `role-definitions/` | Current or proposed role descriptions | `tech-lead.md`, `product-manager.md` |
| `solutions/` | Candidate interventions being evaluated | `add-tpm-role.md`, `restructure-to-pods.md` |
| `outputs/` | What the team/org produces | `api-endpoints.md`, `customer-reports.md` |
| `outcomes-data/` | Quantitative metrics (CSV format) | `turnover-by-team.csv`, `cycle-time.csv` |

## Installation

### For Claude Code Users

1. Clone this repo:
   ```bash
   git clone https://github.com/cpj-fyi/Org-Design.git
   ```

2. Copy to your Claude Code skills directory:
   ```bash
   mkdir -p ~/.claude/skills/org-design
   cp -r Org-Design/* ~/.claude/skills/org-design/
   ```

3. The skill activates automatically when you discuss org design topics.

### Skill Directory Structure

```
~/.claude/skills/org-design/
├── SKILL.md                           # Main skill definition
└── references/
    ├── structural-patterns.md         # Team topologies, coordination, decisions
    └── diagnostic-patterns.md         # Common dysfunctions and fixes
```

## Getting Started

### Option 1: Start Fresh

Ask Claude to help set up a workspace:

> "I need to analyze my platform engineering org. Help me set up an org design workspace."

Claude will create the folder structure and can guide you through what to capture.

### Option 2: Add to Existing Work

If you already have notes and documents, ask Claude to help organize them:

> "I have interview notes in this folder. Help me structure them for org design analysis."

### Option 3: Quick Diagnosis

You don't need a full workspace for quick questions. The skill works with or without the workspace:

> "Decisions take forever in my org. What's usually causing that?"

The workspace becomes valuable when you're doing deeper, sustained analysis.

## Usage Examples

### Workspace-Based Analysis

```
"Read through the interview notes and identify common themes"

"Based on the identified problems, what solutions should we consider?"

"Does the turnover data in outcomes-data/ support the hypothesis in identified-problems/accountability-gaps.md?"

"Create a problem file for what I'm seeing with the platform team"

"How does our situation compare to the Spotify model in benchmarks?"
```

### General Org Design Questions

```
"We have three teams that constantly step on each other's toes. How should I think about this?"

"My team is in too many meetings. What's usually causing that?"

"I need to design a new team structure for a product org of 30 people"

"What's a good framework for thinking about reorgs?"

"Help me write a RACI for our release process"
```

## What's Included

### Core Framework
- **Two traditions** — Structuralist (architecture) + Mutualist (dynamics)
- **Diagnostic questions** — Systematic prompts for structure and dynamics issues
- **Symptom-to-pattern mapping** — Common problems and their root causes
- **Intervention principles** — Guidelines for designing changes

### Reference Patterns
- **Structural Patterns**: Team topologies (stream-aligned, platform, enabling, complicated-subsystem), coordination mechanisms (lightweight to heavy), decision frameworks (RACI, decision rights matrix), role design patterns
- **Diagnostic Patterns**: Accountability dysfunctions, coordination dysfunctions, decision dysfunctions, growth dysfunctions — each with signatures and fixes

### File Templates
The skill includes templates for all workspace file types, so Claude can create properly structured:
- Problem definitions with evidence and root cause analysis
- Solution proposals with tradeoffs and implementation requirements
- Role definitions with accountabilities and decision rights
- Interview notes with structured sections
- Benchmark summaries with applicability guidance

## Workflow Example

Here's how a typical engagement might flow:

1. **Setup** — Create workspace, define what org/team you're analyzing
2. **Discovery** — Conduct interviews, capture in `interview-notes/`
3. **Synthesis** — Extract problems to `identified-problems/`, linking to evidence
4. **Research** — Add relevant benchmarks to `benchmarks/`
5. **Data** — Gather metrics into `outcomes-data/` CSVs
6. **Options** — Develop candidate solutions in `solutions/`
7. **Recommendation** — Synthesize findings into recommendation tied to evidence

Claude can help at every stage — from structuring interview questions to synthesizing across all your files to evaluating solution tradeoffs.

## Tips

- **One file per thing.** One problem per file. One solution per file. One person's interview per file. This keeps things modular.
- **Link across files.** Reference `../interview-notes/sarah-chen.md` when citing evidence. This creates traceability.
- **Don't aim for completeness.** Start with what you know. Claude helps identify gaps.
- **Iterate.** Problems get refined. Solutions evolve. The workspace is living documentation.

## Contributing

Found a pattern that's missing? Have a better framework? PRs welcome.

Ideas for contributions:
- New diagnostic patterns
- Industry-specific benchmarks
- Additional structural patterns
- Improved templates

## License

MIT — use freely, attribution appreciated.
