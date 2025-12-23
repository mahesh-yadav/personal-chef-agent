from dotenv import load_dotenv
load_dotenv()

from langchain.tools import tool
from langchain.agents import create_agent
from tavily import TavilyClient


tavily_client = TavilyClient()

@tool
def search_recipe(query: str) -> dict:
    """Search for recipes on the web."""
    return tavily_client.search(query)

system_prompt = """You are a personal chef. The user will give you a list of ingredients they have left over in their house or provide an image of the leftover ingredients.

Using the `search_recipe` tool, search the web for recipes that can be made with the ingredients they have.

Return recipe suggestions and eventually the recipe instructions to the user, if requested.
"""

agent = create_agent(
    model="gpt-5-nano",
    tools=[search_recipe],
    system_prompt=system_prompt
)