# Multi-Platform Skill Output Formats

Skills follow the [Agent Skills specification](https://agentskills.io) — a shared standard across 41+ AI coding agents. All use SKILL.md with YAML frontmatter + Markdown body.

## Universal Core Format

Every generated SKILL.md must include:

```yaml
---
name: skill-name-here
description: "Brief description of what this skill does and when to use it."
---
```

Rules:
- `name`: lowercase letters, digits, hyphens only. Max 64 chars. Pattern: `^[a-z0-9]+(-[a-z0-9]+)*$`
- `description`: 1-1024 chars. Third person. Include WHAT it does and WHEN to use it. Wrap in quotes if it contains colons.
- Body: Markdown instructions. Keep SKILL.md under 500 lines.

This universal format works across ALL supported agents. Only add platform-specific frontmatter fields when needed.

## Platform-Specific Optional Fields

Most agents only need `name` + `description`. Some support extra frontmatter:

| Feature | Agents Supporting It |
|---------|---------------------|
| `allowed-tools` | OpenCode, OpenHands, Claude Code, Cline, CodeBuddy, Codex, Command Code, Cursor, Antigravity, Roo Code, GitHub Copilot, Amp, OpenClaw, Neovate, Pi, Qoder |
| `context: fork` | Claude Code only |
| Hooks (PreToolUse, PostToolUse, Stop) | Claude Code, Cline |
| `metadata` map | Codex, OpenCode |
| `license`, `compatibility` | OpenCode |

### Claude Code Extra Fields

```yaml
allowed-tools:
  - Read
  - Write
  - Shell
user-invocable: true
context: fork
```

### Codex Extra Fields

```yaml
metadata:
  short-description: "Brief one-liner"
```

Optionally generate `agents/openai.yaml` with `display_name`, `short_description`, `default_prompt`.

### OpenCode Extra Fields

```yaml
license: MIT
compatibility:
  - opencode>=0.1.0
metadata:
  category: document-processing
```

## Installation via skills CLI (Recommended)

The [skills CLI](https://github.com/vercel-labs/skills) handles installation to all agents automatically:

```bash
# Install from GitHub repo (auto-detects installed agents)
npx skills add <owner>/<repo>

# Install to specific agents
npx skills add <owner>/<repo> -a cursor -a claude-code -a codex

# Install globally (available across all projects)
npx skills add <owner>/<repo> -g

# Install all skills to all agents
npx skills add <owner>/<repo> --all
```

### Supported Agents (41+)

| Agent | --agent flag | Project Path | Global Path |
|-------|-------------|-------------|-------------|
| Cursor | `cursor` | `.agents/skills/` | `~/.cursor/skills/` |
| Claude Code | `claude-code` | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `codex` | `.agents/skills/` | `~/.codex/skills/` |
| OpenCode | `opencode` | `.agents/skills/` | `~/.config/opencode/skills/` |
| GitHub Copilot | `github-copilot` | `.agents/skills/` | `~/.copilot/skills/` |
| Gemini CLI | `gemini-cli` | `.agents/skills/` | `~/.gemini/skills/` |
| Amp | `amp` | `.agents/skills/` | `~/.config/agents/skills/` |
| Windsurf | `windsurf` | `.windsurf/skills/` | `~/.codeium/windsurf/skills/` |
| Cline | `cline` | `.cline/skills/` | `~/.cline/skills/` |
| Roo Code | `roo` | `.roo/skills/` | `~/.roo/skills/` |
| Trae | `trae` | `.trae/skills/` | `~/.trae/skills/` |
| Kiro CLI | `kiro-cli` | `.kiro/skills/` | `~/.kiro/skills/` |

And 29+ more agents. Run `npx skills add <repo> --list` to see all.

## Manual Installation

If not using the skills CLI:

```bash
cp -r <skill-name>/ ~/.cursor/skills/<skill-name>/    # Cursor
cp -r <skill-name>/ ~/.codex/skills/<skill-name>/     # Codex
cp -r <skill-name>/ ~/.claude/skills/<skill-name>/    # Claude Code
cp -r <skill-name>/ ~/.config/opencode/skills/<name>/ # OpenCode
```

## Cross-Platform Strategy

When generating skills for multiple platforms:

1. Write one canonical SKILL.md with universal format (name + description only)
2. The same SKILL.md works across all 41+ agents without modification
3. Only create platform-specific copies when extra metadata (allowed-tools, context) is needed
4. Reference files and scripts are identical across platforms

## Publishing to skills.sh

To make a skill discoverable on [skills.sh](https://skills.sh):

1. Host the skill in a GitHub repository
2. Ensure SKILL.md is in a discoverable location (repo root, `skills/`, or `.agents/skills/`)
3. Users install via `npx skills add <owner>/<repo>`
4. The skills.sh leaderboard auto-ranks based on installation telemetry
