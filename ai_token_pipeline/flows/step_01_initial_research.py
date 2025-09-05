"""Initial token research flow implementation."""

from ai_pipeline_core import (
    DocumentList,
    FlowConfig,
    get_pipeline_logger,
    pipeline_flow,
)

from ai_token_pipeline.documents.flow.initial_research_document import (
    InitialResearchDocument,
)
from ai_token_pipeline.documents.input.input_document import InputDocument
from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models.token_research import ResearchFindings
from ai_token_pipeline.tasks.create_report.create_report import create_report
from ai_token_pipeline.tasks.research_token.research_token import research_token

logger = get_pipeline_logger(__name__)


class InitialResearchFlowConfig(FlowConfig):
    """Configuration for initial research flow."""

    INPUT_DOCUMENT_TYPES = [InputDocument]
    OUTPUT_DOCUMENT_TYPE = InitialResearchDocument


@pipeline_flow
async def step_01_initial_research(
    project_name: str, documents: DocumentList, flow_options: TokenFlowOptions
) -> DocumentList:
    """Conduct comprehensive initial token research.

    Performs iterative research on a token through multiple search iterations,
    each building on previous findings, then synthesizes everything into a
    comprehensive 15-20 page report.

    Args:
        project_name: Name of the analysis project
        documents: Input documents containing token description
        flow_options: Flow configuration options

    Returns:
        DocumentList containing the comprehensive research report
    """
    logger.info(f"Starting initial research flow for project: {project_name}")

    # Get input document
    input_doc = documents.get_by(InputDocument)
    token_description = input_doc.text
    logger.info(f"Processing token description: {len(token_description)} characters")

    # Perform iterative research
    findings: ResearchFindings | None = None
    for iteration in range(1, flow_options.research_iterations + 1):
        logger.info(f"Starting research iteration {iteration}/{flow_options.research_iterations}")
        findings = await research_token(
            token_description=token_description,
            iteration=iteration,
            previous_findings=findings,
            flow_options=flow_options,
        )
        logger.info(
            f"Iteration {iteration} complete - "
            f"Token: {findings.basic_info.name} ({findings.basic_info.symbol}) "
            f"Use cases: {len(findings.use_cases)}, "
            f"Risks: {len(findings.risks)}"
        )

    if not findings:
        raise ValueError("No research findings generated")

    # Generate comprehensive report
    logger.info("Creating comprehensive research report")
    report_doc = await create_report(research_findings=findings, flow_options=flow_options)

    # Create metadata document with full ResearchFindings model
    # This is required by Flow 2 which parses it as ResearchFindings
    metadata_doc = InitialResearchDocument.create(
        name=InitialResearchDocument.FILES.METADATA, content=findings
    )

    # Create output document list
    output_docs = DocumentList([report_doc, metadata_doc])

    word_count = len(report_doc.text.split())
    page_estimate = word_count // 250

    logger.info(
        f"Initial research flow complete - "
        f"Generated {page_estimate} page report ({word_count} words) "
        f"for {findings.basic_info.name} ({findings.basic_info.symbol})"
    )

    # Validate and return output
    return InitialResearchFlowConfig.create_and_validate_output(output_docs)
