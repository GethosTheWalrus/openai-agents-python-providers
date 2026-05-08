# openai-agents-providers

Community model providers for the [OpenAI Agents SDK](https://github.com/openai/openai-agents-python).

Because OpenAI's SDK is intentionally focused on first-party integrations, this package provides ready-to-use `ModelProvider` implementations for locally-hosted and OpenAI-compatible backends:

| Provider | Backend |
|---|---|
| `OllamaProvider` | [Ollama](https://ollama.com/) |
| `LlamaCppProvider` | [llama.cpp](https://github.com/ggerganov/llama.cpp), [vLLM](https://github.com/vllm-project/vllm), and any OpenAI-compatible server |

## Installation

```bash
pip install openai-agents-providers
```

## Quickstart

### Ollama

Make sure Ollama is running locally and you have a model pulled:

```bash
ollama pull llama3.2
```

```python
import asyncio
from agents import Agent, Runner, RunConfig
from openai_agents_providers import OllamaProvider

provider = OllamaProvider(model="llama3.2")

agent = Agent(
    name="Assistant",
    instructions="You are a helpful assistant.",
)

async def main():
    result = await Runner.run(
        agent,
        "What is the capital of France?",
        run_config=RunConfig(model_provider=provider),
    )
    print(result.final_output)

asyncio.run(main())
```

### llama.cpp

Start a llama.cpp server:

```bash
llama-server --model my-model.gguf --port 8080
```

```python
import asyncio
from agents import Agent, Runner, RunConfig
from openai_agents_providers import LlamaCppProvider

provider = LlamaCppProvider(
    base_url="http://localhost:8080/v1",
    model="my-model",       # or None to use the server's loaded model
    api_key="sk-anything",  # required by the OpenAI SDK; llama.cpp ignores it
)

agent = Agent(
    name="Assistant",
    instructions="You are a helpful assistant.",
)

async def main():
    result = await Runner.run(
        agent,
        "Explain quantum entanglement in one sentence.",
        run_config=RunConfig(model_provider=provider),
    )
    print(result.final_output)

asyncio.run(main())
```

`LlamaCppProvider` works with any OpenAI-compatible endpoint — including vLLM, LM Studio, Jan, Koboldcpp, and others — just point `base_url` at the server's `/v1` endpoint.

## API Reference

### `OllamaProvider`

```python
OllamaProvider(
    *,
    base_url: str = "http://localhost:11434/v1",
    model: str | None = None,
    api_key: str = "ollama",
    **kwargs,          # forwarded to AsyncOpenAI
)
```

| Parameter | Default | Description |
|---|---|---|
| `base_url` | `http://localhost:11434/v1` | Ollama API base URL |
| `model` | `None` | Model name (e.g. `"llama3.2"`, `"qwen3:8b"`). Overrides any name passed by the agent. |
| `api_key` | `"ollama"` | Ignored by Ollama; required by the OpenAI SDK. |

### `LlamaCppProvider`

```python
LlamaCppProvider(
    *,
    base_url: str,
    model: str | None = None,
    api_key: str = "sk-anything",
    **kwargs,          # forwarded to AsyncOpenAI
)
```

| Parameter | Default | Description |
|---|---|---|
| `base_url` | *(required)* | OpenAI-compatible API base URL, e.g. `http://localhost:8080/v1`. |
| `model` | `None` | Model name. Overrides any name passed by the agent. |
| `api_key` | `"sk-anything"` | Ignored by most backends; required by the OpenAI SDK. |

## License

MIT
