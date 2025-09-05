"""Technical analysis prediction task for price prediction flow."""

from ai_pipeline_core import (
    AIMessages,
    DocumentList,
    PromptManager,
    get_pipeline_logger,
    llm,
    pipeline_task,
)

# Document types are received as DocumentLists, no need to import them
from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models.price_prediction import MethodPrediction

logger = get_pipeline_logger(__name__)
prompt_manager = PromptManager(__file__)


@pipeline_task
async def technical_analysis(
    initial_research_docs: DocumentList,
    history_community_docs: DocumentList,
    market_metrics_docs: DocumentList,
    flow_options: TokenFlowOptions,
) -> MethodPrediction:
    """Perform technical analysis for price prediction.

    Uses price history, chart patterns, technical indicators,
    and market structure to predict future price movements.
    Multiple iterations of analysis with deep reasoning.
    """
    logger.info("Starting technical analysis prediction")

    # Extract market data
    market_data = market_metrics_docs.get_by("market_metrics.json").as_json()
    market_report = market_metrics_docs.get_by("market_metrics_report.md").text

    # Extract basic info (unused but available if needed)
    # initial_report = initial_research_docs.filter_by("initial_research_report.md")[0].text

    # Initialize conversation for iterative analysis
    messages = AIMessages()

    # Iteration 1: Price history and trend analysis
    logger.info("Iteration 1: Analyzing price history and trends")
    prompt_1 = prompt_manager.get(
        "technical_iteration_1.jinja2", market_data=market_data, market_report=market_report
    )

    response_1 = await llm.generate(
        model=flow_options.analysis_model, messages=AIMessages([prompt_1])
    )
    messages.append(prompt_1)
    messages.append(response_1)

    # Iteration 2: Support/resistance and chart patterns
    logger.info("Iteration 2: Analyzing support/resistance and patterns")
    prompt_2 = prompt_manager.get(
        "technical_iteration_2.jinja2", previous_analysis=response_1.content
    )

    response_2 = await llm.generate(
        model=flow_options.analysis_model, context=messages, messages=AIMessages([prompt_2])
    )
    messages.append(prompt_2)
    messages.append(response_2)

    # Iteration 3: Volume analysis and market structure
    logger.info("Iteration 3: Analyzing volume and market structure")
    prompt_3 = prompt_manager.get(
        "technical_iteration_3.jinja2", previous_analysis=response_2.content
    )

    response_3 = await llm.generate(
        model=flow_options.analysis_model, context=messages, messages=AIMessages([prompt_3])
    )
    messages.append(prompt_3)
    messages.append(response_3)

    # Final synthesis: Generate structured predictions
    logger.info("Synthesizing technical analysis predictions")
    synthesis_prompt = prompt_manager.get(
        "technical_synthesis.jinja2",
        iteration_1=response_1.content,
        iteration_2=response_2.content,
        iteration_3=response_3.content,
        token_name=market_data.get("token_name", "Unknown"),
        current_price=market_data.get("current_price", 0),
    )

    final_response = await llm.generate_structured(
        model=flow_options.analysis_model,
        response_format=MethodPrediction,
        context=messages,
        messages=AIMessages([synthesis_prompt]),
    )

    prediction = final_response.parsed
    # Ensure method is set correctly
    prediction.method = "technical"

    logger.info(f"Technical analysis complete. Overall confidence: {prediction.confidence}")
    logger.info(f"Trend direction: {prediction.trend_direction}")

    return prediction
