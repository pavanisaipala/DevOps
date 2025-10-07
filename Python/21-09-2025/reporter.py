
import requests
import platform

def fetch_weather(city):
    """Fetches weather information for a given city"""
    url = f"https://wttr.in/{city}?format=3"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.text
        else:
            return f"Error: Unable to fetch weather (Status code: {response.status_code})"
    except requests.RequestException as e:
        return f"Request failed: {e}"

def system_info():
    """Returns OS and Python version information"""
    os_info = platform.system() + " " + platform.release()
    python_version = platform.python_version()
    return f"Operating System: {os_info}, Python Version: {python_version}"
