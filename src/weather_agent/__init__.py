
import os

from openai import OpenAI
import httpx
import json


def main() -> None:
    print("Hello from dsa-ai-tutor!")
    model = "gemini-3.5-flash-lite" #gemini-helium  gemini-3.8-flash. gemini-3.5-flash-lite

    max_tries = 10

    tools = [
        {
            "type": "function",
            "function": {
                "name": "get_weather",
                "description": "Get the current weather for provided location's latitude and longitude.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "latitude": {"type": "number", "description": "Latitude in decimal degrees, e.g. 20.9"},
                        "longitude": {"type": "number", "description": "Longitude in decimal degrees, e.g. 20.9"},
                    },
                    "required": ["latitude", "longitude"],
                },
            },
        }
    ]


    client = OpenAI(
        base_url=os.getenv("GEMINI_BASE_URL"),
        api_key=os.getenv("GEMINI_API_KEY")
    )

    print("Ask a temperature related quesiton.")
    prompt = input()

    messages = [{"role": "user", "content": prompt}]

    for _ in range(max_tries):

        response = client.chat.completions.create(
                model=model,
                messages=messages,
                tools=tools
            )
    
        print("Got Response")

        message = response.choices[0].message
        # If No tool calls
        if not message.tool_calls:
            #No tool calls
            if message.content is not None:
                print(response.choices[0].message.content)
                break
        else:
            for call in message.tool_calls:
                tool_name=call.function.name
                args = json.loads(call.function.arguments)
                result = execute_tool(tool_name, args)
                messages.append(message)
                messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
    


def execute_tool(tool_name, args):
    match tool_name:
        case "get_weather":
            return get_weather(**args)
        case _:
            return "UNKNOWN"



def get_weather(latitude: float, longitude:float) -> str:
    r = httpx.get("https://api.open-meteo.com/v1/forecast",params={"latitude":latitude, "longitude":longitude, "current":"temperature_2m"})
    r.raise_for_status()
    
    data = r.json()
    unit = data["current_units"]["temperature_2m"]
    temp = data["current"]["temperature_2m"]

    return f"{temp}{unit}"