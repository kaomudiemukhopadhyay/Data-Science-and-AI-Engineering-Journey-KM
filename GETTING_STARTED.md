<div align="center">

<img src="assets/learning-path-banner.svg" alt="Data Science and AI Engineering Learning Path" width="100%">

# Getting Started

### A Practical Entry Guide for Data Science and AI Engineering Learners

| Learning Levels | Learning Days | Daily Commitment | Planned Hours |
| :---: | :---: | :---: | :---: |
| 22 | 666 | 3 Hours | 1,998 |

**Start with Fundamentals · Build Understanding · Progress Through Practice**

**What · Why · When · Where · Which · How**

</div>

---

[Overview](README.md) · [Syllabus](SYLLABUS.md) · [Roadmap](ROADMAP.md) · [Prerequisites](PREREQUISITES.md) · [Learning Methodology](LEARNING_METHODOLOGY.md) · [Resources](RESOURCES.md) · [Progress](PROGRESS.md)

---

## 1. Who Can Follow This Learning Path?

This learning path is designed for anyone interested in developing knowledge and practical capabilities in Data Science and AI Engineering.

It may be suitable for:

- Beginners learning programming.
- Students and graduates.
- Working professionals.
- Data analysts and business analysts.
- Software developers.
- Aspiring data scientists.
- Machine learning engineers.
- AI engineers.
- Researchers.
- Independent learners.

Previous professional experience or advanced academic qualifications are not required to begin the foundational levels.

Learners should progress according to their understanding, available time and demonstrated readiness.

---

## 2. Where to Begin

| Step | Document | Purpose |
| :---: | :--- | :--- |
| 01 | [README.md](README.md) | Understand the learning path |
| 02 | [PREREQUISITES.md](PREREQUISITES.md) | Identify foundational requirements |
| 03 | [SYLLABUS.md](SYLLABUS.md) | Understand the complete technical curriculum |
| 04 | [ROADMAP.md](ROADMAP.md) | Review the day-wise learning sequence |
| 05 | [LEARNING_METHODOLOGY.md](LEARNING_METHODOLOGY.md) | Understand the learning approach |
| 06 | [TECHNOLOGIES.md](TECHNOLOGIES.md) | Understand technology selection |
| 07 | [RESOURCES.md](RESOURCES.md) | Identify suitable learning materials |
| 08 | [PROGRESS.md](PROGRESS.md) | Record learning evidence |

After reviewing the foundational requirements, begin Level 01, Day 001.

---

## 3. Learning Environment Options

| Environment | Suitable For |
| :--- | :--- |
| Local development | Programming, testing, software engineering and infrastructure learning |
| Google Colab | Notebook-based learning and selected AI experiments |
| Jupyter Notebook | Interactive analytics, mathematics and experimentation |
| Browser-based tools | Initial exercises when local installation is unavailable |

Local development is recommended for gradually developing software engineering skills.

Notebook-based environments can supplement local development when computational resources are limited.

---

## 4. Initial Hardware Requirements

| Component | Initial Requirements |
| :--- | :--- |
| Computer | Desktop or laptop capable of running Python |
| Operating system | Windows, macOS or Linux |
| Memory | 4 GB may be sufficient for basic exercises; 8 GB or more is preferable |
| Storage | Sufficient free space for development tools and learning files |
| Internet | Required for downloading tools and accessing online resources |
| GPU | Not required for foundational programming or mathematics |

Advanced AI experiments may require additional memory, storage, GPU resources or alternative computational environments.

Do not purchase specialised hardware before evaluating the actual requirements of the planned implementation.

---

## 5. Initial Software Requirements

| Tool | Purpose | Requirement |
| :--- | :--- | :--- |
| Python | Programming and computational problem-solving | Required for local learning |
| Git | Version control | Recommended |
| Visual Studio Code or another editor | Source code development | Recommended |
| GitHub | Repository hosting and collaboration | Recommended |
| Jupyter | Interactive experimentation | Optional initially |
| Google Colab | Browser-based notebook execution | Optional |

Official download links:

