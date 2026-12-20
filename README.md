# BillProof

**Insurance paperwork, checked with evidence.** BillProof reads prior-authorization packets and medical-bill packets, ties each extracted fact to a page region, applies published rules in code, and drafts a dispute or appeal for a person to review and sign.

![BillProof overview](docs/images/billproof-overview.png)

## Project status

Built at **Drexathon 2026** (Track 1, “Apex Predator: Drex vs. the Giants”) and continued as post-hackathon work. There is no hosted demo; the repository includes a frozen demo snapshot so the interface can be inspected without API keys.

BillProof is a research/demo system. It is not medical advice, legal advice, or a coverage determination. A person must review and sign every dispute or appeal.

## What it does

- Reads prior-authorization packets or bill packets containing bills, explanations of benefits, denials, and plan documents.
- Cites the page region behind extracted fields.
- Asks Drex a fixed list of typed questions, with a probability on every answer.
- Applies published AND/OR criteria, CMS unit limits, bundling edits, and fee schedules in code; models do not set dollar amounts.
- Drafts dispute and appeal letters from reviewed clauses. Quoted text in letters comes from the source documents.
- Replays recorded benchmark results in Demo mode without making model calls.

## Quick start

Requirements: Python 3.12 and [uv](https://docs.astral.sh/uv/).

```bash
uv venv .venv --python 3.12
uv pip install -r requirements.txt
cp .env.example .env
scripts/serve.sh
```

Open <http://127.0.0.1:8000>. The interface starts in **Demo** mode and replays the frozen snapshot under `src/billproof/server/static/snapshot/`; no keys or model calls are required.

For a static offline copy of the same demo snapshot:

```bash
scripts/offline_demo.sh
```

Then open <http://127.0.0.1:8795/static/index.html>.

Live mode requires the relevant API keys in `.env`. Copy [.env.example](.env.example), fill only the services you use, and open `/?mode=live` or choose **Live** in the interface. For a Live run matching the published rows, set `DREX_MODEL=drex-max-v1.1` (the adapter default is `drex-max-finance`). Key names only are documented in `.env.example`; do not commit filled values.

## How it works

A prior-authorization request follows:

```text
Browser run → NDI → Drex Search → Drex → rules code → letter
```

A bill follows:

```text
PDF packet → NDI → CMS rule checks → Drex → verdict code → letter
```

The live case view and benchmark runner call the same decision code. `MOCK_MODE` is separate from Demo mode: when a key is missing, adapters can use fixtures labelled **SIMULATED** in the UI. Fixture output is not a model answer and is not part of the published benchmark rows.

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), [docs/METHODS.md](docs/METHODS.md), and [docs/NACE_PRODUCTS.md](docs/NACE_PRODUCTS.md) for details.

## Results

These are recorded results from the hackathon build, copied from [docs/RESULTS.md](docs/RESULTS.md). The comparison model is Qwen3.8-Max called through DeepInfra.

| Set | n | Drex / BillProof system | Qwen3.8-Max | Cost per 1,000 cases | Median latency |
|---|---:|---|---|---|---|
| Prior authorization, whole case | 370 | Drex 100.0% (370/370), CI 98.97–100.00% | 95.7% (354/370), CI 93.09–97.32% | 60× cheaper ($0.0557 vs $3.32) | 17× faster (400 ms vs 6.70 s) |
| Appeals, overturn yes/no | 400 | Drex 72.3% (289/400), CI 67.67–76.41% | 70.8% (283/400), CI 66.11–74.99% | 105× cheaper ($0.00815 vs $0.856) | 12× faster (377 ms vs 4.52 s) |
| Hard bills, line verdict | 100 bills, 3,101 lines | BillProof system 96.3% (2,985/3,101), CI 95.53–96.87% | 88.9% (2,756/3,101), CI 87.72–89.93% | 113× cheaper ($0.584 vs $65.84) | 137× faster (895 ms vs 123.0 s) |

Important caveats:

