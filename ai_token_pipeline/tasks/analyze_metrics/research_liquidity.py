"""Token liquidity and TVL analysis task."""

from ai_pipeline_core import (
    AIMessages,
    PromptManager,
    get_pipeline_logger,
    llm,
    pipeline_task,
)

from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models.market_metrics import LiquidityMetrics
from ai_token_pipeline.models.token_research import TokenBasicInfo

logger = get_pipeline_logger(__name__)
prompt_manager = PromptManager(__file__)


@pipeline_task
async def research_liquidity(
    token_info: TokenBasicInfo,
    flow_options: TokenFlowOptions,
) -> LiquidityMetrics:
    """Research token liquidity, TVL, and pool information.

    Analyzes Total Value Locked, liquidity pools across chains,
    market depth, and slippage metrics.

    Args:
        token_info: Basic token information for search context
        flow_options: Configuration with model selection

    Returns:
        LiquidityMetrics with TVL and pool data
    """
    logger.info(f"Researching liquidity metrics for {token_info.name} ({token_info.symbol})")

    # Build liquidity research prompt
    prompt = prompt_manager.get(
        "liquidity_analysis.jinja2",
        token_name=token_info.name,
        token_symbol=token_info.symbol,
        blockchain=token_info.blockchain,
        contract_address=token_info.contract_address,
    )

    messages = AIMessages([prompt])

    # Step 1: Use search model with generate (not generate_structured)
    search_response = await llm.generate(
        model=flow_options.search_model,
        messages=messages,
    )

    # Step 2: Convert to structured output using small model
    structure_prompt = prompt_manager.get(
        "convert_liquidity_to_structure.jinja2",
        search_results=search_response.content,
    )

    structured_response = await llm.generate_structured(
        model=flow_options.small_model,
        response_format=LiquidityMetrics,
        messages=AIMessages([structure_prompt]),
    )

    liquidity_data = structured_response.parsed

    logger.info(
        f"Liquidity analysis complete: TVL ${liquidity_data.total_value_locked:,.0f}, "
        f"{len(liquidity_data.primary_pools)} primary pools"
    )

    return liquidity_data
