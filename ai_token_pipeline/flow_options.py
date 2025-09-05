"""Flow options configuration for token analysis pipeline."""

from typing import Literal

from ai_pipeline_core import FlowOptions, ModelName
from pydantic import Field


class TokenFlowOptions(FlowOptions):
    """Configuration for token analysis pipeline.

    Provides model selection and research parameters for the 5-stage
    token analysis pipeline.
    """

    # Model selection
    search_model: ModelName = Field(
        default="gpt-4o-search", description="Model for web search tasks"
    )
    analysis_model: ModelName = Field(default="gpt-5", description="Model for deep analysis")
    synthesis_model: ModelName = Field(default="gpt-5", description="Model for report synthesis")

    # Override base class models for compatibility
    core_model: ModelName = Field(default="gpt-5")
    small_model: ModelName = Field(default="gpt-5-mini")

    # Research parameters
    research_iterations: int = Field(
        default=3, ge=1, le=5, description="Number of research iterations"
    )
    search_context_size: Literal["low", "medium", "high"] = Field(
        default="high", description="Search result depth"
    )

    # Report parameters
    min_pages_initial: int = Field(default=15)
    max_pages_initial: int = Field(default=20)
    min_pages_final: int = Field(default=20)
    max_pages_final: int = Field(default=30)

    # Processing options
    enable_parallel_tasks: bool = Field(default=True)
    enable_caching: bool = Field(default=True)
    cache_ttl_seconds: int = Field(default=300)
