import os
import json
import sys
import dotenv
from typing import Annotated, TypedDict
from openai import OpenAI
from pinecone import Pinecone, ServerlessSpec
from langchain.tools import tool
from langchain_tavily import TavilySearch
from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, ToolMessage, SystemMessage
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode

# Load environment variables from .env file
dotenv.load_dotenv()

# Configure AI Portal environment variables
try:
    AI_PORTAL_CHAT_HOST = os.environ["AI_PORTAL_CHAT_HOST"]
    AI_PORTAL_CHAT_KEY = os.environ["AI_PORTAL_CHAT_KEY"]
    AI_PORTAL_CHAT_MODEL = os.environ["AI_PORTAL_CHAT_MODEL"]
    AI_PORTAL_EMBEDDING_HOST = os.environ["AI_PORTAL_EMBEDDING_HOST"]
    AI_PORTAL_EMBEDDING_KEY = os.environ["AI_PORTAL_EMBEDDING_KEY"]
    AI_PORTAL_EMBEDDING_MODEL = os.environ["AI_PORTAL_EMBEDDING_MODEL"]
    PINECONE_API_KEY = os.environ["PINECONE_API_KEY"]
    TAVILY_API_KEY = os.environ["TAVILY_API_KEY"]
except KeyError:
    raise ValueError(
        "at least one of AI_PORTAL_CHAT_HOST, AI_PORTAL_CHAT_KEY, AI_PORTAL_CHAT_MODEL, "
        "AI_PORTAL_EMBEDDING_HOST, AI_PORTAL_EMBEDDING_KEY, AI_PORTAL_EMBEDDING_MODEL, "
        "PINECONE_API_KEY, TAVILY_API_KEY environment variable not set")

# Create OpenAI client for Embedding
embedding_client = OpenAI(
    base_url=AI_PORTAL_EMBEDDING_HOST,
    api_key=AI_PORTAL_EMBEDDING_KEY
)


def create_embeddings(texts):
    """Create embeddings for a list of texts using the OpenAI API."""
    response = embedding_client.embeddings.create(
        model=AI_PORTAL_EMBEDDING_MODEL,
        input=texts
    )
    response_dict = response.model_dump()
    return [data['embedding'] for data in response_dict['data']]


# Initialize the Pinecone client
PINECONE_INDEX_NAME = 'ai-ready-course'
pc = Pinecone(api_key=PINECONE_API_KEY)

# Get Pinecone index or create it if it doesn't exist
if PINECONE_INDEX_NAME not in [index.name for index in pc.list_indexes()]:
    pc.create_index(
        name=PINECONE_INDEX_NAME,
        dimension=1536,
        metric='cosine',
        spec=ServerlessSpec(
            cloud='aws',
            region='us-east-1'
        )
    )
index = pc.Index(PINECONE_INDEX_NAME)

# ============================================================================
# DATA SECTION: Comprehensive list of symptoms with medical advice
# ============================================================================

