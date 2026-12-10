# Contributing

Thanks for helping improve BillProof. The project began as a Drexathon 2026 entry and is now maintained as post-hackathon work.

## Development setup

Requirements: Python 3.12 and [uv](https://docs.astral.sh/uv/).

```bash
uv venv .venv --python 3.12
uv pip install -r requirements.txt
cp .env.example .env
```

Run the tests before opening a pull request:

```bash
.venv/bin/pytest -q
```

The demo UI does not require API keys:

```bash
scripts/serve.sh
```

Then open <http://127.0.0.1:8000>.

## Project rules

- Never commit API keys, access tokens, or filled `.env` files. `.env.example` must contain names and non-secret defaults only.
- Do not commit real patient paperwork or personal health information. Use synthetic or already approved fixture data.
- Keep benchmark claims traceable to recorded files. Do not invent results or update result tables without the supporting data and reproduction command.
- Demo mode replays recorded results; fixture or mock output must remain labelled simulated.
- Code, not a model, must compute dollar amounts and apply published billing or coverage rules.
- Letters are drafts for human review. Do not present generated text as medical or legal advice.

## Changes and pull requests

- Keep changes focused and explain any data or metric regeneration in the pull request.
- Update documentation when behavior, setup, environment variables, or reproduction commands change.
- Run `.venv/bin/pytest -q` and include the result in the pull request.
- Large generated files should not be committed unless they are required fixtures or evidence for documented results.

## Data and licensing

Third-party datasets keep their own licences; see [docs/METHODS.md](docs/METHODS.md) and the notes under `data/real/`. New data needs a source and licence note. By contributing, you agree that your code contributions are provided under the repository's [MIT license](LICENSE).
