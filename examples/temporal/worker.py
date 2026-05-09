import asyncio
import os
from datetime import timedelta
from dotenv import load_dotenv

from temporalio.client import Client
from temporalio.contrib.openai_agents import (
    ModelActivityParameters,
    OpenAIAgentsPlugin,
)
from temporalio.worker import Worker

from openai_agents_providers import OllamaProvider, LlamaCppProvider
from activities import (
    get_ip_address,
    get_location_info,
    get_coordinates,
    get_weather,
)
from workflow import AgentWorkflow

TASK_QUEUE = os.getenv("TASK_QUEUE", "temporal-openai-agents-demo")

async def main() -> None:
    load_dotenv()
    # 1. Configuration from environment variables
    temporal_address = os.getenv("TEMPORAL_ADDRESS", "localhost:7233")
    provider_type = os.getenv("PROVIDER_TYPE", "ollama").lower()
    provider_url = os.getenv("PROVIDER_URL")
    model_name = os.getenv("MODEL_NAME", "llama3.2")

    print(f"Configuring worker:")
    print(f"  Temporal Address: {temporal_address}")
    print(f"  Provider Type:    {provider_type}")
    print(f"  Provider URL:     {provider_url or 'default'}")
    print(f"  Model Name:       {model_name}")

    # 2. Initialize the requested provider
    if provider_type == "ollama":
        provider_kwargs = {"model": model_name}
        if provider_url:
            provider_kwargs["base_url"] = provider_url
        provider = OllamaProvider(**provider_kwargs)
    elif provider_type == "llamacpp":
        if not provider_url:
            provider_url = "http://localhost:8080/v1"
        provider = LlamaCppProvider(base_url=provider_url, model=model_name)
    else:
        raise ValueError(f"Unsupported provider type: {provider_type}")

    # 3. Configure the OpenAIAgentsPlugin with our provider
    plugin = OpenAIAgentsPlugin(
        model_params=ModelActivityParameters(
            start_to_close_timeout=timedelta(seconds=60),
        ),
        model_provider=provider,
    )

    # 4. Connect to Temporal and register the plugin
    client = await Client.connect(temporal_address, plugins=[plugin])

    # 5. Start the worker
    worker = Worker(
        client,
        task_queue=TASK_QUEUE,
        workflows=[AgentWorkflow],
        activities=[
            get_ip_address,
            get_location_info,
            get_coordinates,
            get_weather,
        ],
    )
    
    print(f"Worker started on task queue: {TASK_QUEUE}")
    await worker.run()

if __name__ == "__main__":
    asyncio.run(main())
