
import asyncio

from mcp_agent import run_mcp_query


async def run_agent(query: str):
    response = await run_mcp_query("airbnb", query)
    print(response)


if __name__ == "__main__":
    query = input("Query: ").strip()
    if query:
        asyncio.run(run_agent(query))

    

      
