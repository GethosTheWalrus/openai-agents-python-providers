from __future__ import annotations

import os
from datetime import timedelta
from typing import Any

from temporalio import workflow
from temporalio.contrib.openai_agents.workflow import activity_as_tool

with workflow.unsafe.imports_passed_through():
    from agents import Agent, Runner
    from activities import (
        get_ip_address,
        get_location_info,
        get_coordinates,
        get_weather,
    )

SYSTEM_PROMPT = """
You are a helpful assistant. Use the provided tools to help accomplish the user's goal.
Always use tools when they would help answer the question accurately.
When you have enough information to fully answer, provide your final response as plain text.
"""

@workflow.defn
class AgentWorkflow:
    @workflow.run
    async def run(self, question: str) -> str:
        # Note: model name is usually managed by the OpenAIAgentsPlugin 
        # but can be overridden here if needed.
        model_name = os.getenv("MODEL_NAME", "llama3.2")
        
        agent = Agent(
            name="Assistant",
            instructions=SYSTEM_PROMPT,
            model=model_name,
            tools=[
                activity_as_tool(get_ip_address, start_to_close_timeout=timedelta(seconds=30)),
                activity_as_tool(get_location_info, start_to_close_timeout=timedelta(seconds=30)),
                activity_as_tool(get_coordinates, start_to_close_timeout=timedelta(seconds=30)),
                activity_as_tool(get_weather, start_to_close_timeout=timedelta(seconds=30)),
            ],
        )

        result = await Runner.run(agent, question)
        return result.final_output
