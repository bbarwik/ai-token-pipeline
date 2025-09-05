"""Generate investment recommendations based on all research."""

from ai_pipeline_core import (
    AIMessages,
    PromptManager,
    get_pipeline_logger,
    llm,
    pipeline_task,
)

from ai_token_pipeline.documents.flow import (
    HistoryCommunityDocument,
    InitialResearchDocument,
    MarketMetricsDocument,
    PricePredictionDocument,
)
from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models.report_sections import InvestmentRecommendation

logger = get_pipeline_logger(__name__)
prompt_manager = PromptManager(__file__)


@pipeline_task
async def generate_recommendations(
    initial_research: InitialResearchDocument,
    history_community: HistoryCommunityDocument,
    market_metrics: MarketMetricsDocument,
    price_prediction: PricePredictionDocument,
    flow_options: TokenFlowOptions,
) -> InvestmentRecommendation:
    """Generate comprehensive investment recommendations.

    Synthesizes all research findings to produce actionable investment
    recommendations with risk management strategies.
    """
    logger.info("Generating investment recommendations")

    # Extract all research data
    initial_data = initial_research.as_json() if initial_research.name.endswith('.json') else initial_research.text
    history_data = history_community.text  # This is markdown report
    market_data = market_metrics.as_json() if market_metrics.name.endswith('.json') else market_metrics.text
    price_data = price_prediction.as_json() if price_prediction.name.endswith('.json') else price_prediction.text

    # Generate recommendations
    prompt = prompt_manager.get(
        "recommendations.jinja2",
        initial_research=initial_data,
        history_community=history_data,
        market_metrics=market_data,
        price_prediction=price_data,
    )

    response = await llm.generate_structured(
        model=flow_options.synthesis_model,
        response_format=InvestmentRecommendation,
        messages=AIMessages([prompt]),
    )

    recommendations = response.parsed
    logger.info(
        f"Generated {recommendations.recommendation_type} recommendation "
        f"with {recommendations.confidence_level} confidence"
    )

    return recommendations
