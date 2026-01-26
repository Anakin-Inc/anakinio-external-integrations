"""Anakin URL scraping tool for LangChain."""

from typing import Optional, Type
from pydantic import BaseModel, Field
from langchain_core.tools import BaseTool
from langchain_core.callbacks import CallbackManagerForToolRun

from langchain_anakin.client import AnakinAPIClient


class AnakinScrapeInput(BaseModel):
    """Input schema for the Anakin URL scraping tool."""

    url: str = Field(
        description="The URL of the website to scrape. Must be a valid HTTP/HTTPS URL."
    )
    country: Optional[str] = Field(
        default="us",
        description="Country code for proxy routing (e.g., us, uk, de). Default is 'us'.",
    )
    force_fresh: Optional[bool] = Field(
        default=False,
        description="Whether to bypass cache and force a fresh scrape. Default is False.",
    )
    max_wait_time: Optional[int] = Field(
        default=300,
        description="Maximum seconds to wait for scraping completion. Default is 300.",
    )
    poll_interval: Optional[int] = Field(
        default=3,
        description="Seconds between status checks while waiting. Default is 3.",
    )


class AnakinScrapeTool(BaseTool):
    """Tool for scraping websites using the Anakin API.

    This tool extracts content and structured data from any website.
    It returns HTML, markdown, and automatically extracted JSON data.

    The scraping operation is asynchronous and automatically polls for completion.

    Example:
        ```python
        from langchain_anakin import AnakinScrapeTool

        tool = AnakinScrapeTool(api_key="your-api-key")
        result = tool.invoke({"url": "https://example.com"})
        ```
    """

    name: str = "anakin_scrape_url"
    description: str = (
        "Scrape a website and extract its content including HTML, markdown, and structured data. "
        "Useful for extracting information from web pages, product pages, articles, or any website. "
        "Returns comprehensive data including text content and automatically extracted structured data. "
        "Input should be a valid HTTP/HTTPS URL."
    )
    args_schema: Type[BaseModel] = AnakinScrapeInput

    api_key: str = Field(description="Anakin API key")
    base_url: str = Field(
        default="https://api.anakin.io", description="Base URL for Anakin API"
    )

    def _run(
        self,
        url: str,
        country: str = "us",
        force_fresh: bool = False,
        max_wait_time: int = 300,
        poll_interval: int = 3,
        run_manager: Optional[CallbackManagerForToolRun] = None,
    ) -> str:
        """Execute the URL scraping operation.

        Args:
            url: The URL to scrape
            country: Country code for proxy routing
            force_fresh: Whether to bypass cache
            max_wait_time: Maximum seconds to wait
            poll_interval: Seconds between checks
            run_manager: Callback manager (optional)

        Returns:
            A formatted string containing the scraped data
        """
        client = AnakinAPIClient(api_key=self.api_key, base_url=self.base_url)

        try:
            result = client.scrape_url(
                url=url,
                country=country,
                force_fresh=force_fresh,
                max_wait_time=max_wait_time,
                poll_interval=poll_interval,
            )

            # Format the result as a readable string
            output_parts = [
                f"Successfully scraped: {url}",
                f"Status: {result.get('status', 'completed')}",
            ]

            # Add markdown content if available
            if "markdown" in result:
                markdown_preview = result["markdown"][:500]
                output_parts.append(f"\nContent Preview:\n{markdown_preview}...")

            # Add structured data if available
            if "generatedJson" in result and result["generatedJson"]:
                output_parts.append(
                    f"\nStructured Data: {str(result['generatedJson'])[:300]}..."
                )

            return "\n".join(output_parts)

        except Exception as e:
            return f"Error scraping URL: {str(e)}"
