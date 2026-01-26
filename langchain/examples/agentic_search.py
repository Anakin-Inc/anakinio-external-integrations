"""Example of using AnakinAgenticSearchTool for comprehensive research."""

import os
from langchain_anakin import AnakinAgenticSearchTool

# Set your API key
API_KEY = os.environ.get("ANAKIN_API_KEY", "your-api-key-here")

def main():
    """Run agentic search examples."""
    # Initialize the agentic search tool
    agentic_tool = AnakinAgenticSearchTool(api_key=API_KEY)
    
    # Example 1: Market research
    print("Example 1: Market research on CRM software")
    print("-" * 50)
    
    result = agentic_tool.invoke({
        "prompt": "Find pricing information and key features for the top 5 CRM software platforms"
    })
    
    print(result)
    print("\n")
    
    # Example 2: Competitive analysis without browser
    print("Example 2: Quick competitive analysis")
    print("-" * 50)
    
    result = agentic_tool.invoke({
        "prompt": "Compare the main features of ChatGPT, Claude, and Gemini",
        "use_browser": False  # Faster but may be less reliable
    })
    
    print(result)
    print("\n")
    
    # Example 3: Deep research with longer timeout
    print("Example 3: Deep research on industry trends")
    print("-" * 50)
    
    result = agentic_tool.invoke({
        "prompt": "Analyze the current state of electric vehicle market, including major players, market share, and future predictions",
        "use_browser": True,
        "max_wait_time": 900,  # 15 minutes
        "poll_interval": 10  # Check every 10 seconds
    })
    
    print(result)

if __name__ == "__main__":
    main()
