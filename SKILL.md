---
name: org-design
description: Organizational design analysis, diagnosis, and intervention planning. Use when analyzing team structures, reporting relationships, coordination mechanisms, role clarity, decision rights, or organizational dysfunction. Covers both structuralist approaches (boxes, lines, formal architecture) and mutualist approaches (culture, relationships, development). Triggers on org charts, reorgs, team design, role definition, coordination problems, decision-making issues, or questions about how organizations should be structured.
---

# Organizational Design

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

## Output Formats

Adapt output to the request:

- **Quick diagnosis**: 2-3 paragraphs identifying likely root causes
- **Options memo**: Problem statement, 3 options with tradeoffs, recommendation
- **Detailed analysis**: Full template above, may include diagrams (Mermaid)
- **Workshop design**: Facilitation plan for org design sessions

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
