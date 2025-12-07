import os
import json
import sys
import dotenv
from typing import Annotated, TypedDict
from openai import OpenAI
from langchain.tools import tool
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, ToolMessage, SystemMessage
from langchain_community.vectorstores import FAISS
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
except KeyError:
    raise ValueError(
        "at least one of AI_PORTAL_CHAT_HOST, AI_PORTAL_CHAT_KEY, AI_PORTAL_CHAT_MODEL, "
        "AI_PORTAL_EMBEDDING_HOST, AI_PORTAL_EMBEDDING_KEY, AI_PORTAL_EMBEDDING_MODEL "
        "environment variable not set")

# ============================================================================
# EMBEDDINGS SETUP
# ============================================================================

# Create custom embeddings using OpenAI API
embeddings = OpenAIEmbeddings(
    model=AI_PORTAL_EMBEDDING_MODEL,
    api_key=AI_PORTAL_EMBEDDING_KEY,
    base_url=AI_PORTAL_EMBEDDING_HOST
)

# ============================================================================
# DATA SECTION: Retail Product and Policy Documents
# ============================================================================

RETAIL_DOCUMENTS = [
    {
        "title": "Smart Watch Pro - Product Specifications",
        "content": """Product Name: Smart Watch Pro
Model: SWP-2024
Price: $299.99

Specifications:
- Display: 1.4-inch AMOLED touchscreen
- Resolution: 454 x 454 pixels
- Processor: Dual-core processor
- RAM: 1GB
- Storage: 8GB
- Battery: 500mAh, up to 14 days battery life
- Water resistance: 5ATM (50m water resistant)
- Heart rate monitor: Continuous monitoring
- Sleep tracking: Advanced sleep analysis
- Workout modes: 100+ sports modes
- GPS: Built-in GPS with GLONASS support
- Connectivity: Bluetooth 5.2, Wi-Fi, NFC
- Compatibility: iOS 12+ and Android 6.0+
- Warranty: 1-year manufacturer's warranty
- Color options: Black, Silver, Gold, Rose Gold"""
    },
    {
        "title": "Wireless Earbuds Elite - Product Specifications",
        "content": """Product Name: Wireless Earbuds Elite
Model: WBE-2024
Price: $149.99

Specifications:
- Driver size: 8mm dynamic drivers
- Frequency response: 20Hz - 20kHz
- Impedance: 32 Ohms
- Sensitivity: 98dB
- Battery life: 8 hours per charge, 32 hours with charging case
- Charging time: 2 hours for full charge
- Waterproof rating: IPX5 (splash and sweat resistant)
- Connectivity: Bluetooth 5.2
- Range: Up to 10 meters
- Active noise cancellation: Yes
- Transparency mode: Yes
- Touch controls: Tap and hold gestures
- Weight: 4.2g per earbud
- Warranty: 1-year manufacturer's warranty"""
    },
    {
        "title": "Product Warranty Policy",
        "content": """COMPREHENSIVE WARRANTY POLICY

Standard Warranty Coverage (1 Year):
- Covers manufacturing defects and hardware failures
- Does not include physical damage, water damage, or misuse
- Includes replacement or repair at no cost
- Warranty is non-transferable

Extended Warranty Options:
- 2-Year Extended: Covers accidental damage, drop protection (Cost: $59.99)
- 3-Year Extended: Includes accidental damage, theft protection (Cost: $99.99)

What is NOT covered:
- Normal wear and tear
- Physical damage from drops or impacts
- Water damage (except water-resistant products when used within specifications)
- Software issues not caused by hardware defects
- Battery degradation beyond 20% capacity loss
- Cosmetic damage
- Products damaged due to unauthorized repairs
- Damage from modifications or accessories not made by manufacturer

Warranty Claim Process:
1. Contact customer service with proof of purchase and serial number
2. Describe the issue and when it started
3. Follow troubleshooting steps if applicable
4. If defective, we will provide replacement or repair
5. Return shipping is covered for warranty claims
6. Processing time: 5-7 business days"""
    },
    {
        "title": "Return and Exchange Policy",
        "content": """RETURN AND EXCHANGE POLICY

30-Day Return Guarantee:
- All products can be returned within 30 days of purchase
- Product must be in original condition and packaging
- All accessories and documentation must be included
- Refund will be issued to original payment method
- For defective items: full refund, no questions asked
- For returns without defect: 15% restocking fee applies

Exchange Policy:
- Exchange for different model/size: Free within 30 days
- Exchange after 30 days: Free only if defective
- Processing time: 3-5 business days

Return Conditions:
- Unopened products: Full refund
- Opened but unused: Full refund minus 15% restocking fee
- Used products: 20% restocking fee applies
- Damaged or missing parts: No refund, only store credit at 80% value

Shipping:
- Return shipping: Free for defective items
- Return shipping: Customer pays if not defective
- Original shipping: Non-refundable
- International returns: Subject to local regulations

How to Initiate Return:
1. Log into your account on our website
2. Select the order and click "Return/Exchange"
3. Choose reason and print return label
4. Pack item securely with all documentation
5. Drop at any shipping location
6. Receive confirmation when processed"""
    },
    {
        "title": "In-Store Services",
        "content": """IN-STORE SERVICES AND SUPPORT

Availability:
- All services available at 150+ stores nationwide
- Hours: Monday-Saturday 10AM-9PM, Sunday 12PM-6PM
- Holiday hours vary by location

Services Offered:

1. Product Demonstrations:
   - Hands-on experience with all products
   - Expert staff available for questions
   - No appointment needed
   - Average time: 15-30 minutes

2. Setup and Installation:
   - Device pairing and configuration
   - Account setup and synchronization
   - Free for all purchases
   - Appointment required for complex setups

3. Technical Support:
   - Troubleshooting and diagnostics
   - Software updates and troubleshooting
   - Free for warranty period
   - Extended support available ($99/year)

4. Repairs and Maintenance:
   - Quick fixes available same-day for minor issues
   - Major repairs: 3-5 business days
   - Warranty repairs: Free
   - Out-of-warranty repairs: $49.99 diagnostic fee + parts

5. Device Trade-In Program:
   - Get credit for old devices
   - Values range from $10-$150 depending on condition
   - Immediate credit toward new purchase
   - Store credit can be used immediately

6. Gift Wrapping and Engraving:
   - Free gift wrapping with purchase
   - Personalized engraving available
   - Processing time: 30 minutes
   - Additional cost for engraving: $9.99

Store Locator:
- Visit our website to find nearest store
- Book appointment online
- Call 1-800-RETAIL-1 for assistance"""
    },
    {
        "title": "Price Match and Promotions",
        "content": """PRICE MATCH GUARANTEE AND PROMOTIONS

Price Match Policy:
- We match any competitor's price
- Applies to identical products (same model, brand)
- Does not include clearance, open-box, or refurbished items
- Must present competitor's current price or website
- Valid for 30 days from purchase
- Excludes marketplace sellers

Current Promotions:
- Black Friday Sale: Up to 40% off select items (Nov 1-30)
- Student Discount: 15% off with valid student ID
- Senior Discount: 10% off for 65+
- Military Discount: 15% off with valid military ID
- Bundle Deals: Buy 2 or more items, save 10-20%

Loyalty Program - RetailRewards:
- Free to join, no annual fee
- Earn 5 points per dollar spent
- 100 points = $10 store credit
- Member-exclusive deals and early access to sales
- Birthday bonus: 25 bonus points in birthday month
- Free shipping on online orders

How to Redeem Price Match:
1. Complete your purchase
2. Within 30 days, bring receipt and proof of lower price
3. We will refund the difference immediately
4. No questions asked - satisfaction guaranteed"""
    },
    {
        "title": "Shipping and Delivery Options",
        "content": """SHIPPING AND DELIVERY OPTIONS

Standard Shipping:
- Delivery time: 5-7 business days
- Cost: FREE on orders over $50 (normally $5.99)
- Tracking provided
- Insured in transit

Express Shipping:
- Delivery time: 2-3 business days
- Cost: $14.99
- Tracking provided
- Insured in transit

Overnight Shipping:
- Delivery time: Next business day (if ordered before 2PM EST)
- Cost: $29.99
- Tracking provided
- Insured in transit

In-Store Pickup:
- Ready in 2 hours (if in stock)
- No shipping cost
- Available at 150+ locations
- Reserve online and pick up same day

Shipping to International:
- Canada: 5-10 business days, $24.99
- UK/EU: 7-14 business days, $39.99
- Australia: 10-14 business days, $49.99
- Other countries available upon request

Delivery Instructions:
- Signature required for orders over $500
- Packages left in secure location if requested
- Delivery address changes available up to 24 hours before delivery
- Failed delivery attempts: 3 attempts before return to warehouse"""
    },
    {
        "title": "Customer Support Contact Information",
        "content": """CUSTOMER SUPPORT - MULTIPLE CONTACT OPTIONS

Phone Support:
- Main line: 1-800-RETAIL-1 (1-800-738-2451)
- Hours: Monday-Friday 9AM-8PM EST, Saturday 10AM-6PM EST
- Average wait time: 5-10 minutes
- Technical support available

Email Support:
- General inquiries: support@retail.com
- Returns/Exchanges: returns@retail.com
- Technical support: tech@retail.com
- Response time: Within 24 hours

Live Chat:
- Available on website: www.retail.com/chat
- Hours: Monday-Saturday 10AM-9PM EST
- Average response time: 2-3 minutes
- Chat history saved to account

Social Media:
- Twitter: @RetailSupport
- Facebook: facebook.com/RetailCorp
- Instagram: @RetailOfficial
- Response time: Within 4 business hours

In-Store Support:
- Visit any of our 150+ retail locations
- Expert staff for demonstrations and questions
- No appointment needed for general inquiries
- Store locator at www.retail.com/stores

Self-Service:
- Knowledge base: www.retail.com/help
- FAQ section with searchable database
- Video tutorials for product setup
- Community forums for peer support"""
    }
]

