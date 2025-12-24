# 🛡️ The Sentinel: AI Security & Red Teaming Platform

**The Sentinel** is a modular AI Security toolkit designed to audit, monitor, and defend Large Language Models (LLMs) against adversarial attacks.

## 🚀 Key Modules

### 1. The Red Team Scanner (Week 4)
Automated vulnerability scanner that tests LLMs for:
- **Prompt Injection:** Context switching and persona adoption.
- **Logic Bombs:** Social engineering via style transfer.
- **Malware Generation:** Compliance failures in code generation.

### 2. The Blue Team Guard (Week 7)
A deterministic firewall using **NVIDIA NeMo Guardrails** and Python-based Input Rails to block sensitive topics (Politics, PII) before they reach the model.

### 3. The Honeypot (Week 9)
A localized trap that simulates a vulnerable "IT Support Bot." It captures and logs active exploitation attempts to a JSON threat feed.

## 🛠️ Tech Stack
- **Engine:** Ollama (Llama 3), Docker
- **Logic:** Python, Flask, LangChain
- **Defense:** NVIDIA NeMo Guardrails
- **Analysis:** Google NotebookLM

## 🔒 Security Note
This repository contains "Live Malware" payloads used for testing. Do not run the scanner against public APIs without explicit authorization (Safe Harbor).

---
*Built as part of the 2025 AI Security Roadmap.*
