import os
import time
import dotenv
import requests
import base64
from PIL import Image
from io import BytesIO
from langchain.tools import tool
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

# Load environment variables from .env file
dotenv.load_dotenv()

# Configure AI Portal environment variables
try:
    AI_PORTAL_CHAT_HOST = os.environ["AI_PORTAL_CHAT_HOST"]
    AI_PORTAL_CHAT_KEY = os.environ["AI_PORTAL_CHAT_KEY"]
    AI_PORTAL_CHAT_MODEL = os.environ["AI_PORTAL_CHAT_MODEL"]
except KeyError:
    raise ValueError(
        "at least one of AI_PORTAL_CHAT_HOST, AI_PORTAL_CHAT_KEY, AI_PORTAL_CHAT_MODEL environment variable not set")


llm = ChatOpenAI(
    model=AI_PORTAL_CHAT_MODEL,
    api_key=AI_PORTAL_CHAT_KEY,
    base_url=AI_PORTAL_CHAT_HOST
)

image_urls = [
    "https://images.unsplash.com/photo-1541734091135-d4a3c6235ed8",
    "https://images.unsplash.com/photo-1763344321010-c064ca1949f5",
    "https://images.unsplash.com/photo-1722586663795-f93b06500b9e",
    "https://images.unsplash.com/photo-1566321343730-237ec35e53f3",
]

user_prompt = """
Detect if there are clouds in the image. Answer with 'Cloud' or 'Clear', and 'Accuracy' in percentage.
For example: 'Cloud, Accuracy 95%'. No explanations, just the answer.
Here is an JPEG Image data in base64 format:
```
{image_data}
```
"""


for url in image_urls:
    # download image
    response = requests.get(url)
    response_bytes = response.content

    # resize image to 256x256 to not exceed token limit
    image = Image.open(BytesIO(response_bytes))
    image = image.resize((256, 256))
    buffered = BytesIO()
    image.save(buffered, format="JPEG")
    image_bytes = buffered.getvalue()

    # convert image to base64
    image_base64 = base64.b64encode(image_bytes).decode('utf-8')

    # create prompt with image data
    prompt = user_prompt.format(image_data=image_base64)

    # create agent with tool
    result = llm.invoke(prompt)
    print(f"Image URL: {url}")
    print(f"Result: {result.content}\n")
