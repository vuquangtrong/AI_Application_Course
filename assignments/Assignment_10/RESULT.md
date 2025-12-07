# Retrieve similar product using Pinecone

Run:

``` bash
python3 query_similar_products.py
```

Output:

``` txt
User Query: I need a lightweight laptop for travel and work.

Conext from Pinecone:
- LG Gram 17: Ultra-lightweight 17-inch laptop weighing under 3 pounds. Intel Core i7, 16GB RAM, perfect for mobility.
- HP Pavilion 15: Budget-friendly 15-inch laptop with Intel Core i3, 8GB RAM, 256GB SSD. Great for everyday tasks and students.
- Dell XPS 13: Ultra-thin 13-inch laptop with Intel Core i7 processor, 16GB RAM, and 512GB SSD. Perfect for professionals and students.


Suggested Products: **LG Gram 17** is the best choice for a lightweight laptop for travel and work. It is ultra-lightweight, weighing under 3 pounds, making it highly portable while offering a large 17-inch display and powerful Intel Core i7 processor with 16GB RAM, ideal for productivity on the go.

--------------------------------------------------

User Query: Can you suggest a budget laptop for my college studies?

Conext from Pinecone:
- HP Pavilion 15: Budget-friendly 15-inch laptop with Intel Core i3, 8GB RAM, 256GB SSD. Great for everyday tasks and students.
- Acer Aspire 5: Mid-range laptop with AMD Ryzen 5, 12GB RAM, 512GB SSD, and full HD display. Good value for money.
- LG Gram 17: Ultra-lightweight 17-inch laptop weighing under 3 pounds. Intel Core i7, 16GB RAM, perfect for mobility.


Suggested Products: **HP Pavilion 15** is the best budget-friendly laptop for your college studies. It offers a 15-inch screen, Intel Core i3 processor, 8GB RAM, and 256GB SSD, making it suitable for everyday tasks and student use without breaking the bank.

--------------------------------------------------

User Query: Looking for a powerful gaming laptop with high-end graphics.

Conext from Pinecone:
- ASUS ROG Strix G15: Gaming laptop with AMD Ryzen 9, NVIDIA RTX 3070, 32GB RAM, 1TB SSD. High refresh rate display for competitive gaming.
- Razer Blade 15: Premium gaming laptop with Intel Core i9, NVIDIA RTX 4070, 32GB RAM. Slim design with powerful performance.
- Lenovo ThinkPad X1 Carbon: Business-grade laptop with 14-inch display, Intel Core i5, 16GB RAM, and military-grade durability.


Suggested Products: **Razer Blade 15** is the best choice for a powerful gaming laptop with high-end graphics. It features an Intel Core i9 processor and NVIDIA RTX 4070 GPU, offering top-tier performance for demanding games, along with a sleek and premium design.

--------------------------------------------------
```
