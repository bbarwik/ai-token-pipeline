"""CLI entry point for token analysis pipeline."""

from ai_pipeline_core.simple_runner import run_cli

from .flow_options import TokenFlowOptions
from .flows import (
    FinalReportFlowConfig,
    HistoryCommunityFlowConfig,
    InitialResearchFlowConfig,
    MarketMetricsFlowConfig,
    PricePredictionFlowConfig,
    history_community_flow,
    price_prediction_flow,
    step_01_initial_research,
    step_03_market_metrics,
    step_05_final_report,
)


def main():
    """Main CLI entry point for token analysis pipeline."""
    flows = [
        step_01_initial_research,
        history_community_flow,
        step_03_market_metrics,
        price_prediction_flow,
        step_05_final_report,
    ]

    flow_configs = [
        InitialResearchFlowConfig,
        HistoryCommunityFlowConfig,
        MarketMetricsFlowConfig,
        PricePredictionFlowConfig,
        FinalReportFlowConfig,
    ]

    run_cli(
        flows=flows,
        flow_configs=flow_configs,
        options_cls=TokenFlowOptions,
        trace_name="ai-token-pipeline",
    )


if __name__ == "__main__":
    main()