SYMPTOMS_AND_ADVICE = [
    {
        "symptom": "high fever, chills, body aches",
        "advice": "High fever with chills suggests an infection. Drink plenty of water to stay hydrated. Take over-the-counter fever reducers like acetaminophen or ibuprofen. Get plenty of rest. If fever persists beyond 3 days or exceeds 103°F (39.4°C), seek medical attention immediately."
    },
    {
        "symptom": "persistent cough, chest pain, shortness of breath",
        "advice": "These symptoms suggest a respiratory infection or pneumonia. Get evaluated by a doctor promptly. Avoid irritants. Use a humidifier. Stay hydrated. Do not self-treat - seek immediate medical evaluation if breathing becomes difficult."
    },
    {
        "symptom": "headache, sensitivity to light, stiff neck",
        "advice": "These are classic signs of meningitis. Seek immediate emergency medical attention. Do not wait - go to the emergency room or call emergency services right away."
    },
    {
        "symptom": "nausea, vomiting, abdominal pain, diarrhea",
        "advice": "You may have gastroenteritis or food poisoning. Rest and avoid solid foods. Drink clear fluids like water, broth, or electrolyte drinks. Take small frequent sips. If symptoms persist more than 24 hours or you have severe pain, see a doctor."
    },
    {
        "symptom": "chest pain, shortness of breath, sweating",
        "advice": "EMERGENCY: These are potential signs of a heart attack. Call emergency services (911) immediately. Do not drive yourself. Chew aspirin if not allergic and available. Stay calm and wait for emergency personnel."
    },
    {
        "symptom": "severe headache, confusion, fever",
        "advice": "This combination may indicate meningitis or encephalitis. Seek emergency medical attention immediately. Do not self-treat. These conditions require urgent hospital evaluation."
    },
    {
        "symptom": "sore throat, difficulty swallowing",
        "advice": "You may have pharyngitis or strep throat. Gargle with warm salt water several times daily. Take throat lozenges. Drink warm fluids like tea with honey. If symptoms persist beyond 3 days or you have a high fever, see a doctor for testing."
    },
    {
        "symptom": "joint pain, swelling, stiffness",
        "advice": "You may have arthritis or other joint inflammation. Apply ice for acute swelling, heat for stiffness. Take over-the-counter NSAIDs like ibuprofen. Rest the joint. If pain is severe or limits mobility, see a rheumatologist."
    },
    {
        "symptom": "fatigue, weight loss, night sweats",
        "advice": "These symptoms can indicate various conditions including anemia, thyroid issues, or infections. Schedule an appointment with your primary care doctor for proper evaluation. Get blood work done to identify the cause."
    },
    {
        "symptom": "dizziness, lightheadedness, fainting",
        "advice": "Sit or lie down immediately. Drink water and ensure proper hydration. Avoid sudden position changes. If dizziness persists or you have fainting episodes, see a doctor to rule out cardiovascular or neurological issues."
    },
    {
        "symptom": "skin rash, itching, hives",
        "advice": "You may have an allergic reaction or skin infection. Avoid scratching. Apply cool compresses. Use over-the-counter antihistamines. Identify and avoid potential allergens. If rash spreads or doesn't improve in 3 days, see a dermatologist."
    },
    {
        "symptom": "back pain, muscle stiffness",
        "advice": "Most back pain is from muscle strain. Apply heat or ice packs. Do gentle stretching. Take over-the-counter pain relievers. Maintain proper posture. If pain is severe, radiates down the leg, or doesn't improve, see a physical therapist or doctor."
    },
    {
        "symptom": "frequent urination, increased thirst, fatigue",
        "advice": "These may be signs of diabetes. Schedule a blood test with your doctor to check blood sugar levels. Monitor your diet and hydration. Reduce sugar intake. Early detection and management are crucial."
    },
    {
        "symptom": "insomnia, difficulty sleeping, nightmares",
        "advice": "Establish a consistent sleep schedule. Avoid caffeine and screens before bed. Practice relaxation techniques like deep breathing or meditation. Keep your bedroom cool and dark. If insomnia persists beyond 2 weeks, consult a sleep specialist."
    },
    {
        "symptom": "anxiety, panic attacks, rapid heartbeat",
        "advice": "Practice deep breathing exercises (4-7-8 technique). Use grounding techniques. Avoid caffeine. Exercise regularly. Consider therapy or mindfulness apps. If attacks are frequent or severe, see a mental health professional."
    },
    {
        "symptom": "eye redness, pain, vision changes",
        "advice": "Avoid touching your eyes. Do not wear contact lenses until evaluated. Apply cool compresses. If you have sudden vision changes or severe pain, seek immediate eye care from an ophthalmologist."
    },
    {
        "symptom": "ear pain, hearing loss, tinnitus",
        "advice": "For ear pain, avoid inserting objects in the ear. Use over-the-counter pain relievers. Apply warm compresses. If pain persists beyond 2 days or hearing is affected, see an otolaryngologist (ENT doctor)."
    },
    {
        "symptom": "mild cough, runny nose, sneezing",
        "advice": "You likely have a common cold. Rest and hydrate well. Use saline nasal drops or spray. Take vitamin C. Use honey to soothe cough. Most colds resolve in 7-10 days. Avoid spreading to others by covering your mouth and washing hands."
    },
    {
        "symptom": "muscle pain, weakness, tremors",
        "advice": "Rest the affected muscles. Apply heat therapy. Gentle stretching can help. Take over-the-counter pain relievers. If weakness is severe or progressive, see a neurologist for evaluation."
    },
    {
        "symptom": "numbness, tingling in hands or feet",
        "advice": "Check your posture and circulation. Move around and stretch regularly. If numbness is persistent or accompanied by weakness, it may indicate nerve issues. See a neurologist for proper evaluation."
    }
]


# ============================================================================
# DATA MANAGEMENT FUNCTIONS
# ============================================================================

def push_data_to_pinecone():
    """
    Create embeddings and push symptoms and advice data to Pinecone.
    """

    # Create embeddings for all symptoms
    print("Creating embeddings for symptoms...")
    symptoms_text = [item["symptom"] for item in SYMPTOMS_AND_ADVICE]
    embeddings = create_embeddings(symptoms_text)

    # Prepare vectors for insertion
    vectors_to_insert = []
    for i, (embedding, item) in enumerate(zip(embeddings, SYMPTOMS_AND_ADVICE)):
        vector_id = f"symptom_{i}"
        vectors_to_insert.append({
            "id": vector_id,
            "values": embedding,
            "metadata": {
                "symptom": item["symptom"],
                "advice": item["advice"]
            }
        })

    # Upsert vectors to Pinecone
    print(
        f"Pushing {len(vectors_to_insert)} symptoms and advice to Pinecone...")
    index.upsert(vectors=vectors_to_insert)

    print("Successfully pushed all symptoms and advice to Pinecone!")
    print(f"Total symptoms: {len(vectors_to_insert)}")


# ============================================================================
# TOOLS SECTION: Available tools for the agent
# ============================================================================

