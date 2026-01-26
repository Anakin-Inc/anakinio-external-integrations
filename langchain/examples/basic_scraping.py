"""Basic example of using AnakinScrapeTool to scrape a website."""

import os
from langchain_anakin import AnakinScrapeTool

# Set your API key
API_KEY = os.environ.get("ANAKIN_API_KEY", "your-api-key-here")

def main():
    """Run basic web scraping example."""
    # Initialize the scraping tool
    scrape_tool = AnakinScrapeTool(api_key=API_KEY)
    
    # Example 1: Basic scraping
    print("Example 1: Scraping a product page")
    print("-" * 50)
    
    result = scrape_tool.invoke({
        "url": "https://example.com/product"
    })
    
    print(result)
    print("\n")
    
    # Example 2: Scraping with custom options
    print("Example 2: Scraping with custom country and force fresh")
    print("-" * 50)
    
    result = scrape_tool.invoke({
        "url": "https://example.com/article",
        "country": "uk",  # Use UK proxy
        "force_fresh": True,  # Bypass cache
        "max_wait_time": 120  # Wait up to 2 minutes
    })
    
    print(result)

if __name__ == "__main__":
    main()
