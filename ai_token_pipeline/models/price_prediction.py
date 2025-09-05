"""Price prediction models for token analysis pipeline."""

from typing import Literal

from pydantic import BaseModel, Field


class PriceTarget(BaseModel):
    """Individual price target with reasoning."""

    price: float = Field(description="Predicted price in USD")
    percentage_change: float = Field(description="Percentage change from current price")
    reasoning: str = Field(description="Detailed reasoning for this price target")


class TimeframePrediction(BaseModel):
    """Prediction for a specific timeframe."""

    timeframe: Literal["1_month", "3_months", "6_months", "1_year"] = Field(
        description="Prediction timeframe"
    )
    current_price: float = Field(description="Current token price in USD")

    # Price targets
    bearish_target: PriceTarget = Field(description="Bearish scenario price target")
    base_target: PriceTarget = Field(description="Base case price target")
    bullish_target: PriceTarget = Field(description="Bullish scenario price target")

    confidence: float = Field(ge=0, le=1, description="Overall confidence in predictions (0-1)")
    key_factors: list[str] = Field(description="Key factors influencing this timeframe")


class MethodPrediction(BaseModel):
    """Predictions from a specific analysis method."""

    method: Literal["technical", "fundamental", "sentiment"] = Field(
        description="Analysis method used"
    )
    methodology_description: str = Field(description="Description of the analysis approach")

    # Predictions for each timeframe
    predictions: list[TimeframePrediction] = Field(
        description="Predictions for different timeframes"
    )

    # Overall assessment
    trend_direction: Literal[
        "strongly_bearish", "bearish", "neutral", "bullish", "strongly_bullish"
    ] = Field(description="Overall trend assessment")
    confidence: float = Field(
        ge=0, le=1, description="Overall confidence in this method's predictions"
    )

    # Supporting analysis
    key_indicators: list[str] = Field(description="Key indicators or metrics used")
    risk_factors: list[str] = Field(description="Risk factors identified")
    opportunities: list[str] = Field(description="Opportunities identified")


class ConsensusPrediction(BaseModel):
    """Synthesized consensus prediction from all methods."""

    # Aggregated predictions by timeframe
    consensus_predictions: list[TimeframePrediction] = Field(
        description="Consensus predictions for each timeframe"
    )

    # Overall market assessment
    overall_trend: Literal[
        "strongly_bearish", "bearish", "neutral", "bullish", "strongly_bullish"
    ] = Field(description="Overall consensus trend")
    average_confidence: float = Field(
        ge=0, le=1, description="Average confidence across all methods"
    )

    # Risk assessment
    risk_level: Literal["very_low", "low", "medium", "high", "very_high"] = Field(
        description="Overall risk assessment"
    )
    risk_reward_ratio: float = Field(description="Risk-reward ratio for investment")

    # Key insights
    strongest_signals: list[str] = Field(description="Strongest bullish or bearish signals")
    conflicting_signals: list[str] = Field(description="Areas where methods disagree")

    # Investment recommendation
    recommendation: Literal["strong_buy", "buy", "hold", "sell", "strong_sell"] = Field(
        description="Investment recommendation"
    )
    recommendation_reasoning: str = Field(description="Detailed reasoning for the recommendation")


class PricePredictionAnalysis(BaseModel):
    """Complete price prediction analysis."""

    # Token identification
    token_name: str = Field(description="Token name")
    token_symbol: str = Field(description="Token symbol")
    analysis_date: str = Field(description="Date of analysis")

    # Current market snapshot
    current_price: float = Field(description="Current price in USD")
    market_cap: float = Field(description="Current market cap in USD")
    volume_24h: float = Field(description="24-hour trading volume in USD")

    # Individual method predictions
    technical_analysis: MethodPrediction = Field(description="Technical analysis predictions")
    fundamental_analysis: MethodPrediction = Field(description="Fundamental analysis predictions")
    sentiment_analysis: MethodPrediction = Field(description="Sentiment analysis predictions")

    # Synthesized consensus
    consensus: ConsensusPrediction = Field(description="Consensus predictions from all methods")

    # Market context
    market_conditions: str = Field(description="Current overall market conditions assessment")
    sector_performance: str = Field(description="Performance of token's sector")

    # Caveats and disclaimers
    major_assumptions: list[str] = Field(description="Major assumptions in the analysis")
    limitations: list[str] = Field(description="Limitations of the predictions")
