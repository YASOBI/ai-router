"""
AI Router - Simple multi-provider LLM routing with fallback.
"""
import os
import time
import httpx


class AIRouter:
    """Route requests to multiple LLM providers with automatic fallback."""

    def __init__(self):
        self.providers = []
        self.stats = {}

    def add_provider(self, name, endpoint, api_key, model):
        """Register an LLM provider."""
        self.providers.append({
            "name": name,
            "endpoint": endpoint,
            "api_key": api_key,
            "model": model,
        })
        self.stats[name] = {"calls": 0, "errors": 0, "total_ms": 0}

    def chat(self, messages, max_tokens=1000):
        """Send chat completion, try each provider until one succeeds."""
        last_error = None
        for provider in self.providers:
            start = time.time()
            try:
                result = self._call(provider, messages, max_tokens)
                elapsed = int((time.time() - start) * 1000)
                self.stats[provider["name"]]["calls"] += 1
                self.stats[provider["name"]]["total_ms"] += elapsed
                return {
                    "provider": provider["name"],
                    "response": result,
                    "latency_ms": elapsed,
                }
            except Exception as e:
                self.stats[provider["name"]]["errors"] += 1
                last_error = e
                continue

        raise RuntimeError(f"All providers failed. Last error: {last_error}")

    def _call(self, provider, messages, max_tokens):
        """Make HTTP request to provider's chat endpoint."""
        headers = {"Authorization": f"Bearer {provider['api_key']}"}
        payload = {
            "model": provider["model"],
            "messages": messages,
            "max_tokens": max_tokens,
        }
        with httpx.Client(timeout=60.0) as client:
            r = client.post(
                f"{provider['endpoint']}/chat/completions",
                headers=headers,
                json=payload,
            )
            r.raise_for_status()
            data = r.json()
            return data["choices"][0]["message"]["content"]

    def get_stats(self):
        """Return usage statistics per provider."""
        return self.stats


if __name__ == "__main__":
    router = AIRouter()
    router.add_provider(
        "openai",
        "https://api.openai.com/v1",
        os.getenv("OPENAI_KEY", ""),
        "gpt-4o-mini",
    )
    router.add_provider(
        "mimo",
        "https://token-plan-sgp.xiaomimimo.com/v1",
        os.getenv("MIMO_KEY", ""),
        "mimo-v2.5-pro",
    )

    result = router.chat([{"role": "user", "content": "Hello"}])
    print(f"Provider: {result['provider']}")
    print(f"Response: {result['response']}")
    print(f"Stats: {router.get_stats()}")
