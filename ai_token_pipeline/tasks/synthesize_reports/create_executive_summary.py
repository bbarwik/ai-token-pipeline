"""Create executive summary for the final report."""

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
from ai_token_pipeline.models.report_sections import ExecutiveSummary

logger = get_pipeline_logger(__name__)
prompt_manager = PromptManager(__file__)


@pipeline_task
async def create_executive_summary(
    initial_research: InitialResearchDocument,
    history_community: HistoryCommunityDocument,
    market_metrics: MarketMetricsDocument,
    price_prediction: PricePredictionDocument,
    flow_options: TokenFlowOptions,
) -> ExecutiveSummary:
    """Create a 2-page executive summary of all findings.

    Synthesizes key insights from all research stages into a concise
    executive summary suitable for high-level decision makers.
    """
    logger.info("Creating executive summary from all research documents")

    # Extract key data from each document
    # Initial research has JSON metadata
    initial_data = initial_research.as_json() if initial_research.name.endswith('.json') else initial_research.text
    # History/community documents are markdown reports
    history_data = history_community.text
    # Market metrics has JSON data
    market_data = market_metrics.as_json() if market_metrics.name.endswith('.json') else market_metrics.text
    # Price prediction has JSON data
    price_data = price_prediction.as_json() if price_prediction.name.endswith('.json') else price_prediction.text

    # Prepare the synthesis prompt
    prompt = prompt_manager.get(
        "executive_summary.jinja2",
        initial_research=initial_data,
        history_community=history_data,
        market_metrics=market_data,
        price_prediction=price_data,
        min_words=600,  # ~2 pages
        max_words=800,
    )

    # Generate the executive summary
    response = await llm.generate_structured(
        model=flow_options.synthesis_model,
        response_format=ExecutiveSummary,
        messages=AIMessages([prompt]),
    )

    summary = response.parsed
    logger.info(f"Created executive summary with {len(summary.key_findings)} key findings")

    return summary
