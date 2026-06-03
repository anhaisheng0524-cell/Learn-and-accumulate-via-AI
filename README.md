# Learn and Accumulate via AI

[中文说明](README.zh-CN.md)

An open, early-stage toolkit for turning AI learning into practical learning assets, reusable workflows, and small service offerings.

This repository is built for non-technical Chinese-speaking learners who want to move beyond collecting prompts and start producing useful outcomes:

- beginner-friendly AI concept cards
- reusable SOPs and checklists
- service delivery templates
- public content examples
- lightweight monetization experiments

> This is a sanitized public version. It does not include private customer records, deal records, internal databases, private reflections, or complete paid-course drafts.

## Why This Exists

Many beginner AI learners get stuck in a loop:

```text
watch tutorials -> collect prompts -> try tools -> forget what was learned
```

This project uses a different loop:

```text
learn -> review -> extract -> publish -> deliver -> improve
```

Every learning topic should become at least one reusable asset: a card, a checklist, an SOP, a service template, or a public explanation.

## Who It Is For

- AI beginners who want structured learning materials
- non-technical workers who want to apply AI at work
- creators who want to turn AI learning into content
- solo service providers exploring small AI-assisted services
- educators building Chinese AI literacy material

## Main Use Cases

### 1. AI Learning Assets

The repository includes plain-language concept cards and beginner notes for topics such as:

- AIGC
- large language models
- tokens and context windows
- AI hallucinations and human review
- prompt communication patterns

See: [`assets/ordinary-ai-learning`](assets/ordinary-ai-learning)

### 2. Practical Toolkits

Reusable workflows and checklists for real AI usage:

- long-text processing SOP
- AI output quality checklist
- workplace material context template
- AI communication quadrant
- DeepSeek beginner SOP

See: [`assets/toolkits`](assets/toolkits)

### 3. Service Packaging

Public examples of how AI-assisted work can become small service packages:

- meeting notes optimization workflow
- workplace material review checklist
- trial service package for workplace writing support

See: [`service-packages`](service-packages)

### 4. Content and Poster Samples

Examples of private-domain and social content for explaining AI services in a practical way.

See:

- [`assets/content-samples`](assets/content-samples)
- [`assets/posters`](assets/posters)

## Repository Structure

```text
.
├── assets/
│   ├── content-samples/
│   ├── ordinary-ai-learning/
│   ├── posters/
│   └── toolkits/
├── docs/
│   ├── learning-roadmap/
│   └── monetization/
├── examples/
├── scripts/
├── service-packages/
├── templates/
├── CONTRIBUTING.md
├── PUBLIC_SCOPE.md
├── README.md
└── ROADMAP.md
```

## Quick Start

1. Read the 90-day learning roadmap:
   [`docs/learning-roadmap/90天路线图.md`](docs/learning-roadmap/90天路线图.md)

2. Browse the asset index:
   [`docs/asset-index.md`](docs/asset-index.md)

3. Pick one concept card from:
   [`assets/ordinary-ai-learning`](assets/ordinary-ai-learning)

4. Use one toolkit, such as:
   [`assets/toolkits/长文本喂给AI的分段处理SOP.md`](assets/toolkits/长文本喂给AI的分段处理SOP.md)

5. Create your own asset using:
   [`templates`](templates)

6. Optionally run the starter script:

```bash
python scripts/generate_learning_asset.py examples/sample-course-note.md --output generated
```

The script creates a first draft learning card, SOP, review note, and service idea from a course note.

Run the minimal test:

```bash
python -m unittest discover tests
```

## Minimal Script

This repository includes a small Python helper:

```text
scripts/generate_learning_asset.py
```

It is intentionally simple. The goal is not automation for automation's sake, but to demonstrate a repeatable pattern:

```text
raw note -> structured learning asset -> reusable template
```

## Open Source Status

This is an early-stage open resource project. It is not yet a mature software package. The current goal is to keep improving:

- documentation quality
- reusable templates
- public learning assets
- lightweight scripts
- contribution workflow

## Public Scope

See [`PUBLIC_SCOPE.md`](PUBLIC_SCOPE.md).

The public version excludes:

- private workspace handoff notes
- private customer data
- internal database credentials or identifiers
- transaction details
- private course drafts
- customer-provided raw materials

## Contributing

Contributions are welcome, especially:

- improving English translations
- adding beginner-friendly AI concept cards
- contributing practical SOPs
- improving templates
- improving the learning asset generation script
- reporting unclear or unsafe advice

See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## License

See [`LICENSE.md`](LICENSE.md).
