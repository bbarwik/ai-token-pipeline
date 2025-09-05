"""Create comprehensive prediction report from analysis data."""

from ai_pipeline_core import (
    AIMessages,
    PromptManager,
    get_pipeline_logger,
    llm,
    pipeline_task,
)

from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models.price_prediction import PricePredictionAnalysis

logger = get_pipeline_logger(__name__)
prompt_manager = PromptManager(__file__)


@pipeline_task
async def create_prediction_report(
    prediction_analysis: PricePredictionAnalysis, flow_options: TokenFlowOptions
) -> str:
    """Generate comprehensive 5-page price prediction report.

    Creates a detailed, well-structured markdown report presenting
    all price predictions with clear reasoning, charts, and
    investment recommendations.
    """
    logger.info("Creating comprehensive prediction report")

    # Generate the comprehensive report
    prompt = prompt_manager.get(
        "prediction_report.jinja2",
        analysis=prediction_analysis.model_dump(),
        token_name=prediction_analysis.token_name,
        token_symbol=prediction_analysis.token_symbol,
        current_price=prediction_analysis.current_price,
        market_cap=prediction_analysis.market_cap,
        consensus=prediction_analysis.consensus.model_dump(),
    )

    response = await llm.generate(model=flow_options.synthesis_model, messages=AIMessages([prompt]))

    report = response.content

    # Log report statistics
    word_count = len(report.split())
    line_count = len(report.split("\n"))

    logger.info(f"Generated prediction report: {word_count} words, {line_count} lines")
    logger.info(f"Investment recommendation: {prediction_analysis.consensus.recommendation}")
    logger.info(f"Overall trend: {prediction_analysis.consensus.overall_trend}")

    # Target is 5 pages (~2500 words)
    if word_count < 2000:
        logger.warning(f"Report may be too short: {word_count} words (target: 2500)")
    elif word_count > 3500:
        logger.warning(f"Report may be too long: {word_count} words (target: 2500)")

    return report
