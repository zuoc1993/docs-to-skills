# docs-to-skills

Convert professional documents (`txt`, `md`, `docx`, `pdf`) into reusable `SKILL.md` files for AI coding agents.

## What It Does

- Parses source documents into structured text
- Extracts workflows, concepts, and tool/API references
- Produces compact, reusable skill documentation

## Requirements

- Python 3.9+
- Dependencies in `requirements.txt`

## Setup

```bash
pip install -r requirements.txt
```

## Usage

Parse a document as plain text:

```bash
python scripts/parse_document.py <file_path> --format text
```

Parse as JSON:

```bash
python scripts/parse_document.py <file_path> --format json
```

Supported input extensions: `.txt`, `.md`, `.docx`, `.pdf`.

## Workflow

1. Parse document content with `scripts/parse_document.py`.
2. Classify extracted content (concepts, process, API/tool docs, or hybrid).
3. Generate one or more `SKILL.md` files.
4. Validate naming, description quality, and content size.
5. Install skills into your target agent environment.

## Project Structure

- `SKILL.md`: Main skill instructions and conversion workflow
- `scripts/parse_document.py`: Document parser
- `references/`: Extraction and output-format guides

