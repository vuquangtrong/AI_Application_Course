# Product Search with Embeddings

## Overview

This assignment demonstrates a semantic product search system using OpenAI embeddings and cosine similarity. The system allows users to search for products using natural language queries and returns the most relevant results based on semantic meaning rather than exact keyword matching.

## How Embeddings Were Created and Used

### Embedding Creation Process

1. **Batch Embedding Generation**
   - All product descriptions are collected into a single list
   - The `create_embeddings()` function sends the entire batch to the OpenAI API in one request
   - This approach is more efficient than creating embeddings one at a time, reducing API calls and latency

2. **Embedding Model**
   - Uses the OpenAI embedding model configured via `AI_PORTAL_EMBEDDING_MODEL` environment variable
   - The model converts text into high-dimensional vectors (typically 1536 dimensions for text-embedding-ada-002 or similar models)
   - Each dimension captures different semantic features of the text

3. **Product Embedding Storage**
   - Each product's short description is converted into an embedding vector
   - The embedding is attached directly to the product dictionary: `product["embedding"] = embedding_vector`
   - This pre-computation allows for fast similarity searches without regenerating embeddings

### How Embeddings Are Used

1. **Query Processing**
   - When a user submits a search query, it is converted into an embedding vector using the same model
   - This ensures the query and product descriptions are in the same vector space and can be compared

2. **Semantic Matching**
   - Embeddings capture semantic meaning, allowing the system to match:
     - "comfortable denim jeans" with "Classic Blue Jeans" (direct match)
     - "warm clothing for winter" with "Flannel Shirt" and "Red Hoodie" (conceptual match)
     - "shoes for outdoor activities" with "Running Shoes" (activity-based match)

3. **Advantages Over Keyword Search**
   - Understands synonyms: "cozy" and "warm" are semantically similar
   - Captures context: "outdoor activities" relates to "running" and "performance"
   - Language flexibility: Different phrasings can match similar products

## Explanation of Cosine Similarity for Ranking

### What is Cosine Similarity?

Cosine similarity measures the angle between two vectors in multi-dimensional space. It ranges from -1 to 1:

- **1**: Vectors point in exactly the same direction (identical meaning)
- **0**: Vectors are orthogonal (unrelated)
- **-1**: Vectors point in opposite directions (opposite meaning)

### Mathematical Formula

```text
cosine_similarity(A, B) = (A · B) / (||A|| × ||B||)
```

Where:

- `A · B` is the dot product of vectors A and B
- `||A||` and `||B||` are the magnitudes (lengths) of the vectors

### Cosine Distance

The code uses **cosine distance** from scipy: `distance.cosine(query_embedding, product_embedding)`

```text
cosine_distance = 1 - cosine_similarity
```

- **Lower distance** = Higher similarity = Better match
- **Higher distance** = Lower similarity = Worse match

### Ranking Process

1. **Calculate Distances**
   - For each product, compute the cosine distance between the query embedding and product embedding
   - Store all distances in a list

2. **Sort by Distance**
   - Use Python's `sorted()` function with the distances as the sort key
   - Sort in ascending order (smallest distance first = most similar)

3. **Select Top Results**
   - Take the top N products (default: 3) with the smallest distances
   - These represent the most semantically similar products to the query

### Why Cosine Similarity for Text?

1. **Magnitude Invariance**
   - Cosine similarity focuses on direction, not magnitude
   - Two descriptions with different lengths but similar meaning will still have high similarity

2. **High-Dimensional Efficiency**
   - Works well in the high-dimensional space of embeddings (1536+ dimensions)
   - Captures subtle semantic relationships

3. **Normalized Comparison**
   - The normalization makes it easy to compare different pairs of vectors
   - Provides a consistent scale for ranking

### Example Ranking

For the query "comfortable denim jeans":

1. **Classic Blue Jeans** (lowest distance)
   - Contains exact keywords: "comfortable", "denim", "jeans"
   - Embedding vectors are very close in semantic space

2. **Denim Jacket** (medium distance)
   - Shares "denim" concept
   - "Jacket" is semantically related to clothing like "jeans"

3. **Running Shoes** (higher distance)
   - Shares "comfortable" concept
   - Less related overall but still captures one semantic element

## Implementation Details

### Key Functions

- `create_embeddings(texts)`: Converts text list to embedding vectors using OpenAI API
- `get_similar_products(query, products, top_n)`: Finds most similar products using cosine similarity
- `print_product(product)`: Formats product information for display

### Search Flow

1. Pre-compute embeddings for all product descriptions
2. User enters a search query
3. Convert query to embedding
4. Calculate cosine distance to all products
5. Sort and return top N matches

## Results

The system successfully matches queries with relevant products based on semantic understanding. See `RESULT.md` for example queries and their top 3 results.
