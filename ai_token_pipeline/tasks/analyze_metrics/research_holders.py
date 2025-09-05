"""Token holders analysis task."""

from ai_pipeline_core import (
    AIMessages,
    PromptManager,
    get_pipeline_logger,
    llm,
    pipeline_task,
)

from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models.market_metrics import HolderAnalysis
from ai_token_pipeline.models.token_research import TokenBasicInfo

logger = get_pipeline_logger(__name__)
prompt_manager = PromptManager(__file__)


@pipeline_task
async def research_holders(
    token_info: TokenBasicInfo,
    flow_options: TokenFlowOptions,
) -> HolderAnalysis:
    """Research token holder distribution and whale analysis.

    Analyzes token holder patterns, concentration metrics, and
    identifies major holders including exchanges and institutions.

    Args:
        token_info: Basic token information for search context
        flow_options: Configuration with model selection

    Returns:
        HolderAnalysis with distribution metrics
    """
    logger.info(f"Researching holder distribution for {token_info.name} ({token_info.symbol})")

    # Build holder analysis prompt
    prompt = prompt_manager.get(
        "holders_analysis.jinja2",
        token_name=token_info.name,
        token_symbol=token_info.symbol,
        blockchain=token_info.blockchain,
        contract_address=token_info.contract_address,
        total_supply=token_info.total_supply,
        circulating_supply=token_info.circulating_supply,
    )

    messages = AIMessages([prompt])

    # Step 1: Use search model with generate (not generate_structured)
    search_response = await llm.generate(
        model=flow_options.search_model,
        messages=messages,
    )

    # Step 2: Convert to structured output using small model
    structure_prompt = prompt_manager.get(
        "convert_holders_to_structure.jinja2",
        search_results=search_response.content,
    )

    structured_response = await llm.generate_structured(
        model=flow_options.small_model,
        response_format=HolderAnalysis,
        messages=AIMessages([structure_prompt]),
    )

    holder_data = structured_response.parsed

    logger.info(
        f"Holder analysis complete: {holder_data.total_holders} holders, "
        f"top 10 own {holder_data.top_10_percentage:.1f}%"
    )

    return holder_data
