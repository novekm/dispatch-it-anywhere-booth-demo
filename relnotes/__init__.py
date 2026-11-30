"""Turn a list of changes into release notes in Markdown."""

SECTIONS = {
    "feat": "Features",
    "fix": "Fixes",
    "docs": "Documentation",
}


def format_notes(lines):
    """Group conventional-commit style lines ("feat: ...") into Markdown sections."""
    grouped = {}
    for line in lines:
        if not line.strip():
            continue
        kind, _, text = line.partition(":")
        title = SECTIONS.get(kind.strip(), "Other")
        grouped.setdefault(title, []).append(text.strip())
    out = []
    for title, items in grouped.items():
        out.append(f"## {title}")
        out.extend(f"- {item}" for item in items)
        out.append("")
    return "\n".join(out)
