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

# Define Transcript
try:
    # open and read transcript from file
    with open("meeting_transcript.txt", "r") as file:
        transcript = file.read()
except:
    # example transcript if file not found
    transcript = """
    [10:02 AM - Project Sync Meeting]
    Anna: Chào mọi người, hôm nay mình sẽ cập nhật tiến độ dự án AI chatbot.
    Minh: Backend đã xong phần xử lý intent, còn API thì đang test.
    Trang: Bên frontend mình gặp chút lỗi khi hiển thị gợi ý từ chatbot, sẽ fix hôm nay.
    Anna: Tốt rồi. Nhớ cập nhật trên Jira trước chiều nhé. Có gì blocker không?
    Minh: Không có gì lớn.
    Trang: Mình cần thêm access từ devops.
    Anna: Ok, mình sẽ nhờ Huy cấp cho.
    """


def generate_summary(transcript):
    """Generate a summary of the meeting transcript."""

    # create system prompt as instruction
    system_prompt = f"""Summarize the following meeting transcript into key points, decisions, and action items.
    Write the output in the same language of the transcript, using bullet points for clarity."""

    # create user prompt with the task
    user_prompt = f"""Transcript:
    ```
    {transcript}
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
        temperature=0.3,  # 0.3 is more deterministic, means less creative
        # limit the response length
        max_tokens=500,
    )
    return response.choices[0].message.content


# Generate and print summary for the transcript
summary = generate_summary(transcript)
print(f"\nTranscript: {transcript}\nSummary:\n{summary}\n")
