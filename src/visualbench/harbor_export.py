import json
import shutil
import re
from pathlib import Path

import click


def safe_name(value):
    return re.sub(r"[^a-z0-9-]+", "-", value.lower()).strip("-")


def export_task(source, destination):
    data = json.loads((source / "task.json").read_text(encoding="utf-8"))
    task_name = safe_name(data["task_id"])
    target = destination / task_name

    if target.exists():
        shutil.rmtree(target)

    (target / "environment").mkdir(parents=True)
    (target / "tests").mkdir()
    (target / "solution").mkdir()

    shutil.copy2(source / data["image"], target / "environment" / "image.png")

    instruction = f"""# Visual Reasoning Task

Inspect the image at `/app/image.png` and answer the question below.

**Question:** {data["prompt"]}

Write only your final answer to `/app/answer.txt`.
For yes/no questions, write exactly `yes` or `no`.
For counting questions, write only the integer.
For colour questions, write only the colour name.
Do not include explanations.
"""

    (target / "instruction.md").write_text(instruction, encoding="utf-8")

    (target / "task.toml").write_text(f'''schema_version = "1.3"

[task]
name = "visualbench-ai/{task_name}"
description = "Synthetic visual reasoning: {data["category"]}"
keywords = ["visual-reasoning", "{data["category"]}", "image-understanding"]

[metadata]
difficulty = "easy"
category = "vision"
tags = ["synthetic", "visual-question-answering"]

[verifier]
timeout_sec = 30.0

[agent]
timeout_sec = 120.0

[environment]
build_timeout_sec = 120.0
cpus = 1
memory_mb = 1024
''', encoding="utf-8")

    (target / "environment" / "Dockerfile").write_text('''FROM python:3.11-slim
WORKDIR /app
COPY image.png /app/image.png
''', encoding="utf-8")

    answer = str(data["ground_truth"]).strip().lower()

    (target / "tests" / "answer.txt").write_text(answer + "\n", encoding="utf-8")
    (target / "tests" / "test.sh").write_text('''#!/bin/sh
set -eu

REWARD_FILE="/logs/verifier/reward.txt"
mkdir -p /logs/verifier

if [ ! -f /app/answer.txt ]; then
    echo "0" > "$REWARD_FILE"
    echo "FAIL: answer file missing" >&2
    exit 1
fi

expected="$(tr -d '\\r\\n' < /tests/answer.txt | tr '[:upper:]' '[:lower:]')"
actual="$(tr -d '\\r\\n' < /app/answer.txt | tr '[:upper:]' '[:lower:]')"

if [ "$actual" = "$expected" ]; then
    echo "1" > "$REWARD_FILE"
    echo "PASS: correct answer"
    exit 0
fi

echo "0" > "$REWARD_FILE"
echo "FAIL: incorrect answer" >&2
exit 1
''', encoding="utf-8")

    (target / "solution" / "solve.sh").write_text(
        "#!/bin/sh\nset -eu\ncp /solution/answer.txt /app/answer.txt\n",
        encoding="utf-8"
    )
    (target / "solution" / "answer.txt").write_text(answer + "\n", encoding="utf-8")

    return target


@click.command()
@click.option("--input", "input_dir", default="generated_tasks", show_default=True)
@click.option("--output", "output_dir", default="harbor_tasks", show_default=True)
def export(input_dir, output_dir):
    """Convert generated visual tasks into Harbor task directories."""
    source = Path(input_dir)
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)

    tasks = sorted(source.glob("visual_task_*"))
    if not tasks:
        raise click.ClickException(f"No visual tasks found in {source}")

    for task_dir in tasks:
        exported = export_task(task_dir, destination)
        print(f"[EXPORTED] {exported}")

    print(f"\nExported {len(tasks)} Harbor task packages to {destination.resolve()}")


if __name__ == "__main__":
    export()
