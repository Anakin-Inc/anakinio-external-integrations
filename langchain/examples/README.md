# Anakin LangChain Examples

This directory contains example scripts demonstrating how to use the Anakin LangChain integration.

## Prerequisites

Before running these examples, make sure you have:

1. Installed the package:
   ```bash
   pip install langchain-anakin
   ```

2. Set your API key as an environment variable:
   ```bash
   export ANAKIN_API_KEY="your-anakin-api-key"
   ```

3. For agent examples, also install and set up OpenAI:
   ```bash
   pip install langchain-openai
   export OPENAI_API_KEY="your-openai-api-key"
   ```

## Examples

### 1. Basic Scraping (`basic_scraping.py`)

Demonstrates basic web scraping functionality:
- Simple URL scraping
- Custom scraping options (country, force fresh, timeouts)

```bash
python basic_scraping.py
```

### 2. AI Search (`ai_search.py`)

Shows how to use AI-powered search:
- Simple search queries
- Controlling result count
- Fact-checking queries

```bash
python ai_search.py
```

### 3. Agentic Search (`agentic_search.py`)

Advanced research with agentic search:
- Market research
- Competitive analysis
- Deep research with custom timeouts

```bash
python agentic_search.py
```

### 4. LangChain Agent (`langchain_agent.py`)

Integration with LangChain agents:
- Creating agents with Anakin tools
- Multi-step research workflows
- Autonomous tool selection

```bash
python langchain_agent.py
```

### 5. Custom Workflow (`custom_workflow.py`)

Building custom workflows:
- Research and scrape pipeline
- Competitive analysis workflow
- Sequential tool usage

```bash
python custom_workflow.py
```

## Environment Variables

You can set your API keys directly in the code or use environment variables:

```bash
# Anakin API key (required for all examples)
export ANAKIN_API_KEY="your-anakin-api-key"

# OpenAI API key (required only for agent examples)
export OPENAI_API_KEY="your-openai-api-key"

# Optional: Custom Anakin API endpoint
export ANAKIN_BASE_URL="https://api.anakin.io"
```

## Common Issues

### Authentication Error

If you see authentication errors, make sure your API key is correct:
- Check that `ANAKIN_API_KEY` is set
- Verify the key at https://anakin.io/dashboard

### Timeout Errors

For long-running operations, increase the timeout:
```python
result = tool.invoke({
    "url": "https://example.com",
    "max_wait_time": 600  # Increase to 10 minutes
})
```

### Rate Limiting

If you hit rate limits, add delays between requests:
```python
import time

for url in urls:
    result = scrape_tool.invoke({"url": url})
    time.sleep(1)  # Wait 1 second between requests
```

## Additional Resources

- [Main Documentation](../README.md)
- [API Reference](https://anakin.io/docs)
- [LangChain Documentation](https://python.langchain.com/docs/get_started/introduction)

## Support

For issues or questions:
- Open an issue on GitHub
- Email: anakin@anakininc.com
- Community: https://community.anakin.io
