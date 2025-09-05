"""Input document for token analysis pipeline."""

from enum import StrEnum

from ai_pipeline_core.documents import FlowDocument


class InputDocument(FlowDocument):
    """Initial token description document.

    Contains the user-provided description of the token to be analyzed.
    This serves as the starting point for the entire analysis pipeline.
    """

    class FILES(StrEnum):
        """Allowed file names for input documents."""

        DESCRIPTION = "token_description.txt"
