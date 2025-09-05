"""Trading venues research task."""

from ai_pipeline_core import (
    AIMessages,
    PromptManager,
    get_pipeline_logger,
    llm,
    pipeline_task,
)

from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models.market_metrics import TradingVenues
from ai_token_pipeline.models.token_research import TokenBasicInfo

logger = get_pipeline_logger(__name__)
prompt_manager = PromptManager(__file__)


@pipeline_task
async def research_trading_venues(
    token_info: TokenBasicInfo,
    flow_options: TokenFlowOptions,
) -> TradingVenues:
    """Research exchange listings and trading venues.

    Identifies all centralized and decentralized exchanges where the
    token is traded, including trading pairs and volume distribution.

    Args:
        token_info: Basic token information for search context
        flow_options: Configuration with model selection

    Returns:
        TradingVenues with exchange and DEX listings
    """
    logger.info(f"Researching trading venues for {token_info.name} ({token_info.symbol})")

    # Build trading venues research prompt
    prompt = prompt_manager.get(
        "trading_venues.jinja2",
        token_name=token_info.name,
        token_symbol=token_info.symbol,
        blockchain=token_info.blockchain,
    )

    messages = AIMessages([prompt])

    # Step 1: Use search model with generate (not generate_structured)
    search_response = await llm.generate(
        model=flow_options.search_model,
        messages=messages,
    )

    # Step 2: Convert to structured output using small model
    structure_prompt = prompt_manager.get(
        "convert_venues_to_structure.jinja2",
        search_results=search_response.content,
    )

    structured_response = await llm.generate_structured(
        model=flow_options.small_model,
        response_format=TradingVenues,
        messages=AIMessages([structure_prompt]),
    )

    venues_data = structured_response.parsed

    logger.info(
        f"Trading venues research complete: {len(venues_data.centralized_exchanges)} CEX, "
        f"{len(venues_data.decentralized_exchanges)} DEX"
    )

    return venues_data
