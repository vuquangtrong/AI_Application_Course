import os
import time
import dotenv
from openai import OpenAI, RateLimitError, APIError
from tenacity import retry, wait_random_exponential, stop_after_attempt, retry_if_exception_type

# Load environment variables from .env file
dotenv.load_dotenv()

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


LOG_ENTRIES = [
    "Driver reported heavy traffic on highway due to construction",
    "Package not accepted, customer unavailable at given time",
    "Vehicle engine failed during route, replacement dispatched",
    "Unexpected rainstorm delayed loading at warehouse",
    "Sorting label missing, required manual barcode scan",
    "Driver took a wrong turn and had to reroute",
    "No issue reported, arrived on time",
    "Address was incorrect, customer unreachable",
    "System glitch during check-in at loading dock",
    "Road accident caused a long halt near delivery point"
]

DELAY_REASONS = [
    "No Issue",
    "Traffic",
    "Customer Issue",
    "Vehicle Issue",
    "Weather",
    "Sorting/Labeling Error",
    "Human Error",
    "Technical System Failure",
    "Other"
]


def initial_classify(text):
    keywords = {
        "traffic": "Traffic",
        "road accident": "Traffic",
        "customer": "Customer Issue",
        "unavailable": "Customer Issue",
        "engine": "Vehicle Issue",
        "vehicle": "Vehicle Issue",
        "rain": "Weather",
        "storm": "Weather",
        "label": "Sorting/Labeling Error",
        "barcode": "Sorting/Labeling Error",
        "wrong turn": "Human Error",
        "reroute": "Human Error",
        "system": "Technical System Failure",
        "glitch": "Technical System Failure"
    }

    for k, v in keywords.items():
        if k in text.lower():
            return v

    return "Other"


@retry(
    reraise=True,
    wait=wait_random_exponential(min=1, max=60),
    stop=stop_after_attempt(6),
    retry=(retry_if_exception_type(RateLimitError)
           | retry_if_exception_type(APIError))
)
def classify_refine(log_entry, initial_reason):
    system_prompt = f"""You are a logistic assistant that helps classify delay reasons based on log entries.
The possible delay reasons are: {', '.join(DELAY_REASONS)}.
Given a log entry, return the most appropriate delay reason from the list above."""

    user_prompt = f"""The below log entry has been initially classified as '{initial_reason}'.
Review the log entry and confirm or correct the delay reason. Output only the final delay reason.
Log Entry:\n\n"{log_entry}" """

    response = client.chat.completions.create(
        model=AI_PORTAL_CHAT_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        max_tokens=50,
        temperature=0.2
    )

    return response.choices[0].message.content.strip()


def classify_reason(log_entry):
    initial_reason = initial_classify(log_entry)
    refined_reason = classify_refine(log_entry, initial_reason)
    return refined_reason


def main():
    for entry in LOG_ENTRIES:
        reason = classify_reason(entry)
        print(f"Log Entry: {entry}\nClassified Delay Reason: {reason}\n")
        time.sleep(1)  # To avoid hitting rate limits


if __name__ == "__main__":
    main()
