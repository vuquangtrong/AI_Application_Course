import os
import time
import dotenv
import chromadb
from openai import OpenAI, RateLimitError, APIError
from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction
from tenacity import retry, wait_random_exponential, stop_after_attempt, retry_if_exception_type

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
        "at least one of AI_PORTAL_CHAT_HOST, AI_PORTAL_CHAT_KEY and AI_PORTAL_CHAT_MODEL;"
        "AI_PORTAL_EMBEDDING_HOST, AI_PORTAL_EMBEDDING_KEY and AI_PORTAL_EMBEDDING_MODEL environment variable not set")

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


# List of laptops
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


# Create database
chroma_client = chromadb.PersistentClient()
# Delete collection if it exists to avoid dimension mismatch
try:
    chroma_client.delete_collection(name="laptops")
except:
    pass
collection = chroma_client.create_collection(name="laptops")

# add laptops to database
collection.add(
    documents=[laptop["description"] for laptop in laptops],
    metadatas=[{"name": laptop["name"], "tags": ", ".join(laptop["tags"])}
               for laptop in laptops],
    ids=[laptop["id"] for laptop in laptops],
    # use custom embedding function
    embeddings=create_embeddings([laptop["description"] for laptop in laptops])
)


# user queries
queries = [
    "I need a lightweight laptop for travel and work.",
    "Can you suggest a budget laptop for my college studies?",
    "Looking for a powerful gaming laptop with high-end graphics."
]

for query in queries:
    print(f"User Query: {query}\n")

    # retrieve relevant laptops from database
    results = collection.query(
        # use the same custom embedding function
        query_embeddings=create_embeddings([query]),
        n_results=3
    )
    print(f"Top 3 relevant laptops for query:\n{results}\n")

    # prepare context from retrieved laptops
    context = ""
    for document, metadata in zip(results['documents'][0], results['metadatas'][0]):
        context += f"- {metadata['name']}: {document} (Tags: {metadata['tags']})\n"
    print(f"Context for chat model:\n{context}\n")

    # get answer from chat model
    answer = answer_query(context, query)
    print(f"Suggested Products: {answer}\n")
    print("-" * 50)
    print()
