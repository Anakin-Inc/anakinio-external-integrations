"""Example of using Anakin tools with a LangChain agent."""

import os
from langchain_anakin import (
    AnakinScrapeTool,
    AnakinSearchTool,
    AnakinAgenticSearchTool
)
from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, AgentType

# Set your API keys
ANAKIN_API_KEY = os.environ.get("ANAKIN_API_KEY", "your-anakin-api-key-here")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "your-openai-api-key-here")

def main():
    """Run LangChain agent examples with Anakin tools."""
    
    # Initialize Anakin tools
    scrape_tool = AnakinScrapeTool(api_key=ANAKIN_API_KEY)
    search_tool = AnakinSearchTool(api_key=ANAKIN_API_KEY)
    agentic_tool = AnakinAgenticSearchTool(api_key=ANAKIN_API_KEY)
    
    # Initialize LangChain LLM
    llm = ChatOpenAI(
        model="gpt-4",
        temperature=0,
        openai_api_key=OPENAI_API_KEY
    )
    
    # Create agent with all three tools
    agent = initialize_agent(
        tools=[scrape_tool, search_tool, agentic_tool],
        llm=llm,
        agent=AgentType.OPENAI_FUNCTIONS,
        verbose=True
    )
    
    # Example 1: Simple web research
    print("Example 1: Research AI companies")
    print("-" * 50)
    
    result = agent.run(
        "Search for the top 3 AI companies in 2026 and tell me about their main products"
    )
    
    print(result)
    print("\n")
    
    # Example 2: Scraping specific URLs
    print("Example 2: Scrape and analyze")
    print("-" * 50)
    
    result = agent.run(
        "Scrape https://example.com and summarize the main content"
    )
    
    print(result)
    print("\n")
    
    # Example 3: Comprehensive research with agentic search
    print("Example 3: Deep market analysis")
    print("-" * 50)
    
    result = agent.run(
        "Perform a comprehensive analysis of project management software. "
        "Find pricing, features, and user reviews for at least 3 major platforms."
    )
    
    print(result)

if __name__ == "__main__":
    main()
