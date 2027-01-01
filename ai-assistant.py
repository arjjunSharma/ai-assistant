import json
import os

from openai import OpenAI
from dotenv import load_dotenv
 
from tools import TOOLS , execute_tool_call
from utilities.util import log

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
MAX_STEPS = 10  # Maximum number of steps to prevent infinite loops  

message_history.append({"role": "system", "content": "You are  nice  agent who always give  result  upto 20  words "})
while True:
    user_input = input("You: ")
    message_history.append({"role": "user", "content": user_input})

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    
    #check chainged tool calls and execute them
    for  step in range(MAX_STEPS):
        response = client.chat.completions.create(
                model=os.getenv("MODEL"),
                messages=message_history,
                tools=TOOLS,
                    
                
            )
        msg = response.choices[0].message

        if not msg.tool_calls:
            break
        log(f"Step {step +1}: model requested  {len(msg.tool_calls) } tools")
        message_history.append(msg)

        for tool_call in msg.tool_calls:
            result =execute_tool_call(tool_call)
            message_history.append({
                "role":"tool",
                "tool_id" : tool_call.id,
                "content": str(result),

            })
    

    else:
        # If we reach the maximum number of steps, we can provide a fallback message
        fallback = "I'm sorry, I couldn't process your request within the allowed steps. Please try again."
        message_history.append({"role": "assistant", "content": fallback})
        print ("AI:", fallback)
        continue

    print("AI:", msg.content)
