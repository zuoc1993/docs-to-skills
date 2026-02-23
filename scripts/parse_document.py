#!/usr/bin/env python3
"""Unified document parser for docs-to-skills.

Extracts structured text from txt, md, docx, and pdf files.
Outputs content with heading hierarchy annotations for downstream analysis.

Usage:
    python parse_document.py <file_path> [--format text|json]
"""

import argparse
import json
import os
import sys
from pathlib import Path


def parse_txt(file_path: str) -> dict:
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    return {
        "source": os.path.basename(file_path),
        "format": "txt",
        "sections": [{"heading": None, "level": 0, "content": content}],
        "tables": [],
    }


def parse_markdown(file_path: str) -> dict:
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    sections = []
    current_heading = None
    current_level = 0
    current_lines = []

    for line in lines:
        stripped = line.lstrip()
        if stripped.startswith("#"):
            if current_lines:
                sections.append(
                    {
                        "heading": current_heading,
                        "level": current_level,
                        "content": "".join(current_lines).strip(),
                    }
                )
                current_lines = []
            hashes = len(stripped) - len(stripped.lstrip("#"))
            current_level = hashes
            current_heading = stripped.lstrip("#").strip()
        else:
            current_lines.append(line)

    if current_lines:
        sections.append(
            {
                "heading": current_heading,
                "level": current_level,
                "content": "".join(current_lines).strip(),
            }
        )

    if not sections:
        sections.append({"heading": None, "level": 0, "content": ""})

    return {
        "source": os.path.basename(file_path),
        "format": "markdown",
        "sections": sections,
        "tables": [],
    }


def parse_pdf(file_path: str) -> dict:
    try:
        import pdfplumber
    except ImportError:
        print(
            "Error: pdfplumber is required for PDF parsing.\n"
            "Install it with: pip install pdfplumber",
            file=sys.stderr,
        )
        sys.exit(1)

    sections = []
    tables = []

    with pdfplumber.open(file_path) as pdf:
        for i, page in enumerate(pdf.pages):
            text = page.extract_text() or ""
            if text.strip():
                sections.append(
                    {
                        "heading": f"Page {i + 1}",
                        "level": 1,
                        "content": text.strip(),
                    }
                )

            page_tables = page.extract_tables()
            for j, table in enumerate(page_tables):
                if table and len(table) > 0:
                    tables.append(
                        {
                            "page": i + 1,
                            "index": j + 1,
                            "headers": table[0] if table else [],
                            "rows": table[1:] if len(table) > 1 else [],
                        }
                    )

    return {
        "source": os.path.basename(file_path),
        "format": "pdf",
        "sections": sections,
        "tables": tables,
    }


def parse_docx(file_path: str) -> dict:
    try:
        from docx import Document
    except ImportError:
        print(
            "Error: python-docx is required for DOCX parsing.\n"
            "Install it with: pip install python-docx",
            file=sys.stderr,
        )
        sys.exit(1)

    doc = Document(file_path)
    sections = []
    tables = []
    current_heading = None
    current_level = 0
    current_paragraphs = []

    heading_style_map = {
        "Heading 1": 1,
        "Heading 2": 2,
        "Heading 3": 3,
        "Heading 4": 4,
        "Heading 5": 5,
        "Heading 6": 6,
    }

    for para in doc.paragraphs:
        style_name = para.style.name if para.style else ""
        level = heading_style_map.get(style_name, 0)

        if level > 0:
            if current_paragraphs:
                sections.append(
                    {
                        "heading": current_heading,
                        "level": current_level,
                        "content": "\n".join(current_paragraphs).strip(),
                    }
                )
                current_paragraphs = []
            current_heading = para.text.strip()
            current_level = level
        elif para.text.strip():
            current_paragraphs.append(para.text)

    if current_paragraphs:
        sections.append(
            {
                "heading": current_heading,
                "level": current_level,
                "content": "\n".join(current_paragraphs).strip(),
            }
        )

    if not sections:
        sections.append({"heading": None, "level": 0, "content": ""})

    for i, table in enumerate(doc.tables):
        rows = []
        for row in table.rows:
            cells = [cell.text.strip() for cell in row.cells]
            rows.append(cells)
        if rows:
            tables.append(
                {
                    "page": None,
                    "index": i + 1,
                    "headers": rows[0],
                    "rows": rows[1:] if len(rows) > 1 else [],
                }
            )

    return {
        "source": os.path.basename(file_path),
        "format": "docx",
        "sections": sections,
        "tables": tables,
    }


PARSERS = {
    ".txt": parse_txt,
    ".md": parse_markdown,
    ".markdown": parse_markdown,
    ".pdf": parse_pdf,
    ".docx": parse_docx,
}


def format_as_text(result: dict) -> str:
    lines = [f"# Document: {result['source']} ({result['format']})", ""]

    for section in result["sections"]:
        if section["heading"]:
            prefix = "#" * max(section["level"], 1)
            lines.append(f"{prefix} {section['heading']}")
        if section["content"]:
            lines.append(section["content"])
        lines.append("")

    if result["tables"]:
        lines.append("---")
        lines.append("# Tables")
        lines.append("")
        for table in result["tables"]:
            location = f"Page {table['page']}" if table.get("page") else "Document"
            lines.append(f"## Table {table['index']} ({location})")
            if table["headers"]:
                lines.append("| " + " | ".join(str(h) for h in table["headers"]) + " |")
                lines.append("| " + " | ".join("---" for _ in table["headers"]) + " |")
            for row in table["rows"]:
                lines.append("| " + " | ".join(str(c) for c in row) + " |")
            lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Parse documents (txt, md, docx, pdf) into structured text."
    )
    parser.add_argument("file_path", help="Path to the document file")
    parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )
    args = parser.parse_args()

    file_path = Path(args.file_path)
    if not file_path.exists():
        print(f"Error: File not found: {file_path}", file=sys.stderr)
        sys.exit(1)

    ext = file_path.suffix.lower()
    if ext not in PARSERS:
        supported = ", ".join(PARSERS.keys())
        print(
            f"Error: Unsupported file format '{ext}'. Supported: {supported}",
            file=sys.stderr,
        )
        sys.exit(1)

    result = PARSERS[ext](str(file_path))

    if args.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(format_as_text(result))


if __name__ == "__main__":
    main()
