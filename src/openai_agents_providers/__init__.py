"""Community model providers for the OpenAI Agents SDK.

Provides ready-to-use :class:`~agents.ModelProvider` implementations for
locally-hosted and OpenAI-compatible backends:

- :class:`~openai_agents_providers.OllamaProvider` — Ollama (``http://localhost:11434/v1``)
- :class:`~openai_agents_providers.LlamaCppProvider` — llama.cpp, vLLM, and any
  other OpenAI-compatible server

Usage example::

    import os
    from agents import Agent, Runner, RunConfig
    from openai_agents_providers import OllamaProvider

    provider = OllamaProvider(
        model=os.getenv("MODEL_NAME", "llama3.2"),
        base_url=os.getenv("PROVIDER_URL", "http://localhost:11434/v1")
    )
    agent = Agent(name="Assistant", instructions="You are a helpful assistant.")
    result = await Runner.run(
        agent,
        "What is the capital of France?",
        run_config=RunConfig(model_provider=provider),
    )
    print(result.final_output)
"""

from .llama_cpp_provider import LlamaCppProvider
from .ollama_provider import OllamaProvider

__all__ = [
    "LlamaCppProvider",
    "OllamaProvider",
]
