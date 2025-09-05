# AI Token Pipeline - Comprehensive Project Plan

## Executive Summary

The ai-token-pipeline is a sophisticated 5-stage analysis system that progressively builds comprehensive token research through sequential flows. Each flow enriches the analysis with specific research aspects, ultimately producing a 20-30 page final report synthesizing all findings.

## Architecture Overview

### Core Design Principles
- **Sequential Processing**: Each flow builds upon previous outputs
- **Search-Driven Research**: Leverages search models for real-time data
- **Iterative Refinement**: Multiple research iterations per flow
- **Type Safety**: Pydantic models for all data structures
- **Async Processing**: All I/O operations are async
- **Document Persistence**: FlowDocument base class for data flow

### Pipeline Flow

```
InputDocument (token description)
    ↓
Flow 1: Initial Research (15-20 pages)
    ↓
Flow 2: History & Community (15 pages)
    ↓
Flow 3: Market Metrics (10-15 pages)
    ↓
Flow 4: Price Prediction (5 pages)
    ↓
Flow 5: Final Report (20-30 pages)
```

## Project Structure

```
ai_token_pipeline/
├── __init__.py
├── __main__.py                              # CLI entry point
├── flow_options.py                          # Configuration for models and parameters
│
├── documents/
│   ├── __init__.py
│   ├── input/
│   │   ├── __init__.py
│   │   └── input_document.py                # Initial token description
│   └── flow/
│       ├── __init__.py
│       ├── initial_research_document.py     # Flow 1 output
│       ├── history_community_document.py    # Flow 2 output
│       ├── market_metrics_document.py       # Flow 3 output
│       ├── price_prediction_document.py     # Flow 4 output
│       └── final_report_document.py         # Flow 5 output
│
├── models/
│   ├── __init__.py
│   ├── token_research.py                    # Pydantic models for research data
│   ├── market_metrics.py                    # Market data models
│   ├── price_prediction.py                  # Prediction models
│   └── report_sections.py                   # Report structure models
│
├── tasks/
│   ├── __init__.py
│   │
│   ├── research_token/
│   │   ├── __init__.py
│   │   ├── research_token.py                # Initial research task
│   │   └── prompts/
│   │       ├── initial_research.jinja2
│   │       ├── refine_research.jinja2
│   │       └── synthesize_findings.jinja2
│   │
│   ├── analyze_history/
│   │   ├── __init__.py
│   │   ├── analyze_history.py               # History analysis task
│   │   ├── analyze_community.py             # Community analysis task
│   │   ├── analyze_future_plans.py          # Future plans task
│   │   └── prompts/
│   │       ├── history_research.jinja2
│   │       ├── community_analysis.jinja2
│   │       └── future_plans.jinja2
│   │
│   ├── analyze_metrics/
│   │   ├── __init__.py
│   │   ├── research_market_cap.py           # Market cap research
│   │   ├── research_holders.py              # Token holders analysis
│   │   ├── research_trading_venues.py       # Exchange/DEX research
│   │   ├── research_price_history.py        # Historical price data
│   │   ├── research_liquidity.py            # Pool and TVL analysis
│   │   └── prompts/
│   │       ├── market_cap_research.jinja2
│   │       ├── holders_analysis.jinja2
│   │       ├── trading_venues.jinja2
│   │       ├── price_history.jinja2
│   │       └── liquidity_analysis.jinja2
│   │
│   ├── predict_price/
│   │   ├── __init__.py
│   │   ├── technical_analysis.py            # TA-based prediction
│   │   ├── fundamental_analysis.py          # FA-based prediction
│   │   ├── sentiment_analysis.py            # Sentiment-based prediction
│   │   ├── synthesize_predictions.py        # Combine predictions
│   │   └── prompts/
│   │       ├── technical_prediction.jinja2
│   │       ├── fundamental_prediction.jinja2
│   │       ├── sentiment_prediction.jinja2
│   │       └── synthesize_predictions.jinja2
│   │
│   └── synthesize_reports/
│       ├── __init__.py
│       ├── create_executive_summary.py      # Executive summary
│       ├── compile_research_sections.py     # Main research compilation
│       ├── generate_recommendations.py      # Investment recommendations
│       ├── format_final_report.py           # Final formatting
│       └── prompts/
│           ├── executive_summary.jinja2
│           ├── compile_sections.jinja2
│           ├── recommendations.jinja2
│           └── final_format.jinja2
│
└── flows/
    ├── __init__.py
    ├── step_01_initial_research.py          # Flow 1: Initial token research
    ├── step_02_history_community.py         # Flow 2: History & community
    ├── step_03_market_metrics.py            # Flow 3: Market analysis
    ├── step_04_price_prediction.py          # Flow 4: Price prediction
    └── step_05_final_report.py              # Flow 5: Final synthesis
```

