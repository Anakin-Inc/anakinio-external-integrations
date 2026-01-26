# Quick Start Guide - langchain-anakin

Get started with Anakin tools in LangChain in under 5 minutes!

## Installation

```bash
pip install langchain-anakin
```

## Get Your API Key

1. Go to [https://anakin.io](https://anakin.io)
2. Sign up or log in
3. Navigate to API settings
4. Copy your API key

## Your First Anakin Tool

### Simple Web Scraping

```python
from langchain_anakin import AnakinScrapeTool

# Initialize the tool
tool = AnakinScrapeTool(api_key="your-api-key")

# Scrape a website
result = tool.invoke({"url": "https://example.com"})
print(result)
```

### AI-Powered Search

```python
from langchain_anakin import AnakinSearchTool

# Initialize the tool
tool = AnakinSearchTool(api_key="your-api-key")

# Perform a search
result = tool.invoke({
    "query": "What are the latest AI trends in 2026?"
})
print(result)
```

### Advanced Agentic Search

```python
from langchain_anakin import AnakinAgenticSearchTool

# Initialize the tool
tool = AnakinAgenticSearchTool(api_key="your-api-key")

# Perform comprehensive research
result = tool.invoke({
    "prompt": "Find pricing and features for top 5 CRM platforms"
})
print(result)
```

## Use with LangChain Agents

```python
from langchain_anakin import AnakinScrapeTool, AnakinSearchTool
from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, AgentType

# Set up tools
scrape_tool = AnakinScrapeTool(api_key="your-anakin-key")
search_tool = AnakinSearchTool(api_key="your-anakin-key")

# Create agent
llm = ChatOpenAI(model="gpt-4", openai_api_key="your-openai-key")
agent = initialize_agent(
    tools=[scrape_tool, search_tool],
    llm=llm,
    agent=AgentType.OPENAI_FUNCTIONS,
    verbose=True
)

# Let the agent work
result = agent.run(
    "Research the top 3 AI companies and their main products"
)
```

## Environment Variables (Recommended)

Instead of hardcoding API keys:

```bash
# Set environment variables
export ANAKIN_API_KEY="your-anakin-api-key"
export OPENAI_API_KEY="your-openai-api-key"
```

```python
import os
from langchain_anakin import AnakinScrapeTool

# Tool will use environment variable
tool = AnakinScrapeTool(api_key=os.environ["ANAKIN_API_KEY"])
```

## Common Use Cases

### 1. Web Research
```python
search_tool = AnakinSearchTool(api_key="your-key")
result = search_tool.invoke({"query": "Latest trends in machine learning"})
```

### 2. Data Extraction
```python
scrape_tool = AnakinScrapeTool(api_key="your-key")
result = scrape_tool.invoke({"url": "https://example.com/products"})
```

### 3. Market Research
```python
agentic_tool = AnakinAgenticSearchTool(api_key="your-key")
result = agentic_tool.invoke({
    "prompt": "Analyze competitors in the SaaS CRM space"
})
```

### 4. Automated Workflows
```python
# 1. Search
search_result = search_tool.invoke({"query": "Best Python frameworks"})

# 2. Scrape top result
scrape_result = scrape_tool.invoke({"url": "https://framework-site.com"})

# 3. Analyze
analysis = agentic_tool.invoke({
    "prompt": "Compare features of Django, Flask, and FastAPI"
})
```

## Troubleshooting

### "Authentication failed"
- Check your API key is correct
- Verify it's active at https://anakin.io/dashboard

### "Timeout error"
```python
# Increase timeout for slow websites
result = tool.invoke({
    "url": "https://slow-site.com",
    "max_wait_time": 600  # 10 minutes
})
```

### "Rate limit exceeded"
- Upgrade your plan at https://anakin.io/pricing
- Add delays between requests

## Next Steps

- 📖 Read the [full documentation](README.md)
- 🔍 Explore [example scripts](examples/)
- 💡 Check [API reference](https://anakin.io/docs)
- 🤝 Join [community](https://community.anakin.io)

## Need Help?

- 📧 Email: anakin@anakininc.com
- 🐛 Issues: [GitHub Issues](https://github.com/Anakin-Inc/langchain-anakin/issues)
- 💬 Discuss: [Community Forum](https://community.anakin.io)

Happy coding! 🚀
