---
name: docs-to-skills
description: "Convert professional documents (txt, md, docx, pdf) into reusable AI agent skills compatible with 41+ coding agents. Use when the user wants to extract knowledge, workflows, SOPs, API docs, or domain expertise from documents and turn them into SKILL.md files. Keywords: document conversion, knowledge extraction, SOP to skill, process documentation, skill generation."
---

# Docs to Skills

Convert professional documents into structured, reusable AI agent skills.

## Quick Start

1. User provides document path(s)
2. Parse document → analyze content → generate SKILL.md → validate

## Workflow

### Step 1: Parse Document

Run the parser to extract structured text:

```bash
python scripts/parse_document.py <file_path> --format text
```

Supported formats: `.txt`, `.md`, `.docx`, `.pdf`

For JSON output (useful for programmatic processing):

```bash
python scripts/parse_document.py <file_path> --format json
```

**Prerequisites**: Install dependencies first:

```bash
pip install -r requirements.txt
```

If the document is a plain `.txt` or `.md` file, you may also read it directly instead of using the script.

### Step 2: Analyze Content

After parsing, scan the extracted text and classify the primary content type:

| Signal | Content Type | Skill Type to Generate |
|--------|-------------|----------------------|
| Definitions, glossaries, rules, constraints | Concept Knowledge | Reference skill |
| Numbered steps, sequential procedures, SOPs | Process/Workflow | Workflow skill |
| Endpoints, parameters, code samples | API/Tool Documentation | Tool Integration skill |
| Mix of the above | Hybrid | Split into multiple skills |

**For detailed extraction methodology**, read [references/knowledge-extraction-guide.md](references/knowledge-extraction-guide.md).

Key extraction targets:
- **Concepts**: Definitions, terminology, rules, constraints
- **Processes**: Step sequences, conditional branches, decision points
- **Best practices**: Do/don't patterns, common mistakes, troubleshooting
- **Tool references**: Commands, APIs, parameters, return values

### Step 3: Generate SKILL.md

#### 3.1 Choose Skill Name

- Lowercase letters, digits, hyphens only
- Max 64 characters
- Verb-led, descriptive: `processing-refunds` not `refund-helper`

#### 3.2 Write Description

- Third person, 1-1024 characters
- Include WHAT it does AND WHEN to use it
- Include trigger keywords for discoverability
- Do NOT summarize the workflow in the description

```yaml
# Good
description: Process customer refund requests following standard SOP. Use when handling refund requests, checking refund eligibility, or troubleshooting refund issues.

# Bad
description: A skill for refunds.
```

#### 3.3 Structure the Body

Choose structure based on content volume:

| Extracted Content Size | Skill Structure |
|-----------------------|-----------------|
| < 200 lines | Single SKILL.md, everything inline |
| 200-500 lines | SKILL.md (core) + 1-2 reference files |
| > 500 lines | SKILL.md (overview) + multiple reference files |
| Contains reusable code | Add scripts/ directory |

Body structure template:

```markdown
# [Skill Name]

[One-sentence overview]

## Core Concepts (if concept knowledge)
[Tables of terms and definitions]

## Workflow (if process knowledge)
[Numbered steps with decision branches]

## Quick Reference (if API/tool docs)
[Command/endpoint tables]

## Common Mistakes
[Pitfalls and fixes]

## Additional Resources (if multi-file)
- For [topic], see [reference-file.md](reference-file.md)
```

#### 3.4 Compress

- Tables over prose for parameter lists and definitions
- One example per pattern (the most representative)
- Remove information the AI already knows
- Imperative voice: "Run X" not "You should run the X command"
- Target: SKILL.md body under 300 words (simple) or 500 words (complex)

#### 3.5 Split if Necessary

Split source document into multiple skills when:
- It covers 2+ independent domains
- Processes share no steps
- Content exceeds 500 lines after compression

### Step 4: Select Output Format

**All 41+ supported agents use the same core SKILL.md format** (name + description frontmatter + Markdown body). A single SKILL.md works across all agents without modification.

Only add platform-specific frontmatter when needed:

| Extra Field | When to Add |
|-------------|-------------|
| `allowed-tools` | Claude Code, Cline — to restrict which tools the skill may use |
| `context: fork` | Claude Code only — to run in a sub-agent |
| `metadata` map | Codex, OpenCode — for extra categorization |

For full platform details, read [references/skill-output-formats.md](references/skill-output-formats.md).

### Step 5: Validate

Check the generated skill:

- [ ] `name` matches pattern `^[a-z0-9]+(-[a-z0-9]+)*$`
- [ ] `description` is 1-1024 chars, third person, includes WHAT + WHEN
- [ ] SKILL.md body under 500 lines
- [ ] No redundant or obvious information
- [ ] Reference files linked from SKILL.md (one level deep)
- [ ] Consistent terminology throughout
- [ ] All code examples are concrete and runnable

### Step 6: Install

Recommend the [skills CLI](https://github.com/vercel-labs/skills) for one-command installation to all agents:

```bash
# If skill is on GitHub
npx skills add <owner>/<repo> -g

# Install to specific agents
npx skills add <owner>/<repo> -a cursor -a claude-code -a codex -g

# From local path
npx skills add ./<skill-name> -g
```

Manual alternative:

```bash
cp -r <skill-name>/ ~/.cursor/skills/<skill-name>/    # Cursor
cp -r <skill-name>/ ~/.claude/skills/<skill-name>/    # Claude Code
cp -r <skill-name>/ ~/.codex/skills/<skill-name>/     # Codex
```

## Handling Large Documents

For documents exceeding ~20 pages:

1. Parse the full document
2. Identify natural section boundaries (chapters, major headings)
3. Treat each major section as a candidate for an independent skill
4. Generate a "parent" skill with overview + links to child skills if sections are related

## Handling Multiple Documents

When given a batch of documents on the same topic:

1. Parse all documents
2. Deduplicate overlapping content (prefer the most recent/detailed version)
3. Merge into a unified knowledge base
4. Generate skill(s) from the merged content

## Example

For a complete input-to-output conversion example, see [references/example-output.md](references/example-output.md).
