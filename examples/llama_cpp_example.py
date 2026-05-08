"""Example: use LlamaCppProvider to run an agent against a local llama.cpp server.

Prerequisites:
  1. Install llama.cpp: https://github.com/ggerganov/llama.cpp
  2. Start the server:
       llama-server --model /path/to/your-model.gguf --port 8080
  3. Install this package: pip install openai-agents-providers
"""

import asyncio

from agents import Agent, RunConfig, Runner

from openai_agents_providers import LlamaCppProvider


async def main() -> None:
    provider = LlamaCppProvider(
        base_url="http://localhost:8080/v1",
        # model is optional; if omitted, the server's loaded model is used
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
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
