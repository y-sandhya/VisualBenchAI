# VisualBench AI

### Synthetic Visual Reasoning Task Factory & Evaluation Workbench

VisualBench AI is a Python-based prototype that generates synthetic visual reasoning tasks, creates ground-truth answers from scene metadata, exports tasks into a Harbor-oriented package structure, validates generated packages, and provides a dashboard for inspecting tasks and evaluating prediction files.

Built for the **Innodata Frontier AI Hackathon 2026 — Track 2: Visual Task Factory**.

## Problem

Visual reasoning systems need tasks with clear questions, unambiguous visual references, and verifiable answers. Creating and checking these tasks manually can be time-consuming.

VisualBench AI explores an automated pipeline for generating synthetic scenes, producing reasoning questions, deriving reference answers, and preparing structured task packages.

## Current Features

- Synthetic image generation using Pillow.
- Four task categories: counting, colour, shape-and-colour identification, and spatial reasoning.
- Ground-truth answers derived from scene metadata.
- JSON task records and reference answers.
- Harbor-oriented task package exporter.
- Structural validation of exported packages.
- Streamlit dashboard for task inspection.
- CSV-based prediction evaluation.
- Downloadable evaluation results.

## Dataset

The current production dataset contains **100 synthetic visual reasoning tasks**.

| Task category | Number of tasks |
|---|---:|
| Spatial reasoning | 23 |
| Counting | 24 |
| Colour | 23 |
| Shape and colour | 30 |
| **Total** | **100** |

Each generated task includes a visual image, task metadata, and a reference answer.

The exporter produces 100 corresponding Harbor-oriented task packages.

## Architecture

```text
Synthetic Scene Generator
          |
          v
     Scene Metadata
          |
          v
    Question Generator
          |
          v
  Ground-Truth Answers
          |
          +------------------+
          |                  |
          v                  v
   JSON Task Dataset    Harbor Exporter
          |                  |
          v                  v
     Streamlit UI       Task Packages
          |
          v
    CSV Predictions
          |
          v
   Accuracy Evaluator
          |
          v
    Evaluation Report
```
## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Core task generation and validation |
| Pillow | Synthetic visual scene generation |
| Click | Command-line interface |
| Pandas | Prediction and evaluation data handling |
| Streamlit | Interactive benchmark dashboard |
| TOML | Harbor task configuration |
| Git and GitHub | Version control and project hosting |

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/y-sandhya/VisualBenchAI.git
cd VisualBenchAI
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Generate visual reasoning tasks

```bash
uv run python -m visualbench --count 100 --output generated_tasks
```

### 4. Export tasks to Harbor format

```bash
uv run python -m visualbench.harbor_export --input generated_tasks --output harbor_tasks
```

### 5. Validate generated tasks

```bash
uv run python -m visualbench.validate
```

### 6. Launch the dashboard

```bash
uv run streamlit run app.py
```

## Task Categories

VisualBench AI currently supports four task categories:

1. **Spatial reasoning:** Determine whether one uniquely identifiable object is to the left of another.
2. **Counting:** Count objects belonging to a specified shape category.
3. **Colour identification:** Count objects of a specified colour.
4. **Shape and colour identification:** Identify the colour associated with a specified shape.

Spatial questions use uniquely identifiable object descriptions to reduce ambiguity.

## Evaluation

The dashboard supports prediction-based evaluation using CSV files containing model predictions and reference answers.

The current 100% demonstration result is a pipeline smoke test using reference answers. It is not an independently measured vision-model performance result.

## Validation Results

| Validation item | Result |
|---|---:|
| Generated production tasks | 100 |
| Exported Harbor packages | 100 |
| Structurally validated packages | 100 |
| Structural validation failures | 0 |
| Production dataset audit errors | 0 |

The validation confirms the generated task files and Harbor package structure. Official Harbor container execution has not yet been verified.

## Project Status

| Component | Status |
|---|---|
| Synthetic task generation | Implemented |
| Four visual reasoning categories | Implemented |
| Spatial question ambiguity checks | Implemented |
| Harbor package export | Implemented |
| Structural validation | Passed |
| Streamlit dashboard | Implemented |
| Independent vision-model evaluation | Future work |
| Harbor runtime execution | Not yet verified |

## Limitations and Future Work

- Expand the dataset beyond the initial 100 production tasks.
- Introduce more diverse visual scenes and object arrangements.
- Add more complex spatial reasoning tasks.
- Expand task categories and difficulty levels.
- Integrate independent multimodal model predictions.
- Add more comprehensive evaluation metrics.
- Verify task execution in the official Harbor runtime.

## Reproducibility

The task generator supports repeatable generation through its task-generation logic and random seed handling. Generated task metadata and answer files are stored alongside each image to support inspection and evaluation.

## Dashboard Screenshots

### Task Explorer

![Task Explorer](docs/screenshots/task-explorer.png)

### Model Evaluation

![Model Evaluation](docs/screenshots/model-evaluation.png)

### Dataset Overview

![Dataset Overview](docs/screenshots/dataset-overview.png)

## Author

**Sandhya Y**

VisualBench AI — Innodata Frontier AI Hackathon 2026
Track 2: Visual Task Factory
