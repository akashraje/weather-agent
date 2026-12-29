# Weather Agent

A small AI agent that answers questions about the current temperature. I built it to learn how tool calling and agent loops work, without using an agent framework.

Example question and answer:

> **You:** What's the weather in Dhule, India?
>
> **Agent:** The current weather in Dhule, India is 24.3°C (approx. 75.7°F).

> **You:** Which is the coldest city among Mahableshwar, Nagpur, Delhi, Nainital, Srinagar and Pune?
>
> **Agent:** 
Based on the current weather temperatures, here is how the cities compare:

* **Srinagar**: -12.8°C
* **Nainital**: 1.8°C
* **Mahabaleshwar**: 17.7°C
* **Nagpur**: 23.4°C
* **Pune**: 23.9°C
* **Delhi**: 28.9°C (approx.)

## How it works

A model can't look up live data. It can only ask the program to do it.

1. Your question goes to the model, along with a description of the `get_weather` tool.
2. The model replies with a tool request, including the latitude and longitude.
3. Python runs `get_weather`, which calls the Open-Meteo API.
4. The result is added to the conversation and sent back to the model.
5. This repeats until the model answers in text, up to 10 model calls.

The model remembers nothing between calls, so the full message list is sent every time.

## Setup

You need [uv](https://docs.astral.sh/uv/) and a Gemini API key from [Google AI Studio](https://aistudio.google.com/). Open-Meteo needs no key.

```
cp .env.example .env
```

Then fill in `.env`:

```
GEMINI_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
GEMINI_API_KEY=your-key
```

## Run

```
uv run --env-file .env weather-agent
```

## Built with

- **openai**: the client library, pointed at Gemini's OpenAI-compatible API
- **httpx**: calls the weather API
- **Open-Meteo**: free weather data

The model name is set in `src/weather_agent/__init__.py`.

## Limitations

- It handles one question per run.
- It only knows the current temperature, not forecasts or rain.
- The model supplies the coordinates from memory, so small places may be wrong.
- Questions about several places at once are not reliable yet.
- The free Gemini tier can return 429 (rate limit) or 503 (busy) errors.

## Next steps

- Add a `geocode` tool to look up coordinates
- Support follow-up questions
- Try an open-weight model running locally
