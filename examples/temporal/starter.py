import asyncio
import os
import sys
import uuid

from dotenv import load_dotenv
from temporalio.client import Client
from workflow import AgentWorkflow

TASK_QUEUE = os.getenv("TASK_QUEUE", "temporal-openai-agents-demo")


async def main() -> None:
    load_dotenv()
    temporal_address = os.getenv("TEMPORAL_ADDRESS", "localhost:7233")
    client = await Client.connect(temporal_address)

    question = sys.argv[1] if len(sys.argv) > 1 else "What is the weather where I am?"
    model_name = os.getenv("MODEL_NAME", "llama3.2")

    print(f"Starting workflow for: '{question}' (model: {model_name})")

    result = await client.execute_workflow(
        AgentWorkflow.run,
        args=[question, model_name],
        id=f"agent-demo-{uuid.uuid4()}",
        task_queue=TASK_QUEUE,
    )

    print(f"\nResult: {result}")


if __name__ == "__main__":
    asyncio.run(main())