# ============================================================================
# VECTOR STORE SETUP WITH FAISS
# ============================================================================

def create_vector_store():
    """Create and initialize FAISS vector store with retail documents."""
    print("Creating FAISS vector store with retail documents...")

    # Convert documents to text format
    texts = [doc["content"] for doc in RETAIL_DOCUMENTS]
    metadatas = [{"title": doc["title"]} for doc in RETAIL_DOCUMENTS]

    # Create FAISS vector store
    vector_store = FAISS.from_texts(
        texts=texts,
        embedding=embeddings,
        metadatas=metadatas
    )

    print(f"Successfully created FAISS vector store with {len(texts)} documents")
    return vector_store


# ============================================================================
# TOOLS SECTION: Available tools for the agent
# ============================================================================

# Initialize vector store globally
vector_store = create_vector_store()


@tool
def retrieve_product_policy_info(query: str) -> str:
    """
    Retrieve relevant product specifications, policies, and services information
    based on customer query from the knowledge base.
    Use this tool when customers ask about products, policies, services, or pricing.
    """
    try:
        # Retrieve relevant documents from FAISS
        results = vector_store.similarity_search_with_score(query, k=3)

        if results:
            context_list = []
            for doc, score in results:
                context_list.append({
                    "title": doc.metadata.get("title", "Unknown"),
                    "content": doc.page_content[:500],  # Limit content length
                    "relevance_score": float(score)
                })
            return json.dumps(context_list, indent=2)
        else:
            return json.dumps([{"error": "No relevant information found in the knowledge base."}])
    except Exception as e:
        error_msg = f"Error retrieving information: {str(e)}"
        return json.dumps([{"error": error_msg}])


