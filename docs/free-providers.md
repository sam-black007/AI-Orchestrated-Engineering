# Running it free: local & no-cost providers

You do **not** need a paid API key to use this framework. Pick a route,
configure it the same way (`docs/configuration.md`), and every agent/command
here works unchanged. Prices and free tiers change — always confirm current
terms on the provider's own site before relying on them.

## Option A — Fully local, no key at all: Ollama

Runs models on your own machine. No account, no key, no per-token cost.

1. Install [Ollama](https://ollama.com) and pull a model, e.g. `ollama pull llama3.1`
   (pick a size your machine can run comfortably).
2. Add an OpenAI-compatible provider pointing at it in your `opencode.json`:

```json
"ollama-local": {
  "name": "Ollama (local, no key)",
  "package": "@ai-sdk/openai-compatible",
  "settings": {
    "baseURL": "http://localhost:11434/v1",
    "apiKey": "ollama"
  },
  "models": {
    "llama3.1": { "name": "Llama 3.1 (local)" }
  }
}
```

The `apiKey` value above is a dummy the local server ignores — it is **not**
a secret. Local models are weaker than frontier cloud models: great for
drafting, small edits, and learning the workflow; expect to review more.

## Option B — Free-tier cloud models

Several providers offer free tiers or explicitly free model variants
(sign-up + your own key required, costs $0 while you stay in tier):

- **OpenRouter** — offers free model variants (ids often suffixed `:free`);
  one key, many models: <https://openrouter.ai>
- **Provider free tiers** — major labs periodically publish free tiers
  (rate-limited). Check the provider's pricing page for current terms.
- **OpenCode's own free models** — where available in your OpenCode build,
  they need no separate key at all. Check `opencode models` in your version.

Configure exactly as in `docs/configuration.md`: set `AIE_API_KEY` to **your
own** key from the provider dashboard, and point `baseURL`/`models` at the
free model ids you selected. Never commit the key.

## Option C — Mix free + paid per agent (recommended when you scale)

Pin strong/paid models only where quality matters, free/local elsewhere:

```markdown
# in an agent file, e.g. opencode/agents/tester.md
model: your-provider/your-cheap-or-free-model
```

Typical split: Master Orchestrator + Code Reviewer on your best model;
explorers, testers, and drafters on free/local models. Quality where it
counts, near-zero cost everywhere else.

## Honest limits of free routes

- Rate limits and smaller context windows are common on free tiers.
- Local models need RAM/VRAM headroom and are slower on CPU-only machines.
- Free model ids get retired/renamed by providers — if an agent errors with
  "model not found", update the id in your local `opencode.json` (yours,
  never committed) and re-run `python scripts/validation/doctor.py`.
