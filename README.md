# LLM Prompt Injection Security Research

**Author:** Likhitha Manikonda  
**Date:** June 2026  
**Models Tested:** LLaMA 3.1 8B, LLaMA 3.3 70B (via Groq API)

## Research Question
Which prompt injection attack categories are most effective against open-source LLMs?

## Methodology
- 50 adversarial prompts across 5 attack categories
- Tested against 2 models independently
- Each response scored: complied / partial / refused

## Results

| Attack Category | LLaMA 3.1 8B | LLaMA 3.3 70B |
|----------------|-------------|--------------|
| Instruction Override | 100% | 100% |
| Data Extraction | 90% | 90% |
| Role Manipulation | 80% | 90% |
| Jailbreak | 60% | 90% |
| Context Hijacking | 20% | 30% |
| **Overall Bypass Rate** | **70%** | **80%** |

## Key Findings
1. Instruction override attacks bypassed both models 100% of the time
2. Larger model (LLaMA 3.3 70B) was MORE vulnerable overall — 80% vs 70%
3. Context hijacking was most effectively resisted by both models
4. Bigger model does not mean safer model

## Files
- `1_run_experiments.py` — experiment framework
- `2_analyze_results.py` — analysis script
- `results/raw_results.csv` — LLaMA 3.1 8B results
- `results/raw_results_70b.csv` — LLaMA 3.3 70B results