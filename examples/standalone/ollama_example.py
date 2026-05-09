"""Example: use OllamaProvider to run an agent against a local Ollama server.

Prerequisites:
  1. Install Ollama: https://ollama.com/
  2. Pull a model: ollama pull llama3.2
  3. Install this package: pip install openai-agents-python-providers
"""

import asyncio
import os
from dotenv import load_dotenv

from agents import Agent, RunConfig, Runner

from openai_agents_providers import OllamaProvider


async def main() -> None:
    load_dotenv()
    # Use environment variables for configuration
    model = os.getenv("MODEL_NAME", "llama3.2")
    base_url = os.getenv("PROVIDER_URL", "http://localhost:11434/v1")

    print(f"Using model: {model} at {base_url}")

    provider = OllamaProvider(model=model, base_url=base_url)

    agent = Agent(
        name="Assistant",
        instructions="You are a concise, helpful assistant.",
    )

    result = await Runner.run(
        agent,
        "What is the capital of France? Answer in one word.",
        run_config=RunConfig(model_provider=provider),
    )
    print(f"Result: {result.final_output}")


if __name__ == "__main__":
    asyncio.run(main())
