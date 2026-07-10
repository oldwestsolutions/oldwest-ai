# OldWest AI Workflows

AI-powered automation for OldWest development and community management.

## Workflows

| Workflow | Trigger | Description |
|----------|---------|-------------|
| Issue Summary | Issue opened | Generate structured summary |
| PR Review | PR opened | Suggest review focus areas |
| Doc Suggestions | PR with code changes | Suggest documentation updates |
| Duplicate Detection | Issue opened | Find similar open issues |
| Spam Detection | Content created | Flag potential spam |
| Moderation Assist | Report filed | Suggest moderation action |
| Contribution Summary | PR merged | Generate contribution summary |
| Release Notes | Release tag | Generate release notes |

## Architecture

```mermaid
graph LR
    GH[GitHub Webhook] --> AI[oldwest-ai Service]
    OW[OldWest Platform] --> AI
    AI --> LLM[LLM Provider]
    AI --> EMB[Embedding Store]
    AI --> GH
    AI --> MOD[oldwest-moderation]
```

## Models

| Task | Model | Rationale |
|------|-------|-----------|
| Issue/PR summary | GPT-4o-mini | Cost-effective, fast |
| Code review assist | GPT-4o | Higher quality analysis |
| Duplicate detection | text-embedding-3-small | Semantic similarity |
| Spam detection | Fine-tuned classifier | Low latency |
| Release notes | GPT-4o | Quality prose |

## API

```bash
POST /v1/ai/summarize
POST /v1/ai/review-suggestions
POST /v1/ai/duplicates
POST /v1/ai/spam-check
POST /v1/ai/release-notes
```

## GitHub Actions Integration

See [oldwest-github-actions/ai-summary](https://github.com/oldwest/oldwest-github-actions/tree/main/actions/ai-summary).

## Privacy

- No user PII sent to LLM providers
- Content truncated to minimum necessary context
- Opt-out available for repositories via label `ai/opt-out`
- All AI actions logged in audit trail

## Development

```bash
cd oldwest-ai
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
uvicorn src.main:app --reload
```

## Contributing

AI workflow improvements welcome! See [CONTRIBUTING.md](CONTRIBUTING.md).
