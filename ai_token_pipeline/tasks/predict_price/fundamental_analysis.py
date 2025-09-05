"""Fundamental analysis prediction task for price prediction flow."""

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
async def fundamental_analysis(
    initial_research_docs: DocumentList,
    history_community_docs: DocumentList,
    market_metrics_docs: DocumentList,
    flow_options: TokenFlowOptions,
) -> MethodPrediction:
    """Perform fundamental analysis for price prediction.

    Analyzes tokenomics, utility, adoption metrics, team strength,
    partnerships, and competitive positioning to predict value.
    Multiple iterations of analysis with deep reasoning.
    """
    logger.info("Starting fundamental analysis prediction")

    # Extract research data
    initial_report = initial_research_docs.get_by("initial_research_report.md").text
    research_metadata = initial_research_docs.get_by("research_metadata.json").as_json()

    # Extract community and future plans
    community_report = history_community_docs.get_by("history_community_report.md").text

    # Extract market metrics
    market_data = market_metrics_docs.get_by("market_metrics.json").as_json()
    market_report = market_metrics_docs.get_by("market_metrics_report.md").text

    # Initialize conversation for iterative analysis
    messages = AIMessages()

    # Iteration 1: Tokenomics and value proposition
    logger.info("Iteration 1: Analyzing tokenomics and value proposition")
    prompt_1 = prompt_manager.get(
        "fundamental_iteration_1.jinja2",
        initial_report=initial_report,
        research_metadata=research_metadata,
        market_data=market_data,
    )

    response_1 = await llm.generate(
        model=flow_options.analysis_model, messages=AIMessages([prompt_1])
    )
    messages.append(prompt_1)
    messages.append(response_1)

    # Iteration 2: Adoption metrics and growth potential
    logger.info("Iteration 2: Analyzing adoption and growth potential")
    prompt_2 = prompt_manager.get(
        "fundamental_iteration_2.jinja2",
        previous_analysis=response_1.content,
        community_report=community_report,
        market_report=market_report,
    )

    response_2 = await llm.generate(
        model=flow_options.analysis_model, context=messages, messages=AIMessages([prompt_2])
    )
    messages.append(prompt_2)
    messages.append(response_2)

    # Iteration 3: Competitive analysis and moat
    logger.info("Iteration 3: Analyzing competitive positioning and moat")
    prompt_3 = prompt_manager.get(
        "fundamental_iteration_3.jinja2",
        previous_analysis=response_2.content,
        initial_report=initial_report,
    )

    response_3 = await llm.generate(
        model=flow_options.analysis_model, context=messages, messages=AIMessages([prompt_3])
    )
    messages.append(prompt_3)
    messages.append(response_3)

    # Iteration 4: Risk assessment and valuation
    logger.info("Iteration 4: Assessing risks and fair value")
    prompt_4 = prompt_manager.get(
        "fundamental_iteration_4.jinja2",
        previous_analysis=response_3.content,
        market_data=market_data,
    )

    response_4 = await llm.generate(
        model=flow_options.analysis_model, context=messages, messages=AIMessages([prompt_4])
    )
    messages.append(prompt_4)
    messages.append(response_4)

    # Final synthesis: Generate structured predictions
    logger.info("Synthesizing fundamental analysis predictions")
    synthesis_prompt = prompt_manager.get(
        "fundamental_synthesis.jinja2",
        iteration_1=response_1.content,
        iteration_2=response_2.content,
        iteration_3=response_3.content,
        iteration_4=response_4.content,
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
    prediction.method = "fundamental"

    logger.info(f"Fundamental analysis complete. Overall confidence: {prediction.confidence}")
    logger.info(f"Trend direction: {prediction.trend_direction}")

    return prediction
