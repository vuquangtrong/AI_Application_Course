import os
import dotenv
from openai import OpenAI

# Load environment variables from .env file
dotenv.load_dotenv()

# Configuration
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

# Define Tasks
task_descriptions = [
    "Install the battery module in the rear compartment, connect to the high-voltage harness, and verify torque on fasteners.",
    # "Calibrate the ADAS (Advanced Driver Assistance Systems) radar sensors onthe front bumper using factory alignment targets.",
    # "Apply anti-corrosion sealant to all exposed welds on the door panels before painting.",
    # "Perform leak test on coolant system after radiator installation. Record pressure readings and verify against specifications.",
    # "Program the infotainment ECU with the latest software package and validate connectivity with dashboard display."
]


def generate_instruction(task):
    """Generate step-by-step work instructions for a given automotive manufacturing task."""

    # create system prompt as instruction
    system_prompt = f"""You are an expert automotive manufacturing supervisor.
    Generate step-by-step work instructions for the following new model task.
    Include safety precautions, required tools (if any), and acceptance checks.
    Write in clear, numbered steps suitable for production workers."""

    # create user prompt with the task
    user_prompt = f"""Task:
    ```
    {task}
    ```
    """

    # call the chat completions API to get the response
    response = client.chat.completions.create(
        # specify the model to use
        model=AI_PORTAL_CHAT_MODEL,
        # provide context and request
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        # set deterministic response
        temperature=0,  # 0 is most deterministic, means no creative
    )

    # return the generated instructions
    return response.choices[0].message.content


# for each task, generate instructions
for task in task_descriptions:
    instructions = generate_instruction(task)
    print(f"\nTask: {task}\nWork Instructions:\n{instructions}\n")
