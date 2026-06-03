# Scripts

This folder contains lightweight helpers for turning AI learning notes into reusable assets.

## generate_learning_asset.py

Generate starter Markdown files from a course note:

```bash
python scripts/generate_learning_asset.py examples/sample-course-note.md --output generated
```

Output:

- beginner learning card
- practical SOP
- review note

The script does not call any AI model. It only creates structured drafts so learners can review, complete, and improve them safely.

## Why Keep It Simple

The project is currently focused on repeatable learning workflows:

```text
course note -> review -> learning card -> SOP -> service template
```

Future versions may add:

- public-safety scanning
- Markdown front matter
- bilingual output
- template selection
- tests
