# Streaming chat

A small chat app, built step by step to learn how AI apps work.

## Run step 1

Needs [uv](https://docs.astral.sh/uv/) and [Ollama](https://ollama.com/download).

```bash
ollama pull qwen3.5:9b
cp .env.example .env
uv run step_1_model_memory.py
```

## Run step 2

Compares the same question with and without streaming.

```bash
uv run step_2_streaming.py
```
