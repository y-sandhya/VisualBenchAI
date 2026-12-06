import json
from pathlib import Path

import pandas as pd
import streamlit as st
from PIL import Image

st.set_page_config(
    page_title="VisualBench AI",
    page_icon="👁️",
    layout="wide"
)

TASKS = Path("generated_tasks")

st.title("VisualBench AI")
st.caption("Synthetic Visual Reasoning Task Factory & Evaluation Workbench")

tasks = sorted(TASKS.glob("visual_task_*"))

if not tasks:
    st.warning("No tasks found. Generate tasks first.")
    st.stop()

records = []
for folder in tasks:
    data = json.loads((folder / "task.json").read_text(encoding="utf-8"))
    records.append(data)

df = pd.DataFrame([
    {
        "Task ID": item["task_id"],
        "Category": item["category"],
        "Question": item["prompt"],
        "Ground Truth": str(item["ground_truth"])
    }
    for item in records
])

c1, c2, c3 = st.columns(3)
c1.metric("Total tasks", len(records))
c2.metric("Task categories", df["Category"].nunique())
c3.metric("Images generated", len(records))

st.divider()

tab1, tab2, tab3 = st.tabs([
    "Task Explorer",
    "Model Evaluation",
    "Dataset Overview"
])

with tab1:
    selected = st.selectbox(
        "Choose a visual task",
        range(len(records)),
        format_func=lambda i: records[i]["task_id"]
    )

    task = records[selected]
    folder = TASKS / task["task_id"]

    left, right = st.columns([1, 1])

    with left:
        st.image(
            Image.open(folder / task["image"]),
            caption=task["task_id"],
            use_container_width=True
        )

    with right:
        st.subheader("Question")
        st.write(task["prompt"])
        st.write("**Category:**", task["category"])
        st.write("**Number of objects:**", len(task["objects"]))

        with st.expander("Ground-truth answer"):
            st.success(str(task["ground_truth"]))

        with st.expander("Scene metadata"):
            st.json(task["objects"])

with tab2:
    st.subheader("Evaluate model predictions")
    st.write(
        "Upload a CSV containing two columns: "
        "`task_id` and `answer`."
    )

    uploaded = st.file_uploader("Upload predictions CSV", type=["csv"])

    if uploaded:
        predictions = pd.read_csv(uploaded)

        if not {"task_id", "answer"}.issubset(predictions.columns):
            st.error("CSV must contain task_id and answer columns.")
        else:
            truth = pd.DataFrame([
                {
                    "task_id": item["task_id"],
                    "expected": str(item["ground_truth"]).strip().lower()
                }
                for item in records
            ])

            predictions["answer"] = (
                predictions["answer"].astype(str).str.strip().str.lower()
            )

            results = predictions.merge(truth, on="task_id", how="inner")
            results["correct"] = results["answer"] == results["expected"]

            if results.empty:
                st.warning("No matching task IDs found.")
            else:
                accuracy = results["correct"].mean() * 100
                a, b, c = st.columns(3)
                a.metric("Accuracy", f"{accuracy:.1f}%")
                b.metric("Correct", int(results["correct"].sum()))
                c.metric("Evaluated", len(results))

                st.dataframe(results, use_container_width=True)

                st.download_button(
                    "Download evaluation results",
                    results.to_csv(index=False),
                    file_name="visualbench_evaluation.csv",
                    mime="text/csv"
                )

with tab3:
    st.subheader("Dataset distribution")
    st.bar_chart(df["Category"].value_counts())
    st.dataframe(df, use_container_width=True)

    st.download_button(
        "Download task manifest",
        df.to_csv(index=False),
        file_name="visualbench_manifest.csv",
        mime="text/csv"
    )

st.divider()
st.caption("VisualBench AI | Synthetic benchmark generation and evaluation")
