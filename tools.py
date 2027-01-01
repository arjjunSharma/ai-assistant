import requests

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
    }
]

FUNCTION_NAME_TO_FUNCTION_MAP={
    "get_current_time":get_current_time,
    "get_weather":get_weather,
}