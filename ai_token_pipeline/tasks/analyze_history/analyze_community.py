"""Task to analyze token community and governance."""

from ai_pipeline_core import (
    AIMessages,
    PromptManager,
    get_pipeline_logger,
    llm,
    pipeline_task,
)

from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models.history_community import CommunityAnalysis
from ai_token_pipeline.models.token_research import ResearchFindings

logger = get_pipeline_logger(__name__)
prompt_manager = PromptManager(__file__)


@pipeline_task
async def analyze_community(
    token_name: str,
    token_symbol: str,
    initial_research: ResearchFindings,
    flow_options: TokenFlowOptions,
) -> tuple[CommunityAnalysis, str]:
    """Analyze token community with multiple search iterations.

    Performs deep research on community size, engagement, governance,
    and sentiment, generating a comprehensive 5-page community report.

    Args:
        token_name: Name of the token
        token_symbol: Symbol of the token
        initial_research: Initial research findings from Flow 1
        flow_options: Flow configuration options

    Returns:
        Tuple of structured community data and 5-page markdown report
    """
    logger.info(f"Starting community analysis for {token_name} ({token_symbol})")

    # Build context from initial research
    context = f"""
    Token: {token_name} ({token_symbol})
    Use Cases: {", ".join(initial_research.use_cases) if initial_research.use_cases else "N/A"}
    Ecosystem: {initial_research.basic_info.blockchain if initial_research.basic_info else "N/A"}
    """

    # Iteration 1: Community size and platforms
    logger.info("Community iteration 1: Size and social platforms")
    prompt1 = prompt_manager.get(
        "community_analysis.jinja2",
        token_name=token_name,
        token_symbol=token_symbol,
        context=context,
        focus=(
            "community size, social media presence (Twitter/X, Discord, Telegram, Reddit), "
            "follower counts, active users"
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
        "convert_community_to_structure.jinja2",
        search_results=search_response1.content,
    )

    structured_response1 = await llm.generate_structured(
        model=flow_options.small_model,
        response_format=CommunityAnalysis,
        messages=AIMessages([structure_prompt1]),
    )
    community_data = structured_response1.parsed

    # Iteration 2: Engagement and governance
    logger.info("Community iteration 2: Engagement and governance")
    prompt2 = prompt_manager.get(
        "community_analysis.jinja2",
        token_name=token_name,
        token_symbol=token_symbol,
        context=context,
        focus=(
            "community engagement metrics, governance structure, DAO participation, "
            "proposal activity, voting patterns, key contributors and influencers"
        ),
        iteration=2,
        previous_findings=community_data.model_dump_json(indent=2),
    )

    # Step 1: Use search model with generate (not generate_structured)
    search_response2 = await llm.generate(
        model=flow_options.search_model,
        messages=AIMessages([prompt2]),
    )

    # Step 2: Convert to structured output using small model
    structure_prompt2 = prompt_manager.get(
        "convert_community_to_structure.jinja2",
        search_results=search_response2.content,
    )

    structured_response2 = await llm.generate_structured(
        model=flow_options.small_model,
        response_format=CommunityAnalysis,
        messages=AIMessages([structure_prompt2]),
    )

    # Merge findings
    if structured_response2.parsed.engagement_metrics:
        community_data.engagement_metrics.update(structured_response2.parsed.engagement_metrics)
    if structured_response2.parsed.governance_structure:
        community_data.governance_structure = structured_response2.parsed.governance_structure
    if structured_response2.parsed.dao_participation:
        community_data.dao_participation = structured_response2.parsed.dao_participation

    # Iteration 3: Community sentiment and culture
    logger.info("Community iteration 3: Sentiment and culture")
    prompt3 = prompt_manager.get(
        "community_analysis.jinja2",
        token_name=token_name,
        token_symbol=token_symbol,
        context=context,
        focus=(
            "community sentiment, culture, values, memes, narratives, "
            "developer activity, ecosystem growth, partnerships"
        ),
        iteration=3,
        previous_findings=community_data.model_dump_json(indent=2),
    )

    response3 = await llm.generate(
        model=flow_options.search_model,
        messages=AIMessages([prompt3]),
    )

    # Generate comprehensive 5-page community report
    logger.info("Generating comprehensive community report")
    synthesis_prompt = f"""
    # Generate Comprehensive Community Analysis Report

    Create a detailed 5-page (2500-3500 words) community analysis report for {token_name}.

    ## Community Data
    {community_data.model_dump_json(indent=2)}

    ## Additional Research
    {response3.content}

    ## Requirements
    1. Professional, analytical tone
    2. Data-driven insights with specific metrics
    3. 2500-3500 words (5 pages)
    4. Clear structure with subsections
    5. Focus on engagement, governance, and sentiment

    ## Structure
    1. Community Overview
    2. Social Media Presence & Growth
    3. Engagement Metrics & Activity
    4. Governance & DAO Participation
    5. Community Culture & Sentiment
    6. Developer Ecosystem
    7. Key Strengths & Challenges
    8. Community Growth Trajectory
    """

    report_response = await llm.generate(
        model=flow_options.synthesis_model,
        messages=AIMessages([synthesis_prompt]),
    )

    return community_data, report_response.content
