"""Research token task implementation."""

from ai_pipeline_core import (
    AIMessages,
    PromptManager,
    get_pipeline_logger,
    llm,
    pipeline_task,
)

from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models.token_research import ResearchFindings

logger = get_pipeline_logger(__name__)
prompt_manager = PromptManager(__file__)


@pipeline_task
async def research_token(
    token_description: str,
    iteration: int,
    previous_findings: ResearchFindings | None,
    flow_options: TokenFlowOptions,
) -> ResearchFindings:
    """Conduct iterative token research using search models.

    Performs deep research on a token through multiple iterations,
    each focusing on different aspects of the token.

    Args:
        token_description: User-provided token description
        iteration: Research iteration number (1-3)
        previous_findings: Findings from previous iteration if any
        flow_options: Flow configuration options

    Returns:
        ResearchFindings with comprehensive token data
    """
    logger.info(f"Starting research iteration {iteration} for token")

    # Define search focus based on iteration
    search_focuses = {
        1: (
            "basic token information, official website, tokenomics, "
            "token distribution, official documentation, whitepaper"
        ),
        2: (
            "technical architecture, blockchain platform, smart contracts, "
            "security audits, technical features, consensus mechanism"
        ),
        3: (
            "ecosystem partnerships, use cases, real-world adoption, "
            "community metrics, development activity, future roadmap"
        ),
    }

    search_focus = search_focuses.get(iteration, search_focuses[1])

    # Select appropriate prompt template
    if iteration == 1:
        prompt_template = "initial_research.jinja2"
    elif iteration == 3:
        prompt_template = "synthesize_findings.jinja2"
    else:
        prompt_template = "refine_research.jinja2"

    # Build prompt with context
    prompt = prompt_manager.get(
        prompt_template,
        token_description=token_description,
        search_focus=search_focus,
        iteration=iteration,
        previous_findings=previous_findings.model_dump() if previous_findings else None,
    )

    # Execute search-based research
    logger.info(f"Executing search for iteration {iteration}: {search_focus}")

    # Step 1: Use search model with generate (not generate_structured)
    search_response = await llm.generate(
        model=flow_options.search_model,
        messages=AIMessages([prompt]),
    )

    # Step 2: Convert to structured output using small model
    structure_prompt = prompt_manager.get(
        "convert_to_structure.jinja2",
        search_results=search_response.content,
    )

    structured_response = await llm.generate_structured(
        model=flow_options.small_model,
        response_format=ResearchFindings,
        messages=AIMessages([structure_prompt]),
    )

    findings = structured_response.parsed

    logger.info(f"Completed research iteration {iteration} - found {findings.basic_info.name}")

    return findings
