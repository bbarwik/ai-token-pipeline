"""Compile and organize all research sections."""

from ai_pipeline_core import (
    AIMessages,
    PromptManager,
    get_pipeline_logger,
    llm,
    pipeline_task,
)

from ai_token_pipeline.documents.flow import (
    HistoryCommunityDocument,
    InitialResearchDocument,
    MarketMetricsDocument,
    PricePredictionDocument,
)
from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models.report_sections import ReportSection

logger = get_pipeline_logger(__name__)
prompt_manager = PromptManager(__file__)


@pipeline_task
async def compile_research_sections(
    initial_research: InitialResearchDocument,
    history_community: HistoryCommunityDocument,
    market_metrics: MarketMetricsDocument,
    price_prediction: PricePredictionDocument,
    flow_options: TokenFlowOptions,
) -> list[ReportSection]:
    """Compile and organize all research findings into coherent sections.

    Transforms the raw research from all stages into well-structured
    report sections with proper flow and narrative.
    """
    logger.info("Compiling research sections from all documents")

    # Extract all research data
    initial_data = initial_research.as_json() if initial_research.name.endswith('.json') else initial_research.text
    history_data = history_community.text  # This is markdown report
    market_data = market_metrics.as_json() if market_metrics.name.endswith('.json') else market_metrics.text
    price_data = price_prediction.as_json() if price_prediction.name.endswith('.json') else price_prediction.text

    # Define the main sections we need to create
    section_templates = [
        "Token Overview and Fundamentals",
        "Technical Architecture",
        "Tokenomics Deep Dive",
        "Historical Analysis",
        "Community and Ecosystem",
        "Market Position and Metrics",
        "Price Analysis and Predictions",
        "Risk Assessment",
        "Future Outlook",
    ]

    sections: list[ReportSection] = []

    for section_title in section_templates:
        logger.info(f"Generating section: {section_title}")

        # Generate content for this section
        prompt = prompt_manager.get(
            "compile_sections.jinja2",
            section_title=section_title,
            initial_research=initial_data,
            history_community=history_data,
            market_metrics=market_data,
            price_prediction=price_data,
            min_words=800,  # ~2-3 pages per section
            max_words=1500,
        )

        response = await llm.generate(
            model=flow_options.synthesis_model, messages=AIMessages([prompt])
        )

        section = ReportSection(title=section_title, content=response.content, subsections=[])
        sections.append(section)

    logger.info(f"Compiled {len(sections)} report sections")
    return sections
