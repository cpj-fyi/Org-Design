---
name: org-design
description: Organizational design analysis, diagnosis, and intervention planning. Use when analyzing team structures, reporting relationships, coordination mechanisms, role clarity, decision rights, or organizational dysfunction. Covers both structuralist approaches (boxes, lines, formal architecture) and mutualist approaches (culture, relationships, development). Triggers on org charts, reorgs, team design, role definition, coordination problems, decision-making issues, or questions about how organizations should be structured.
---

# Organizational Design

## Workspace Structure

This skill is designed to work with a structured workspace. When starting an org design engagement, look for or help create this folder structure:

```
project-root/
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

### Folder Purposes

**benchmarks/** — External examples that inform the work. How other companies structured similar teams. Industry patterns. Academic research summaries. Reference these when generating options or evaluating tradeoffs.

**interview-notes/** — Raw notes from conversations with stakeholders. Name files by person (e.g., `sarah-chen.md`, `marcus-johnson.md`). Include their role, what they said about current state, pain points, and what good looks like to them. These are primary diagnostic data.

**identified-problems/** — Synthesized problems extracted from interviews and observation. Each file is one problem with its symptoms, evidence, and hypothesized root cause. Link back to interview notes as evidence. Problems may be incomplete—Claude helps identify gaps and suggests what else to investigate.

**role-definitions/** — Current role definitions or proposed new ones. Include accountabilities, decision rights, key collaborators, and success metrics. Use for gap analysis and redesign work.

**solutions/** — Candidate interventions being considered. Each file describes one option: what it is, what problem it addresses, tradeoffs, implementation requirements. Solutions should trace back to identified problems.

**outputs/** — What the team/org produces. Products, services, deliverables, artifacts. Understanding outputs helps design structure around value creation. Include volume, quality expectations, and who consumes each output.

**outcomes-data/** — Quantitative data in CSV format. Business metrics (revenue, velocity, quality), people analytics (turnover, engagement scores, tenure), operational data (cycle time, incidents). Used to validate diagnoses and measure intervention impact.

## Working With the Workspace

### Starting an Engagement

1. **Check for existing workspace** — Look for the folder structure above
2. **If empty or missing**, help create it and seed with templates
3. **If populated**, read key files to understand current state before advising

### Reading Order for Context

When orienting to an existing workspace:

1. `outputs/` — Understand what value this org creates
2. `interview-notes/` — Hear from stakeholders in their words
3. `identified-problems/` — See what's already been diagnosed
4. `role-definitions/` — Understand current structure
5. `solutions/` — See what's being considered
6. `benchmarks/` — Know what external patterns are in play
7. `outcomes-data/` — Ground everything in data

### Synthesizing Across Files

Key synthesis tasks:

- **Problem validation**: Do interview notes support identified problems? What's missing?
- **Solution fit**: Do proposed solutions address root causes of identified problems?
- **Benchmark relevance**: Which benchmarks apply to this context? Which don't?
- **Role gaps**: Do role definitions cover all outputs? Are there overlaps?
- **Data triangulation**: Do outcomes-data patterns match qualitative findings?

---

## Core Framework: Two Traditions

Org design draws from two traditions that are complementary, not competing:

**Structuralist** (the architecture): Reporting lines, team boundaries, role definitions, decision rights, information flows, coordination mechanisms. Answers "who reports to whom" and "who decides what."

**Mutualist** (the relationships): Culture, trust, psychological safety, team dynamics, development, how people actually work together. Answers "how do people collaborate" and "how do we grow."

Effective org design integrates both. Structure without culture creates bureaucracy. Culture without structure creates chaos.

## Diagnostic Questions

When analyzing an org problem, systematically consider:

### Structure
- Are accountabilities clear? Can people answer "who owns this?"
- Do decision rights match accountability? (Authority without responsibility or vice versa)
- Are there coordination gaps? (Work falling between teams)
- Are there coordination overloads? (Too many dependencies, too many meetings)
- Does span of control make sense? (Too flat = manager spread thin; too deep = slow decisions)
- Are there shadow structures? (Informal structures doing what formal structures should)

### Dynamics
- Is there psychological safety to surface problems?
- Are conflicts productive or destructive?
- Do teams have shared context or are they siloed?
- Is there trust between interdependent groups?
- Are there development paths for people?

### Symptoms to Patterns
Common symptoms and their typical root causes:

| Symptom | Likely Patterns |
|---------|-----------------|
| Decisions take forever | Unclear decision rights, too many stakeholders, missing RACI |
| Things fall through cracks | Accountability gaps, unclear ownership, poor handoff design |
| Constant firefighting | Insufficient capacity, poor prioritization mechanisms, missing escalation paths |
| Siloed teams | Missing coordination roles, no shared goals, communication structure gaps |
| Meeting overload | Compensation for unclear roles, missing async mechanisms, poor information flow |
| Talent leaving | Role ambiguity, no growth paths, accountability without authority |

## Intervention Principles

1. **Diagnose before prescribing** — Symptoms often point to different root causes. An org chart change won't fix a trust problem.

2. **Structure follows strategy** — Design the org to execute the strategy, not the other way around. Ask "what do we need to be great at?"

3. **Minimize coordination cost** — Group work that requires tight coordination. Separate work that can be independent. Reduce dependencies where possible.

4. **Design for the 80%** — Optimize for common cases. Handle exceptions through escalation, not structural complexity.

5. **Preserve optionality** — Reversible changes over irreversible. Pilot before scaling.

6. **Both/and over either/or** — Integrate structuralist and mutualist interventions. Changing boxes without changing behaviors rarely works.

## Common Patterns

For detailed pattern descriptions, see:
- [references/structural-patterns.md](references/structural-patterns.md) — Team topologies, coordination mechanisms, decision frameworks
- [references/diagnostic-patterns.md](references/diagnostic-patterns.md) — Common dysfunctions and their signatures

## Analysis Template

When asked to analyze an org situation:

1. **Clarify the presenting problem** — What symptom prompted this? What's the impact?
2. **Map the current state** — Structure, key roles, decision flows, dependencies
3. **Identify root causes** — Use diagnostic questions above; distinguish structure vs dynamics issues
4. **Generate options** — Multiple interventions, ranging conservative to transformative
5. **Evaluate tradeoffs** — Each option's benefits, risks, reversibility, implementation cost
6. **Recommend with rationale** — Clear recommendation tied to diagnosis

### Workspace-Informed Analysis

When a workspace exists, enhance the template:

1. **Clarify the presenting problem** — Check `identified-problems/` for existing diagnosis
2. **Map the current state** — Read `role-definitions/` and `outputs/`; synthesize `interview-notes/`
3. **Identify root causes** — Cross-reference `interview-notes/` with `outcomes-data/`
4. **Generate options** — Draw from `benchmarks/`; check `solutions/` for options already considered
5. **Evaluate tradeoffs** — Use `outcomes-data/` to quantify impact where possible
6. **Recommend with rationale** — Trace recommendation to specific evidence in workspace files

## Output Formats

Adapt output to the request:

- **Quick diagnosis**: 2-3 paragraphs identifying likely root causes
- **Options memo**: Problem statement, 3 options with tradeoffs, recommendation
- **Detailed analysis**: Full template above, may include diagrams (Mermaid)
- **Workshop design**: Facilitation plan for org design sessions
- **Workspace files**: Create/update files in the appropriate folders

### Creating Workspace Files

When creating files for the workspace:

**Problem files** (`identified-problems/`):
```markdown
# [Problem Name]

