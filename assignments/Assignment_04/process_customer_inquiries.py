import os
import json
import logging
import time
import dotenv
from openai import OpenAI, RateLimitError, APIError
from tenacity import retry, wait_random_exponential, stop_after_attempt, retry_if_exception_type

# Load environment variables from .env file
dotenv.load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Configure AI Portal environment variables
try:
    AI_PORTAL_CHAT_HOST = os.environ["AI_PORTAL_CHAT_HOST"]
    AI_PORTAL_CHAT_KEY = os.environ["AI_PORTAL_CHAT_KEY"]
    AI_PORTAL_CHAT_MODEL = os.environ["AI_PORTAL_CHAT_MODEL"]
except KeyError:
    raise ValueError(
        "at least one of AI_PORTAL_CHAT_HOST, AI_PORTAL_CHAT_KEY and AI_PORTAL_CHAT_MODEL environment variable not set")

# Create OpenAI client
client = OpenAI(
    base_url=AI_PORTAL_CHAT_HOST,
    api_key=AI_PORTAL_CHAT_KEY
)

# Define function schemas which will be used for function calling
TOOLS_DEFINITION = [
    {
        "type": "function",
        "function": {
            "name": "analyze_sentiment",
            "description": "Analyze the sentiment and urgency level of a customer support inquiry",
            "parameters": {
                "type": "object",
                "properties": {
                    "sentiment": {
                        "type": "string",
                        "enum": ["positive", "neutral", "negative"],
                        "description": "The sentiment of the customer inquiry"
                    },
                    "urgency": {
                        "type": "string",
                        "enum": ["low", "medium", "high"],
                        "description": "The urgency level of the issue"
                    },
                    "issue_category": {
                        "type": "string",
                        "description": "The category of the customer's issue (e.g., billing, technical, general)"
                    }
                },
                "required": ["sentiment", "urgency", "issue_category"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "draft_email",
            "description": "Draft a professional customer support email response based on the customer's inquiry",
            "parameters": {
                "type": "object",
                "properties": {
                    "subject": {
                        "type": "string",
                        "description": "The subject line for the email response"
                    },
                    "body": {
                        "type": "string",
                        "description": "The body content of the email response"
                    },
                    "resolution": {
                        "type": "string",
                        "description": "The proposed solution or resolution to the customer's issue"
                    }
                },
                "required": ["subject", "body", "resolution"]
            }
        }
    }
]


# Dummy function implementations to demonstrate execution
def analyze_sentiment(sentiment: str, urgency: str, issue_category: str):
    """
    Dummy implementation of sentiment analysis.
    """
    logger.info(
        f"Executing analyze_sentiment: sentiment={sentiment}, urgency={urgency}, issue_category={issue_category}")


def draft_email(subject: str, body: str, resolution: str):
    """
    Dummy implementation of email drafting.
    """
    logger.info(
        f"Executing draft_email: subject={subject[:50]}, body={body[:50]}, resolution={resolution[:50]}")


# Function dispatch registry - maps function names to their implementations
FUNCTION_REGISTRY = {
    "analyze_sentiment": analyze_sentiment,
    "draft_email": draft_email
}


# Main processing function with retry logic
@retry(
    retry=retry_if_exception_type((RateLimitError, APIError)),
    wait=wait_random_exponential(multiplier=1, min=1, max=10),
    stop=stop_after_attempt(5),
    reraise=True
)
def process_customer_inquiry(inquiry: str) -> dict:
    """
    Make an API call to OpenAI with function calling support.
    Retries on rate limit or transient errors with exponential backoff (max 5 attempts).
    """
    logger.info(f"Processing inquiry: {inquiry[:50]}...")

    try:
        response = client.chat.completions.create(
            model=AI_PORTAL_CHAT_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful customer support specialist. Analyze customer inquiries and draft appropriate responses using the available functions."
                },
                {
                    "role": "user",
                    "content": inquiry
                }
            ],
            tools=TOOLS_DEFINITION,
            tool_choice="auto"
        )

        logger.info(
            f"Received response with finish_reason: {response.choices[0].finish_reason}")

        # Process function calls if present
        if response.choices[0].finish_reason == "tool_calls":
            tool_calls = response.choices[0].message.tool_calls
            results = {
                "inquiry": inquiry,
                "function_calls": [],
                "api_status": "success"
            }

            if tool_calls:
                for tool_call in tool_calls:
                    # Access function attributes correctly for ChatCompletionMessageToolCall
                    function_name = tool_call.function.name
                    function_args = json.loads(tool_call.function.arguments)

                    logger.info(f"Function called: {function_name}")
                    logger.debug(f"Function arguments: {function_args}")

                    # Execute function using registry dispatch (no if-else needed)
                    function_result = None
                    if function_name in FUNCTION_REGISTRY:
                        function_result = FUNCTION_REGISTRY[function_name](
                            **function_args)
                    else:
                        logger.warning(f"Unknown function: {function_name}")

                    results["function_calls"].append({
                        "function": function_name,
                        "arguments": function_args,
                        "result": function_result
                    })

            return results
        else:
            # If no function calls were made, return the text response
            logger.info("No function calls triggered, returning text response")
            return {
                "inquiry": inquiry,
                "response": response.choices[0].message.content,
                "api_status": "success",
                "function_calls": []
            }

    except RateLimitError as e:
        logger.warning(f"Rate limit encountered: {str(e)}")
        raise
    except APIError as e:
        logger.warning(f"API error encountered: {str(e)}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error processing prompt: {str(e)}")
        raise


