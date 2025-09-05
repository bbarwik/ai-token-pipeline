"""Flow 3: Market metrics analysis for token research pipeline."""

import asyncio
from datetime import datetime, timezone

from ai_pipeline_core import (
    DocumentList,
    FlowConfig,
    get_pipeline_logger,
    pipeline_flow,
)

from ai_token_pipeline.documents.flow.history_community_document import (
    HistoryCommunityDocument,
)
from ai_token_pipeline.documents.flow.initial_research_document import (
    InitialResearchDocument,
)
from ai_token_pipeline.documents.flow.market_metrics_document import (
    MarketMetricsDocument,
)
from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models.market_metrics import (
    ComprehensiveMarketMetrics,
    HolderAnalysis,
    LiquidityMetrics,
    MarketData,
    PriceHistory,
    TradingVenues,
)
from ai_token_pipeline.models.token_research import ResearchFindings
from ai_token_pipeline.tasks.analyze_metrics.research_holders import research_holders
from ai_token_pipeline.tasks.analyze_metrics.research_liquidity import research_liquidity
from ai_token_pipeline.tasks.analyze_metrics.research_market_cap import research_market_cap
from ai_token_pipeline.tasks.analyze_metrics.research_price_history import (
    research_price_history,
)
from ai_token_pipeline.tasks.analyze_metrics.research_trading_venues import (
    research_trading_venues,
)
from ai_token_pipeline.tasks.create_metrics_report.create_metrics_report import (
    create_metrics_report,
)

logger = get_pipeline_logger(__name__)


class MarketMetricsFlowConfig(FlowConfig):
    """Configuration for market metrics analysis flow."""

    INPUT_DOCUMENT_TYPES = [InitialResearchDocument, HistoryCommunityDocument]
    OUTPUT_DOCUMENT_TYPE = MarketMetricsDocument


@pipeline_flow
async def step_03_market_metrics(
    project_name: str,
    documents: DocumentList,
    flow_options: TokenFlowOptions = TokenFlowOptions(),
) -> DocumentList:
    """Analyze comprehensive market metrics for the token.

    Performs parallel research of market cap, holders, trading venues,
    price history, and liquidity metrics. Generates a 10-15 page report
    with detailed market analysis.

    Args:
        project_name: Name of the analysis project
        documents: Input documents (InitialResearchDocument, HistoryCommunityDocument)
        flow_options: Configuration options for the flow

    Returns:
        DocumentList containing MarketMetricsDocument with:
        - market_metrics.json: Structured market data
        - market_metrics_report.md: 10-15 page analysis report
    """
    logger.info(f"Starting market metrics analysis for project: {project_name}")

    # Get input documents
    initial_research_doc = documents.get_by("research_metadata.json")
    if not initial_research_doc:
        raise ValueError("InitialResearchDocument not found in input documents")

    # Parse research findings using as_pydantic_model
    research_findings = initial_research_doc.as_pydantic_model(ResearchFindings)
    token_info = research_findings.basic_info

    logger.info(f"Analyzing market metrics for {token_info.name} ({token_info.symbol})")

    # Run all market research tasks in parallel for efficiency
    if flow_options.enable_parallel_tasks:
        logger.info("Running 5 market research tasks in parallel")
        # Execute all research tasks concurrently
        (
            market_data,
            holder_data,
            venues_data,
            price_data,
            liquidity_data,
        ) = await asyncio.gather(
            research_market_cap(token_info, flow_options),
            research_holders(token_info, flow_options),
            research_trading_venues(token_info, flow_options),
            research_price_history(token_info, flow_options),
            research_liquidity(token_info, flow_options),
        )
    else:
        # Sequential execution (fallback)
        logger.info("Running market research tasks sequentially")
        market_data = await research_market_cap(token_info, flow_options)
        holder_data = await research_holders(token_info, flow_options)
        venues_data = await research_trading_venues(token_info, flow_options)
        price_data = await research_price_history(token_info, flow_options)
        liquidity_data = await research_liquidity(token_info, flow_options)

    # Combine all metrics into comprehensive structure
    comprehensive_metrics = ComprehensiveMarketMetrics(
        market_data=market_data,
        holder_analysis=holder_data,
        liquidity_metrics=liquidity_data,
        trading_venues=venues_data,
        price_history=price_data,
        analysis_timestamp=datetime.now(timezone.utc).isoformat(),
        data_quality_score=calculate_data_quality_score(
            market_data, holder_data, liquidity_data, venues_data, price_data
        ),
    )

    logger.info(
        f"Market research complete - Market Cap: ${market_data.market_cap:,.0f}, "
        f"Holders: {holder_data.total_holders:,}, "
        f"TVL: ${liquidity_data.total_value_locked:,.0f}"
    )

    # Generate comprehensive report
    logger.info("Generating comprehensive market metrics report")
    report = await create_metrics_report(
        token_info=token_info,
        market_metrics=comprehensive_metrics,
        flow_options=flow_options,
    )

    # Create output documents
    metrics_doc = MarketMetricsDocument.create(
        name=MarketMetricsDocument.FILES.METRICS,
        content=comprehensive_metrics,
    )

    report_doc = MarketMetricsDocument.create(
        name=MarketMetricsDocument.FILES.REPORT, content=report
    )

    output_documents = DocumentList([metrics_doc, report_doc])

    # Log completion statistics
    word_count = len(report.split())
    logger.info(
        f"Market metrics flow complete - Generated {word_count} word report "
        f"(~{word_count // 300} pages) with data quality score: "
        f"{comprehensive_metrics.data_quality_score:.1f}/100"
    )

    # Validate and return output
    return MarketMetricsFlowConfig.create_and_validate_output(output_documents)


def calculate_data_quality_score(
    market_data: MarketData,
    holder_data: HolderAnalysis,
    liquidity_data: LiquidityMetrics,
    venues_data: TradingVenues,
    price_data: PriceHistory,
) -> float:
    """Calculate data quality/completeness score.

    Evaluates how complete and reliable the gathered data is.

    Returns:
        Score from 0-100 indicating data quality
    """
    score = 0.0
    max_score = 100.0

    # Market data completeness (20 points)
    if market_data.market_cap > 0:
        score += 10
    if market_data.fully_diluted_valuation:
        score += 5
    if market_data.market_cap_rank:
        score += 5

    # Holder data completeness (20 points)
    if holder_data.total_holders > 0:
        score += 10
    if holder_data.distribution_score > 0:
        score += 5
    if len(holder_data.whale_addresses) > 0:
        score += 5

    # Liquidity data completeness (20 points)
    if liquidity_data.total_value_locked > 0:
        score += 10
    if len(liquidity_data.primary_pools) > 0:
        score += 5
    if liquidity_data.liquidity_score > 0:
        score += 5

    # Trading venues completeness (20 points)
    if len(venues_data.exchanges) > 0:
        score += 10
    if len(venues_data.trading_pairs) > 0:
        score += 5
    if len(venues_data.volume_distribution) > 0:
        score += 5

    # Price history completeness (20 points)
    if len(price_data.price_data_points) > 0:
        score += 10
    if len(price_data.support_levels) > 0:
        score += 5
    if len(price_data.major_price_events) > 0:
        score += 5

    return min(score, max_score)
