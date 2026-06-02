import requests
import math

def calculator(expression: str) -> str:
    """Evaluate a math expression."""
    try:
        result = eval(expression, {"__builtins__": {}}, {"math": math})
        return f"Result: {result}"
    except Exception as e:
        return f"Error: {e}"

def get_weather(city: str) -> str:
    """Get current weather for a city (mock or use free API)."""
    # For simplicity, use a mock. Replace with real API later.
    weather_data = {
        "san francisco": "62°F, Foggy",
        "new york": "75°F, Sunny",
        "london": "55°F, Rainy",
    }
    return weather_data.get(city.lower(), f"Weather data not available for {city}")

def search_wikipedia(query: str) -> str:
    """Search Wikipedia for a summary."""
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{query}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data.get("extract", "No summary found.")[:500]
    return "Could not find information."

# Registry of available tools
TOOLS = {
    "calculator": calculator,
    "get_weather": get_weather,
    "search_wikipedia": search_wikipedia,
}