def process_batch(batch_prompts: list) -> dict:
    """
    Process a batch of customer inquiries.
    """
    logger.info(f"Starting batch processing for {len(batch_prompts)} prompts")

    results = {
        "total_inquiries": len(batch_prompts),
        "successful": 0,
        "failed": 0,
        "responses": []
    }

    for idx, inquiry in enumerate(batch_prompts, 1):
        try:
            logger.info(f"Processing prompt {idx}/{len(batch_prompts)}")
            response = process_customer_inquiry(inquiry)
            results["responses"].append(response)
            results["successful"] += 1
            logger.info(f"Prompt {idx} processed successfully")
            time.sleep(1)

        except (RateLimitError, APIError, Exception) as e:
            error_type = type(e).__name__
            if isinstance(e, RateLimitError):
                error_msg = "Rate limit exceeded after 5 retries"
            else:
                error_msg = str(e)

            logger.error(f"{error_type} on prompt {idx}: {error_msg}")
            results["failed"] += 1
            results["responses"].append({
                "inquiry": inquiry,
                "error": error_msg,
                "api_status": "failed",
                "error_type": error_type
            })

    logger.info(
        f"Batch processing complete. Successful: {results['successful']}, Failed: {results['failed']}")
    return results


def main():
    """Main execution function with sample batch data."""
    # Sample batch of customer support inquiries
    batch_inquiries = [
        "I've been charged twice for my subscription this month. Please help me resolve this billing issue immediately.",
        "Your product keeps crashing when I try to upload large files. Can you help me troubleshoot this technical issue?",
        "I'm very satisfied with your service and would like to upgrade my account. What are my options?",
        "The mobile app is not working properly and I'm frustrated. I need a solution as soon as possible.",
        "I have a question about the new features released last week. How do I access them?"
    ]

    logger.info("Customer Support Email Drafting Batch Processing Started")

    # Process the batch
    batch_results = process_batch(batch_inquiries)

    # Print results
    logger.info("\n--- Batch Processing Results ---")
    logger.info(f"Total Inquiries: {batch_results['total_inquiries']}")
    logger.info(f"Successful: {batch_results['successful']}")
    logger.info(f"Failed: {batch_results['failed']}")

    # Print detailed responses
    for idx, response in enumerate(batch_results['responses'], 1):
        logger.info(f"\n--- Response {idx} ---")
        logger.info(f"Inquiry: {response['inquiry'][:50]}...")

        if response.get('api_status') == 'failed':
            logger.error(f"Error: {response.get('error', 'Unknown error')}")
        else:
            if response.get('function_calls'):
                logger.info(
                    f"Function calls made: {len(response['function_calls'])}")
                for func_call in response['function_calls']:
                    logger.info(f"  - Function: {func_call['function']}")
                    logger.info(
                        f"    Arguments: {json.dumps(func_call['arguments'], indent=6)}")
                    if func_call.get('result'):
                        logger.info(
                            f"    Result: {json.dumps(func_call['result'], indent=6)}")
            else:
                logger.info(
                    f"Response: {response.get('response', 'No response')}")


if __name__ == "__main__":
    main()
