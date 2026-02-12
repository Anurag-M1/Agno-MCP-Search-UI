import asyncio
from typing import Literal

from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.mcp import MCPTools
from dotenv import load_dotenv

MODEL_ID = "qwen/qwen3-32b"
QUERY_PREFIX = (
    "Please use the provided tools and answer the query and also show the exact "
    "tools used: "
)

ToolName = Literal["airbnb", "firecrawl"]


def _get_mcp_command(tool_name: ToolName) -> str:
    if tool_name == "airbnb":
        return "npx -y @openbnb/mcp-server-airbnb --ignore-robots-txt"
    if tool_name == "firecrawl":
        return "npx -y firecrawl-mcp"
    raise ValueError(f"Unsupported tool name: {tool_name}")


def _get_include_tools(tool_name: ToolName) -> list[str]:
    if tool_name == "airbnb":
        return ["airbnb_search", "airbnb_listing_details"]
    if tool_name == "firecrawl":
        return ["firecrawl_search", "firecrawl_scrape"]
    raise ValueError(f"Unsupported tool name: {tool_name}")


async def run_mcp_query(tool_name: ToolName, query: str) -> str:
    load_dotenv()
    async with MCPTools(
        _get_mcp_command(tool_name),
        include_tools=_get_include_tools(tool_name),
    ) as mcp_tools:
        agent = Agent(
            model=Groq(id=MODEL_ID, max_tokens=1024),
            tools=[mcp_tools],
            markdown=True,
        )
        run_output = await agent.arun(f"{QUERY_PREFIX}{query}", stream=False)
        return run_output.get_content_as_string()


def run_mcp_query_sync(tool_name: ToolName, query: str) -> str:
    try:
        return asyncio.run(run_mcp_query(tool_name, query))
    except RuntimeError:
        loop = asyncio.new_event_loop()
        try:
            return loop.run_until_complete(run_mcp_query(tool_name, query))
        finally:
            loop.close()
