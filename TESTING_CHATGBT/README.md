# TESTING_CHATGBT

A collection of 50 Python examples: 10 simple fundamentals and 40 complex, LLM-powered workflows (ChatGPT via OpenAI) across different websites and tasks.

## Structure

- `examples/simple/`: 10 beginner-friendly Python scripts
- `examples/complex/`: 40 advanced examples using an LLM and website content
- `src/utils/`: helper modules for web fetching and LLM calls
- `src/examples_catalog.py`: centralized registry and runner for complex examples

## Prerequisites

- Python 3.9+
- Optional: OpenAI API key to enable LLM features (set `OPENAI_API_KEY`)

## Install
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Run

- Simple examples:
```bash
python examples/simple/simple_01_hello_world.py
```

- Complex LLM examples (requires `OPENAI_API_KEY`):
```bash
python examples/complex/complex_01_article_summary.py
```

- Run all (best-effort):
```bash
python run_all.py
```

Notes:
- Website fetching is best-effort and may fall back to sample text if a URL is unavailable.
- LLM calls are skipped with a notice if `OPENAI_API_KEY` is not set.

