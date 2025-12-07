import os
import dotenv
from pinecone import Pinecone, ServerlessSpec
from openai import OpenAI, RateLimitError, APIError
from tenacity import retry, wait_random_exponential, stop_after_attempt, retry_if_exception_type
from uuid import uuid4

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
except KeyError:
    raise ValueError(
        "at least one of AI_PORTAL_CHAT_HOST, AI_PORTAL_CHAT_KEY and AI_PORTAL_CHAT_MODEL;"
        "AI_PORTAL_EMBEDDING_HOST, AI_PORTAL_EMBEDDING_KEY and AI_PORTAL_EMBEDDING_MODEL;"
        "PINECONE_API_KEY environment variable not set")


# Create OpenAI client for Chat
chat_client = OpenAI(
    base_url=AI_PORTAL_CHAT_HOST,
    api_key=AI_PORTAL_CHAT_KEY
)


@retry(
    reraise=True,
    wait=wait_random_exponential(min=1, max=60),
    stop=stop_after_attempt(6),
    retry=(retry_if_exception_type(RateLimitError)
           | retry_if_exception_type(APIError))
)
def answer_query(context, query):
    """ Ask a question to the chat model and return the response."""

    system_prompt = """
    You are a helpful assistant specialized in laptop product recommendations.
    Use the given product list to suggest the most relevant laptops based on user queries.
    Provide the **only one** best matching product with brief explanations.
    Output the name of the laptop in bold, then the explanation.
    """

    user_prompt = f"""
    Given the following product list:
    {context}

    Answer the following user query:
    {query}
    """

    response = chat_client.chat.completions.create(
        model=AI_PORTAL_CHAT_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    )

    return response.choices[0].message.content


# Create OpenAI client for Embedding
embedding_client = OpenAI(
    base_url=AI_PORTAL_EMBEDDING_HOST,
    api_key=AI_PORTAL_EMBEDDING_KEY
)


def create_embeddings(texts):
    """ Create embeddings for a list of texts using the OpenAI API."""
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


# Sample product data
laptops = [
    {
        "id": "laptop_001",
        "name": "Dell XPS 13",
        "description": "Ultra-thin 13-inch laptop with Intel Core i7 processor, 16GB RAM, and 512GB SSD. Perfect for professionals and students.",
        "tags": ["ultrabook", "lightweight", "business", "portable", "intel", "premium"]
    },
    {
        "id": "laptop_002",
        "name": "MacBook Air M2",
        "description": "Apple's latest MacBook Air with M2 chip, 8GB unified memory, 256GB storage. Excellent battery life and sleek design.",
        "tags": ["apple", "lightweight", "premium", "long-battery", "silent", "creative"]
    },
    {
        "id": "laptop_003",
        "name": "Lenovo ThinkPad X1 Carbon",
        "description": "Business-grade laptop with 14-inch display, Intel Core i5, 16GB RAM, and military-grade durability.",
        "tags": ["business", "durable", "lightweight", "intel", "enterprise", "reliable"]
    },
    {
        "id": "laptop_004",
        "name": "ASUS ROG Strix G15",
        "description": "Gaming laptop with AMD Ryzen 9, NVIDIA RTX 3070, 32GB RAM, 1TB SSD. High refresh rate display for competitive gaming.",
        "tags": ["gaming", "powerful", "rgb", "nvidia", "amd", "high-performance"]
    },
    {
        "id": "laptop_005",
        "name": "HP Pavilion 15",
        "description": "Budget-friendly 15-inch laptop with Intel Core i3, 8GB RAM, 256GB SSD. Great for everyday tasks and students.",
        "tags": ["budget", "student", "everyday", "affordable", "intel", "15-inch"]
    },
    {
        "id": "laptop_006",
        "name": "Microsoft Surface Laptop 5",
        "description": "Premium 13.5-inch touchscreen laptop with Intel Core i7, 16GB RAM, excellent for productivity and creativity.",
        "tags": ["touchscreen", "premium", "portable", "intel", "creative", "stylish"]
    },
    {
        "id": "laptop_007",
        "name": "Acer Aspire 5",
        "description": "Mid-range laptop with AMD Ryzen 5, 12GB RAM, 512GB SSD, and full HD display. Good value for money.",
        "tags": ["mid-range", "amd", "value", "everyday", "student", "affordable"]
    },
    {
        "id": "laptop_008",
        "name": "Razer Blade 15",
        "description": "Premium gaming laptop with Intel Core i9, NVIDIA RTX 4070, 32GB RAM. Slim design with powerful performance.",
        "tags": ["gaming", "premium", "powerful", "nvidia", "intel", "slim"]
    },
    {
        "id": "laptop_009",
        "name": "LG Gram 17",
        "description": "Ultra-lightweight 17-inch laptop weighing under 3 pounds. Intel Core i7, 16GB RAM, perfect for mobility.",
        "tags": ["lightweight", "large-screen", "portable", "intel", "long-battery", "17-inch"]
    },
    {
        "id": "laptop_010",
        "name": "ASUS ZenBook 14",
        "description": "Compact 14-inch laptop with AMD Ryzen 7, 16GB RAM, 512GB SSD. Features OLED display with vivid colors.",
        "tags": ["ultrabook", "oled", "amd", "portable", "premium", "vivid-display"]
    }
]

# create id, metadata and descriptions lists
ids = [str(uuid4()) for _ in laptops]
descriptions = [laptop['description'] for laptop in laptops]
metadatas = [{
    'id': laptop['id'],
    'name': laptop['name'],
    'tags': ",".join(laptop['tags'])
} for laptop in laptops]

# Create embeddings for laptop descriptions
embeddings = create_embeddings(descriptions)

# Upsert embeddings into Pinecone index
index.upsert(vectors=list(zip(ids, embeddings, metadatas)))

# user queries
queries = [
    "I need a lightweight laptop for travel and work.",
    "Can you suggest a budget laptop for my college studies?",
    "Looking for a powerful gaming laptop with high-end graphics."
]

for query in queries:
    print(f"User Query: {query}\n")

    # Query Pinecone index for similar laptops
    results = index.query(
        # use the same custom embedding function
        vector=create_embeddings([query])[0],
        top_k=3,
        include_metadata=True
    )

    # Prepare context from retrieved laptops
    context = ""
    for match in results.matches:
        context += f"- {match.metadata['name']}: {descriptions[ids.index(match.id)]}\n"
    print(f"Conext from Pinecone:\n{context}\n")

    # Get answer from chat model
    answer = answer_query(context, query)
    print(f"Suggested Products: {answer}\n")
    print("-" * 50)
    print()
