"""Market cap research task."""

from ai_pipeline_core import (
    AIMessages,
    PromptManager,
    get_pipeline_logger,
    llm,
    pipeline_task,
)

from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models.market_metrics import MarketData
from ai_token_pipeline.models.token_research import TokenBasicInfo

logger = get_pipeline_logger(__name__)
prompt_manager = PromptManager(__file__)


@pipeline_task
async def research_market_cap(
    token_info: TokenBasicInfo,
    flow_options: TokenFlowOptions,
) -> MarketData:
    """Research current and historical market cap data.

    Gathers comprehensive market data including market cap, volume,
    price changes, and historical highs/lows.

    Args:
        token_info: Basic token information for search context
        flow_options: Configuration with model selection

    Returns:
        MarketData with comprehensive market metrics
    """
    logger.info(f"Researching market cap for {token_info.name} ({token_info.symbol})")

    # Build market cap research prompt
    prompt = prompt_manager.get(
        "market_cap_research.jinja2",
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
        "convert_market_to_structure.jinja2",
        search_results=search_response.content,
    )

    structured_response = await llm.generate_structured(
        model=flow_options.small_model,
        response_format=MarketData,
        messages=AIMessages([structure_prompt]),
    )

    market_data = structured_response.parsed

    logger.info(
        f"Market cap research complete: ${market_data.market_cap:,.0f}, "
        f"24h volume: ${market_data.volume_24h:,.0f}"
    )

    return market_data
