# 🔍 CodeClone Gemini — Advanced AST-Based Plagiarism Detection

[![Python Version](https://img.shields.io/badge/python-3.7%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Framework: FastAPI](https://img.shields.io/badge/Framework-FastAPI-009688.svg)](https://fastapi.tiangolo.com/)

**CodeClone Gemini** is a professional-grade, multi-layered code plagiarism detection system specifically designed for Python. It transcends traditional text-based "diff" tools by analyzing the **Abstract Syntax Tree (AST)** and **Token Streams** of code to identify structural identity, even through sophisticated obfuscation techniques.

---

## 📖 Table of Contents
1. [Core Philosophy](#-core-philosophy)
2. [Multi-Layer Detection Engine](#-multi-layer-detection-engine)
3. [Key Features](#-key-features)
4. [Installation & Setup](#-installation--setup)
5. [Usage Guide](#-usage-guide)
    - [Web Dashboard](#web-dashboard)
    - [CLI Interface](#cli-interface)
6. [Technical Architecture](#-technical-architecture)
7. [The "Evidence Reporter"](#-the-suspicious-evidence-reporter)
8. [Whitelist & False Positives](#-problem-complexity-whitelist)
9. [Project Structure](#-project-structure)
10. [Limitations](#-limitations)

---

## 🧠 Core Philosophy
Traditional plagiarism checkers fail when a student renames variables (`a` to `my_list`) or changes formatting (tabs to spaces). **CodeClone Gemini** ignores the surface-level "cosmetics" and focuses on the **DNA of the code**. If the logic structure is the same, CodeClone Gemini will find it.

---

## 🔬 Multi-Layer Detection Engine
The system uses a weighted scoring model to provide a single, reliable similarity percentage:

| Layer | Weight | Focus | Detects |
| :--- | :--- | :--- | :--- |
| **AST Analysis** | **60%** | Structural "Skeleton" | Renamed variables, changed comments, reordered imports. |
| **Token Matching** | **40%** | Operational Logic | Logic flow, specific operator usage, control flow sequences. |

**Final Score = (AST_Score * 0.6) + (Token_Score * 0.4)**

---

## ✨ Key Features

### 🚀 Modern Web Dashboard
- **Interactive UI**: Real-time analysis with animated progress rings and bars.
- **File Upload**: Support for drag-and-drop or browsing local files.
- **Batch Processing**: Upload multiple files to see a "Heatmap" of similarities across the entire group.
- **Live Samples**: One-click loading of complex QuickSort implementations to test the engine.

### 📊 Suspicious Evidence Reporter
- **Concrete Proof**: Don't just say "90%". Show *why*.
- **Findings List**: Identifies specific matching logic blocks, identical function nesting patterns, and continuous operation sequences.

### 🛡️ Problem Complexity Whitelist
- **Trivial Code Handling**: Built-in signatures for Fibonacci, Factorial, and standard Sorts.
- **Contextual Awareness**: Automatically flags standard implementations so you don't punish students for using a "standard" way to solve a simple problem.

---

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.7 or higher
- `pip` (Python package manager)

### 1. Clone the Project
```bash
git clone https://github.com/pssad/code-plagerism.git
cd code-plagerism
```

### 2. Install Dependencies
The core engine uses only standard libraries, but the Web UI requires FastAPI:
```bash
pip install fastapi uvicorn pydantic
```

---

## 🚀 Usage Guide

### Web Dashboard
The web interface is the most user-friendly way to interact with CodeClone.

1. **Start the server:**
   ```bash
   python server.py
   ```
2. **Access the UI:**
   Navigate to `http://localhost:8000`
3. **Analyze:**
   - **Live Demo**: Paste code into the two boxes and click "Run Analysis".
   - **Upload**: Use the "Upload" buttons to select local files.
   - **Batch**: Scroll down to the Batch section to upload 3+ files and see all-to-all comparisons.

### CLI Interface
For power users and automated scripts.

```bash
# Compare two files
python cli.py samples/test6_binary_search.py samples/test7_binary_search_plagiarized.py

# Scan a directory (Batch Mode)
python cli.py --directory samples/

# Set a custom threshold (e.g., 85%)
python cli.py file1.py file2.py --threshold 0.85
```

---

## 🏗️ Technical Architecture

### 1. AST Handler (`core/ast_handler.py`)
- **Parsing**: Uses the `ast` module to walk the code tree.
- **Fingerprinting**: Generates a string of node types (e.g., `Assign`, `For`, `If`).
- **Tokenization**: Uses the `tokenize` module to generate an operation sequence, stripping literals but keeping operators and control keywords.

### 2. Comparator Engine (`core/comparator.py`)
- **Sequence Matching**: Uses `difflib.SequenceMatcher` (Ratcliff/Obershelp algorithm).
- **Evidence Extraction**: Analyzes "matching blocks" to generate natural language descriptions of the suspicious findings.

### 3. Whitelist Registry (`core/whitelist.py`)
- **Signatures**: Pre-computed AST fingerprints for common algorithms.
- **Verification**: If a high-similarity pair matches a whitelist signature, the system provides a "Standard Algorithm" notice.

---

## 📑 The "Evidence Reporter"
When a match is found, the system provides "Suspicious Findings":
- **Structural Match**: Identifies where identical logic flow starts and ends.
- **Structure Pattern**: Notes when function nesting and count are identical.
- **Logic Sequence**: Detects long continuous strings of identical operations.

---

## 📁 Project Structure
```text
C:\Users\pssad\OneDrive\Desktop\Code Plagerism\
├── README.md               # You are here
├── gemini.md               # Original project specs
├── cli.py                  # CLI Entry point
├── server.py               # FastAPI Backend
├── codeplager.html         # Frontend Dashboard
├── core/
│   ├── ast_handler.py      # Parsing logic
│   ├── comparator.py       # Comparison & Evidence
│   └── whitelist.py        # Trivial code registry
└── samples/                # Test library
    ├── test1_original.py
    ├── test2_plagiarized.py
    ├── test3_different.py
    ├── ... (and more)
```

---

## ⚠️ Limitations
- **Logic Redesign**: If a user converts a recursive solution to an iterative one, the structural similarity will drop significantly.
- **Obfuscation**: Extremely aggressive obfuscators that inject "junk nodes" might lower detection accuracy.
- **Comments**: Pure comment plagiarism is not detected (AST ignores comments).

---

**CodeClone v1.0** — Developed for Academic Integrity and Structural Code Analysis.
