# Knowledge Extraction Guide

Guide for analyzing documents and extracting professional knowledge into structured skill components.

## Step 1: Document Overview Scan

Before detailed extraction, scan the document to classify its primary content type:

| Signal | Content Type | Skill Type |
|--------|-------------|------------|
| Definitions, glossaries, rules, constraints | Concept Knowledge | Reference skill |
| Numbered steps, "first...then...", flowcharts | Process/Workflow | Workflow skill |
| Endpoints, parameters, return values, code samples | API/Tool Docs | Tool Integration skill |
| Mix of above | Hybrid | Split into multiple skills |

## Step 2: Extract by Content Type

### 2.1 Concept Knowledge Extraction

Look for and extract:

- **Definitions**: "X is...", "X refers to...", "X means..."
- **Terminology**: Domain-specific terms with explanations
- **Rules/Constraints**: "must", "shall", "required", "never", "always"
- **Categories/Taxonomies**: Classification systems, hierarchies
- **Relationships**: "X depends on Y", "X is a type of Y"

Structure as:

```markdown
## Core Concepts

### [Term]
[Definition in one sentence]

## Rules
- MUST: [requirement]
- NEVER: [constraint]

## Quick Reference
| Term | Definition |
|------|-----------|
| ...  | ...       |
```

### 2.2 Process/Workflow Extraction

Look for and extract:

- **Sequential steps**: Numbered lists, "step 1", "first/then/finally"
- **Conditional branches**: "if...then", "when...do", decision points
- **Loops**: "repeat until", "iterate", review cycles
- **Inputs/Outputs**: What goes in, what comes out at each step
- **Roles**: Who does what (if applicable)

Structure as:

```markdown
## Workflow

### Prerequisites
- [required input/state]

### Steps
1. [Action]: [details]
   - Input: [what's needed]
   - Output: [what's produced]
   - **If [condition]**: [alternative path]

2. [Next action]...

### Decision Points
- **[Decision]**: [criteria for choosing path A vs B]
```

### 2.3 API/Tool Documentation Extraction

Look for and extract:

- **Endpoints/Commands**: URLs, CLI commands, function signatures
- **Parameters**: Names, types, required/optional, defaults
- **Return values**: Types, structures, error codes
- **Authentication**: Keys, tokens, headers
- **Rate limits/Constraints**: Quotas, timeouts

Structure as:

```markdown
## Quick Start
[Minimal working example]

## API Reference

### [Endpoint/Command]
- **Usage**: `command [args]`
- **Parameters**:
  | Name | Type | Required | Description |
  |------|------|----------|-------------|
- **Returns**: [description]
- **Errors**: [common error codes]
```

### 2.4 Best Practices Extraction

Look for and extract:

- **Do/Don't patterns**: Recommended vs discouraged approaches
- **Common mistakes**: Pitfalls, anti-patterns, gotchas
- **Performance tips**: Optimization advice
- **Security notes**: Vulnerability prevention

Structure as:

```markdown
## Best Practices
- DO: [recommended approach] — [reason]
- DON'T: [anti-pattern] — [consequence]

## Common Mistakes
| Mistake | Consequence | Fix |
|---------|------------|-----|
```

## Step 3: Determine Skill Structure

Based on extracted content volume:

| Content Size | Structure |
|-------------|-----------|
| < 200 lines total | Single SKILL.md, everything inline |
| 200-500 lines | SKILL.md (core) + 1-2 reference files |
| > 500 lines | SKILL.md (overview + navigation) + multiple reference files |
| Contains reusable code | Add scripts/ directory |

### Splitting Guidelines

Split into multiple skills when:
- Document covers 2+ independent domains
- Processes have no shared steps
- Different user roles or skill levels are targeted
- Content exceeds 500 lines even after compression

Keep as single skill when:
- All content serves one unified workflow
- Concepts build on each other sequentially
- Splitting would require excessive cross-references

## Step 4: Compress for Token Efficiency

After extraction, apply compression:

1. **Remove redundancy**: Merge overlapping explanations
2. **Use tables over prose**: Especially for parameter lists, term definitions
3. **One example per pattern**: Choose the most representative
4. **Cut obvious information**: Don't explain what the AI already knows
5. **Imperative voice**: "Run X" not "You should run the X command to..."

Target word counts:
- SKILL.md body: < 300 words for simple skills, < 500 for complex
- Each reference file: < 500 words unless heavy API docs
