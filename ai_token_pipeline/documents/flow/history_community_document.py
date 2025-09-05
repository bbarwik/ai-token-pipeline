"""History and community analysis document for token analysis pipeline."""

from enum import StrEnum

from ai_pipeline_core.documents import FlowDocument


class HistoryCommunityDocument(FlowDocument):
    """15 page history, community, and future plans report.

    Contains comprehensive analysis of the token's history,
    community engagement, and future roadmap. Each section
    provides 5 pages of detailed analysis.
    """

    class FILES(StrEnum):
        """Allowed file names for history and community documents."""

        HISTORY = "token_history.md"
        COMMUNITY = "community_analysis.md"
        FUTURE = "future_plans.md"
        COMBINED = "history_community_report.md"
