"""Token research data models."""

from pydantic import BaseModel, Field


class TokenBasicInfo(BaseModel):
    """Basic token information."""

    name: str = Field(description="Official token name")
    symbol: str = Field(description="Token ticker symbol")
    contract_address: str | None = Field(None, description="Smart contract address if applicable")
    blockchain: str = Field(description="Blockchain platform (e.g., Ethereum, Solana, Bitcoin)")
    token_type: str = Field(description="Type of token (e.g., ERC-20, SPL, Native)")
    total_supply: float | None = Field(None, description="Total token supply")
    circulating_supply: float | None = Field(None, description="Current circulating supply")
    description: str = Field(description="Brief description of the token and its purpose")
    launch_date: str | None = Field(None, description="Token launch date")
    website: str | None = Field(None, description="Official website URL")
    whitepaper_url: str | None = Field(None, description="Whitepaper URL if available")


class TokenEconomics(BaseModel):
    """Token economics data."""

    distribution: dict[str, float] = Field(
        default_factory=dict,
        description="Token distribution breakdown (e.g., team, investors, community)",
    )
    vesting_schedule: list[dict[str, str | float]] = Field(
        default_factory=list, description="Vesting schedules for different allocations"
    )
    burn_mechanism: str | None = Field(None, description="Token burn mechanism if exists")
    inflation_rate: float | None = Field(None, description="Annual inflation rate if applicable")
    staking_rewards: float | None = Field(None, description="Staking APY if applicable")
    utility: list[str] = Field(
        default_factory=list, description="Token utility and use cases within the ecosystem"
    )
    governance_rights: str | None = Field(None, description="Governance rights for token holders")
    fee_structure: str | None = Field(None, description="Fee structure involving the token")


class ResearchFindings(BaseModel):
    """Structured research findings from iterative token research."""

    basic_info: TokenBasicInfo = Field(description="Basic token information")
    economics: TokenEconomics = Field(description="Token economics and tokenomics")
    use_cases: list[str] = Field(
        default_factory=list, description="Primary use cases and applications"
    )
    competitive_advantages: list[str] = Field(
        default_factory=list, description="Competitive advantages and unique features"
    )
    risks: list[str] = Field(default_factory=list, description="Identified risks and challenges")
    opportunities: list[str] = Field(
        default_factory=list, description="Growth opportunities and potential"
    )
    ecosystem_partners: list[str] = Field(
        default_factory=list, description="Key ecosystem partners and integrations"
    )
    technical_features: list[str] = Field(
        default_factory=list, description="Notable technical features and innovations"
    )
    regulatory_status: str | None = Field(
        None, description="Regulatory compliance and legal status"
    )
    audit_status: str | None = Field(None, description="Smart contract audit status and findings")
    community_metrics: dict[str, str | int] = Field(
        default_factory=dict, description="Community metrics (social media followers, etc.)"
    )
    development_activity: str | None = Field(
        None, description="Development activity and GitHub metrics"
    )
