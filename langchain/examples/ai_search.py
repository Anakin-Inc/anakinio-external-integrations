"""Example of using AnakinSearchTool for AI-powered searches."""

import os
from langchain_anakin import AnakinSearchTool

# Set your API key
API_KEY = os.environ.get("ANAKIN_API_KEY", "your-api-key-here")

def main():
    """Run AI search examples."""
    # Initialize the search tool
    search_tool = AnakinSearchTool(api_key=API_KEY)
    
    # Example 1: Simple search query
    print("Example 1: Searching for AI trends")
    print("-" * 50)
    
    result = search_tool.invoke({
        "query": "What are the latest trends in artificial intelligence?"
    })
    
    print(result)
    print("\n")
    
    # Example 2: Search with more results
    print("Example 2: Detailed research with more results")
    print("-" * 50)
    
    result = search_tool.invoke({
        "query": "Compare Python vs JavaScript for web development in 2026",
        "max_results": 10
    })
    
    print(result)
    print("\n")
    
    # Example 3: Fact-checking query
    print("Example 3: Fact-checking")
    print("-" * 50)
    
    result = search_tool.invoke({
        "query": "What is the current world population?",
        "max_results": 3
    })
    
    print(result)

if __name__ == "__main__":
    main()