## Document Class Hierarchy

### Base Document Types

```python
# Input document
class InputDocument(FlowDocument):
    """Initial token description document."""
    
    class FILES(StrEnum):
        DESCRIPTION = "token_description.txt"
```

### Flow Output Documents

```python
# Flow 1 Output
class InitialResearchDocument(FlowDocument):
    """15-20 page comprehensive token research."""
    
    class FILES(StrEnum):
        REPORT = "initial_research_report.md"
        METADATA = "research_metadata.json"

# Flow 2 Output
class HistoryCommunityDocument(FlowDocument):
    """15 page history, community, and future plans report."""
    
    class FILES(StrEnum):
        HISTORY = "token_history.md"
        COMMUNITY = "community_analysis.md"
        FUTURE = "future_plans.md"
        COMBINED = "history_community_report.md"

# Flow 3 Output
class MarketMetricsDocument(FlowDocument):
    """10-15 page market metrics report."""
    
    class FILES(StrEnum):
        METRICS = "market_metrics.json"
        REPORT = "market_metrics_report.md"

# Flow 4 Output
class PricePredictionDocument(FlowDocument):
    """5 page price prediction report."""
    
    class FILES(StrEnum):
        PREDICTIONS = "price_predictions.json"
        REPORT = "prediction_report.md"

# Flow 5 Output
class FinalReportDocument(FlowDocument):
    """20-30 page comprehensive final report."""
    
    class FILES(StrEnum):
        FINAL_REPORT = "comprehensive_token_analysis.md"
        EXECUTIVE_SUMMARY = "executive_summary.md"
        RECOMMENDATIONS = "recommendations.md"
```

## Flow Configurations

### Flow 1: Initial Token Research

**Purpose**: Conduct comprehensive initial research using search models

**Tasks**:
1. `research_token` - 3 iterations of search-based research
   - Iteration 1: Basic token information and overview
   - Iteration 2: Technical details and tokenomics
   - Iteration 3: Ecosystem and use cases

**Implementation Approach**:
```python
class InitialResearchFlowConfig(FlowConfig):
    INPUT_DOCUMENT_TYPES = [InputDocument]
    OUTPUT_DOCUMENT_TYPE = InitialResearchDocument

@flow(name="initial_research")
@trace
async def initial_research_flow(
    project_name: str,
    documents: DocumentList,
    flow_options: TokenFlowOptions
) -> DocumentList:
    # Extract token description
    # Run 3 research iterations with gpt-4o-search
    # Each iteration builds on previous findings
    # Synthesize into 15-20 page report
```

### Flow 2: History, Community, and Future Plans

**Purpose**: Deep dive into token's past, present community, and future roadmap

**Tasks**:
1. `analyze_history` - Token launch, major milestones, evolution
2. `analyze_community` - Community size, engagement, governance
3. `analyze_future_plans` - Roadmap, upcoming developments

**Implementation Approach**:
```python
class HistoryCommunityFlowConfig(FlowConfig):
    INPUT_DOCUMENT_TYPES = [InitialResearchDocument]
    OUTPUT_DOCUMENT_TYPE = HistoryCommunityDocument

@flow(name="history_community")
@trace
async def history_community_flow(
    project_name: str,
    documents: DocumentList,
    flow_options: TokenFlowOptions
) -> DocumentList:
    # Parallel execution of 3 analysis tasks
    # Each produces 5 pages of content
    # Combine into structured report
```

