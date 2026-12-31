from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get configuration from .env
base_url = os.getenv("BASE_URL")
api_key = os.getenv("API_KEY")

# Initialize OpenAI client
client = OpenAI(
    base_url=base_url,
    api_key=api_key,
    timeout=120.0
)

response = client.chat.completions.create(
    model="qwen3:4b",
    messages=[
        {
            "role": "user",
            "content": "Hello LLM!"
        }
    ]
)

print("LLM Response:")
print(response.choices[0].message.content)
