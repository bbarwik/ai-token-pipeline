"""Models for final report structure and sections."""

from pydantic import BaseModel, Field


class ExecutiveSummary(BaseModel):
    """Executive summary structure for the final report."""

    overview: str = Field(description="High-level overview of the token")
    key_findings: list[str] = Field(description="Most important findings")
    investment_thesis: str = Field(description="Core investment thesis")
    risk_summary: str = Field(description="Key risks identified")
    recommendation: str = Field(description="Overall recommendation")


class ReportSection(BaseModel):
    """Structure for a report section."""

    title: str = Field(description="Section title")
    content: str = Field(description="Section content in markdown")
    subsections: list["ReportSection"] = Field(
        default_factory=list, description="Nested subsections"
    )


class InvestmentRecommendation(BaseModel):
    """Investment recommendation structure."""

    recommendation_type: str = Field(description="Buy/Hold/Sell/Avoid")
    confidence_level: str = Field(description="High/Medium/Low confidence")
    time_horizon: str = Field(description="Investment time horizon")
    entry_points: list[str] = Field(description="Suggested entry points")
    exit_strategy: str = Field(description="Recommended exit strategy")
    position_sizing: str = Field(description="Position sizing guidance")
    risk_management: list[str] = Field(description="Risk management strategies")


class FinalReportStructure(BaseModel):
    """Complete structure for the final report."""

    executive_summary: ExecutiveSummary
    sections: list[ReportSection]
    recommendations: InvestmentRecommendation
    conclusion: str = Field(description="Report conclusion")
    appendices: list[str] = Field(default_factory=list, description="Additional materials")