### Flow 3: Market Metrics Analysis

**Purpose**: Comprehensive market data research and analysis

**Tasks**:
1. `research_market_cap` - Current and historical market cap
2. `research_holders` - Token distribution, whale analysis
3. `research_trading_venues` - CEX and DEX listings
4. `research_price_history` - Price trends and volatility
5. `research_liquidity` - TVL, pool addresses, market depth

**Implementation Approach**:
```python
class MarketMetricsFlowConfig(FlowConfig):
    INPUT_DOCUMENT_TYPES = [InitialResearchDocument, HistoryCommunityDocument]
    OUTPUT_DOCUMENT_TYPE = MarketMetricsDocument

@flow(name="market_metrics")
@trace
async def market_metrics_flow(
    project_name: str,
    documents: DocumentList,
    flow_options: TokenFlowOptions
) -> DocumentList:
    # Parallel execution of market research tasks
    # Aggregate data into structured metrics
    # Generate 10-15 page detailed report
```

### Flow 4: Price Prediction Analysis

**Purpose**: Multi-approach price prediction using various analytical methods

**Tasks**:
1. `technical_analysis` - Chart patterns, indicators
2. `fundamental_analysis` - Token economics, utility value
3. `sentiment_analysis` - Social sentiment, news analysis
4. `synthesize_predictions` - Combine all predictions

**Implementation Approach**:
```python
class PricePredictionFlowConfig(FlowConfig):
    INPUT_DOCUMENT_TYPES = [InitialResearchDocument, HistoryCommunityDocument, MarketMetricsDocument]
    OUTPUT_DOCUMENT_TYPE = PricePredictionDocument

@flow(name="price_prediction")
@trace
async def price_prediction_flow(
    project_name: str,
    documents: DocumentList,
    flow_options: TokenFlowOptions
) -> DocumentList:
    # Run 3 different prediction approaches in parallel
    # Synthesize into consensus prediction
    # Generate 5 page prediction report
```

### Flow 5: Final Comprehensive Report

**Purpose**: Synthesize all research into comprehensive 20-30 page report

**Tasks**:
1. `create_executive_summary` - 2-page executive summary
2. `compile_research_sections` - Organize all findings
3. `generate_recommendations` - Investment recommendations
4. `format_final_report` - Professional formatting

**Implementation Approach**:
```python
class FinalReportFlowConfig(FlowConfig):
    INPUT_DOCUMENT_TYPES = [
        InitialResearchDocument,
        HistoryCommunityDocument,
        MarketMetricsDocument,
        PricePredictionDocument
    ]
    OUTPUT_DOCUMENT_TYPE = FinalReportDocument

@flow(name="final_report")
@trace
async def final_report_flow(
    project_name: str,
    documents: DocumentList,
    flow_options: TokenFlowOptions
) -> DocumentList:
    # Generate comprehensive final report
    # Include all previous findings
    # Add executive summary and recommendations
    # Format as professional 20-30 page document
```

## FlowOptions Configuration

```python
class TokenFlowOptions(FlowOptions):
    """Configuration for token analysis pipeline."""
    
    # Model selection
    search_model: ModelName = Field(
        default="gpt-4o-search",
        description="Model for web search tasks"
    )
    analysis_model: ModelName = Field(
        default="gpt-5",
        description="Model for deep analysis"
    )
    synthesis_model: ModelName = Field(
        default="gemini-2.5-pro",
        description="Model for report synthesis"
    )
    
    # Research parameters
    research_iterations: int = Field(
        default=3,
        ge=1,
        le=5,
        description="Number of research iterations"
    )
    search_context_size: Literal["low", "medium", "high"] = Field(
        default="high",
        description="Search result depth"
    )
    
    # Report parameters
    min_pages_initial: int = Field(default=15)
    max_pages_initial: int = Field(default=20)
    min_pages_final: int = Field(default=20)
    max_pages_final: int = Field(default=30)
    
    # Processing options
    enable_parallel_tasks: bool = Field(default=True)
    enable_caching: bool = Field(default=True)
    cache_ttl_seconds: int = Field(default=300)
```

