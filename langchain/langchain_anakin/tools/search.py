"""Anakin AI search tool for LangChain."""

from typing import Optional, Type
from pydantic import BaseModel, Field
from langchain_core.tools import BaseTool
from langchain_core.callbacks import CallbackManagerForToolRun

from langchain_anakin.client import AnakinAPIClient


class AnakinSearchInput(BaseModel):
    """Input schema for the Anakin AI search tool."""

    query: str = Field(
        description="The search query or question to ask. Can be a natural language question."
    )
    max_results: Optional[int] = Field(
        default=5,
        description="Maximum number of search results to return. Default is 5.",
    )


class AnakinSearchTool(BaseTool):
    """Tool for performing AI-powered searches using the Anakin API.

    This tool uses Perplexity AI to perform intelligent searches and provide
    instant answers with citations. It's synchronous and returns immediately.

    Perfect for research, fact-checking, competitive intelligence, and
    real-time information gathering.

    Example:
        ```python
        from langchain_anakin import AnakinSearchTool

        tool = AnakinSearchTool(api_key="your-api-key")
        result = tool.invoke({"query": "What are the latest trends in AI?"})
        ```
    """

    name: str = "anakin_ai_search"
    description: str = (
        "Perform an AI-powered search query using Perplexity AI. "
        "Get instant, accurate answers to questions with citations and sources. "
        "Useful for research, fact-checking, finding current information, competitive intelligence, "
        "and answering complex questions. Returns an answer along with relevant search results and sources. "
        "Input should be a natural language question or search query."
    )
    args_schema: Type[BaseModel] = AnakinSearchInput

    api_key: str = Field(description="Anakin API key")
    base_url: str = Field(
        default="https://api.anakin.io", description="Base URL for Anakin API"
    )

    def _run(
        self,
        query: str,
        max_results: int = 5,
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        """Execute the AI search operation.

        Args:
            query: The search query or question
            max_results: Maximum number of results to return
            run_manager: Callback manager (optional)

        Returns:
            A formatted string containing the search answer and results
        """
        client = AnakinAPIClient(api_key=self.api_key, base_url=self.base_url)

        try:
            result = client.search(prompt=query, limit=max_results)

            # Format the result as a readable string
            output_parts = [
                f"Search Query: {query}",
                f"\nAnswer:",
                result.get("answer", "No answer provided"),
            ]

            # Add search results with citations
            if "results" in result and result["results"]:
                output_parts.append("\n\nSources:")
                for idx, source in enumerate(result["results"][:max_results], 1):
                    title = source.get("title", "Untitled")
                    url = source.get("url", "")
                    content = source.get("content", "")[:150]
                    output_parts.append(f"\n{idx}. {title}")
                    output_parts.append(f"   URL: {url}")
                    if content:
                        output_parts.append(f"   Summary: {content}...")

            return "\n".join(output_parts)

        except Exception as e:
            return f"Error performing search: {str(e)}"
