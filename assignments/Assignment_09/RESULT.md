# Product sugesstion with database

Run:

``` bash
python3 suggest_products.py
```

Output:

``` txt
User Query: I need a lightweight laptop for travel and work.

Top 3 relevant laptops for query:
{'ids': [['laptop_009', 'laptop_005', 'laptop_001']], 'embeddings': None, 'documents': [['Ultra-lightweight 17-inch laptop weighing under 3 pounds. Intel Core i7, 16GB RAM, perfect for mobility.', 'Budget-friendly 15-inch laptop with Intel Core i3, 8GB RAM, 256GB SSD. Great for everyday tasks and students.', 'Ultra-thin 13-inch laptop with Intel Core i7 processor, 16GB RAM, and 512GB SSD. Perfect for professionals and students.']], 'uris': None, 'included': ['metadatas', 'documents', 'distances'], 'data': None, 'metadatas': [[{'name': 'LG Gram 17', 'tags': 'lightweight, large-screen, portable, intel, long-battery, 17-inch'}, {'name': 'HP Pavilion 15', 'tags': 'budget, student, everyday, affordable, intel, 15-inch'}, {'name': 'Dell XPS 13', 'tags': 'ultrabook, lightweight, business, portable, intel, premium'}]], 'distances': [[0.778847336769104, 0.9843326807022095, 1.009023904800415]]}

Context for chat model:

- LG Gram 17: Ultra-lightweight 17-inch laptop weighing under 3 pounds. Intel Core i7, 16GB RAM, perfect for mobility. (Tags: lightweight, large-screen, portable, intel, long-battery, 17-inch)
- HP Pavilion 15: Budget-friendly 15-inch laptop with Intel Core i3, 8GB RAM, 256GB SSD. Great for everyday tasks and students. (Tags: budget, student, everyday, affordable, intel, 15-inch)
- Dell XPS 13: Ultra-thin 13-inch laptop with Intel Core i7 processor, 16GB RAM, and 512GB SSD. Perfect for professionals and students. (Tags: ultrabook, lightweight, business, portable, intel, premium)

Suggested Products: **Dell XPS 13** is the best choice for a lightweight laptop suitable for travel and work. It is an ultra-thin and portable 13-inch laptop with a powerful Intel Core i7 processor and 16GB RAM, ideal for professional use while on the go.

--------------------------------------------------

User Query: Can you suggest a budget laptop for my college studies?

Top 3 relevant laptops for query:
{'ids': [['laptop_005', 'laptop_007', 'laptop_009']], 'embeddings': None, 'documents': [['Budget-friendly 15-inch laptop with Intel Core i3, 8GB RAM, 256GB SSD. Great for everyday tasks and students.', 'Mid-range laptop with AMD Ryzen 5, 12GB RAM, 512GB SSD, and full HD display. Good value for money.', 'Ultra-lightweight 17-inch laptop weighing under 3 pounds. Intel Core i7, 16GB RAM, perfect for mobility.']], 'uris': None, 'included': ['metadatas', 'documents', 'distances'], 'data': None, 'metadatas': [[{'tags': 'budget, student, everyday, affordable, intel, 15-inch', 'name': 'HP Pavilion 15'}, {'tags': 'mid-range, amd, value, everyday, student, affordable', 'name': 'Acer Aspire 5'}, {'tags': 'lightweight, large-screen, portable, intel, long-battery, 17-inch', 'name': 'LG Gram 17'}]], 'distances': [[0.8435307741165161, 1.0121514797210693, 1.1083455085754395]]}

Context for chat model:

- HP Pavilion 15: Budget-friendly 15-inch laptop with Intel Core i3, 8GB RAM, 256GB SSD. Great for everyday tasks and students. (Tags: budget, student, everyday, affordable, intel, 15-inch)
- Acer Aspire 5: Mid-range laptop with AMD Ryzen 5, 12GB RAM, 512GB SSD, and full HD display. Good value for money. (Tags: mid-range, amd, value, everyday, student, affordable)
- LG Gram 17: Ultra-lightweight 17-inch laptop weighing under 3 pounds. Intel Core i7, 16GB RAM, perfect for mobility. (Tags: lightweight, large-screen, portable, intel, long-battery, 17-inch)

Suggested Products: **HP Pavilion 15** is the best choice for a budget laptop suitable for college studies. It offers essential performance with an Intel Core i3 processor, 8GB RAM, and a 256GB SSD, making it great for everyday tasks and student use while being affordable.

--------------------------------------------------

User Query: Looking for a powerful gaming laptop with high-end graphics.

Top 3 relevant laptops for query:
{'ids': [['laptop_004', 'laptop_008', 'laptop_003']], 'embeddings': None, 'documents': [['Gaming laptop with AMD Ryzen 9, NVIDIA RTX 3070, 32GB RAM, 1TB SSD. High refresh rate display for competitive gaming.', 'Premium gaming laptop with Intel Core i9, NVIDIA RTX 4070, 32GB RAM. Slim design with powerful performance.', 'Business-grade laptop with 14-inch display, Intel Core i5, 16GB RAM, and military-grade durability.']], 'uris': None, 'included': ['metadatas', 'documents', 'distances'], 'data': None, 'metadatas': [[{'tags': 'gaming, powerful, rgb, nvidia, amd, high-performance', 'name': 'ASUS ROG Strix G15'}, {'name': 'Razer Blade 15', 'tags': 'gaming, premium, powerful, nvidia, intel, slim'}, {'tags': 'business, durable, lightweight, intel, enterprise, reliable', 'name': 'Lenovo ThinkPad X1 Carbon'}]], 'distances': [[0.7028927206993103, 0.7559410333633423, 0.9387332201004028]]}

Context for chat model:

- ASUS ROG Strix G15: Gaming laptop with AMD Ryzen 9, NVIDIA RTX 3070, 32GB RAM, 1TB SSD. High refresh rate display for competitive gaming. (Tags: gaming, powerful, rgb, nvidia, amd, high-performance)
- Razer Blade 15: Premium gaming laptop with Intel Core i9, NVIDIA RTX 4070, 32GB RAM. Slim design with powerful performance. (Tags: gaming, premium, powerful, nvidia, intel, slim)
- Lenovo ThinkPad X1 Carbon: Business-grade laptop with 14-inch display, Intel Core i5, 16GB RAM, and military-grade durability. (Tags: business, durable, lightweight, intel, enterprise, reliable)

Suggested Products: **Razer Blade 15** is the best choice for a powerful gaming laptop with high-end graphics. It features an Intel Core i9 processor and the latest NVIDIA RTX 4070 GPU, providing top-tier gaming performance in a sleek and premium design.

--------------------------------------------------
```
