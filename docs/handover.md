# Handover note (H1)

## Done
ToR v1.0 draft, governance and failure-mode policies, model/runtime comparison, hardware tiers, memory calculator, evaluation config, EN/RU prompt pack.

## How to run
1. `conda env create -f environment.yml`
2. `conda activate offline-llm-tor`
3. `python benchmarks/memory_calculator.py`

## Limitations
No live model runs: TTFT, tokens/sec, peak memory and refusal accuracy are not measured.

## Next steps
Run the prompt pack on the pilot model, record results/benchmark_v1.csv, then confirm or change ADR 001.
