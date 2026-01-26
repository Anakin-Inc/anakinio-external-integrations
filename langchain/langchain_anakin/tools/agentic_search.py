"""Anakin agentic search tool for LangChain."""

from typing import Optional, Type
from pydantic import BaseModel, Field
from langchain_core.tools import BaseTool
from langchain_core.callbacks import CallbackManagerForToolRun

from langchain_anakin.client import AnakinAPIClient


class AnakinAgenticSearchInput(BaseModel):
    """Input schema for the Anakin agentic search tool."""

    prompt: str = Field(
        description="The search prompt or research question for agentic analysis. "
        "This will trigger a multi-stage AI pipeline that searches, scrapes, and extracts structured data."
    )
    use_browser: Optional[bool] = Field(
        default=True,
        description="Whether to use browser for scraping citations (more reliable but slower). Default is True.",
    )
    max_wait_time: Optional[int] = Field(
        default=600,
        description="Maximum seconds to wait for completion. Default is 600.",
    )
    poll_interval: Optional[int] = Field(
        default=5,
        description="Seconds between status checks while waiting. Default is 5.",
    )


class AnakinAgenticSearchTool(BaseTool):
    """Tool for performing advanced agentic searches using the Anakin API.

    This tool implements a multi-stage AI pipeline that automatically:
    1. Searches for relevant information
    2. Identifies and scrapes citation sources
    3. Extracts structured data using AI
    4. Generates a comprehensive summary

    Perfect for market research, competitive analysis, lead generation,
    and automated data collection for reports.

    The operation is asynchronous and automatically polls for completion.

    Example:
        ```python
        from langchain_anakin import AnakinAgenticSearchTool

        tool = AnakinAgenticSearchTool(api_key="your-api-key")
        result = tool.invoke({
            "prompt": "Find pricing plans for top 5 CRM software"
        })
        ```
    """

    name: str = "anakin_agentic_search"
    description: str = (
        "Perform an advanced agentic search with automatic web scraping and structured data extraction. "
        "This multi-stage AI pipeline searches for information, scrapes relevant sources, "
        "and extracts structured data automatically. "
        "Useful for comprehensive market research, competitive analysis, gathering detailed information "
        "about multiple topics, lead generation with enriched data, and automated data collection. "
        "Returns structured data along with sources, summaries, and citations. "
        "Input should be a detailed research prompt or question."
    )
    args_schema: Type[BaseModel] = AnakinAgenticSearchInput

    api_key: str = Field(description="Anakin API key")
    base_url: str = Field(
        default="https://api.anakin.io", description="Base URL for Anakin API"
    )

    def _run(
        self,
        prompt: str,
        use_browser: bool = True,
        max_wait_time: int = 600,
        poll_interval: int = 5,
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        """Execute the agentic search operation.

        Args:
            prompt: The search prompt for agentic analysis
            use_browser: Whether to use browser for scraping
            max_wait_time: Maximum seconds to wait
            poll_interval: Seconds between checks
            run_manager: Callback manager (optional)

        Returns:
            A formatted string containing the comprehensive search results
        """
        client = AnakinAPIClient(api_key=self.api_key, base_url=self.base_url)

        try:
            result = client.agentic_search(
                prompt=prompt,
                use_browser=use_browser,
                max_wait_time=max_wait_time,
                poll_interval=poll_interval,
            )

            # Format the result as a readable string
            output_parts = [
                f"Agentic Search: {prompt}",
                f"Status: {result.get('status', 'completed')}",
            ]

            # Add Perplexity answer if available
            if "perplexity_answer" in result:
                answer_preview = result["perplexity_answer"][:500]
                output_parts.append(f"\nAI Answer:\n{answer_preview}...")

            # Add citations if available
            if "citations" in result and result["citations"]:
                output_parts.append(f"\n\nCitations ({len(result['citations'])}):")
                for idx, citation in enumerate(result["citations"][:5], 1):
                    title = citation.get("title", "Untitled")
                    url = citation.get("url", "")
                    output_parts.append(f"{idx}. {title} - {url}")

            # Add structured data summary if available
            if "chatgpt_structured_data" in result and result["chatgpt_structured_data"]:
                output_parts.append(
                    f"\n\nStructured Data: {str(result['chatgpt_structured_data'])[:300]}..."
                )

            # Add summary if available
            if "chatgpt_summary" in result:
                summary_preview = result["chatgpt_summary"][:300]
                output_parts.append(f"\n\nSummary:\n{summary_preview}...")

            return "\n".join(output_parts)

        except Exception as e:
            return f"Error performing agentic search: {str(e)}"
