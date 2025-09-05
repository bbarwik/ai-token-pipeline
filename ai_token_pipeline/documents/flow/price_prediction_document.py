"""Price prediction document for token analysis pipeline."""

from enum import StrEnum

from ai_pipeline_core import FlowDocument


class PricePredictionDocument(FlowDocument):
    """5 page price prediction report with structured predictions.

    Contains multi-timeframe price predictions using technical,
    fundamental, and sentiment analysis approaches. Includes
    structured prediction data and comprehensive report.
    """

    class FILES(StrEnum):
        """Allowed file names for price prediction documents."""

        PREDICTIONS = "price_predictions.json"
        REPORT = "prediction_report.md"
