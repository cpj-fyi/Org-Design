# Org Design Skill for Claude Code

A Claude Code skill for organizational design analysis, diagnosis, and intervention planning.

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

## Installation

### For Claude Code Users

1. Clone this repo (or download the files):
   ```bash
   git clone https://github.com/cpj-fyi/Org-Design.git
   ```

2. Copy to your Claude Code skills directory:
   ```bash
   mkdir -p ~/.claude/skills/org-design
   cp -r Org-Design/* ~/.claude/skills/org-design/
   ```

3. The skill will automatically activate when you discuss org design topics with Claude Code.

### Directory Structure

```
~/.claude/skills/org-design/
├── SKILL.md                           # Main skill definition
└── references/
    ├── structural-patterns.md         # Team topologies, coordination, decisions
    └── diagnostic-patterns.md         # Common dysfunctions and fixes
```

## Usage Examples

Once installed, the skill activates automatically when relevant. Try prompts like:

- "We have three teams that constantly step on each other's toes. How should I think about this?"
- "My team is in too many meetings. What's usually causing that?"
- "I need to design a new team structure for a product org of 30 people"
- "Decisions take forever here. Help me diagnose why."
- "What's a good framework for thinking about reorgs?"

## What's Included

### Core Framework
- Two traditions of org design (structuralist + mutualist)
- Diagnostic questions for structure and dynamics
- Symptom-to-pattern mapping
- Intervention principles

### Reference Patterns
- **Structural Patterns**: Team topologies, coordination mechanisms, decision frameworks, role design
- **Diagnostic Patterns**: Accountability dysfunctions, coordination dysfunctions, decision dysfunctions, growth dysfunctions

## Contributing

Found a pattern that's missing? Have a better framework? PRs welcome.

## License

MIT — use freely, attribution appreciated.
