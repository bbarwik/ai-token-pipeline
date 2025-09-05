"""Data models for history, community, and future plans analysis."""

from typing import Any

from pydantic import BaseModel, Field


class TokenHistory(BaseModel):
    """Token history and milestones data."""

    launch_date: str | None = Field(default=None, description="Token launch date")
    launch_details: str = Field(description="Details about token launch")
    major_milestones: list[dict[str, str]] = Field(
        default_factory=list, description="List of major milestones with dates and descriptions"
    )
    evolution_phases: list[str] = Field(
        default_factory=list, description="Major phases in token evolution"
    )
    key_events: list[str] = Field(default_factory=list, description="Key historical events")
    protocol_upgrades: list[dict[str, str]] = Field(
        default_factory=list, description="Protocol upgrades and their impacts"
    )
    partnerships_history: list[str] = Field(
        default_factory=list, description="Historical partnerships and collaborations"
    )
    key_partnerships: list[str] = Field(
        default_factory=list, description="Key strategic partnerships"
    )


class CommunityAnalysis(BaseModel):
    """Community engagement and governance data."""

    community_size: int | None = Field(default=None, description="Total community members")
    social_platforms: dict[str, int | str] = Field(
        default_factory=dict, description="Social media presence and follower counts"
    )
    engagement_metrics: dict[str, float | str] = Field(
        default_factory=dict, description="Community engagement metrics"
    )
    governance_structure: str = Field(default="", description="Governance model and structure")
    dao_participation: dict[str, Any] | None = Field(
        default=None, description="DAO participation statistics if applicable"
    )
    community_initiatives: list[str] = Field(
        default_factory=list, description="Community-driven initiatives"
    )
    key_contributors: list[str] = Field(
        default_factory=list, description="Notable community contributors"
    )
    community_sentiment: str = Field(default="", description="Overall community sentiment analysis")


class FuturePlans(BaseModel):
    """Future roadmap and development plans."""

    roadmap_items: list[dict[str, str]] = Field(
        default_factory=list, description="Roadmap items with timelines"
    )
    upcoming_features: list[str] = Field(
        default_factory=list, description="Planned features and enhancements"
    )
    development_priorities: list[str] = Field(
        default_factory=list, description="Development priorities"
    )
    planned_partnerships: list[str] = Field(
        default_factory=list, description="Potential partnerships"
    )
    expansion_plans: str = Field(default="", description="Market and ecosystem expansion plans")
    technical_upgrades: list[str] = Field(
        default_factory=list, description="Planned technical improvements"
    )
    technical_improvements: list[str] = Field(
        default_factory=list, description="Technical improvements and optimizations"
    )
    long_term_vision: str = Field(default="", description="Long-term project vision")
    challenges_risks: list[str] = Field(
        default_factory=list, description="Identified challenges and risks"
    )


class HistoryCommunityReport(BaseModel):
    """Combined history, community, and future plans report."""

    token_name: str = Field(description="Token name")
    token_symbol: str = Field(description="Token symbol")
    history: TokenHistory = Field(description="Token history analysis")
    community: CommunityAnalysis = Field(description="Community analysis")
    future_plans: FuturePlans = Field(description="Future plans and roadmap")
    key_insights: list[str] = Field(
        default_factory=list, description="Key insights from the analysis"
    )
