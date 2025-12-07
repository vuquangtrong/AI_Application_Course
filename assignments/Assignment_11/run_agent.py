import os
import dotenv
import requests
from langchain.tools import tool
from langchain.agents import create_agent
from langchain_tavily import TavilySearch
from langchain_openai import ChatOpenAI

# Load environment variables from .env file
dotenv.load_dotenv()

# Configure AI Portal environment variables
try:
    AI_PORTAL_CHAT_HOST = os.environ["AI_PORTAL_CHAT_HOST"]
    AI_PORTAL_CHAT_KEY = os.environ["AI_PORTAL_CHAT_KEY"]
    AI_PORTAL_CHAT_MODEL = os.environ["AI_PORTAL_CHAT_MODEL"]
    TAVILY_API_KEY = os.environ["TAVILY_API_KEY"]
except KeyError:
    raise ValueError(
        "at least one of AI_PORTAL_CHAT_HOST, AI_PORTAL_CHAT_KEY, AI_PORTAL_CHAT_MODEL, TAVILY_API_KEY environment variable not set")


# DONT HAVE OPENWEATHER API KEY, SO USING WTTR.IN FOR DEMO PURPOSES

@tool
def get_weather(city):
    """
    Fetch weather information for a given city from wttr.in.
    """
    url = f"https://wttr.in/{city}"
    params = {"format": 3}  # short one-line format, e.g. "Hanoi: ☀️ +28°C"

    response = requests.get(url, params=params)

    if response.status_code == 200:
        return response.text.strip()
    else:
        return f"Error: Unable to fetch weather (HTTP {response.status_code})"


# Initialize the Tavily search tool
tavily_search_tool = TavilySearch(
    max_results=1,
    topic="general",
    api_key=TAVILY_API_KEY
)

# Define the list of tools available to the agent
tools = [get_weather, tavily_search_tool]

# Create an agent with the ChatOpenAI model and the weather tool
agent = create_agent(
    model=ChatOpenAI(
        model=AI_PORTAL_CHAT_MODEL,
        api_key=AI_PORTAL_CHAT_KEY,
        base_url=AI_PORTAL_CHAT_HOST,
    ),
    tools=tools
)

# Example queries to test the agent
queries = [
    "What's the weather like in Hanoi?",
    "What is the nobel prize winner of 2025 in physics?",
    "How's the weather in Tokyo today?",
    "How is the war in Ukraine going?"
]

# Invoke the agent with the example queries and print the responses
for query in queries:
    response = agent.invoke({"messages": [("human", query)]})
    print(response['messages'][-1].content)
