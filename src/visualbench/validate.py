import json
from pathlib import Path
import tomllib

ROOT = Path("harbor_tasks")
REQUIRED = [
    "task.toml",
    "instruction.md",
    "environment/Dockerfile",
    "environment/image.png",
    "tests/test.sh",
    "tests/answer.txt",
    "solution/solve.sh",
    "solution/answer.txt",
]

def main():
    folders = sorted(ROOT.glob("visual-task-*"))
    passed = 0
    failed = 0

    for folder in folders:
        errors = []

        for relative in REQUIRED:
            if not (folder / relative).is_file():
                errors.append(f"Missing {relative}")

        try:
            config = tomllib.loads((folder / "task.toml").read_text(encoding="utf-8"))
            if "task" not in config or "environment" not in config:
                errors.append("Missing task/environment configuration")
        except Exception as exc:
            errors.append(f"Invalid TOML: {exc}")

        try:
            instruction = (folder / "instruction.md").read_text(encoding="utf-8")
            if not instruction.strip():
                errors.append("Empty instruction")
        except Exception:
            pass

        if errors:
            failed += 1
            print(f"[FAIL] {folder.name}: {'; '.join(errors)}")
        else:
            passed += 1
            print(f"[PASS] {folder.name}")

    print(f"\nValidation: {passed} passed, {failed} failed, {len(folders)} total")
    if failed:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
