# Delay reason classification using OpenAI

This is a hybrid classification pipeline combining rule-based and LLM-based approaches:

**Architecture**:

1. Initial classification - Fast keyword matching (deterministic rules)
2. Refinement - LLM confirmation/correction of the initial classification
3. Output - Single classified category from a predefined set

**How it differs from retrieval-based pipelines**:

- No retrieval step - Doesn't search a knowledge base or document store for similar examples
- No in-context learning - Doesn't fetch relevant examples to show the LLM (few-shot examples are hardcoded in prompts instead)
- Direct classification - Goes straight to categorization with the LLM used only for validation/refinement

**Where it fits best**:

- Well-defined classification tasks with a fixed category set and clear semantic boundaries
- Cost-optimization scenarios where initial rule-based filtering reduces expensive LLM calls
- Scenarios requiring explainability - keyword matching provides interpretable intermediate results
- Low-latency requirements - rules run instantly before LLM refinement
- Highly domain-specific data where patterns are consistent (logistics, structured logs)

**Trade-offs**:

- Limited to predefined categories (can't discover new reasons)
- Less flexible than retrieval-augmented generation (RAG) for nuanced, contextual decisions

This approach is ideal for operational systems requiring reliability and cost control over maximum flexibility.
