"""Initial research document for token analysis pipeline."""

from enum import StrEnum

from ai_pipeline_core.documents import FlowDocument


class InitialResearchDocument(FlowDocument):
    """15-20 page comprehensive token research document.

    Contains the initial comprehensive research about the token,
    including basic information, tokenomics, technical details,
    ecosystem, and use cases gathered through iterative search.
    """

    class FILES(StrEnum):
        """Allowed file names for initial research documents."""

        REPORT = "initial_research_report.md"
        METADATA = "research_metadata.json"
