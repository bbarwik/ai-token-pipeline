"""Flow 4: Price Prediction Analysis - Multi-method price forecasting."""

import asyncio

from ai_pipeline_core import DocumentList, FlowConfig, get_pipeline_logger, pipeline_flow

from ai_token_pipeline.documents.flow import (
    HistoryCommunityDocument,
    InitialResearchDocument,
    MarketMetricsDocument,
    PricePredictionDocument,
)
from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.tasks.create_prediction_report import create_prediction_report
from ai_token_pipeline.tasks.predict_price import (
    fundamental_analysis,
    sentiment_analysis,
    synthesize_predictions,
    technical_analysis,
)

logger = get_pipeline_logger(__name__)


class PricePredictionFlowConfig(FlowConfig):
    """Configuration for price prediction flow."""

    INPUT_DOCUMENT_TYPES = [
        InitialResearchDocument,
        HistoryCommunityDocument,
        MarketMetricsDocument,
    ]
    OUTPUT_DOCUMENT_TYPE = PricePredictionDocument


@pipeline_flow(name="price_prediction")
async def price_prediction_flow(
    project_name: str, documents: DocumentList, flow_options: TokenFlowOptions
) -> DocumentList:
    """Perform multi-method price prediction analysis.

    Runs technical, fundamental, and sentiment analysis in parallel,
    then synthesizes predictions into consensus view with detailed
    5-page report.

    Args:
        project_name: Project identifier for tracking
        documents: Input documents from previous flows
        flow_options: Configuration options

    Returns:
        DocumentList containing PricePredictionDocument with
        structured predictions and comprehensive report
    """
    logger.info(f"Starting price prediction flow for project: {project_name}")

    # Extract input documents as DocumentLists for each type
    initial_research_docs = documents.filter_by(InitialResearchDocument)
    history_community_docs = documents.filter_by(HistoryCommunityDocument)
    market_metrics_docs = documents.filter_by(MarketMetricsDocument)

    if not initial_research_docs:
        raise ValueError("InitialResearchDocument not found in input documents")
    if not history_community_docs:
        raise ValueError("HistoryCommunityDocument not found in input documents")
    if not market_metrics_docs:
        raise ValueError("MarketMetricsDocument not found in input documents")

    # Run three prediction methods in parallel for efficiency
    logger.info("Running parallel prediction analysis (technical, fundamental, sentiment)")

    technical_task = technical_analysis(
        initial_research_docs=initial_research_docs,
        history_community_docs=history_community_docs,
        market_metrics_docs=market_metrics_docs,
        flow_options=flow_options,
    )

    fundamental_task = fundamental_analysis(
        initial_research_docs=initial_research_docs,
        history_community_docs=history_community_docs,
        market_metrics_docs=market_metrics_docs,
        flow_options=flow_options,
    )

    sentiment_task = sentiment_analysis(
        initial_research_docs=initial_research_docs,
        history_community_docs=history_community_docs,
        market_metrics_docs=market_metrics_docs,
        flow_options=flow_options,
    )

    # Wait for all three analyses to complete
    (technical_prediction, fundamental_prediction, sentiment_prediction) = await asyncio.gather(
        technical_task, fundamental_task, sentiment_task
    )

    logger.info("All prediction methods complete, synthesizing consensus")

    # Synthesize predictions into consensus view
    prediction_analysis = await synthesize_predictions(
        technical_prediction=technical_prediction,
        fundamental_prediction=fundamental_prediction,
        sentiment_prediction=sentiment_prediction,
        market_metrics_docs=market_metrics_docs,
        flow_options=flow_options,
    )

    logger.info("Generating comprehensive prediction report")

    # Generate detailed prediction report
    prediction_report = await create_prediction_report(
        prediction_analysis=prediction_analysis, flow_options=flow_options
    )

    # Create output documents
    predictions_doc = PricePredictionDocument.create(
        name=PricePredictionDocument.FILES.PREDICTIONS, content=prediction_analysis
    )

    report_doc = PricePredictionDocument.create(
        name=PricePredictionDocument.FILES.REPORT, content=prediction_report
    )

    # Log summary statistics
    logger.info(f"Token: {prediction_analysis.token_name} ({prediction_analysis.token_symbol})")
    logger.info(f"Current Price: ${prediction_analysis.current_price}")
    logger.info(f"Recommendation: {prediction_analysis.consensus.recommendation}")
    logger.info(f"Overall Trend: {prediction_analysis.consensus.overall_trend}")
    logger.info(f"Risk Level: {prediction_analysis.consensus.risk_level}")
    logger.info(f"Average Confidence: {prediction_analysis.consensus.average_confidence:.2%}")

    # Log prediction summary for each timeframe
    for timeframe_pred in prediction_analysis.consensus.consensus_predictions:
        logger.info(
            f"{timeframe_pred.timeframe}: "
            f"${timeframe_pred.base_target.price:.2f} "
            f"({timeframe_pred.base_target.percentage_change:+.1f}%)"
        )

    # Create and validate output
    output_documents = DocumentList([predictions_doc, report_doc])

    logger.info(f"Price prediction flow complete for project: {project_name}")

    # Validate and return output
    return PricePredictionFlowConfig.create_and_validate_output(output_documents)
