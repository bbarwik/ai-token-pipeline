"""Task to synthesize comprehensive history and community report."""

from ai_pipeline_core import (
    AIMessages,
    PromptManager,
    get_pipeline_logger,
    llm,
    pipeline_task,
)

from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models.history_community import (
    CommunityAnalysis,
    FuturePlans,
    HistoryCommunityReport,
    TokenHistory,
)

logger = get_pipeline_logger(__name__)
prompt_manager = PromptManager(__file__)


@pipeline_task(retries=2, retry_delay_seconds=10)
async def synthesize_history_report(
    token_name: str,
    token_symbol: str,
    history_data: TokenHistory,
    history_report: str,
    community_data: CommunityAnalysis,
    community_report: str,
    future_data: FuturePlans,
    future_report: str,
    flow_options: TokenFlowOptions,
) -> HistoryCommunityReport:
    """Synthesize all analyses into a comprehensive history and community report.

    Combines history, community, and future plans analyses into a
    unified 15-page report with key insights.

    Args:
        token_name: Name of the token
        token_symbol: Symbol of the token
        history_data: Structured history data
        history_report: 5-page history report
        community_data: Structured community data
        community_report: 5-page community report
        future_data: Structured future plans data
        future_report: 5-page future plans report
        flow_options: Flow configuration options

    Returns:
        Combined history and community report with all sections
    """
    logger.info(f"Synthesizing comprehensive report for {token_name} ({token_symbol})")

    # Extract key insights from all analyses
    insights_prompt = prompt_manager.get(
        "synthesize_report.jinja2",
        token_name=token_name,
        token_symbol=token_symbol,
        history_data=history_data.model_dump_json(indent=2),
        community_data=community_data.model_dump_json(indent=2),
        future_data=future_data.model_dump_json(indent=2),
    )

    insights_response = await llm.generate(
        model=flow_options.analysis_model, messages=AIMessages([insights_prompt])
    )

    # Parse key insights from response
    insights_text = insights_response.content
    key_insights: list[str] = []

    # Extract bullet points from insights response
    for line in insights_text.split("\n"):
        line = line.strip()
        if line.startswith("-") or line.startswith("•") or line.startswith("*"):
            insight = line.lstrip("-•* ").strip()
            if insight and len(insight) > 10:
                key_insights.append(insight)

    # If no bullet points found, take first 5 non-empty lines
    if not key_insights:
        for line in insights_text.split("\n"):
            line = line.strip()
            if line and not line.startswith("#"):
                key_insights.append(line)
                if len(key_insights) >= 5:
                    break

    # Create combined report
    combined_report = HistoryCommunityReport(
        token_name=token_name,
        token_symbol=token_symbol,
        history=history_data,
        community=community_data,
        future_plans=future_data,
        key_insights=key_insights[:10],  # Limit to top 10 insights
    )

    logger.info(f"Completed report synthesis for {token_name}")
    return combined_report
