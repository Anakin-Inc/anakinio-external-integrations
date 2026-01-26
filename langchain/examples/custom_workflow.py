"""Example of creating a custom workflow with Anakin tools."""

import os
from langchain_anakin import (
    AnakinScrapeTool,
    AnakinSearchTool,
    AnakinAgenticSearchTool
)

# Set your API key
API_KEY = os.environ.get("ANAKIN_API_KEY", "your-api-key-here")

def research_and_scrape_workflow(topic: str):
    """
    Custom workflow that:
    1. Searches for information on a topic
    2. Performs deep analysis with agentic search
    3. Scrapes specific URLs found in the research
    
    Args:
        topic: The research topic
    
    Returns:
        Dictionary with research results
    """
    # Initialize tools
    search_tool = AnakinSearchTool(api_key=API_KEY)
    agentic_tool = AnakinAgenticSearchTool(api_key=API_KEY)
    scrape_tool = AnakinScrapeTool(api_key=API_KEY)
    
    print(f"Starting research workflow for: {topic}")
    print("=" * 50)
    
    # Step 1: Initial search
    print("\nStep 1: Performing initial search...")
    search_result = search_tool.invoke({
        "query": f"What are the key aspects of {topic}?",
        "max_results": 5
    })
    print(search_result)
    
    # Step 2: Deep analysis with agentic search
    print("\nStep 2: Performing deep analysis...")
    agentic_result = agentic_tool.invoke({
        "prompt": f"Analyze {topic} in detail, including current state, trends, and key players",
        "use_browser": True
    })
    print(agentic_result)
    
    # Step 3: Scrape a specific URL (in real scenario, extract from results)
    print("\nStep 3: Scraping detailed information...")
    scrape_result = scrape_tool.invoke({
        "url": "https://example.com/article-on-topic",
        "force_fresh": True
    })
    print(scrape_result)
    
    return {
        "search": search_result,
        "analysis": agentic_result,
        "scraped_details": scrape_result
    }

def competitive_analysis_workflow(companies: list):
    """
    Workflow for competitive analysis.
    
    Args:
        companies: List of company names to analyze
    
    Returns:
        Dictionary with competitive analysis results
    """
    agentic_tool = AnakinAgenticSearchTool(api_key=API_KEY)
    
    print(f"Starting competitive analysis for: {', '.join(companies)}")
    print("=" * 50)
    
    results = {}
    
    for company in companies:
        print(f"\nAnalyzing {company}...")
        result = agentic_tool.invoke({
            "prompt": f"Find detailed information about {company} including products, pricing, market position, and recent news",
            "use_browser": True
        })
        results[company] = result
        print(f"Completed analysis for {company}")
    
    return results

def main():
    """Run custom workflow examples."""
    
    # Example 1: Research and scrape workflow
    print("Example 1: Research and Scrape Workflow")
    print("=" * 50)
    
    results = research_and_scrape_workflow("quantum computing")
    print("\n\nWorkflow completed!")
    print(f"Gathered {len(results)} types of data")
    
    print("\n\n")
    
    # Example 2: Competitive analysis workflow
    print("Example 2: Competitive Analysis Workflow")
    print("=" * 50)
    
    companies = ["Salesforce", "HubSpot", "Zoho"]
    results = competitive_analysis_workflow(companies)
    
    print("\n\nCompetitive analysis completed!")
    print(f"Analyzed {len(results)} companies")
    
    # Print summary
    for company, data in results.items():
        print(f"\n{company}:")
        print(f"  - Data collected: {len(str(data))} characters")

if __name__ == "__main__":
    main()
