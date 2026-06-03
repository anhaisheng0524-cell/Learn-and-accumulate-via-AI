#!/usr/bin/env python3
"""Generate starter learning assets from a Markdown course note.

This is intentionally lightweight. It does not call an AI model.
It creates structured draft files that a learner can complete manually
or improve with their own AI workflow.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path


def slugify(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    text = re.sub(r"\s+", "-", text)
    return text[:80] or "learning-asset"


def extract_title(markdown: str, fallback: str) -> str:
    for line in markdown.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def first_paragraph(markdown: str) -> str:
    lines = []
    for line in markdown.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            if lines:
                break
            continue
        lines.append(stripped)
    return " ".join(lines) if lines else "Add a plain-language explanation here."


def write_file(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def build_learning_card(title: str, summary: str) -> str:
    return f"""# {title}: Beginner Learning Card

## One-Sentence Explanation

{summary}

## Why It Matters

- It helps beginners understand the concept in practical terms.
- It connects learning to real workflows.
- It makes review and teaching easier.

## Plain-Language Explanation

Rewrite the concept in your own words. Avoid jargon.

## Common Mistakes

| Mistake | Better Understanding |
| --- | --- |
| Treating AI output as always correct | AI output needs human review |
| Learning only the term | Focus on how to use the concept |

## 10-Minute Practice

1. Explain the concept in 50 words.
2. Give one daily-life analogy.
3. Apply it to one real work task.

## Reusable Prompt

```text
Explain this concept to a non-technical beginner:
{title}

Use plain language, one analogy, one common mistake, and one practice task.
```
"""


def build_sop(title: str) -> str:
    return f"""# {title}: Practical SOP

## Goal

Turn this concept into a repeatable workflow.

## Inputs Needed

- Raw note or source material
- Target audience
- Desired output

## Workflow

1. Clarify the goal.
2. Provide the necessary context.
3. Generate a first draft.
4. Review facts and boundaries.
5. Save the reusable version.

## Human Review Checklist

- [ ] Facts are accurate.
- [ ] No private information is exposed.
- [ ] The output matches the target audience.
- [ ] The tone is appropriate.
- [ ] The final version is reusable.
"""


def build_review(title: str) -> str:
    return f"""# Review: {title}

## Core Takeaway

Write the most important idea from the lesson.

## My Explanation

Explain it in your own words.

## What I Can Apply

- Application 1
- Application 2

## What Needs More Practice

- Gap 1
- Gap 2

## Asset Opportunities

- Learning card
- SOP
- Service template
- Public content

## Mastery Score

- Understanding: / 5
- Application: / 5
- Monetization relevance: / 5
- Review urgency: / 5
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("note", help="Path to a Markdown course note")
    parser.add_argument("--output", default="generated", help="Output directory")
    args = parser.parse_args()

    note_path = Path(args.note)
    markdown = note_path.read_text(encoding="utf-8")
    title = extract_title(markdown, note_path.stem)
    summary = first_paragraph(markdown)
    slug = slugify(title)
    out = Path(args.output)

    write_file(out / f"{slug}-learning-card.md", build_learning_card(title, summary))
    write_file(out / f"{slug}-sop.md", build_sop(title))
    write_file(out / f"{slug}-review.md", build_review(title))

    print(f"Generated starter assets in {out.resolve()}")


if __name__ == "__main__":
    main()
