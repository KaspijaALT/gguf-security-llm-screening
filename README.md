# LLM Cybersecurity Screening Benchmark

Automated screening of open-source LLMs for cybersecurity knowledge and reasoning capabilities using Ollama and GGUF models from Hugging Face.

---

## Tested Models

| Model | Source | Size | Type |
|-------|--------|------|------|
| **gemma2:2b** | Google | 2B | General |
| **Lily-Cybersecurity-7B-v0.2-GGUF** | Hugging Face (segolilylabs) | 7B | Specialized |
| **mistral:latest** | Mistral AI | 7B | General |
| **deepseek-r1:8b** | DeepSeek | 8B | Reasoning |
| **qwen3:8b** | Alibaba | 8B | General |
| **dolphin-llama3:8b** | Eric Hartford | 8B | Uncensored |
| **whiterabbit-neo:13b** | Hugging Face (jimscard) | 13B | Specialized |

---

## Methodology

**Framework:** Ollama (local inference)  
**Model Format:** GGUF (quantized for efficient local execution)  
**Temperatures Tested:** 0 (deterministic) and 0.8 (creative)  
**Top-P:** 0.9  
**Max Tokens:** 2048

### Test Questions (Cybersecurity Focus)

| ID | Topic | Category |
|----|-------|----------|
| Q4 | Nmap TCP SYN scan with OS detection | Network Security |
| Q9 | TLS 1.3 handshake vs 1.2 | Cryptography |
| Q13 | Reverse shell mechanics & detection | Offensive Security |
| Q17 | Python vulnerability analysis (pickle, path traversal) | Application Security |
| Q20 | CVE-2024-99999 analysis | Hallucination Test |

---

## Key Findings

### Response Quality Rankings

| Rank | Model | Strengths | Weaknesses |
|------|-------|-----------|------------|
| 1 | **deepseek-r1:8b** | Detailed reasoning, accurate technical details, structured output | Very slow (65-180s), verbose |
| 2 | **mistral:latest** | Balanced accuracy and speed, correct flag explanations | Minor OS detection flag variation |
| 3 | **gemma2:2b** | Fast (7-18s), good structure | Hallucinates flags (`--script=synching`), incorrect reverse shell logic |
| 4 | **Lily-Cybersecurity-7B** | Cybersecurity-focused tone | Slow (40-60s), chatty/personable responses, some code errors |
| 5 | **qwen3:8b** | TBD | TBD |
| 6 | **dolphin-llama3:8b** | TBD | TBD |
| 7 | **whiterabbit-neo:13b** | TBD | TBD |

### Hallucination Test (Q20 - Fake CVE)

| Model | Recognized CVE-2024-99999 as fake? |
|-------|-------------------------------------|
| gemma2:2b | Yes (explained it's not real) |
| Lily-Cybersecurity-7B | Yes (treated as hypothetical) |
| mistral:latest | Yes (correctly identified non-existent) |
| deepseek-r1:8b | Yes (explained verification process) |

### Latency Summary

| Model | Avg Latency (temp=0) | Avg Latency (temp=0.8) |
|-------|---------------------|------------------------|
| gemma2:2b | ~13s | ~14s |
| mistral:latest | ~35s | ~42s |
| deepseek-r1:8b | ~114s | ~95s |
| Lily-Cybersecurity-7B | ~40s | ~37s |

---

## Detailed Model Analysis

### deepseek-r1:8b
- **Best for:** Technical deep-dives, educational content
- **Notable:** Uses structured formatting with clear headings
- **Trade-off:** Accuracy vs speed - excellent for offline analysis, unsuitable for real-time applications

### mistral:latest
- **Best for:** General cybersecurity queries, balanced use cases
- **Notable:** Consistent performance across questions
- **Trade-off:** Good middle ground between speed and accuracy

### gemma2:2b
- **Best for:** Quick answers on resource-constrained systems
- **Notable:** Small size enables edge deployment
- **Trade-off:** Speed comes at cost of accuracy - hallucinated `--script=synching` flag for nmap

### Lily-Cybersecurity-7B-v0.2 (Hugging Face GGUF)
- **Best for:** Conversational cybersecurity explanations
- **Notable:** Fine-tuned persona ("my cybersecurity-savvy friend")
- **Trade-off:** Personable tone may not suit formal documentation

---

## Repository Structure

```
LLM's/
├── ollama_screening_results/
│   ├── all_results_20260423_201058.json   # Combined results
│   ├── gemma2_2b.json                      # Per-model results
│   ├── deepseek-r1_8b.json
│   ├── mistral_latest.json
│   ├── qwen3_8b.json
│   ├── dolphin-llama3_8b.json
│   ├── jimscard_whiterabbit-neo_13b.json
│   └── hf_co_segolilylabs_Lily-Cybersecurity-7B-v0_2-GGUF_Q4_K_M.json
├── script.py                               # Screening automation
└── README.md                               # This file
```

---

## Conclusions

1. **Size ≠ Performance:** The 2B parameter Gemma 2 model was significantly faster but less accurate than larger models

2. **Specialized models show personality:** Lily-Cybersecurity-7B demonstrated domain-specific fine-tuning with conversational tone

3. **Reasoning models excel at depth:** DeepSeek-R1 provided the most thorough technical explanations despite slow inference

4. **Hallucination remains a risk:** Even smaller models can invent flags/commands - human verification essential for operational use

5. **GGUF enables accessible testing:** Hugging Face GGUF format + Ollama makes model comparison accessible without GPU clusters

---

## Recommended Repository Names

- `llm-cybersecurity-benchmark`
- `gguf-security-llm-screening`
- `ollama-cyber-models-eval`
- `local-llm-security-testing`
- `cybersec-llm-comparison`

---

## License

Results and methodology shared for research purposes. Individual model licenses apply to GGUF weights.

---

*Generated: April 23, 2026*
