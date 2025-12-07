# RAG chatbot for product and support retail

Run:

``` bash
python3 chatbot_retail.py
```

Result:

```txt
Creating FAISS vector store with retail documents...
Successfully created FAISS vector store with 8 documents
================================================================================
RETAIL CHATBOT - Building a RAG Chatbot for Product and Policy Support
================================================================================

--------------------------------------------------------------------------------
Query 1:
  What are the specifications of the Smart Watch Pro?

Retrieved Context:
  [1] Title: Smart Watch Pro - Product Specifications
      Preview: Product Name: Smart Watch Pro
Model: SWP-2024
Price: $299.99

Specifications:
- Display: 1.4-inch AMOLED touchscreen
- Resolution: 454 x 454 pixels
- ...
      Relevance: 0.4565
  [2] Title: Wireless Earbuds Elite - Product Specifications
      Preview: Product Name: Wireless Earbuds Elite
Model: WBE-2024
Price: $149.99

Specifications:
- Driver size: 8mm dynamic drivers
- Frequency response: 20Hz - 2...
      Relevance: 1.2991

LLM Response:
  The Smart Watch Pro (Model: SWP-2024) has the following specifications:

- Display: 1.4-inch AMOLED touchscreen
- Resolution: 454 x 454 pixels
- Processor: Dual-core processor
- RAM: 1GB
- Storage: 8GB
- Battery: 500mAh, with up to 14 days battery life
- Water resistance: 5ATM (50m water resistant)
- Heart rate monitor: Continuous monitoring
- Sleep tracking: Advanced sleep analysis
- Workout modes: 100+ sports modes
- GPS: Built-in GPS with GLONASS support
- Connectivity: Bluetooth 5.2, Wi-Fi

If you need more details or information on pricing or warranty, feel free to ask!

--------------------------------------------------------------------------------
Query 2:
  What's your return policy? Can I return items after 30 days?

Retrieved Context:
  [1] Title: Return and Exchange Policy
      Preview: RETURN AND EXCHANGE POLICY

30-Day Return Guarantee:
- All products can be returned within 30 days of purchase
- Product must be in original condition...
      Relevance: 0.8742
  [2] Title: Product Warranty Policy
      Preview: COMPREHENSIVE WARRANTY POLICY

Standard Warranty Coverage (1 Year):
- Covers manufacturing defects and hardware failures
- Does not include physical d...
      Relevance: 1.2037

LLM Response:
  Our return policy allows you to return products within 30 days of purchase. The items must be in their original condition and packaging, with all accessories and documentation included. Refunds will be issued to the original payment method. For defective items, you can get a full refund with no questions asked. However, if you return an item without a defect, a 15% restocking fee will apply.

Unfortunately, returns are not accepted after 30 days unless the item is defective, in which case some exceptions may apply.

If you need more details or assistance, feel free to ask!

--------------------------------------------------------------------------------
Query 3:
  Do you offer in-store services like product setup?

Retrieved Context:
  [1] Title: In-Store Services
      Preview: IN-STORE SERVICES AND SUPPORT

Availability:
- All services available at 150+ stores nationwide
- Hours: Monday-Saturday 10AM-9PM, Sunday 12PM-6PM
- H...
      Relevance: 0.7244
  [2] Title: Customer Support Contact Information
      Preview: CUSTOMER SUPPORT - MULTIPLE CONTACT OPTIONS

Phone Support:
- Main line: 1-800-RETAIL-1 (1-800-738-2451)
- Hours: Monday-Friday 9AM-8PM EST, Saturday ...
      Relevance: 1.1313

LLM Response:
  Yes, we do offer in-store services including product setup. Our setup and installation services cover device pairing and configuration, account setup, and synchronization. These services are free for all purchases and are available at over 150 stores nationwide. If you need help with product setup, you can visit any of our stores during their operating hours, Monday-Saturday 10AM-9PM, and Sunday 12PM-6PM. Let me know if you need more details or assistance!
```
