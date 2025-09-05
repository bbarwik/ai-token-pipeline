"""Price history research task."""

from ai_pipeline_core import (
    AIMessages,
    PromptManager,
    get_pipeline_logger,
    llm,
    pipeline_task,
)

from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models.market_metrics import PriceHistory
from ai_token_pipeline.models.token_research import TokenBasicInfo

logger = get_pipeline_logger(__name__)
prompt_manager = PromptManager(__file__)


@pipeline_task
async def research_price_history(
    token_info: TokenBasicInfo,
    flow_options: TokenFlowOptions,
) -> PriceHistory:
    """Research historical price data and patterns.

    Analyzes price trends, volatility, support/resistance levels,
    and historical performance across different timeframes.

    Args:
        token_info: Basic token information for search context
        flow_options: Configuration with model selection

    Returns:
        PriceHistory with historical price analysis
    """
    logger.info(f"Researching price history for {token_info.name} ({token_info.symbol})")

    # Build price history research prompt
    prompt = prompt_manager.get(
        "price_history.jinja2",
        token_name=token_info.name,
        token_symbol=token_info.symbol,
    )

    messages = AIMessages([prompt])

    # Step 1: Use search model with generate (not generate_structured)
    search_response = await llm.generate(
        model=flow_options.search_model,
        messages=messages,
    )

    # Step 2: Convert to structured output using small model
    structure_prompt = prompt_manager.get(
        "convert_price_to_structure.jinja2",
        search_results=search_response.content,
    )

    structured_response = await llm.generate_structured(
        model=flow_options.small_model,
        response_format=PriceHistory,
        messages=AIMessages([structure_prompt]),
    )

    price_data = structured_response.parsed

    logger.info(
        f"Price history research complete: {len(price_data.price_data)} data points, "
        f"volatility: {price_data.volatility_30d:.1f}%"
    )

    return price_data
