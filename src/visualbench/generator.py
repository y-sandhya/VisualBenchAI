import json
import random
from pathlib import Path

import click
from PIL import Image, ImageDraw

COLORS = {
    "red": (230, 55, 55),
    "blue": (55, 110, 230),
    "green": (45, 170, 95),
    "yellow": (245, 195, 45),
    "purple": (145, 75, 190),
    "orange": (240, 135, 35),
}

SHAPES = ["circle", "square", "triangle"]


def draw_shape(draw, shape, color, x, y, size):
    half = size // 2

    if shape == "circle":
        draw.ellipse((x-half, y-half, x+half, y+half), fill=color)
    elif shape == "square":
        draw.rectangle((x-half, y-half, x+half, y+half), fill=color)
    else:
        points = [(x, y-half), (x-half, y+half), (x+half, y+half)]
        draw.polygon(points, fill=color)


def describe_object(obj):
    return f"{obj['color']} {obj['shape']}"


def select_spatial_pair(objects):
    # Only use descriptions that identify exactly one object.
    descriptions = [describe_object(obj) for obj in objects]

    unique_objects = [
        obj for obj in objects
        if descriptions.count(describe_object(obj)) == 1
    ]

    if len(unique_objects) < 2:
        return None

    # Prefer pairs with a clear horizontal separation.
    pairs = [
        (a, b)
        for i, a in enumerate(unique_objects)
        for b in unique_objects[i + 1:]
        if abs(a["x"] - b["x"]) >= 90
    ]

    if pairs:
        return random.choice(pairs)

    # Fallback: use the pair with the greatest horizontal separation.
    return max(
        (
            (a, b)
            for i, a in enumerate(unique_objects)
            for b in unique_objects[i + 1:]
        ),
        key=lambda pair: abs(pair[0]["x"] - pair[1]["x"])
    )


def create_task(index, output_dir):
    random.seed(index * 7919)

    image = Image.new("RGB", (512, 512), "white")
    draw = ImageDraw.Draw(image)

    objects = []
    positions = []

    for _ in range(random.randint(5, 9)):
        x = random.randint(65, 447)
        y = random.randint(65, 447)

        attempts = 0
        while (
            any((x-px)**2 + (y-py)**2 < 65**2 for px, py in positions)
            and attempts < 30
        ):
            x = random.randint(65, 447)
            y = random.randint(65, 447)
            attempts += 1

        positions.append((x, y))

        shape = random.choice(SHAPES)
        color_name = random.choice(list(COLORS))
        size = random.randint(38, 58)

        draw_shape(draw, shape, COLORS[color_name], x, y, size)

        objects.append({
            "shape": shape,
            "color": color_name,
            "x": x,
            "y": y,
            "size": size
        })

    question_type = random.choice(["count", "color", "shape", "spatial"])

    if question_type == "count":
        target = random.choice(SHAPES)
        answer = sum(obj["shape"] == target for obj in objects)
        question = f"How many {target}s are in the image?"

    elif question_type == "color":
        target = random.choice(list(COLORS))
        answer = sum(obj["color"] == target for obj in objects)
        question = f"How many objects are {target}?"

    elif question_type == "shape":
        target = random.choice(SHAPES)
        matching = [obj for obj in objects if obj["shape"] == target]

        if matching:
            selected = random.choice(matching)
        else:
            selected = random.choice(objects)

        answer = selected["color"]
        question = f"What color is one of the {selected['shape']}s?"

    else:
        pair = select_spatial_pair(objects)

        # If the scene has no two uniquely identifiable objects,
        # generate a different task category instead.
        if pair is None:
            question_type = random.choice(["count", "color", "shape"])

            if question_type == "count":
                target = random.choice(SHAPES)
                answer = sum(obj["shape"] == target for obj in objects)
                question = f"How many {target}s are in the image?"

            elif question_type == "color":
                target = random.choice(list(COLORS))
                answer = sum(obj["color"] == target for obj in objects)
                question = f"How many objects are {target}?"

            else:
                question_type = "color"
                target = random.choice(list(COLORS))
                answer = sum(obj["color"] == target for obj in objects)
                question = f"How many objects are {target}?"

        else:
            first, second = pair

            # Randomize the order of the two references.
            if random.choice([True, False]):
                first, second = second, first

            answer = "yes" if first["x"] < second["x"] else "no"

            question = (
                f"Is the {describe_object(first)} to the left of "
                f"the {describe_object(second)}?"
            )

    task_id = f"visual_task_{index:04d}"
    task_dir = output_dir / task_id
    task_dir.mkdir(parents=True, exist_ok=True)

    image.save(task_dir / "image.png")

    task = {
        "task_id": task_id,
        "category": question_type,
        "prompt": question,
        "image": "image.png",
        "objects": objects,
        "ground_truth": answer
    }

    with open(task_dir / "task.json", "w", encoding="utf-8") as f:
        json.dump(task, f, indent=2)

    with open(task_dir / "answer.json", "w", encoding="utf-8") as f:
        json.dump({"task_id": task_id, "answer": answer}, f, indent=2)

    return task


@click.command()
@click.option("--count", default=10, show_default=True, type=int)
@click.option("--output", default="generated_tasks", show_default=True)
def generate(count, output):
    """Generate synthetic visual reasoning tasks."""

    if count < 1 or count > 500:
        raise click.BadParameter("Choose a count between 1 and 500.")

    output_dir = Path(output)
    output_dir.mkdir(parents=True, exist_ok=True)

    for index in range(1, count + 1):
        task = create_task(index, output_dir)
        print(
            f"[CREATED] {task['task_id']} | "
            f"{task['category']} | {task['prompt']}"
        )

    print(f"\nSuccessfully generated {count} tasks in {output_dir.resolve()}")


if __name__ == "__main__":
    generate()
