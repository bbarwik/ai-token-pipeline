"""Sentiment analysis prediction task for price prediction flow."""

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
async def sentiment_analysis(
    initial_research_docs: DocumentList,
    history_community_docs: DocumentList,
    market_metrics_docs: DocumentList,
    flow_options: TokenFlowOptions,
) -> MethodPrediction:
    """Perform sentiment analysis for price prediction.

    Analyzes community sentiment, social media trends, news coverage,
    developer activity, and market psychology to predict price movements.
    Multiple iterations of analysis with deep reasoning.
    """
    logger.info("Starting sentiment analysis prediction")

    # Extract community data
    community_analysis = history_community_docs.get_by("community_analysis.md").text
    history_report = history_community_docs.get_by("history_community_report.md").text

    # Extract market sentiment indicators
    market_data = market_metrics_docs.get_by("market_metrics.json").as_json()
    market_report = market_metrics_docs.get_by("market_metrics_report.md").text

    # Extract basic info for context
    initial_report = initial_research_docs.get_by("initial_research_report.md").text

    # Initialize conversation for iterative analysis
    messages = AIMessages()

    # Iteration 1: Community sentiment and engagement
    logger.info("Iteration 1: Analyzing community sentiment and engagement")
    prompt_1 = prompt_manager.get(
        "sentiment_iteration_1.jinja2",
        community_analysis=community_analysis,
        history_report=history_report,
        market_data=market_data,
    )

    response_1 = await llm.generate(
        model=flow_options.analysis_model, messages=AIMessages([prompt_1])
    )
    messages.append(prompt_1)
    messages.append(response_1)

    # Iteration 2: Market psychology and momentum
    logger.info("Iteration 2: Analyzing market psychology and momentum")
    prompt_2 = prompt_manager.get(
        "sentiment_iteration_2.jinja2",
        previous_analysis=response_1.content,
        market_report=market_report,
    )

    response_2 = await llm.generate(
        model=flow_options.analysis_model, context=messages, messages=AIMessages([prompt_2])
    )
    messages.append(prompt_2)
    messages.append(response_2)

    # Iteration 3: News sentiment and narrative analysis
    logger.info("Iteration 3: Analyzing news sentiment and market narrative")
    prompt_3 = prompt_manager.get(
        "sentiment_iteration_3.jinja2",
        previous_analysis=response_2.content,
        initial_report=initial_report,
    )

    response_3 = await llm.generate(
        model=flow_options.analysis_model, context=messages, messages=AIMessages([prompt_3])
    )
    messages.append(prompt_3)
    messages.append(response_3)

    # Final synthesis: Generate structured predictions
    logger.info("Synthesizing sentiment analysis predictions")
    synthesis_prompt = prompt_manager.get(
        "sentiment_synthesis.jinja2",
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
    prediction.method = "sentiment"

    logger.info(f"Sentiment analysis complete. Overall confidence: {prediction.confidence}")
    logger.info(f"Trend direction: {prediction.trend_direction}")

    return prediction
