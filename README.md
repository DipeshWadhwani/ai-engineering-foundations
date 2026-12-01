# AI Engineering Foundations

First-principles Python fundamentals, raw-math algorithm implementations, and core AI/ML systems built from scratch.

This repository documents my end-to-end engineering work following the [AI Engineering from Scratch](https://aiengineeringfromscratch.com/) curriculum—building core algorithms, neural network components, tokenizers, and agent loops in pure Python before scaling up to production frameworks.

---

## Repository Structure

```text
ai-engineering-foundations/
├── phase-00-dev-environment/     # Environment setup, CLI workflows, and Python tooling
├── phase-01-math-foundations/    # Linear algebra, calculus, and probability from scratch
├── phase-02-python-core/         # Data structures, OOP, vectorization, and NumPy/Pandas labs
├── phase-03-classical-ml/        # Regression, classification, and optimization algorithms
├── phase-04-neural-networks/     # Backpropagation, loss functions, and MLP from raw math
├── phase-10-llm-from-scratch/    # Tokenizers, embeddings, self-attention, and GPT architecture
├── phase-14-ai-agents/           # ReAct loops, tool calling, memory, and verification harnesses
└── requirements.txt              # Project dependencies
```

---

## Core Engineering Approach

Every module in this repository follows a 4-step implementation pattern:
1. **Identify the Problem:** Define the concrete computational or system limitation.
2. **Build from Scratch:** Implement the algorithm or loop using raw math and standard library Python (no black-box wrappers).
3. **Production Translation:** Compare and benchmark the raw implementation against industry tools (NumPy, PyTorch, Agent SDKs).
4. **Verify & Test:** Write clean unit tests and documentation to validate behavior.

---

## Tech Stack

* **Primary Language:** Python 3.x
* **Core Libraries:** NumPy, Pandas, PyTorch, Matplotlib
* **Developer Tools:** Git, VS Code, Terminal / CLI Agents

---

## Curriculum Progress

- [x] **Phase 00:** Development Environment & Repository Architecture
- [ ] **Phase 01:** Linear Algebra & Math Intuition
- [ ] **Phase 02–09:** Core ML & Deep Learning Foundations
- [ ] **Phase 10–13:** Tokenizers, Attention & LLM Internals
- [ ] **Phase 14–20:** Agent Loops, Retrieval, Verification & Serving

---

## Local Setup

```bash
# Clone the repository
git clone https://github.com
cd ai-engineering-foundations

# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

## Notes
* Standalone deployed applications and full-stack AI projects built on top of these foundations are maintained in separate repositories on my profile.

