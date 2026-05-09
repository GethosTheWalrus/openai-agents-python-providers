"""Example: use LlamaCppProvider to run an agent against a local llama.cpp server.

Prerequisites:
  1. Install llama.cpp: https://github.com/ggerganov/llama.cpp
  2. Start the server:
       llama-server --model /path/to/your-model.gguf --port 8080
  3. Install this package: pip install openai-agents-python-providers
"""

import asyncio
import os
from dotenv import load_dotenv

from agents import Agent, RunConfig, Runner

from openai_agents_providers import LlamaCppProvider


async def main() -> None:
    load_dotenv()
    # Use environment variables for configuration
    model = os.getenv("MODEL_NAME")  # optional for llama.cpp
    base_url = os.getenv("PROVIDER_URL", "http://localhost:8080/v1")

    print(f"Using model: {model or 'server default'} at {base_url}")

    provider = LlamaCppProvider(
        base_url=base_url,
        model=model,
        api_key="sk-anything",
    )

    agent = Agent(
        name="Assistant",
        instructions="You are a concise, helpful assistant.",
    )

    result = await Runner.run(
        agent,
        "Explain the phrase 'to err is human' in one sentence.",
        run_config=RunConfig(model_provider=provider),
    )
    print(f"Result: {result.final_output}")


if __name__ == "__main__":
    asyncio.run(main())
