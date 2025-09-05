"""Create comprehensive market metrics report."""

from ai_pipeline_core import (
    AIMessages,
    PromptManager,
    get_pipeline_logger,
    llm,
    pipeline_task,
)

from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models.market_metrics import ComprehensiveMarketMetrics
from ai_token_pipeline.models.token_research import TokenBasicInfo

logger = get_pipeline_logger(__name__)
prompt_manager = PromptManager(__file__)


@pipeline_task
async def create_metrics_report(
    token_info: TokenBasicInfo,
    market_metrics: ComprehensiveMarketMetrics,
    flow_options: TokenFlowOptions,
) -> str:
    """Generate comprehensive 10-15 page market metrics report.

    Synthesizes all market research data into a detailed, professional
    report with analysis, insights, and data visualization descriptions.

    Args:
        token_info: Basic token information for context
        market_metrics: Complete market metrics data
        flow_options: Configuration with model selection

    Returns:
        Markdown report of 10-15 pages (3000-4500 words)
    """
    logger.info(f"Creating market metrics report for {token_info.name}")

    # Calculate some key insights for the report
    market_data = market_metrics.market_data
    holder_data = market_metrics.holder_analysis
    liquidity_data = market_metrics.liquidity_metrics

    # Prepare the prompt with all data
    prompt = prompt_manager.get(
        "metrics_report.jinja2",
        token_info=token_info,
        market_data=market_data,
        holder_analysis=holder_data,
        liquidity_metrics=liquidity_data,
        trading_venues=market_metrics.trading_venues,
        price_history=market_metrics.price_history,
        timestamp=market_metrics.analysis_timestamp,
        data_quality_score=market_metrics.data_quality_score,
    )

    messages = AIMessages([prompt])

    # Use synthesis model for comprehensive report generation
    response = await llm.generate(model=flow_options.synthesis_model, messages=messages)

    report = response.content

    # Log report statistics
    word_count = len(report.split())
    line_count = len(report.split("\n"))

    logger.info(
        f"Market metrics report complete: {word_count} words, "
        f"{line_count} lines, ~{word_count // 300} pages"
    )

    return report