@tool
def retrieve_symptom_advice(symptoms: str) -> str:
    """
    Retrieve medical advice based on patient symptoms from the knowledge base.
    Use this tool when the patient describes specific symptoms they're experiencing.
    """
    try:
        query_embedding = create_embeddings([symptoms])[0]
        result = index.query(
            vector=query_embedding,
            top_k=3,
            include_metadata=True
        )

        if result.matches:
            advice_list = []
            for match in result.matches:
                metadata = match.metadata
                advice = metadata.get('advice', 'No advice found.')
                symptom = metadata.get('symptom', '')
                score = match.score
                advice_list.append({
                    "symptom": symptom,
                    "advice": advice,
                    "relevance_score": score
                })
            return json.dumps(advice_list, indent=2)
        else:
            return json.dumps([{"error": "No relevant advice found in the knowledge base."}])
    except Exception as e:
        error_msg = f"Error retrieving advice: {str(e)}"
        return json.dumps([{"error": error_msg}])


# Initialize the Tavily search tool
tavily_search_tool = TavilySearch(
    max_results=2,
    topic="general",
    api_key=TAVILY_API_KEY
)

# Define the list of tools available to the agent
tools = [retrieve_symptom_advice, tavily_search_tool]


# ============================================================================
# STATE MANAGEMENT AND GRAPH SETUP
# ============================================================================

class AgentState(TypedDict):
    """State definition for the graph."""
    messages: Annotated[list[BaseMessage], add_messages]


# ============================================================================
# AGENT SECTION: LangGraph-based patient chatbot agent with graph builder
# ============================================================================

# Create the LLM with tools binding
llm = ChatOpenAI(
    model=AI_PORTAL_CHAT_MODEL,
    api_key=AI_PORTAL_CHAT_KEY,
    base_url=AI_PORTAL_CHAT_HOST,
    temperature=0.7
)

llm_with_tools = llm.bind_tools(tools)


def chatbot_node(state: dict) -> dict:
    """
    Chatbot node that processes user input and generates responses.
    This node invokes the LLM and may decide to use tools.
    """
    system_message = """You are a helpful medical assistant chatbot. You help patients by:
1. Listening to their symptoms carefully
2. Using the retrieve_symptom_advice tool to find relevant medical advice from the knowledge base
3. Using web search if needed for additional information
4. Providing supportive and informative responses
5. Always recommending professional medical evaluation when appropriate
"""

    messages = state["messages"]

    # Invoke LLM with proper message sequence (system prompt + conversation history)
    response = llm_with_tools.invoke(
        [SystemMessage(content=system_message)] + messages
    )

    return {"messages": [response]}


def should_use_tools(state: dict) -> str:
    """
    Conditional routing function to determine if tools should be used.
    Routes to "tools" if the LLM decided to call tools, otherwise routes to END.
    """
    messages = state["messages"]
    last_message = messages[-1]

    # Check if the last message has tool calls
    if hasattr(last_message, 'tool_calls') and last_message.tool_calls:
        return "tools"
    else:
        return END


# ToolNode automatically handles tool execution from the LLM's tool_calls
tool_node = ToolNode(tools)


# Build the graph
graph_builder = StateGraph(AgentState)

# Add nodes
graph_builder.add_node("chatbot", chatbot_node)
graph_builder.add_node("tools", tool_node)

# Add edges
graph_builder.add_edge(START, "chatbot")
graph_builder.add_conditional_edges(
    "chatbot",
    should_use_tools,
    {
        "tools": "tools",
        END: END
    }
)
graph_builder.add_edge("tools", "chatbot")

# Compile the graph
graph = graph_builder.compile()


def run_chatbot(user_message: str) -> str:
    """
    Run the chatbot agent with a user message using the graph.
    """
    try:
        result = graph.invoke({
            "messages": [HumanMessage(content=user_message)]
        })

        # Extract the final response from the last message
        messages = result.get("messages", [])
        if messages:
            # Find the last AI message (response from the chatbot)
            for message in reversed(messages):
                if isinstance(message, AIMessage):
                    return message.content

        return "No response generated"
    except Exception as e:
        return f"Error in chatbot: {str(e)}"


# ============================================================================
# MAIN SECTION
# ============================================================================

def check_index_stats():
    """Check if data exists in Pinecone index."""
    try:
        stats = index.describe_index_stats()
        total_vector_count = stats.total_vector_count
        print(f"Index '{PINECONE_INDEX_NAME}' contains {total_vector_count} vectors")
        return total_vector_count > 0
    except Exception as e:
        print(f"Error checking index stats: {e}")
        return False


if __name__ == "__main__":
    # Check if index has data
    print("Checking Pinecone index...")
    if not check_index_stats():
        print("Index is empty. Pushing data to Pinecone...")
        push_data_to_pinecone()
    else:
        print("Index already has data. Skipping data push.")

    # Example user queries to test the chatbot
    queries = [
        "I have a high fever and body aches",
        "I'm experiencing chest pain and shortness of breath",
        "I have a persistent cough and sore throat"
    ]

    for query in queries:
        print("----- New Query -----")
        print(f"User: {query}")
        response = run_chatbot(query)
        print(f"Chatbot: {response}\n")
        print("")
