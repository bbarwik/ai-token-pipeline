"""Flow 2: History, Community, and Future Plans Analysis."""

import asyncio

from ai_pipeline_core import DocumentList, FlowConfig, get_pipeline_logger, pipeline_flow

from ai_token_pipeline.documents.flow.history_community_document import HistoryCommunityDocument
from ai_token_pipeline.documents.flow.initial_research_document import InitialResearchDocument
from ai_token_pipeline.flow_options import TokenFlowOptions
from ai_token_pipeline.models.token_research import ResearchFindings
from ai_token_pipeline.tasks.analyze_history import (
    analyze_community,
    analyze_future_plans,
    analyze_history,
)
from ai_token_pipeline.tasks.synthesize_history_report import synthesize_history_report

logger = get_pipeline_logger(__name__)


class HistoryCommunityFlowConfig(FlowConfig):
    """Configuration for history and community analysis flow."""

    INPUT_DOCUMENT_TYPES = [InitialResearchDocument]
    OUTPUT_DOCUMENT_TYPE = HistoryCommunityDocument


@pipeline_flow(name="history_community")
async def history_community_flow(
    project_name: str, documents: DocumentList, flow_options: TokenFlowOptions
) -> DocumentList:
    """Analyze token history, community, and future plans.

    This flow performs deep research on three key areas:
    1. Token history and milestones (5 pages)
    2. Community analysis and engagement (5 pages)
    3. Future plans and roadmap (5 pages)

    The analyses run in parallel for efficiency, then are synthesized
    into a comprehensive 15-page report.

    Args:
        project_name: Name of the analysis project
        documents: Input documents containing initial research
        flow_options: Configuration options for the flow

    Returns:
        DocumentList containing the history and community analysis documents
    """
    logger.info(f"Starting history and community analysis for project: {project_name}")

    research_json = documents.get_by("research_metadata.json")
    if not research_json:
        raise ValueError("Research metadata not found in input documents")

    research_findings = research_json.as_pydantic_model(ResearchFindings)

    token_name = research_findings.basic_info.name
    token_symbol = research_findings.basic_info.symbol

    logger.info(f"Analyzing history, community, and future plans for {token_name} ({token_symbol})")

    # Run all three analyses in parallel for efficiency
    if flow_options.enable_parallel_tasks:
        logger.info("Running analyses in parallel")
        results = await asyncio.gather(
            analyze_history(token_name, token_symbol, research_findings, flow_options),
            analyze_community(token_name, token_symbol, research_findings, flow_options),
            analyze_future_plans(token_name, token_symbol, research_findings, flow_options),
        )

        (history_data, history_report) = results[0]
        (community_data, community_report) = results[1]
        (future_data, future_report) = results[2]
    else:
        logger.info("Running analyses sequentially")
        (history_data, history_report) = await analyze_history(
            token_name, token_symbol, research_findings, flow_options
        )
        (community_data, community_report) = await analyze_community(
            token_name, token_symbol, research_findings, flow_options
        )
        (future_data, future_report) = await analyze_future_plans(
            token_name, token_symbol, research_findings, flow_options
        )

    # Synthesize all reports into combined analysis
    logger.info("Synthesizing comprehensive history and community report")
    combined_data = await synthesize_history_report(
        token_name=token_name,
        token_symbol=token_symbol,
        history_data=history_data,
        history_report=history_report,
        community_data=community_data,
        community_report=community_report,
        future_data=future_data,
        future_report=future_report,
        flow_options=flow_options,
    )

    # Create combined 15-page report
    combined_report = f"""# History, Community, and Future Plans Analysis for {token_name} ({
        token_symbol
    })

## Executive Summary

This comprehensive analysis examines three critical dimensions of {
        token_name
    }: its historical evolution, current community dynamics, and future development trajectory.
The research combines multiple data sources and iterative analysis to provide a complete 
picture of the token's past, present, and future.

### Key Insights

{chr(10).join(f"- {insight}" for insight in combined_data.key_insights)}

---

# Part 1: Token History and Evolution

{history_report}

---

# Part 2: Community Analysis

{community_report}

---

# Part 3: Future Plans and Roadmap

{future_report}

---

## Conclusion

The comprehensive analysis of {
        token_name
    }'s history, community, and future plans reveals a project with {
        "strong historical execution"
        if len(history_data.major_milestones) > 5
        else "developing track record"
    }, {
        "highly engaged community"
        if community_data.community_size and community_data.community_size > 10000
        else "growing community"
    }, and {
        "ambitious roadmap" if len(future_data.roadmap_items) > 5 else "focused development plans"
    }.
The synthesis of these three dimensions provides crucial context for understanding the 
token's current position and future potential.

### Historical Foundation
The project's history demonstrates {
        "consistent delivery" if len(history_data.protocol_upgrades) > 3 else "evolving development"
    } with notable milestones including partnership development and technical improvements.

### Community Strength  
Community analysis reveals {
        "strong engagement" if community_data.engagement_metrics else "active participation"
    } across multiple platforms, with particular strength in {
        "governance participation" if community_data.dao_participation else "social engagement"
    }.

### Future Trajectory
The roadmap indicates clear priorities for {
        ", ".join(future_data.development_priorities[:3])
        if future_data.development_priorities
        else "continued development"
    }, positioning the project for {
        future_data.long_term_vision if future_data.long_term_vision else "sustained growth"
    }.

This integrated analysis provides essential context for evaluating {
        token_name
    }'s position in the broader cryptocurrency ecosystem and its potential for future success.
"""

    # Create output documents
    output_docs: list[HistoryCommunityDocument] = []

    # Individual section documents
    history_doc = HistoryCommunityDocument.create(
        name=HistoryCommunityDocument.FILES.HISTORY, content=history_report
    )
    output_docs.append(history_doc)

    community_doc = HistoryCommunityDocument.create(
        name=HistoryCommunityDocument.FILES.COMMUNITY, content=community_report
    )
    output_docs.append(community_doc)

    future_doc = HistoryCommunityDocument.create(
        name=HistoryCommunityDocument.FILES.FUTURE, content=future_report
    )
    output_docs.append(future_doc)

    # Combined report document
    combined_doc = HistoryCommunityDocument.create(
        name=HistoryCommunityDocument.FILES.COMBINED, content=combined_report
    )
    output_docs.append(combined_doc)

    # Validate output
    result = HistoryCommunityFlowConfig.create_and_validate_output(output_docs)

    logger.info(f"Completed history and community analysis for {token_name}")
    return result
