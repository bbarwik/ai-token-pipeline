"""Market metrics document for token analysis pipeline."""

from enum import StrEnum

from ai_pipeline_core.documents import FlowDocument


class MarketMetricsDocument(FlowDocument):
    """10-15 page market metrics report.

    Contains comprehensive market data analysis including market cap,
    holder distribution, TVL, trading venues, price history, liquidity
    metrics, and detailed market insights.
    """

    class FILES(StrEnum):
        """Allowed file names for market metrics documents."""

        METRICS = "market_metrics.json"
        REPORT = "market_metrics_report.md"
