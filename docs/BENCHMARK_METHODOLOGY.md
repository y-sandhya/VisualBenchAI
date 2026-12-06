# Benchmark Methodology

## 1. Objective

Create synthetic visual scenes and generate questions whose answers can be derived from structured scene metadata.

## 2. Scene Generation

Each scene is a 512 x 512 RGB image with a white background. The generator places between five and nine geometric objects.

Current shapes:
- Circle
- Square
- Triangle

Current colours:
- Red
- Blue
- Green
- Yellow
- Purple
- Orange

Object metadata includes shape, colour, x-coordinate, y-coordinate and size.

## 3. Question Generation

The current generator selects one of four categories:

1. Counting by shape.
2. Counting by colour.
3. Shape-to-colour identification.
4. Basic horizontal spatial comparison.

## 4. Reference Answers

Reference answers are calculated from the generated object metadata rather than obtained from a vision model.

This makes the answer-generation process deterministic for the generated scene.

## 5. Evaluation

The prototype accepts predictions in CSV format with task_id and answer columns.

Exact-match accuracy is calculated as:

Accuracy = (Number of correct predictions / Number of evaluated predictions) x 100

Only matching task IDs are evaluated.

## 6. Current Evidence

The initial prototype generated 10 tasks.

All 10 exported task folders passed the project's structural validator.

A CSV containing the reference answers was uploaded to the dashboard. The evaluation pipeline returned 10 correct out of 10.

This result verifies the CSV evaluation workflow only. It does not measure the performance of an independent vision model.

## 7. Limitations

The current dataset is small and synthetic. Spatial question diversity, object relationships, occlusion, visual complexity and difficulty calibration require further development.

Harbor-oriented folders have been generated, but official Harbor validation and container execution have not been completed.
