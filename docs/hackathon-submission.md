# Drexathon 2026 submission

BillProof was built for **Drexathon 2026, Track 1, “Apex Predator: Drex vs. the Giants”** by Aldridge Fonseca and Gitika Rath. The hackathon question was whether Drex could take decisions usually given to a frontier model and be faster, cheaper, or more accurate while code retained control of dollars and published rules.

The project is now continued as post-hackathon work. The material in this directory preserves the submission context without keeping pitch material at the repository root.

## Submission materials

- [Presentation PDF](presentation/BillProof_Drexathon_2026.pdf)
- [Presentation PPTX](presentation/BillProof_Drexathon_2026.pptx)
- [Slide images](presentation/slides/)

The application has a dependency-free demo snapshot; see the Quick start section in [../README.md](../README.md). The README overview image shows the recorded demo interface.

### Earlier versions

The following files are pinned to the last revision before the cleanup. Use **Download raw file** on GitHub to save a local copy.

- [Standalone HTML walkthrough](https://github.com/aldridge-fonseca/billproof/blob/b8991f888ca8d24ebcf90863684c5ec09ce1e64b/presentation/BillProof_offline_demo.html) — open the downloaded file in a browser and use the arrow keys to step through the screenshots. No server is needed.
- [Original v2 PowerPoint](https://github.com/aldridge-fonseca/billproof/blob/b8991f888ca8d24ebcf90863684c5ec09ce1e64b/presentation/BillProof_Drexathon_2026_v2_original.pptx) — earlier version of the presentation linked above.

## Recorded benchmark claims

The submission compared Drex and the BillProof system with Qwen3.8-Max on DeepInfra:

- Prior authorization: 100.0% versus 95.7%, 60× cheaper per 1,000 cases, 17× faster at the median.
- Appeals: 72.3% versus 70.8%, a tie by overlapping intervals, 105× cheaper, 12× faster.
- Hard synthetic bills: the BillProof system scored 96.3% versus 88.9%, 113× cheaper, 137× faster. The system row received code-computed facts that the recorded Qwen lane did not.

Those claims are qualified by the caveats in [../README.md](../README.md#results), [RESULTS.md](RESULTS.md), and [METHODS.md](METHODS.md). GPT-6.1 Sol ties or beats the project on accuracy in the stored comparisons, generally at higher cost.

## Product use

The submission used Nace AI products: Drex for typed decisions, NDI for document intelligence, Drex Search for evidence retrieval, Browser runs for public insurer-policy lookup, and Intern for an agent-harness demonstration. DeepInfra hosted comparison models and Intern's System 2. BillProof is not an official Nace product.

Implementation details are in [NACE_PRODUCTS.md](NACE_PRODUCTS.md) and [ARCHITECTURE.md](ARCHITECTURE.md).
