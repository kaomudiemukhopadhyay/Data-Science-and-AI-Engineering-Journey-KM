# Development Environment

[Repository Overview](../README.md) · [Getting Started](../GETTING_STARTED.md) · [Technologies](../TECHNOLOGIES.md) · [Security](../SECURITY.md)

---

## 1. Purpose

This directory contains development environment guidance and verification tools supporting reproducible programming, data science and AI engineering implementations.

The environment will evolve according to the requirements of each learning level.

---

## 2. Environment Principles

- Use supported software versions.
- Maintain isolated project dependencies.
- Install only necessary packages.
- Record actual software versions.
- Protect credentials and sensitive information.
- Verify implementations in their intended environments.
- Document compatibility requirements and limitations.

---

## 3. Initial Environment Requirements

| Component | Initial Selection |
| :--- | :--- |
| Programming language | Python 3 |
| Suggested compatibility baseline | Python 3.12 |
| Dependency isolation | Python virtual environment |
| Package management | pip |
| Version control | Git |
| Source code editor | Learner's preferred editor |
| External Python libraries | Not required initially |
| GPU | Not required initially |
| Cloud services | Optional when justified |

The suggested Python baseline may change according to actual dependency compatibility and support requirements.

---

## 4. Environment Verification Script

The file [check_environment.py](check_environment.py) provides a basic Python environment readiness check.

It reports:

- Python version.
- Python implementation.
- Operating system.
- Virtual environment detection.
- Successful Python execution.

The script uses only Python standard library modules.

It does not install dependencies, modify configuration, access external services or print personal filesystem paths.

---

## 5. Understanding the Standard Library

| Module | Purpose |
| :--- | :--- |
| `platform` | Retrieve information about the Python runtime and operating system |
| `sys` | Access Python interpreter and runtime environment information |

No additional package installation is required for this script.

---

## 6. Running the Environment Check

Run these commands from the local repository root.

### Windows — PowerShell

Create a virtual environment if one does not already exist:

```powershell
python -m venv .venv
```

Run the verification script:

```powershell
.\.venv\Scripts\python.exe environment\check_environment.py
```

### macOS or Linux

Create a virtual environment:

```bash
python3 -m venv .venv
```

Run the verification script:

```bash
.venv/bin/python environment/check_environment.py
```

### With an Active Python Environment

```bash
python environment/check_environment.py
```

---

## 7. Expected Output

The following is an illustrative example rather than an actual recorded execution result.

```text
==================================================
DATA SCIENCE AND AI ENGINEERING
Development Environment Check
==================================================
Python version: 3.12.x
Python implementation: CPython
Operating system: Windows
Virtual environment: Detected
Python execution: Successful
==================================================
```

Actual values depend on the selected development environment.

Successful execution confirms that the script runs in that environment.

It does not guarantee compatibility with every future dependency.

---

## 8. Environment Record

| Item | Recorded Value |
| :--- | :--- |
| Date verified | Pending |
| Operating system | Pending |
| Python version | Pending |
| Python implementation | Pending |
| Git version | Pending |
| Virtual environment | Pending |
| External dependencies | Not required for initial verification |
| Execution result | Pending |

Update this record after actual execution and verification.

---

## 9. Progressive Dependency Introduction

| Learning Area | Possible Dependencies |
| :--- | :--- |
| Programming | Python standard library |
| Mathematics | NumPy, SciPy |
| Data analytics | pandas, Matplotlib |
| SQL and databases | Appropriate database drivers |
| Machine learning | scikit-learn |
| Deep learning | PyTorch or another suitable framework |
| NLP | NLTK, spaCy |
| Transformers and LLMs | Transformers and supporting libraries |
| RAG | Embedding models and retrieval libraries |
| Context engineering | Appropriate persistence and memory components |
| Agentic AI | Workflow and agent frameworks |
| Software engineering | API and persistence libraries |
| Distributed systems | Messaging and execution infrastructure |
| MLOps and LLMOps | Experiment tracking and observability tools |

These are possible future technology choices rather than installed dependencies.

Every technology should be selected according to its purpose and practical requirements.

---

## 10. Dependency Version Management

- Record required packages and compatible versions.
- Introduce dependency files when external packages are needed.
- Review dependency security and licensing.
- Avoid unnecessary packages.
- Preserve reproducible environment configurations.
- Do not upload virtual environment directories.

---

## 11. Environment Readiness Checklist

- [ ] Python installation verified.
- [ ] Git installation verified, where applicable.
- [ ] Repository obtained locally.
- [ ] Virtual environment prepared.
- [ ] Environment verification script executed.
- [ ] Actual output reviewed.
- [ ] Software versions recorded.
- [ ] Security and privacy requirements reviewed.
- [ ] Environment limitations documented.

---

## 12. Current Status

The initial environment verification script has been provided.

Actual execution and validation must be performed in the learner's selected environment.

Advanced dependencies will be introduced progressively during the learning path.

---

## Official References

- [Python Downloads](https://www.python.org/downloads/)
- [Python Virtual Environments](https://docs.python.org/3/library/venv.html)
- [Git Downloads](https://git-scm.com/downloads/)
- [Visual Studio Code Python Tutorial](https://code.visualstudio.com/docs/python/python-tutorial)

---

**Understand the Requirement · Select the Technology · Verify the Environment**
