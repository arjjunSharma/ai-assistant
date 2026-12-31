from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get API configuration from .env
BASE_URL = os.getenv("BASE_URL")
API_KEY = os.getenv("API_KEY")

# Initialize OpenAI client
client = OpenAI(
    base_url=BASE_URL,
    api_key=API_KEY,
    timeout=120.0
)

print("🤖 AI Assistant Started!")
print("Type 'exit' to quit.\n")

message_history = []
message_history.append({"role": "system", "content": "You are a jolly assistant. who always  gives answers in a friendly and helpful manner. "})
while True:
    user_input = input("You: ")
    message_history.append({"role": "user", "content": user_input})

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    response = client.chat.completions.create(
        model="qwen3:4b",
        messages=message_history
            
        
    )
    message_history.append({"role": "assistant", "content": response.choices[0].message.content})

    print("AI:", response.choices[0].message.content)
