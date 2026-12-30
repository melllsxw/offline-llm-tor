# offline-llm-tor
Offline LLM comparative analysis and ToR.
# Offline LLM Deployment — Comparative Analysis & ToR (`H1`)

Standalone internship repository for **Task H1** (Offline LLM Deployment comparative analysis and Terms of Reference), **Dec 7–31, 2026**.

- **Intern:** Anarbaeva Asel (`I01`)
- **Mentor:** Tauheed Khan
- **Status:** Analytical sizing & ToR completed (no live GPU cluster benchmarks executed due to quota limits)

## Repository Structure

- `docs/` — ToR draft (`tor_draft.md`), governance/security notes, failure & fallback policies
- `analysis/` — Model family comparisons, runtime trade-offs (`llama.cpp`, Ollama, vLLM), `hardware_tiers.csv`
- `benchmarks/` — Evaluation matrix config (`eval_matrix.yaml`), EN/RU prompt pack, `memory_calculator.py`
- `results/` — Analytical footprint estimates (`benchmark_estimates.csv`, ~5.9–26.7 GB across `Q4_K_M` / `Q8_0`)

## Branches

- `main` — Baseline overview and consolidated ToR
- `docs/tor-spec` — Specification, security & failure-mode documents
- `analysis/hardware-models` — Hardware tiers and model/runtime comparison
- `benchmarks/eval-suite` — Evaluation config, prompts, VRAM calculator, and estimate outputs

## Notes & Limitations

- Memory footprints in `results/benchmark_estimates.csv` are analytical estimates based on weights plus KV/runtime overhead (`~1.15–1.35x` rule of thumb), not measured production throughput.
- No PII, credentials, or proprietary datasets are stored in this repository.
