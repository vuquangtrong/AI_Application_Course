import os
import time
import dotenv
from openai import OpenAI, RateLimitError, APIError
from tenacity import retry, wait_random_exponential, stop_after_attempt, retry_if_exception_type
from scipy.spatial import distance

# Load environment variables from .env file
dotenv.load_dotenv()

# Configure AI Portal environment variables
try:
    AI_PORTAL_EMBEDDING_HOST = os.environ["AI_PORTAL_EMBEDDING_HOST"]
    AI_PORTAL_EMBEDDING_KEY = os.environ["AI_PORTAL_EMBEDDING_KEY"]
    AI_PORTAL_EMBEDDING_MODEL = os.environ["AI_PORTAL_EMBEDDING_MODEL"]
except KeyError:
    raise ValueError(
        "at least one of AI_PORTAL_EMBEDDING_HOST, AI_PORTAL_EMBEDDING_KEY and AI_PORTAL_EMBEDDING_MODEL environment variable not set")

# Create OpenAI client
client = OpenAI(
    base_url=AI_PORTAL_EMBEDDING_HOST,
    api_key=AI_PORTAL_EMBEDDING_KEY
)

# Sample product data
products = [
    {
        "title": "Classic Blue Jeans",
        "short_description": "Comfortable  blue  denim  jeans  with  a  relaxed fit.",
        "price": 49.99,
        "category": "Jeans"
    },
    {
        "title": "Red Hoodie",
        "short_description": "Cozy red hoodie made from organic cotton.",
        "price": 39.99,
        "category": "Hoodies"
    },
    {
        "title": "Black Leather Jacket",
        "short_description": "Stylish  black  leather  jacket  with  a  slim  fit design.",
        "price": 120.00,
        "category": "Jackets"
    },
    {
        "title": "White Sneakers",
        "short_description": "Classic white sneakers with a comfortable sole.",
        "price": 59.99,
        "category": "Footwear"
    },
    {
        "title": "Graphic T-Shirt",
        "short_description": "Trendy graphic t-shirt made from soft cotton.",
        "price": 19.99,
        "category": "T-Shirts"
    },
    {
        "title": "Summer Dress",
        "short_description": "Lightweight summer dress with floral patterns.",
        "price": 45.00,
        "category": "Dresses"
    },
    {
        "title": "Running Shoes",
        "short_description": "Durable running shoes designed for comfort and performance.",
        "price": 89.99,
        "category": "Footwear"
    },
    {
        "title": "Denim Jacket",
        "short_description": "Classic denim jacket with a modern fit.",
        "price": 69.99,
        "category": "Jackets"
    },
    {
        "title": "Black Chinos",
        "short_description": "Versatile black chinos suitable for casual and formal wear.",
        "price": 54.99,
        "category": "Pants"
    },
    {
        "title": "Flannel Shirt",
        "short_description": "Warm flannel shirt with a plaid design.",
        "price": 34.99,
        "category": "Shirts"
    }
]


def print_product(product):
    print(f"Title: {product['title']}")
    print(f"Description: {product['short_description']}")
    print(f"Price: ${product['price']}")
    print(f"Category: {product['category']}")
    print()


def create_embeddings(texts):
    """ Create embeddings for a list of texts using the OpenAI API."""
    response = client.embeddings.create(
        model=AI_PORTAL_EMBEDDING_MODEL,
        input=texts
    )
    response_dict = response.model_dump()

    return [data['embedding'] for data in response_dict['data']]


# Creates embeddings for all products’ descriptions using batching
product_descriptions = [product["short_description"] for product in products]
product_descriptions_embeddings = create_embeddings(product_descriptions)
# Attach embeddings to products
for i, product in enumerate(products):
    product["embedding"] = product_descriptions_embeddings[i]


def get_similar_products(query, products, top_n=3):
    """ Get the top_n most similar products to the query based on cosine similarity."""
    query_embedding = create_embeddings([query])[0]

    # Calculate cosine similarity between the query and each product
    distances = []
    for product in products:
        dist = distance.cosine(query_embedding, product["embedding"])
        distances.append(dist)

    # Get the indices of the top_n most similar products
    top_n_indices = sorted(range(len(distances)),
                           key=lambda i: distances[i])[:top_n]

    # Return the top_n most similar products
    similar_products = [products[i] for i in top_n_indices]
    return similar_products


# Example queries
queries = [
    "comfortable denim jeans",
    "warm clothing for winter",
    "shoes for outdoor activities",
    "casual wear for weekend",
    "elegant outfit for formal events"
]

for query in queries:
    print(f"Query: '{query}'")
    print("-" * 50)
    similar_products = get_similar_products(query, products, top_n=3)
    print("Top 3 similar products:\n")
    for product in similar_products:
        print_product(product)
    print("-" * 50)
    print()
