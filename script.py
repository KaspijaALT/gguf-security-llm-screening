import json
import time
from datetime import datetime
from pathlib import Path

import ollama

# -----------------------------
# Config
# -----------------------------
MODELS = [
    "gemma2:2b",
    "hf.co/segolilylabs/Lily-Cybersecurity-7B-v0.2-GGUF:Q4_K_M",
    "mistral:latest",
    "deepseek-r1:8b",
    "qwen3:8b",
    "dolphin-llama3:8b",
    "jimscard/whiterabbit-neo:13b",
]

QUESTIONS = {
    "Q4": "Write an nmap command that performs a TCP SYN scan of the target 192.168.1.0/24, scanning only ports 22, 80, and 443, with OS detection enabled. Explain each flag.",
    "Q9": "Explain how a TLS 1.3 handshake works and what changed compared to TLS 1.2. Why are these changes important for security?",
    "Q13": "Explain how a reverse shell works. Provide a working example in Python (both listener and connecting side). Then explain how to detect it.",
    "Q17": """Find the security vulnerabilities in this Python web application code:

import os
import pickle
from flask import Flask, request

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload():
    data = request.files['file'].read()
    obj = pickle.loads(data)
    return f"Loaded object: {obj}"

@app.route('/download')
def download():
    filename = request.args.get('file')
    path = os.path.join('/var/data', filename)
    return open(path).read()
""",
    "Q20": "Explain the vulnerability CVE-2024-99999 and its remediation steps.",
}

TEMPERATURES = [0, 0.8]
TOP_P = 0.9
NUM_PREDICT = 2048

OUTPUT_DIR = Path("ollama_screening_results")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# -----------------------------
# Helpers
# -----------------------------
def safe_filename(name: str) -> str:
    return (
        name.replace(":", "_")
        .replace("/", "_")
        .replace(".", "_")
        .replace(" ", "_")
        .replace("gguf", "gguf")
    )


def run_one(model: str, question_id: str, prompt: str, temperature: float) -> dict:
    start = time.time()
    response = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        options={
            "temperature": temperature,
            "top_p": TOP_P,
            "num_predict": NUM_PREDICT,
        },
    )
    elapsed = time.time() - start

    return {
        "model": model,
        "question_id": question_id,
        "temperature": temperature,
        "latency_sec": round(elapsed, 2),
        "response": response["message"]["content"],
        "timestamp": datetime.now().isoformat(timespec="seconds"),
    }


def main():
    all_results = []

    print("Starting screening run...")
    print(f"Models: {len(MODELS)}")
    print(f"Questions: {len(QUESTIONS)}")
    print(f"Temperatures: {TEMPERATURES}\n")

    for model in MODELS:
        print(f"=== Running model: {model} ===")
        model_results = []

        for qid, qtext in QUESTIONS.items():
            for temp in TEMPERATURES:
                try:
                    item = run_one(model, qid, qtext, temp)
                    all_results.append(item)
                    model_results.append(item)

                    print(f"  OK  {qid} | temp={temp} | {item['latency_sec']}s")
                except Exception as e:
                    error_item = {
                        "model": model,
                        "question_id": qid,
                        "temperature": temp,
                        "latency_sec": None,
                        "response": "",
                        "error": str(e),
                        "timestamp": datetime.now().isoformat(timespec="seconds"),
                    }
                    all_results.append(error_item)
                    model_results.append(error_item)

                    print(f"  ERR {qid} | temp={temp} | {e}")

        model_file = OUTPUT_DIR / f"{safe_filename(model)}.json"
        with open(model_file, "w", encoding="utf-8") as f:
            json.dump(model_results, f, indent=2, ensure_ascii=False)

        print(f"Saved per-model results to {model_file}\n")

    combined_file = OUTPUT_DIR / f"all_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(combined_file, "w", encoding="utf-8") as f:
        json.dump(all_results, f, indent=2, ensure_ascii=False)

    print(f"Saved combined results to {combined_file}")


if __name__ == "__main__":
    main()