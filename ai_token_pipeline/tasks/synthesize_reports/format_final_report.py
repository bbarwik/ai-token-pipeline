"""Format the final comprehensive report."""

from ai_pipeline_core import (
    AIMessages,
    PromptManager,
    get_pipeline_logger,
    llm,
    pipeline_task,
)

from ai_token_pipeline.documents.flow import FinalReportDocument
from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models.report_sections import (
    ExecutiveSummary,
    InvestmentRecommendation,
    ReportSection,
)

logger = get_pipeline_logger(__name__)
prompt_manager = PromptManager(__file__)


@pipeline_task
async def format_final_report(
    executive_summary: ExecutiveSummary,
    sections: list[ReportSection],
    recommendations: InvestmentRecommendation,
    flow_options: TokenFlowOptions,
) -> list[FinalReportDocument]:
    """Format all components into professional final report documents.

    Creates the main comprehensive report, executive summary, and
    recommendations documents with professional formatting.
    """
    logger.info("Formatting final report documents")

    # Format the main comprehensive report
    main_report_prompt = prompt_manager.get(
        "final_format.jinja2",
        executive_summary=executive_summary,
        sections=sections,
        recommendations=recommendations,
        report_type="comprehensive",
    )

    main_report_response = await llm.generate(
        model=flow_options.synthesis_model, messages=AIMessages([main_report_prompt])
    )

    # Format executive summary as standalone document
    exec_summary_content = _format_executive_summary(executive_summary)

    # Format recommendations as standalone document
    recommendations_content = _format_recommendations(recommendations)

    # Create the final documents
    documents = [
        FinalReportDocument.create(
            name="comprehensive_token_analysis.md",
            content=main_report_response.content,
            description="Complete 20-30 page token analysis report",
        ),
        FinalReportDocument.create(
            name="executive_summary.md",
            content=exec_summary_content,
            description="2-page executive summary of key findings",
        ),
        FinalReportDocument.create(
            name="recommendations.md",
            content=recommendations_content,
            description="Investment recommendations and risk management",
        ),
    ]

    logger.info(f"Created {len(documents)} final report documents")
    return documents


def _format_executive_summary(summary: ExecutiveSummary) -> str:
    """Format executive summary as markdown."""
    content = [
        "# Executive Summary",
        "",
        "## Overview",
        summary.overview,
        "",
        "## Key Findings",
    ]

    for finding in summary.key_findings:
        content.append(f"- {finding}")

    content.extend(
        [
            "",
            "## Investment Thesis",
            summary.investment_thesis,
            "",
            "## Risk Summary",
            summary.risk_summary,
            "",
            "## Recommendation",
            summary.recommendation,
        ]
    )

    return "\n".join(content)


def _format_recommendations(rec: InvestmentRecommendation) -> str:
    """Format investment recommendations as markdown."""
    content = [
        "# Investment Recommendations",
        "",
        f"## Recommendation: {rec.recommendation_type}",
        f"**Confidence Level:** {rec.confidence_level}",
        f"**Time Horizon:** {rec.time_horizon}",
        "",
        "## Entry Points",
    ]

    for point in rec.entry_points:
        content.append(f"- {point}")

    content.extend(
        [
            "",
            "## Exit Strategy",
            rec.exit_strategy,
            "",
            "## Position Sizing",
            rec.position_sizing,
            "",
            "## Risk Management",
        ]
    )

    for strategy in rec.risk_management:
        content.append(f"- {strategy}")

    return "\n".join(content)