- Prior authorization and appeals are Drex alone. The hard-bill row is the BillProof system and received code-computed fee, patient-responsibility, and balance facts that the recorded Qwen lane did not.
- The appeals difference is 6 of 400 and the intervals overlap; that comparison is a tie. On prior authorization the intervals do not overlap. No paired p-value for Drex against Qwen is stored.
- Wilson intervals on hard-bill lines treat lines as counted units, but lines in one bill are not independent.
- GPT-6.1 Sol ties or beats these results on accuracy: 100.0% on prior authorization, 73.5% versus Drex's 72.3% on appeals (stored paired test p=0.70), and 100.0% on hard-bill lines at higher cost. Claude Haiku 5.5 is 97.8% on hard-bill lines, also above the BillProof system.
- Strict-case accuracy is 0 for several lanes on the hard set, including the BillProof system at 0 of 100.

Full scoring definitions, cost bases, additional model lanes, and limitations are in [docs/RESULTS.md](docs/RESULTS.md) and [docs/METHODS.md](docs/METHODS.md).

## Limitations

- The published rows are recorded benchmark results, not a guarantee of performance on new insurers, documents, or datasets.
- GPT-6.1 Sol ties or beats the project on accuracy in the stored comparisons, generally at higher cost; see the caveats above.
- Live mode depends on external API keys and services. There is no hosted deployment.
- A fresh prior-authorization model call needs the criteria-gym source parquet, which is not redistributed here.
- Seven raw per-case JSONL files cited for some latency or cost medians are not committed; accuracy scores can be rescored, but rebuilding the hub cannot reproduce every latency or cost aggregate. See [docs/REPRODUCE.md](docs/REPRODUCE.md).
- Output is administrative drafting support only: not medical advice, legal advice, or a coverage determination. A person must review and sign every letter.

## Tests and reproduction

Run the test suite:

```bash
.venv/bin/pytest -q
```

Rebuild the results hub and results document from recorded files:

```bash
PYTHONPATH=src .venv/bin/python scripts/g_build_results.py
```

That command overwrites `docs/RESULTS.md`. Rescoring recorded answers does not make a new model call; fresh model runs require the corresponding keys and write new JSONL files under `data/runs/`. Full commands are in [docs/REPRODUCE.md](docs/REPRODUCE.md).

A fresh prior-authorization model call needs `data/raw/criteria_gym/development.parquet`, which is not redistributed here and has no dataset URL stored in this repository. Recorded-answer rescoring does not need that file.

## Repository layout

```text
src/billproof/       application, adapters, rules, benchmarks, server, and UI
scripts/             fetch, generate, benchmark, serve, and reproduction commands
data/                CMS tables, synthetic cases, recorded runs, demo evidence, metrics
docs/                architecture, methods, results, reproduction, hackathon materials
tests/               pytest suite
```

## Hackathon materials

- [Hackathon submission notes](docs/hackathon-submission.md)
- [Presentation PDF](docs/presentation/BillProof_Drexathon_2026.pdf)
- [Presentation PPTX](docs/presentation/BillProof_Drexathon_2026.pptx)
- [Slide images](docs/presentation/slides/)
- [Archived offline walkthrough and original deck](docs/hackathon-submission.md#earlier-versions)

## Data and credits

- **criteria-gym `policy_checklist`** (Hammer Labs): published Medicaid prior-authorization criteria with synthetic patient facts. The licence is not declared and no dataset URL is stored here. This repository redistributes scores and five demo cases, not the source parquet.
- **[Persius/imr-appeals](https://huggingface.co/datasets/Persius/imr-appeals)**, CC-BY-SA-4.0, © Persius / TPAFS. Credit Persius and the California Department of Managed Health Care.
- **California DMHC open-data CSV** for `data/real/`; see [data/real/LICENSE_NOTE.md](data/real/LICENSE_NOTE.md) and [data/real/SOURCES.md](data/real/SOURCES.md).
- **CMS** Medically Unlikely Edits, Medicaid NCCI procedure-to-procedure edits, and Physician Fee Schedule data. US government works, public domain.
- **Synthetic bills**, including the hard set, generated by this repository.

Third-party data keeps its own licence. Details are in [docs/METHODS.md](docs/METHODS.md).

## Contributing, security, and license

- [Contributing guide](CONTRIBUTING.md)
- [Security policy](SECURITY.md)
- Code license: [MIT](LICENSE), copyright 2026 Aldridge Fonseca and Gitika Rath

## Team

Aldridge Fonseca and Gitika Rath. Built on Nace AI products during Drexathon 2026; not an official Nace product.
