"""Report synthesis tasks for final comprehensive report generation."""

from .compile_research_sections import compile_research_sections
from .create_executive_summary import create_executive_summary
from .format_final_report import format_final_report
from .generate_recommendations import generate_recommendations

__all__ = [
    "create_executive_summary",
    "compile_research_sections",
    "generate_recommendations",
    "format_final_report",
]
