"""Flow 5: Generate final comprehensive report."""

from ai_pipeline_core import (
    DocumentList,
    FlowConfig,
    get_pipeline_logger,
    pipeline_flow,
)

from ai_token_pipeline.documents.flow import (
    FinalReportDocument,
    HistoryCommunityDocument,
    InitialResearchDocument,
    MarketMetricsDocument,
    PricePredictionDocument,
)
from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.tasks.synthesize_reports import (
    compile_research_sections,
    create_executive_summary,
    format_final_report,
    generate_recommendations,
)

logger = get_pipeline_logger(__name__)


class FinalReportFlowConfig(FlowConfig):
    """Configuration for final report generation flow."""

    INPUT_DOCUMENT_TYPES = [
        InitialResearchDocument,
        HistoryCommunityDocument,
        MarketMetricsDocument,
        PricePredictionDocument,
    ]
    OUTPUT_DOCUMENT_TYPE = FinalReportDocument


@pipeline_flow
async def step_05_final_report(
    project_name: str,
    documents: DocumentList,
    flow_options: TokenFlowOptions,
) -> DocumentList:
    """Generate final comprehensive token analysis report.

    Synthesizes all research from previous flows into a professional,
    20-30 page report with executive summary and investment recommendations.

    Args:
        project_name: Token project name for analysis
        documents: All research documents from previous flows
        flow_options: Configuration options for the flow

    Returns:
        DocumentList containing:
        - comprehensive_token_analysis.md (20-30 page main report)
        - executive_summary.md (2-page summary)
        - recommendations.md (investment recommendations)
    """
    logger.info(f"Starting final report generation for {project_name}")

    # Get input documents - get the specific files we need
    initial_research = documents.get_by("research_metadata.json")
    history_community = documents.get_by("history_community_report.md")
    market_metrics = documents.get_by("market_metrics.json")
    price_prediction = documents.get_by("price_predictions.json")

    logger.info("Retrieved all input documents for synthesis")

    # Step 1: Create executive summary
    logger.info("Creating executive summary")
    executive_summary = await create_executive_summary(
        initial_research=initial_research,
        history_community=history_community,
        market_metrics=market_metrics,
        price_prediction=price_prediction,
        flow_options=flow_options,
    )

    # Step 2: Compile all research sections
    logger.info("Compiling research sections")
    sections = await compile_research_sections(
        initial_research=initial_research,
        history_community=history_community,
        market_metrics=market_metrics,
        price_prediction=price_prediction,
        flow_options=flow_options,
    )

    # Step 3: Generate investment recommendations
    logger.info("Generating investment recommendations")
    recommendations = await generate_recommendations(
        initial_research=initial_research,
        history_community=history_community,
        market_metrics=market_metrics,
        price_prediction=price_prediction,
        flow_options=flow_options,
    )

    # Step 4: Format final report documents
    logger.info("Formatting final report documents")
    report_documents = await format_final_report(
        executive_summary=executive_summary,
        sections=sections,
        recommendations=recommendations,
        flow_options=flow_options,
    )

    # Create output document list
    output = DocumentList()
    for doc in report_documents:
        output.append(doc)

    logger.info(f"Successfully generated {len(output)} final report documents for {project_name}")

    # Validate and return output
    return FinalReportFlowConfig.create_and_validate_output(output)
