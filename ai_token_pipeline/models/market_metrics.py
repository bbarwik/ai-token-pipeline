"""Market metrics data models for token analysis."""

from pydantic import BaseModel, Field


class MarketData(BaseModel):
    """Market metrics data."""

    market_cap: float = Field(description="Current market capitalization in USD")
    fully_diluted_valuation: float | None = Field(
        None, description="Fully diluted market cap if all tokens were in circulation"
    )
    volume_24h: float = Field(description="24-hour trading volume in USD")
    price_change_24h: float = Field(description="24-hour price change percentage")
    price_change_7d: float = Field(description="7-day price change percentage")
    price_change_30d: float = Field(description="30-day price change percentage")
    all_time_high: float = Field(description="All-time high price in USD")
    all_time_low: float = Field(description="All-time low price in USD")
    current_price: float = Field(description="Current token price in USD")
    ath_date: str | None = Field(None, description="Date of all-time high")
    atl_date: str | None = Field(None, description="Date of all-time low")
    market_cap_rank: int | None = Field(None, description="Market cap ranking")
    price_volatility: float | None = Field(None, description="30-day price volatility")
    market_dominance: float | None = Field(None, description="Market dominance percentage")


class HolderAnalysis(BaseModel):
    """Token holder distribution analysis."""

    total_holders: int = Field(description="Total number of unique token holders")
    top_10_percentage: float = Field(description="Percentage of supply held by top 10 addresses")
    top_100_percentage: float = Field(description="Percentage of supply held by top 100 addresses")
    whale_addresses: list[str] = Field(
        default_factory=list, description="Top whale addresses (anonymized or labeled)"
    )
    distribution_score: float = Field(
        description="Decentralization score from 0-100 (100 = highly decentralized)"
    )
    holder_growth_30d: float | None = Field(
        None, description="30-day holder count growth percentage"
    )
    average_holding: float | None = Field(None, description="Average tokens per holder")
    median_holding: float | None = Field(None, description="Median tokens per holder")
    institutional_holders: list[str] = Field(
        default_factory=list, description="Known institutional holders"
    )
    exchange_wallets: list[str] = Field(
        default_factory=list, description="Identified exchange wallets"
    )


class LiquidityMetrics(BaseModel):
    """Liquidity and trading venue data."""

    total_value_locked: float = Field(description="Total value locked across all protocols in USD")
    primary_pools: list[dict[str, str | float]] = Field(
        default_factory=list, description="Primary liquidity pools with TVL and APY"
    )
    cex_listings: list[str] = Field(
        default_factory=list, description="Centralized exchange listings"
    )
    dex_listings: list[str] = Field(
        default_factory=list, description="Decentralized exchange listings"
    )
    market_depth_2_percent: float = Field(
        description="Market depth within 2% of current price in USD"
    )
    bid_ask_spread: float | None = Field(None, description="Average bid-ask spread percentage")
    liquidity_score: float = Field(
        description="Overall liquidity score from 0-100 (100 = highly liquid)"
    )
    primary_trading_pairs: list[str] = Field(
        default_factory=list, description="Main trading pairs by volume"
    )
    chain_deployments: list[str] = Field(
        default_factory=list, description="Blockchain deployments (e.g., Ethereum, BSC, Polygon)"
    )
    pool_addresses: dict[str, list[str]] = Field(
        default_factory=dict, description="Pool addresses by chain"
    )


class TradingVenues(BaseModel):
    """Trading venues and exchange information."""

    centralized_exchanges: list[str] = Field(
        default_factory=list, description="Centralized exchange listings"
    )
    decentralized_exchanges: list[str] = Field(
        default_factory=list, description="Decentralized exchange listings"
    )
    exchanges: list[dict[str, str | float]] = Field(
        default_factory=list, description="Exchange listings with volume and market share"
    )
    trading_pairs: dict[str, list[str]] = Field(
        default_factory=dict, description="Trading pairs by exchange"
    )
    volume_distribution: dict[str, float] = Field(
        default_factory=dict, description="Volume distribution by exchange/venue"
    )
    geographic_distribution: dict[str, float] = Field(
        default_factory=dict, description="Trading volume by geographic region"
    )
    derivative_markets: list[str] = Field(
        default_factory=list, description="Derivative markets (futures, options)"
    )


class PriceHistory(BaseModel):
    """Historical price data and analysis."""

    price_data: list[dict[str, float | str]] = Field(
        default_factory=list, description="Historical price data points"
    )
    price_data_points: list[dict[str, float | str]] = Field(
        default_factory=list, description="Historical price data points with date and price"
    )
    volatility_30d: float = Field(default=0.0, description="30-day price volatility percentage")
    moving_averages: dict[str, float] = Field(
        default_factory=dict, description="Moving averages (MA20, MA50, MA200)"
    )
    support_levels: list[float] = Field(
        default_factory=list, description="Key support price levels"
    )
    resistance_levels: list[float] = Field(
        default_factory=list, description="Key resistance price levels"
    )
    historical_volatility: dict[str, float] = Field(
        default_factory=dict, description="Historical volatility by period"
    )
    correlation_with_btc: float | None = Field(None, description="Correlation with Bitcoin price")
    correlation_with_eth: float | None = Field(None, description="Correlation with Ethereum price")
    major_price_events: list[dict[str, str | float]] = Field(
        default_factory=list, description="Major price movement events with dates and causes"
    )


class ComprehensiveMarketMetrics(BaseModel):
    """Complete market metrics analysis combining all data."""

    market_data: MarketData = Field(description="Core market metrics")
    holder_analysis: HolderAnalysis = Field(description="Token holder distribution")
    liquidity_metrics: LiquidityMetrics = Field(description="Liquidity and TVL data")
    trading_venues: TradingVenues = Field(description="Exchange and trading venue data")
    price_history: PriceHistory = Field(description="Historical price analysis")
    analysis_timestamp: str = Field(description="Timestamp of analysis")
    data_quality_score: float = Field(description="Data completeness and quality score 0-100")
