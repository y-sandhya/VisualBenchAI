# VisualBench AI

### Synthetic Visual Reasoning Task Factory & Evaluation Workbench

VisualBench AI is a Python-based prototype for generating synthetic visual reasoning tasks, storing reference answers, packaging tasks into a Harbor-oriented directory structure, and evaluating model predictions.

## Problem

Visual reasoning systems need tasks with clear questions and verifiable answers. Manually creating and checking such tasks can be time-consuming.

VisualBench AI explores an automated workflow for generating simple visual scenes and corresponding reasoning questions.

## Current Features

- Synthetic image generation using Pillow.
- Shape, colour, counting and spatial question categories.
- Ground-truth answers derived from scene metadata.
- JSON task records.
- Harbor-oriented task directory exporter.
- Structural validation of generated packages.
- Streamlit dashboard for task inspection.
- CSV-based prediction evaluation.
- Downloadable evaluation results.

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
    Streamlit UI       Task Directories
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
| Python 3.11 | Core implementation |
| Pillow | Synthetic image generation |
| Click | Command-line interface |
| Pandas | Evaluation and tabular data |
| Streamlit | Interactive dashboard |
| TOML / JSON | Task configuration and metadata |
| Harbor | Intended task packaging and execution integration |

## Getting Started

### Requirements

- Python 3.11
- uv package manager

Docker is required for container-based task execution. Harbor execution has not yet been verified in this prototype.

### Install

```powershell
uv sync
```

### Generate visual tasks

```powershell
uv run python -m visualbench --count 10
```

### Export task packages

```powershell
uv run python -m visualbench.harbor_export
```

### Validate generated packages

```powershell
uv run python -m visualbench.validate
```

### Launch dashboard

```powershell
uv run streamlit run app.py
```

Open `http://localhost:8501`.

## Task Categories

| Category | Example |
|---|---|
| Counting | How many squares are in the image? |
| Colour | How many objects are red? |
| Shape and colour | What colour is one of the squares? |
| Spatial | Is the square on the left of the square? |

## Evaluation

The dashboard accepts a CSV with these columns:

```csv
task_id,answer
visual_task_0001,yes
visual_task_0002,yes
```

Predictions are matched with the reference answers using task IDs. The prototype reports the number of correct predictions and exact-match accuracy.

The included demo predictions were generated from the reference answers. Their 100% accuracy is a pipeline smoke-test result, not an independent model benchmark.

## Project Status

| Component | Status |
|---|---|
| Synthetic image generation | Implemented |
| Question generation | Implemented |
| Reference answer generation | Implemented |
| JSON task storage | Implemented |
| Harbor-oriented exporter | Prototype |
| Structural validation | Passed for 10 generated tasks |
| Streamlit dashboard | Implemented |
| CSV evaluation | Implemented |
| Independent vision model evaluation | Not yet implemented |
| Harbor container execution | Not yet verified |

## Limitations and Future Work

- Increase scene diversity and visual complexity.
- Improve spatial reasoning question generation.
- Add difficulty levels and more question categories.
- Integrate independent multimodal model predictions.
- Support additional evaluation metrics.
- Validate and execute tasks using the official Harbor runtime.
- Expand the dataset beyond the initial 10 examples.

## Reproducibility

The generator uses deterministic random seeds based on task indices. Re-running the generator with the same implementation and task count reproduces the same scenes.

## Author

VisualBench AI — Innodata Frontier AI Hackathon 2026 prototype.

## Dashboard Screenshots

### Task Explorer
Browse generated visual reasoning tasks, inspect images, and view questions with their ground-truth answers.

![Task Explorer](docs/screenshots/task-explorer.png)

### Model Evaluation
Upload prediction CSV files and evaluate model responses against reference answers.

![Model Evaluation](docs/screenshots/model-evaluation.png)

### Dataset Overview
Explore task category distribution and the generated task manifest.

![Dataset Overview](docs/screenshots/dataset-overview.png)

