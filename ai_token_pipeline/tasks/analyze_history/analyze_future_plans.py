"""Task to analyze token future plans and roadmap."""

from ai_pipeline_core import (
    AIMessages,
    PromptManager,
    get_pipeline_logger,
    llm,
    pipeline_task,
)

from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models.history_community import FuturePlans
from ai_token_pipeline.models.token_research import ResearchFindings

logger = get_pipeline_logger(__name__)
prompt_manager = PromptManager(__file__)


@pipeline_task
async def analyze_future_plans(
    token_name: str,
    token_symbol: str,
    initial_research: ResearchFindings,
    flow_options: TokenFlowOptions,
) -> tuple[FuturePlans, str]:
    """Analyze token future plans with multiple search iterations.

    Performs deep research on roadmap, upcoming developments, and long-term vision,
    generating a comprehensive 5-page future plans report.

    Args:
        token_name: Name of the token
        token_symbol: Symbol of the token
        initial_research: Initial research findings from Flow 1
        flow_options: Flow configuration options

    Returns:
        Tuple of structured future plans data and 5-page markdown report
    """
    logger.info(f"Starting future plans analysis for {token_name} ({token_symbol})")

    # Build context from initial research
    context = f"""
    Token: {token_name} ({token_symbol})
    Current Use Cases: {
        ", ".join(initial_research.use_cases) if initial_research.use_cases else "N/A"
    }
    Opportunities: {
        ", ".join(initial_research.opportunities) if initial_research.opportunities else "N/A"
    }
    """

    # Iteration 1: Official roadmap and announced plans
    logger.info("Future plans iteration 1: Official roadmap")
    prompt1 = prompt_manager.get(
        "future_plans.jinja2",
        token_name=token_name,
        token_symbol=token_symbol,
        context=context,
        focus=(
            "official roadmap, announced features, upcoming releases, "
            "development milestones, planned integrations"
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
        "convert_future_to_structure.jinja2",
        search_results=search_response1.content,
    )

    structured_response1 = await llm.generate_structured(
        model=flow_options.small_model,
        response_format=FuturePlans,
        messages=AIMessages([structure_prompt1]),
    )
    future_data = structured_response1.parsed

    # Iteration 2: Technical developments and scaling solutions
    logger.info("Future plans iteration 2: Technical developments")
    prompt2 = prompt_manager.get(
        "future_plans.jinja2",
        token_name=token_name,
        token_symbol=token_symbol,
        context=context,
        focus=(
            "technical improvements, scaling solutions, protocol upgrades, "
            "security enhancements, interoperability plans"
        ),
        iteration=2,
        previous_findings=future_data.model_dump_json(indent=2),
    )

    # Step 1: Use search model with generate (not generate_structured)
    search_response2 = await llm.generate(
        model=flow_options.search_model,
        messages=AIMessages([prompt2]),
    )

    # Step 2: Convert to structured output using small model
    structure_prompt2 = prompt_manager.get(
        "convert_future_to_structure.jinja2",
        search_results=search_response2.content,
    )

    structured_response2 = await llm.generate_structured(
        model=flow_options.small_model,
        response_format=FuturePlans,
        messages=AIMessages([structure_prompt2]),
    )

    # Merge findings
    if structured_response2.parsed.roadmap_items:
        future_data.roadmap_items.extend(structured_response2.parsed.roadmap_items)
    if structured_response2.parsed.upcoming_features:
        future_data.upcoming_features.extend(structured_response2.parsed.upcoming_features)
    if structured_response2.parsed.technical_improvements:
        future_data.technical_improvements.extend(
            structured_response2.parsed.technical_improvements
        )

    # Iteration 3: Long-term vision and strategic goals
    logger.info("Future plans iteration 3: Long-term vision")
    prompt3 = prompt_manager.get(
        "future_plans.jinja2",
        token_name=token_name,
        token_symbol=token_symbol,
        context=context,
        focus=(
            "long-term vision, strategic goals, market expansion plans, "
            "ecosystem growth, potential partnerships, adoption strategies"
        ),
        iteration=3,
        previous_findings=future_data.model_dump_json(indent=2),
    )

    response3 = await llm.generate(
        model=flow_options.search_model,
        messages=AIMessages([prompt3]),
    )

    # Generate comprehensive 5-page future plans report
    logger.info("Generating comprehensive future plans report")
    synthesis_prompt = f"""
    # Generate Comprehensive Future Plans Report

    Create a detailed 5-page (2500-3500 words) future plans analysis report for {token_name}.

    ## Future Plans Data
    {future_data.model_dump_json(indent=2)}

    ## Strategic Vision Research
    {response3.content}

    ## Requirements
    1. Forward-looking, strategic perspective
    2. Specific timelines and milestones
    3. 2500-3500 words (5 pages)
    4. Professional, analytical tone
    5. Balance optimism with realistic assessment

    ## Structure
    1. Executive Roadmap Overview
    2. Near-Term Developments (3-6 months)
    3. Medium-Term Goals (6-12 months)
    4. Long-Term Vision (1-3 years)
    5. Technical Evolution Plans
    6. Ecosystem Expansion Strategy
    7. Potential Challenges & Mitigation
    8. Success Metrics & KPIs
    """

    report_response = await llm.generate(
        model=flow_options.synthesis_model,
        messages=AIMessages([synthesis_prompt]),
    )

    return future_data, report_response.content
