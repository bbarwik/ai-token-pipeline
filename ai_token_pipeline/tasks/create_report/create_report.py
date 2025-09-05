"""Create comprehensive report task implementation."""

from ai_pipeline_core import (
    AIMessages,
    PromptManager,
    get_pipeline_logger,
    llm,
    pipeline_task,
)

from ai_token_pipeline.documents import InitialResearchDocument
from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models import ResearchFindings

logger = get_pipeline_logger(__name__)
prompt_manager = PromptManager(__file__)


@pipeline_task
async def create_report(
    research_findings: ResearchFindings, flow_options: TokenFlowOptions
) -> InitialResearchDocument:
    """Create comprehensive 15-20 page research report from findings.

    Synthesizes all research iterations into a professional,
    detailed report suitable for investors and analysts.

    Args:
        research_findings: Complete research findings from all iterations
        flow_options: Flow configuration options

    Returns:
        InitialResearchDocument containing the comprehensive report
    """
    logger.info(f"Creating comprehensive report for {research_findings.basic_info.name}")

    # Calculate target word count (assuming ~250 words per page)
    min_words = flow_options.min_pages_initial * 250
    max_words = flow_options.max_pages_initial * 250
    target_words = (min_words + max_words) // 2

    # Generate comprehensive report
    prompt = prompt_manager.get(
        "create_report.jinja2",
        findings=research_findings.model_dump(),
        min_words=min_words,
        max_words=max_words,
        target_words=target_words,
        min_pages=flow_options.min_pages_initial,
        max_pages=flow_options.max_pages_initial,
    )

    logger.info(
        f"Generating {flow_options.min_pages_initial}-{flow_options.max_pages_initial} page report"
    )

    response = await llm.generate(model=flow_options.synthesis_model, messages=AIMessages([prompt]))

    report_content = response.content

    # Create the report document
    report_doc = InitialResearchDocument.create(
        name=InitialResearchDocument.FILES.REPORT, content=report_content
    )

    word_count = len(report_content.split())
    page_estimate = word_count // 250

    logger.info(
        f"Created {page_estimate} page report "
        f"({word_count} words) for {research_findings.basic_info.name}"
    )

    return report_doc