## Data Models

### Token Research Models

```python
class TokenBasicInfo(BaseModel):
    """Basic token information."""
    name: str
    symbol: str
    contract_address: str | None
    blockchain: str
    token_type: str
    total_supply: float | None
    circulating_supply: float | None

class TokenEconomics(BaseModel):
    """Token economics data."""
    distribution: dict[str, float]
    vesting_schedule: list[dict]
    burn_mechanism: str | None
    inflation_rate: float | None
    staking_rewards: float | None

class ResearchFindings(BaseModel):
    """Structured research findings."""
    basic_info: TokenBasicInfo
    economics: TokenEconomics
    use_cases: list[str]
    competitive_advantages: list[str]
    risks: list[str]
    opportunities: list[str]
```

### Market Metrics Models

```python
class MarketData(BaseModel):
    """Market metrics data."""
    market_cap: float
    fully_diluted_valuation: float | None
    volume_24h: float
    price_change_24h: float
    price_change_7d: float
    price_change_30d: float
    all_time_high: float
    all_time_low: float

class HolderAnalysis(BaseModel):
    """Token holder distribution."""
    total_holders: int
    top_10_percentage: float
    top_100_percentage: float
    whale_addresses: list[str]
    distribution_score: float  # 0-100 decentralization score

class LiquidityMetrics(BaseModel):
    """Liquidity and trading data."""
    total_value_locked: float
    primary_pools: list[dict]
    cex_listings: list[str]
    dex_listings: list[str]
    market_depth_2_percent: float
```

### Price Prediction Models

```python
class PricePrediction(BaseModel):
    """Individual price prediction."""
    method: str
    timeframe: str
    predicted_price: float
    confidence: float  # 0-1
    reasoning: str

class PredictionSummary(BaseModel):
    """Aggregated predictions."""
    predictions: list[PricePrediction]
    consensus_price: float
    average_confidence: float
    risk_assessment: str
```

## Task Implementation Details

### Research Token Task (Flow 1)

```python
@task
@trace
async def research_token(
    token_description: str,
    iteration: int,
    previous_findings: ResearchFindings | None,
    flow_options: TokenFlowOptions,
) -> ResearchFindings:
    """Conduct iterative token research using search models."""
    
    # Select search focus based on iteration
    search_focuses = {
        1: "basic information, tokenomics, official documentation",
        2: "technical architecture, smart contracts, audits",
        3: "ecosystem, partnerships, use cases, adoption"
    }
    
    # Build search query
    prompt = prompt_manager.get(
        "initial_research.jinja2",
        token_description=token_description,
        search_focus=search_focuses[iteration],
        previous_findings=previous_findings
    )
    
    # Execute search-based research
    response = await generate_structured(
        model=flow_options.search_model,
        response_format=ResearchFindings,
        messages=AIMessages([prompt]),
        options=ModelOptions(
            search_context_size="high",
            reasoning_effort="high"
        )
    )
    
    return response.parsed
```

### Market Metrics Research Tasks (Flow 3)

```python
@task
@trace
async def research_market_cap(
    token_info: TokenBasicInfo,
    flow_options: TokenFlowOptions,
) -> MarketData:
    """Research current and historical market cap data."""
    
    prompt = prompt_manager.get(
        "market_cap_research.jinja2",
        token_name=token_info.name,
        token_symbol=token_info.symbol
    )
    
    response = await generate_structured(
        model=flow_options.search_model,
        response_format=MarketData,
        messages=AIMessages([prompt]),
        options=ModelOptions(
            search_context_size="high",
            cache_ttl="60s"  # Short cache for market data
        )
    )
    
    return response.parsed
```

### Price Prediction Tasks (Flow 4)

