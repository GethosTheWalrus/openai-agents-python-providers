# Examples

This directory contains examples of how to use the `openai-agents-python-providers` package.

## Configuration

All examples can be configured using environment variables. You can set these directly in your shell or use a `.env` file in the project root (see `.env.example` for a template).

| Variable | Default | Description |
|---|---|---|
| `MODEL_NAME` | `llama3.2` | The LLM model name. |
| `PROVIDER_URL` | *(varies)* | The API endpoint for the provider (Ollama or llama.cpp). |
| `TEMPORAL_ADDRESS` | `localhost:7233` | Address of the Temporal server (Temporal demo only). |

## Standalone Examples

Located in `examples/standalone/`. These demonstrate using the providers directly with the OpenAI Agents SDK in a standard Python script.

### Ollama

```bash
# Optional: override default model or URL
export MODEL_NAME="qwen2.5:7b"
export PROVIDER_URL="http://192.168.1.10:11434/v1"

uv run examples/standalone/ollama_example.py
```

### llama.cpp

```bash
# Optional: override default URL
export PROVIDER_URL="http://localhost:8080/v1"

uv run examples/standalone/llama_cpp_example.py
```

---

## Temporal Integration Example

This is a comprehensive "tool-as-activity" demonstration showing how to run durable agents in [Temporal](https://temporal.io/).

**Location:** [examples/temporal/](temporal/)

### Quick Start (Local)

```bash
# Install temporal dependencies via extra
pip install "openai-agents-python-providers[temporal]"

# Or if using uv locally
uv sync --group temporal

# Start the worker (configure as needed)
TEMPORAL_ADDRESS="temporal.example.com:7233" \
PROVIDER_TYPE="ollama" \
MODEL_NAME="llama3.2" \
uv run examples/temporal/worker.py

# Start the workflow
TEMPORAL_ADDRESS="temporal.example.com:7233" \
uv run examples/temporal/starter.py "What is the weather where I am?"
```

### Dockerized Test

If you have Temporal or model providers running externally, you can run the demo in Docker:

```bash
cd examples/temporal
docker-compose up --build worker
docker-compose run --rm starter "What is the weather where I am?"
```

See the [Temporal README](temporal/README.md) for more configuration options.
