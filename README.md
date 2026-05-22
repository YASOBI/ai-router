# AI Router

Simple multi-provider LLM router with automatic fallback. Tries each provider until one succeeds.

## Why?

When OpenAI is down or your quota runs out, your app shouldn't crash. AI Router automatically falls back to the next provider in line.

## Install

```bash
pip install -r requirements.txt
```

## Usage

```python
from router import AIRouter

router = AIRouter()
router.add_provider("openai", "https://api.openai.com/v1", "sk-...", "gpt-4o-mini")
router.add_provider("mimo", "https://token-plan-sgp.xiaomimimo.com/v1", "tp-...", "mimo-v2.5-pro")

result = router.chat([{"role": "user", "content": "Hello"}])
print(result["response"])
```

## Features

- Automatic fallback on errors
- Per-provider statistics (calls, errors, latency)
- Pluggable provider list
- Standard OpenAI-compatible chat format

## Tested With

- OpenAI GPT-4o-mini
- Xiaomi MiMo v2.5-pro
- DeepSeek Chat

## License

MIT
