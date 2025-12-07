# Efficient Azure OpenAI API Usage with Function Calling, Batching, and Robust Retry Mechanisms

## Design

1. **Batch Processing**: The `process_batch()` function handles multiple customer inquiries sequentially, allowing scalable processing of large datasets with controlled rate limiting.

2. **Retry Mechanism with Exponential Backoff**: Uses the `tenacity` library to implement automatic retries on transient failures (RateLimitError, APIError) with exponential backoff strategy, ensuring robustness against temporary API issues.

## Challenges and Resolution

**Problem**: Function calls from the API needed to be mapped to actual Python function implementations for execution.

Uinsg if-else blocks is not a good practice:

``` py
if function_name == "analyze_sentiment":
    function_result = analyze_sentiment(**function_args)
elif function_name == "draft_email":
    function_result = draft_email(**function_args)
else:
    logger.warning(f"Unknown function: {function_name}")
```

**Resolution**:

Use a dictinary to hold a list of methods:

``` py
FUNCTION_REGISTRY = {
    "analyze_sentiment": analyze_sentiment,
    "draft_email": draft_email
}

# Usage:
if function_name in FUNCTION_REGISTRY:
    function_result = FUNCTION_REGISTRY[function_name](**function_args)
else:
    logger.warning(f"Unknown function: {function_name}")
```
