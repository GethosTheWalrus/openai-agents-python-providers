"""Example: use OllamaProvider to run an agent against a local Ollama server.

Prerequisites:
  1. Install Ollama: https://ollama.com/
  2. Pull a model: ollama pull llama3.2
  3. Install this package: pip install openai-agents-providers
"""

import asyncio

from agents import Agent, RunConfig, Runner

from openai_agents_providers import OllamaProvider


async def main() -> None:
    provider = OllamaProvider(model="llama3.2")

    agent = Agent(
        name="Assistant",
        instructions="You are a concise, helpful assistant.",
    )

    result = await Runner.run(
        agent,
        "What is the capital of France? Answer in one word.",
        run_config=RunConfig(model_provider=provider),
    )
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
