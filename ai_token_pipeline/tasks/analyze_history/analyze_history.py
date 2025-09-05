"""Task to analyze token history and milestones."""

from ai_pipeline_core import (
    AIMessages,
    PromptManager,
    get_pipeline_logger,
    llm,
    pipeline_task,
)

from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models.history_community import TokenHistory
from ai_token_pipeline.models.token_research import ResearchFindings

logger = get_pipeline_logger(__name__)
prompt_manager = PromptManager(__file__)


@pipeline_task
async def analyze_history(
    token_name: str,
    token_symbol: str,
    initial_research: ResearchFindings,
    flow_options: TokenFlowOptions,
) -> tuple[TokenHistory, str]:
    """Analyze token history with multiple search iterations.

    Performs deep research on token launch, milestones, and evolution,
    generating a comprehensive 5-page history report.

    Args:
        token_name: Name of the token
        token_symbol: Symbol of the token
        initial_research: Initial research findings from Flow 1
        flow_options: Flow configuration options

    Returns:
        Tuple of structured history data and 5-page markdown report
    """
    logger.info(f"Starting history analysis for {token_name} ({token_symbol})")

    # Build context from initial research
    context = f"""
    Token: {token_name} ({token_symbol})
    Basic Info: {initial_research.basic_info.model_dump_json()}
    Economics: {
        initial_research.economics.model_dump_json() if initial_research.economics else "N/A"
    }
    """

    # Iteration 1: Launch and early history
    logger.info("History iteration 1: Launch and early history")
    prompt1 = prompt_manager.get(
        "history_research.jinja2",
        token_name=token_name,
        token_symbol=token_symbol,
        context=context,
        focus=(
            "token launch, initial distribution, founding team, "
            "early development, genesis block or contract deployment"
        ),
        iteration=1,
        previous_findings=None,
    )

    # Step 1: Use search model with generate (not generate_structured)
    search_response1 = await llm.generate(
        model=flow_options.search_model,
        messages=AIMessages([prompt1]),
    )

    # Step 2: Convert to structured output using small model
    structure_prompt1 = prompt_manager.get(
        "convert_history_to_structure.jinja2",
        search_results=search_response1.content,
    )

    structured_response1 = await llm.generate_structured(
        model=flow_options.small_model,
        response_format=TokenHistory,
        messages=AIMessages([structure_prompt1]),
    )
    history_data = structured_response1.parsed

    # Iteration 2: Major milestones and partnerships
    logger.info("History iteration 2: Milestones and partnerships")
    prompt2 = prompt_manager.get(
        "history_research.jinja2",
        token_name=token_name,
        token_symbol=token_symbol,
        context=context,
        focus=(
            "major milestones, protocol upgrades, partnerships, integrations, "
            "exchange listings, significant events, hard forks or migrations"
        ),
        iteration=2,
        previous_findings=history_data.model_dump_json(indent=2),
    )

    # Step 1: Use search model with generate (not generate_structured)
    search_response2 = await llm.generate(
        model=flow_options.search_model,
        messages=AIMessages([prompt2]),
    )

    # Step 2: Convert to structured output using small model
    structure_prompt2 = prompt_manager.get(
        "convert_history_to_structure.jinja2",
        search_results=search_response2.content,
    )

    structured_response2 = await llm.generate_structured(
        model=flow_options.small_model,
        response_format=TokenHistory,
        messages=AIMessages([structure_prompt2]),
    )

    # Merge findings
    if structured_response2.parsed.major_milestones:
        history_data.major_milestones.extend(structured_response2.parsed.major_milestones)
    if structured_response2.parsed.key_partnerships:
        history_data.key_partnerships.extend(structured_response2.parsed.key_partnerships)
    if structured_response2.parsed.protocol_upgrades:
        history_data.protocol_upgrades.extend(structured_response2.parsed.protocol_upgrades)

    # Iteration 3: Recent developments and evolution
    logger.info("History iteration 3: Recent developments")
    prompt3 = prompt_manager.get(
        "history_research.jinja2",
        token_name=token_name,
        token_symbol=token_symbol,
        context=context,
        focus=(
            "recent developments (last 12 months), current status, evolution of the project, "
            "team changes, funding rounds, regulatory developments"
        ),
        iteration=3,
        previous_findings=history_data.model_dump_json(indent=2),
    )

    response3 = await llm.generate(
        model=flow_options.search_model,
        messages=AIMessages([prompt3]),
    )

    # Generate comprehensive 5-page history report
    logger.info("Generating comprehensive history report")
    synthesis_prompt = f"""
    # Generate Comprehensive Token History Report

    Create a detailed 5-page (2500-3500 words) historical analysis report for {token_name}.

    ## History Data
    {history_data.model_dump_json(indent=2)}

    ## Recent Developments
    {response3.content}

    ## Requirements
    1. Chronological narrative structure
    2. Specific dates and events
    3. 2500-3500 words (5 pages)
    4. Professional, analytical tone
    5. Focus on significant events and their impact

    ## Structure
    1. Genesis & Launch
    2. Early Development Phase
    3. Major Milestones Timeline
    4. Key Partnerships & Integrations
    5. Protocol Evolution & Upgrades
    6. Recent Developments (Last 12 Months)
    7. Current Status
    8. Historical Impact Analysis
    """

    report_response = await llm.generate(
        model=flow_options.synthesis_model,
        messages=AIMessages([synthesis_prompt]),
    )

    return history_data, report_response.content
