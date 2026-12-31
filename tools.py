def get_current_time():
    """
    Get the current time in a specific format.

    Returns:
        str: The current time formatted as 'YYYY-MM-DD HH:MM:SS'.
    """
    from datetime import datetime
    return datetime.now().strftime('%Y-%m-%d %H:%M:%S')

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Get the current time in a specific format.",
            "parameters": { "type": "object", "properties": {} },
        }
    }
]

FUNCTION_NAME_TO_FUNCTION_MAP={
    "get_current_time":get_current_time,
}