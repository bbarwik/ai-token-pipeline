"""Synthesize predictions task for combining all analysis methods."""

from datetime import datetime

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
from ai_token_pipeline.models.price_prediction import (
    ConsensusPrediction,
    MethodPrediction,
    PricePredictionAnalysis,
)

logger = get_pipeline_logger(__name__)
prompt_manager = PromptManager(__file__)


@pipeline_task
async def synthesize_predictions(
    technical_prediction: MethodPrediction,
    fundamental_prediction: MethodPrediction,
    sentiment_prediction: MethodPrediction,
    market_metrics_docs: DocumentList,
    flow_options: TokenFlowOptions,
) -> PricePredictionAnalysis:
    """Synthesize predictions from all analysis methods into consensus view.

    Combines technical, fundamental, and sentiment predictions,
    resolves conflicts, weighs confidence levels, and produces
    final consolidated price predictions with recommendations.
    """
    logger.info("Starting prediction synthesis")

    # Extract market data for context
    market_data = market_metrics_docs.get_by("market_metrics.json").as_json()

    # Initialize conversation for synthesis
    messages = AIMessages()

    # Step 1: Compare and contrast predictions
    logger.info("Step 1: Comparing predictions across methods")
    comparison_prompt = prompt_manager.get(
        "compare_predictions.jinja2",
        technical=technical_prediction.model_dump(),
        fundamental=fundamental_prediction.model_dump(),
        sentiment=sentiment_prediction.model_dump(),
    )

    comparison_response = await llm.generate(
        model=flow_options.analysis_model, messages=AIMessages([comparison_prompt])
    )
    messages.append(comparison_prompt)
    messages.append(comparison_response)

    # Step 2: Resolve conflicts and find consensus
    logger.info("Step 2: Resolving conflicts and finding consensus")
    consensus_prompt = prompt_manager.get(
        "find_consensus.jinja2",
        comparison_analysis=comparison_response.content,
        technical_confidence=technical_prediction.confidence,
        fundamental_confidence=fundamental_prediction.confidence,
        sentiment_confidence=sentiment_prediction.confidence,
    )

    consensus_response = await llm.generate(
        model=flow_options.analysis_model, context=messages, messages=AIMessages([consensus_prompt])
    )
    messages.append(consensus_prompt)
    messages.append(consensus_response)

    # Step 3: Generate final consensus predictions
    logger.info("Step 3: Generating consensus predictions")
    final_consensus_prompt = prompt_manager.get(
        "generate_consensus.jinja2",
        consensus_analysis=consensus_response.content,
        current_price=market_data.get("current_price", 0),
    )

    consensus_prediction = await llm.generate_structured(
        model=flow_options.analysis_model,
        response_format=ConsensusPrediction,
        context=messages,
        messages=AIMessages([final_consensus_prompt]),
    )

    # Step 4: Assess market conditions and context
    logger.info("Step 4: Assessing market conditions")
    market_context_prompt = prompt_manager.get(
        "market_context.jinja2",
        market_data=market_data,
        consensus=consensus_prediction.parsed.model_dump(),
    )

    market_context_response = await llm.generate(
        model=flow_options.analysis_model,
        context=messages,
        messages=AIMessages([market_context_prompt]),
    )

    # Parse market context response
    context_lines = market_context_response.content.strip().split("\n")
    market_conditions = ""
    sector_performance = ""
    assumptions: list[str] = []
    limitations: list[str] = []

    current_section = None
    for line in context_lines:
        line = line.strip()
        if "Market Conditions:" in line:
            current_section = "conditions"
        elif "Sector Performance:" in line:
            current_section = "sector"
        elif "Assumptions:" in line:
            current_section = "assumptions"
        elif "Limitations:" in line:
            current_section = "limitations"
        elif line:
            if current_section == "conditions" and not market_conditions:
                market_conditions = line
            elif current_section == "sector" and not sector_performance:
                sector_performance = line
            elif current_section == "assumptions" and line.startswith("-"):
                assumptions.append(line[1:].strip())
            elif current_section == "limitations" and line.startswith("-"):
                limitations.append(line[1:].strip())

    # Construct final analysis
    final_analysis = PricePredictionAnalysis(
        token_name=market_data.get("token_name", "Unknown"),
        token_symbol=market_data.get("token_symbol", "Unknown"),
        analysis_date=datetime.now().strftime("%Y-%m-%d"),
        current_price=market_data.get("current_price", 0),
        market_cap=market_data.get("market_cap", 0),
        volume_24h=market_data.get("volume_24h", 0),
        technical_analysis=technical_prediction,
        fundamental_analysis=fundamental_prediction,
        sentiment_analysis=sentiment_prediction,
        consensus=consensus_prediction.parsed,
        market_conditions=market_conditions or "Current crypto market showing mixed signals",
        sector_performance=sector_performance
        or "Sector performance varies across different categories",
        major_assumptions=assumptions
        or [
            "Market conditions remain relatively stable",
            "No major regulatory changes",
            "Project continues development as planned",
            "Crypto adoption trend continues",
        ],
        limitations=limitations
        or [
            "Predictions based on currently available information",
            "Crypto markets are highly volatile and unpredictable",
            "External events can significantly impact prices",
            "Past performance does not guarantee future results",
        ],
    )

    logger.info(f"Synthesis complete. Overall trend: {final_analysis.consensus.overall_trend}")
    logger.info(f"Investment recommendation: {final_analysis.consensus.recommendation}")
    logger.info(f"Average confidence: {final_analysis.consensus.average_confidence:.2%}")

    return final_analysis