# Define the list of tools available to the agent
tools = [retrieve_product_policy_info]


# ============================================================================
# STATE MANAGEMENT AND GRAPH SETUP
# ============================================================================

class AgentState(TypedDict):
    """State definition for the graph."""
    messages: Annotated[list[BaseMessage], add_messages]


# ============================================================================
# AGENT SECTION: LangGraph-based retail chatbot agent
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
    system_message = """You are a helpful retail customer support chatbot. You assist customers by:
1. Understanding their questions about products, services, and policies
2. Using the retrieve_product_policy_info tool to find relevant information from our knowledge base
3. Providing clear, accurate information about products, specifications, warranties, returns, and policies
4. Offering guidance on shipping, in-store services, and support options
5. Being professional, friendly, and solution-oriented
6. Recommending contacting support if the issue requires human intervention

You have access to:
- Product specifications and pricing
- Warranty and return policies
- In-store services information
- Shipping and delivery options
- Customer support contact information
Always use the retrieve_product_policy_info tool to find relevant information.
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


def run_chatbot(user_message: str) -> tuple[str, list]:
    """
    Run the chatbot agent with a user message using the graph.
    Returns the chatbot response and any retrieved context.
    """
    retrieved_context = []

    try:
        result = graph.invoke({
            "messages": [HumanMessage(content=user_message)]
        })

        # Extract retrieved context from tool messages
        messages = result.get("messages", [])
        for message in messages:
            if isinstance(message, ToolMessage):
                try:
                    tool_result = json.loads(message.content)
                    if isinstance(tool_result, list):
                        retrieved_context.extend(tool_result)
                except:
                    pass

        # Extract the final response from the last AI message
        for message in reversed(messages):
            if isinstance(message, AIMessage):
                return message.content, retrieved_context

        return "No response generated", retrieved_context
    except Exception as e:
        return f"Error in chatbot: {str(e)}", retrieved_context


# ============================================================================
# MAIN SECTION: Example Queries and Results
# ============================================================================

if __name__ == "__main__":
    print("=" * 80)
    print("RETAIL CHATBOT - Building a RAG Chatbot for Product and Policy Support")
    print("=" * 80)
    print()

    # Example customer queries
    queries = [
        "What are the specifications of the Smart Watch Pro?",
        "What's your return policy? Can I return items after 30 days?",
        "Do you offer in-store services like product setup?",
        "How long does shipping usually take?",
        "What warranty coverage do I get with my purchase?",
        "Can I exchange a product for a different color without extra cost?"
    ]

    for i, query in enumerate(queries, 1):
        print("-" * 80)
        print(f"Query {i}:")
        print(f"  {query}")
        print()

        # Get chatbot response and retrieved context
        response, context = run_chatbot(query)

        # Print retrieved context
        print("Retrieved Context:")
        if context:
            for j, doc in enumerate(context[:2], 1):  # Show top 2 retrieved docs
                print(f"  [{j}] Title: {doc.get('title', 'N/A')}")
                if 'content' in doc:
                    preview = doc['content'][:150] + "..." if len(doc.get('content', '')) > 150 else doc.get('content', '')
                    print(f"      Preview: {preview}")
                if 'relevance_score' in doc:
                    print(f"      Relevance: {doc['relevance_score']:.4f}")
        else:
            print("  No context retrieved")
        print()

        # Print LLM Response
        print("LLM Response:")
        print(f"  {response}")
        print()

    print("=" * 80)
    print("Chatbot session completed")
    print("=" * 80)
