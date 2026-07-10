"""OldWest AI — Issue summary workflow."""

from pydantic import BaseModel


class SummarizeRequest(BaseModel):
    title: str
    body: str
    labels: list[str] = []
    repo: str


class SummarizeResponse(BaseModel):
    summary: str
    suggested_labels: list[str]
    priority: str  # low | medium | high | critical
    category: str


def summarize_issue(request: SummarizeRequest) -> SummarizeResponse:
    """Generate structured issue summary.

    Production implementation calls LLM provider.
    """
    return SummarizeResponse(
        summary=f"Issue in {request.repo}: {request.title}",
        suggested_labels=request.labels or ["triage"],
        priority="medium",
        category="general",
    )
