import requests
from utilities.util import log
import json

def get_current_time():
    """
    Get the current time in a specific format.

    Returns:
        str: The current time formatted as 'YYYY-MM-DD HH:MM:SS'.
    """
    from datetime import datetime
    return datetime.now().strftime('%Y-%m-%d %H:%M:%S')

def get_weather(location):
    """
    Get the current weather for a specific location.

    Args:
        location (str): The location to get the weather for.

    Returns:
        dict: The current weather information for the specified location.
    """
    # Placeholder implementation - replace with actual weather API call
    url = f"https://wttr.in/{location}?format=3"
    response = requests.get(url , timeout=10)
    if response.status_code == 200:
        return response.text
    else:
        return f"Could not retrieve weather information for {location}. Please try again later."


def get_user_city():
    """
    Get the user's city based on their IP address.

    Returns:
        str: The user's city.
    """
    try:
        response = requests.get("https://ipinfo.io/json", timeout=10)
        if response.status_code == 200:
            data = response.json()
            return data.get("city", "Unknown")
        else:
            return "Unknown"
    except requests.RequestException:
        return "Unknown"

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Get the current time in a specific format.",
            "parameters": { "type": "object", "properties": {} },
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a specific location.",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The location to get the weather for."
                    }
                },
                "required": ["location"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_user_city",
            "description": "Get the user's city based on their IP address.",
            "parameters": { "type": "object", "properties": {} },
        }
    }
]

FUNCTION_NAME_TO_FUNCTION_MAP={
    "get_current_time":get_current_time,
    "get_weather":get_weather,
    "get_user_city":get_user_city
}


def execute_tool_call(tool_call):
    """
    Execute a tool call based on the provided tool call object.

    Args:
        tool_call (dict): The tool call object containing the function name and arguments.

    Returns:
        Any: The result of the executed tool function.
    """
    func_name = tool_call.function.name
    func_args = {}
    try:
        func_args = json.loads(tool_call.function.arguments or "{}")
        log(f"Executing tool '{func_name}' with arguments: {func_args}")
        fn = FUNCTION_NAME_TO_FUNCTION_MAP[func_name]
        result = fn(**func_args) 
    except Exception as e:
        result = f"Error executing tool '{func_name}': {str(e)}"
    
    log(f"  Tool '{func_name}' returned: {result}")
    return result