- [Python](https://www.python.org/downloads/)
- [Git](https://git-scm.com/downloads/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Project Jupyter](https://jupyter.org/)
- [Google Colab](https://colab.research.google.com/)

Install software only from trusted sources.

---

## 6. Understanding the Initial Tools

| Question | Explanation |
| :--- | :--- |
| What? | Python, Git, a code editor and a development environment |
| Why? | To write, execute, organise and maintain source code |
| When? | At the beginning of Level 01 |
| Where? | Local development or an appropriate notebook environment |
| Which? | Select tools compatible with the operating system and requirements |
| How? | Install, verify, configure and test each selected tool |

---

## 7. Python Installation

Install a supported Python 3 version using the official Python website.

Python 3.12 is a reasonable initial compatibility baseline for this learning path, subject to dependency requirements and future version reviews.

Other supported Python versions may also be suitable.

Do not install multiple Python versions unnecessarily.

### Verify Python on Windows

Open PowerShell or Command Prompt:

```powershell
python --version
```

If the Python launcher is available:

```powershell
py --version
```

### Verify Python on macOS or Linux

Open a terminal:

```bash
python3 --version
```

### Expected Result

The command should display the installed Python version.

Example:

```text
Python 3.12.x
```

The actual version may differ.

If Python is not recognised, review the installation instructions and operating system PATH configuration.

---

## 8. Git Installation and Verification

Install Git from the official website.

Verify the installation:

```bash
git --version
```

Expected output:

```text
git version x.y.z
```

The actual version depends on the installed release.

Git installation is separate from creating a GitHub account.

---

## 9. Code Editor Setup

Install Visual Studio Code or another suitable code editor.

For Visual Studio Code:

1. Open the editor.
2. Install the official Python extension if required.
3. Open the learning repository folder.
4. Select the intended Python interpreter.
5. Open the integrated terminal.
6. Verify the selected Python environment.

Official guide:

[Getting Started with Python in Visual Studio Code](https://code.visualstudio.com/docs/python/python-tutorial)

---

## 10. Obtain the Learning Repository

### Option A — Read Online

Open the repository directly:

[Data Science and AI Engineering Learning Journey](https://github.com/kaomudiemukhopadhyay/Data-Science-and-AI-Engineering-Journey-KM)

This option is suitable for reviewing documentation and learning objectives.

### Option B — Clone the Repository

Choose a suitable local directory for learning projects.

Run:

```bash
git clone https://github.com/kaomudiemukhopadhyay/Data-Science-and-AI-Engineering-Journey-KM.git
```

Move into the cloned repository:

```bash
cd Data-Science-and-AI-Engineering-Journey-KM
```

This creates a local working copy.

### Option C — Fork the Repository

Learners who want their own GitHub copy may use GitHub's Fork feature.

Clone the personal fork instead of the original repository when planning to push independent learning records to that fork.

Do not clone into an unrelated existing project directory.

---

## 11. Create an Isolated Python Environment

A virtual environment helps separate project dependencies from other Python installations and projects.

### Windows — PowerShell

From the repository directory:

```powershell
python -m venv .venv
```

Verify the environment directly:

```powershell
.\.venv\Scripts\python.exe --version
```

Optional activation:

```powershell
.\.venv\Scripts\Activate.ps1
```

If activation is restricted by local security settings, use the virtual environment's Python executable directly instead of changing security policies unnecessarily.

### macOS or Linux

```bash
python3 -m venv .venv
```

Verify the environment:

```bash
.venv/bin/python --version
```

Optional activation:

```bash
source .venv/bin/activate
```

### Deactivate an Active Environment

```bash
deactivate
```

Virtual environments should be recreated from documented dependencies rather than uploaded to GitHub.

Official reference:

[Python Virtual Environment Documentation](https://docs.python.org/3/library/venv.html)

---

## 12. Initial Environment Verification

Create a temporary Python file named:

```text
environment_check.py
```

Add the following code:

```python
import sys

print("Python environment is working.")
print("Python version:", sys.version)
print("Python executable:", sys.executable)
```

### Run on Windows

```powershell
.\.venv\Scripts\python.exe environment_check.py
```

### Run on macOS or Linux

```bash
.venv/bin/python environment_check.py
```

### Expected Behaviour

The program should display:

- A confirmation message.
- The Python version.
- The Python executable path.

The executable path is useful for local verification but may include personal directory information.

Review or redact machine-specific information before sharing outputs publicly.

This is an environment readiness check, not evidence of completion of the full Day 001 learning objectives.

---

## 13. Dependency Management

Do not install all machine learning and AI libraries at the beginning.

Install dependencies only when required by a specific learning objective.

For example:

- NumPy when numerical computation is introduced.
- pandas when data manipulation is introduced.
- scikit-learn when machine learning implementation begins.
- PyTorch when relevant deep learning concepts are introduced.
- Transformer libraries when language model implementation begins.
- Database packages when database integration requires them.

For an activated virtual environment, package management can be performed using:

```bash
python -m pip --version
```

The exact dependencies and versions should be documented as implementations are developed.

---

## 14. Initial Security Review

Before adding files to the repository, verify that the following are excluded or appropriately protected:

- Virtual environments.
- API keys.
- Passwords.
- Authentication tokens.
- Personal configuration files.
- Confidential datasets.
- Notebook outputs containing sensitive information.
- Machine-specific credentials.

Review [SECURITY.md](SECURITY.md) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) before publishing implementations involving third-party materials or sensitive information.

---

## 15. Learning Schedule

| Activity | Daily Duration |
| :--- | ---: |
| Theory and mathematical understanding | 45 minutes |
| Coding and practical implementation | 90 minutes |
| Testing, evaluation and revision | 30 minutes |
| Documentation and reflection | 15 minutes |
| **Total** | **180 minutes** |

The 666 learning days represent planned learning activities rather than a mandatory uninterrupted calendar schedule.

Learners may adjust their calendar commitments without misrepresenting actual completed learning hours.

---

## 16. Before Beginning Day 001

### Understanding Checklist

- [ ] Understand the purpose of the repository.
- [ ] Review the learning roadmap.
- [ ] Understand the daily learning methodology.
- [ ] Identify the initial programming requirements.
- [ ] Understand how learning progress will be recorded.

### Environment Checklist

- [ ] Select an appropriate learning environment.
- [ ] Install or obtain access to Python.
- [ ] Verify the Python version.
- [ ] Verify Git if using local version control.
- [ ] Select a suitable code editor.
- [ ] Obtain the learning repository if needed.
- [ ] Create an isolated environment for local development.
- [ ] Perform the initial execution check.

### Responsible Learning Checklist

- [ ] Understand source attribution requirements.
- [ ] Understand credential and privacy protection.
- [ ] Identify relevant learning resources.
- [ ] Commit to independent understanding and verification.
- [ ] Avoid recording uncompleted activities as completed.

Browser-based learners may adapt installation-related checklist items to their environment.

---

## 17. Begin Day 001

| Field | Learning Objective |
| :--- | :--- |
| Learning level | Level 01 |
| Learning day | Day 001 |
| Topic | Python execution and environment |
| Planned duration | 180 minutes |
| Main focus | Understand how Python programs are executed |
| Practical focus | Verify and use an appropriate Python environment |
| Evidence | Implementation, execution results and documented understanding |

Day 001 should investigate:

- What is a programming language?
- Why is Python used?
- How is Python code executed?
- What is an interpreter?
- What is a development environment?
- What is dependency isolation?
- Which environment is appropriate for the current task?
- Where are Python programs used?
- When are different execution approaches appropriate?

Refer to [ROADMAP.md](ROADMAP.md) for the complete learning sequence.

---

## 18. Recording Progress

After completing a learning activity:

1. Record actual learning time.
2. Document conceptual understanding.
3. Save relevant implementations.
4. Verify expected and observed results.
5. Record errors and corrections.
6. Identify remaining limitations.
7. Provide references.
8. Update the progress record.

Refer to [PROGRESS.md](PROGRESS.md) for the detailed tracking framework.

---

## 19. Getting Help

When requesting technical assistance, provide:

- Learning day and topic.
- Concept or problem being investigated.
- Relevant source code.
- Expected behaviour.
- Actual behaviour.
- Relevant error messages.
- Software and environment versions.
- Steps already attempted.

Remove private information and credentials before sharing any technical details.

Refer to [CONTRIBUTING.md](CONTRIBUTING.md) for community participation guidelines.

---

<div align="center">

### Start with the Fundamentals.

### Understand Before Implementing.

### Learn One Concept at a Time.

### Validate Through Practice.

### Progress with Evidence.

**What · Why · When · Where · Which · How**

</div>