## Symptoms
- What people are experiencing

## Evidence
- Links to interview notes, data points

## Hypothesized Root Cause
- Structural or dynamic issue driving this

## Impact
- What this costs the org

## Related Problems
- Links to other problem files if connected
```

**Solution files** (`solutions/`):
```markdown
# [Solution Name]

## Summary
One paragraph description

## Addresses
- Links to problem files this solves

## How It Works
Detailed description

## Tradeoffs
| Benefit | Risk |
|---------|------|
| ... | ... |

## Implementation Requirements
What it takes to execute

## Reversibility
How easy to undo if it doesn't work
```

**Role definition files** (`role-definitions/`):
```markdown
# [Role Title]

## Purpose
Why this role exists

## Accountabilities
- What outcomes this role owns

## Decision Rights
- What this role decides unilaterally
- What requires consultation
- What requires escalation

## Key Collaborators
- Who this role works closely with

## Success Metrics
- How we know this role is working
```

**Output files** (`outputs/`):
```markdown
# [Output Name]

## Description
What this deliverable/artifact/service is

## Consumers
Who uses this output and for what

## Quality Expectations
What "good" looks like

## Volume/Frequency
How often, how much

## Current Owners
Who produces this today
```

**Benchmark files** (`benchmarks/`):
```markdown
# [Company/Pattern Name]

## Context
Size, industry, stage relevant to comparison

## Structure
How they organized

## What Worked
Benefits they saw

## What Didn't
Problems or limitations

## Applicability
When this pattern fits; when it doesn't
```

**Interview notes** (`interview-notes/`):
```markdown
# [Person Name]

## Role
Their title and responsibilities

## Date
When the conversation happened

## Current State
How they describe how things work now

## Pain Points
What frustrates them, what's broken

## What Good Looks Like
Their vision of success

## Key Quotes
Verbatim statements worth preserving

## Follow-up Questions
Things to clarify or dig into
```

## Mermaid Diagrams

For org structure visualization, use Mermaid flowcharts:

```mermaid
flowchart TB
    subgraph "Product"
        PM[Product Manager]
        D1[Designer]
        E1[Engineers]
    end
    subgraph "Platform"
        EM[Eng Manager]
        E2[Engineers]
    end
    PM --> D1
    PM --> E1
    EM --> E2
    E1 -.->|depends on| E2
```

Use solid lines for reporting, dashed for dependencies/coordination.