```python
@task
@trace
async def technical_analysis(
    market_data: MarketData,
    price_history: list[dict],
    flow_options: TokenFlowOptions,
) -> PricePrediction:
    """Perform technical analysis for price prediction."""
    
    prompt = prompt_manager.get(
        "technical_prediction.jinja2",
        market_data=market_data,
        price_history=price_history
    )
    
    response = await generate_structured(
        model=flow_options.analysis_model,
        response_format=PricePrediction,
        messages=AIMessages([prompt]),
        options=ModelOptions(
            reasoning_effort="high",
        )
    )
    
    prediction = response.parsed
    prediction.method = "technical_analysis"
    return prediction
```

## Testing Strategy

### Unit Tests

```python
# tests/test_tasks/test_research_token.py
@pytest.mark.asyncio
async def test_research_token_iteration():
    """Test single research iteration."""
    findings = await research_token(
        token_description="Test token",
        iteration=1,
        previous_findings=None,
        flow_options=TokenFlowOptions()
    )
    assert findings.basic_info.name
    assert findings.basic_info.symbol
```

### Integration Tests

```python
# tests/test_flows/test_initial_research.py
@pytest.mark.asyncio
async def test_initial_research_flow():
    """Test complete initial research flow."""
    input_doc = InputDocument.create(
        name="token_description.txt",
        content="Ethereum blockchain token"
    )
    
    documents = DocumentList([input_doc])
    
    result = await initial_research_flow(
        project_name="test",
        documents=documents,
        flow_options=TokenFlowOptions()
    )
    
    assert len(result) == 1
    assert isinstance(result[0], InitialResearchDocument)
```

### End-to-End Tests

```python
# tests/test_pipeline.py
@pytest.mark.asyncio
async def test_full_pipeline():
    """Test complete 5-flow pipeline."""
    from ai_token_pipeline.simple_runner import run_pipeline
    
    result = await run_pipeline(
        flows=[
            initial_research_flow,
            history_community_flow,
            market_metrics_flow,
            price_prediction_flow,
            final_report_flow
        ],
        input_docs=[test_input_doc],
        options=TokenFlowOptions()
    )
    
    assert isinstance(result[-1], FinalReportDocument)
    report_text = result[-1].text
    assert len(report_text.split()) > 5000  # Verify report length
```

## CLI Interface

```python
# __main__.py
import asyncio
from ai_pipeline_core.simple_runner import run_cli
from .flows import (
    initial_research_flow,
    history_community_flow,
    market_metrics_flow,
    price_prediction_flow,
    final_report_flow
)
from .flow_options import TokenFlowOptions

def main():
    """CLI entry point for token analysis pipeline."""
    flows = [
        initial_research_flow,
        history_community_flow,
        market_metrics_flow,
        price_prediction_flow,
        final_report_flow
    ]
    
    run_cli(
        flows=flows,
        options_cls=TokenFlowOptions,
        description="AI Token Analysis Pipeline - Comprehensive 5-stage token research"
    )

if __name__ == "__main__":
    main()
```

## Usage Examples

### Basic Usage

```bash
# Analyze a token with default settings
python -m ai_token_pipeline \
    --project-name "bitcoin-analysis" \
    --input-file token_description.txt \
    --output-dir ./output

# With custom models
python -m ai_token_pipeline \
    --project-name "ethereum-analysis" \
    --input-file eth_description.txt \
    --search-model "gemini-2.5-flash-search" \
    --analysis-model "gpt-5" \
    --synthesis-model "gemini-2.5-pro"

# With specific research depth
python -m ai_token_pipeline \
    --project-name "defi-token" \
    --input-file defi_token.txt \
    --research-iterations 5 \
    --search-context-size "high"
```

### Programmatic Usage

```python
import asyncio
from ai_token_pipeline import run_pipeline
from ai_token_pipeline.documents import InputDocument
from ai_token_pipeline.flow_options import TokenFlowOptions

async def analyze_token():
    # Create input document
    input_doc = InputDocument.create(
        name="token_description.txt",
        content="Solana is a high-performance blockchain..."
    )
    
    # Configure options
    options = TokenFlowOptions(
        search_model="gpt-4o-search",
        research_iterations=3,
        search_context_size="high"
    )
    
    # Run pipeline
    result = await run_pipeline(
        project_name="solana-analysis",
        input_docs=[input_doc],
        options=options
    )
    
    # Access final report
    final_report = result.get_by(FinalReportDocument)
    print(final_report.text)

asyncio.run(analyze_token())
```

