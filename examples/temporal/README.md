# Temporal "Tool as Activity" Demo

This example demonstrates how to use `OllamaProvider` or `LlamaCppProvider` with the Temporal OpenAI Agents SDK integration.

## Configuration

The worker and starter scripts can be configured using environment variables:

| Variable | Default | Description |
|---|---|---|
| `TEMPORAL_ADDRESS` | `localhost:7233` | Address of the Temporal server. |
| `PROVIDER_TYPE` | `ollama` | Either `ollama` or `llamacpp`. |
| `PROVIDER_URL` | *(varies)* | API URL for the provider. Defaults to standard local ports. |
| `MODEL_NAME` | `llama3.2` | The model name to use. |

## Prerequisites

1.  **Temporal Server**: Ensure you have a Temporal server running.
2.  **Provider**: Ensure you have [Ollama](https://ollama.com/) or [llama.cpp](https://github.com/ggerganov/llama.cpp) running with your desired model.

## Running Locally

1.  **Install dependencies**:
    ```bash
    uv sync --group temporal
    ```

2.  **Start the Worker**:
    Configure the worker to point to your Temporal server and model provider:
    ```bash
    TEMPORAL_ADDRESS="temporal.example.com:7233" \
    PROVIDER_TYPE="ollama" \
    PROVIDER_URL="http://ollama.internal:11434/v1" \
    MODEL_NAME="llama3.2" \
    uv run examples/temporal/worker.py
    ```

3.  **Start the Workflow**:
    Ensure the starter uses the same Temporal address:
    ```bash
    TEMPORAL_ADDRESS="temporal.example.com:7233" \
    uv run examples/temporal/starter.py "What's the weather and timezone in Tokyo?"
    ```

## Running with Docker

This is useful if your Temporal or model provider services are running elsewhere (e.g., on your host machine or in other containers).

1.  **Build and Start the Worker**:
    ```bash
    docker-compose up --build worker
    ```
    *Note: By default, it looks for services on `host.docker.internal`. Adjust `TEMPORAL_ADDRESS` and `PROVIDER_URL` in `docker-compose.yml` if needed.*

2.  **Run the Starter**:
    ```bash
    docker-compose run --rm starter "Tell me a joke about weather."
    ```

## How it works

- **Activities (`activities.py`)**: Define standard Temporal activities. These are automatically converted into agent tools using `activity_as_tool`.
- **Workflow (`workflow.py`)**: Runs the agentic loop. Because it's a Temporal workflow, it's durable and can survive worker restarts.
- **Worker (`worker.py`)**: Configures the `OpenAIAgentsPlugin` with a local provider. This tells the Temporal SDK to use your local LLM for all model interactions within the workflow.