## Performance Considerations

### Optimization Strategies

1. **Parallel Task Execution**: Use `asyncio.gather()` for independent tasks
2. **Context Caching**: Cache search results for 5 minutes
3. **Batch Processing**: Group similar API calls
4. **Progressive Enhancement**: Each flow adds to previous work

### Resource Management

```python
# Parallel task execution example
async def market_metrics_flow(...):
    # Run all market research tasks in parallel
    tasks = [
        research_market_cap(token_info, flow_options),
        research_holders(token_info, flow_options),
        research_trading_venues(token_info, flow_options),
        research_price_history(token_info, flow_options),
        research_liquidity(token_info, flow_options)
    ]
    
    results = await asyncio.gather(*tasks)
```

## Error Handling

### Retry Logic

```python
@task(retries=3, retry_delay_seconds=10)
@trace
async def research_market_cap(...):
    """Market data research with automatic retry."""
    # Task automatically retries on failure
```

### Graceful Degradation

```python
async def price_prediction_flow(...):
    predictions = []
    
    # Try multiple prediction methods
    for method in [technical_analysis, fundamental_analysis, sentiment_analysis]:
        try:
            prediction = await method(...)
            predictions.append(prediction)
        except Exception as e:
            logger.warning(f"Prediction method {method.__name__} failed: {e}")
    
    if not predictions:
        raise ValueError("All prediction methods failed")
    
    # Continue with available predictions
```

## Monitoring and Observability

### Tracing

All flows and tasks are automatically traced with LMNR when `LMNR_PROJECT_API_KEY` is set:

```bash
export LMNR_PROJECT_API_KEY="your-key"
export LMNR_DEBUG="true"  # For detailed traces
```

### Logging

```python
from ai_pipeline_core import get_pipeline_logger

logger = get_pipeline_logger(__name__)

logger.info(f"Starting research for token: {token_name}")
logger.debug(f"Search query: {search_query}")
logger.warning(f"Market data incomplete for metric: {metric}")
```

## Deployment Considerations

### Environment Variables

```bash
# Required
OPENAI_BASE_URL=http://localhost:4000
OPENAI_API_KEY=your-litellm-key

# Optional
PREFECT_API_URL=http://localhost:4200/api
LMNR_PROJECT_API_KEY=your-lmnr-key
LMNR_DEBUG=true
```

### Docker Support

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml .
RUN pip install -e .

COPY . .

CMD ["python", "-m", "ai_token_pipeline"]
```

## Next Steps

1. **Implementation Priority**:
   - Start with Flow 1 (Initial Research) as foundation
   - Implement document classes and models
   - Build tasks with prompts
   - Create flows with proper configurations
   - Add CLI interface

2. **Testing Priority**:
   - Unit tests for each task
   - Integration tests for each flow
   - End-to-end pipeline test

3. **Enhancement Opportunities**:
   - Add real-time price feeds integration
   - Implement caching layer for API responses
   - Add webhook notifications for completion
   - Create web UI for report viewing

## Success Metrics

- **Report Quality**: 20-30 page comprehensive analysis
- **Research Depth**: Multiple data sources per metric
- **Processing Time**: < 10 minutes for full pipeline
- **Accuracy**: Validated against known token data
- **Reliability**: 95%+ success rate with retries

## Conclusion

This plan provides a comprehensive blueprint for implementing a sophisticated token analysis pipeline that:
- Progressively builds deep understanding through 5 sequential flows
- Leverages search models for real-time data
- Produces professional-grade analysis reports
- Follows ai-pipeline-core best practices
- Maintains type safety and async processing throughout

The modular design allows for easy extension and modification while maintaining clean separation of concerns between flows, tasks, and document types.