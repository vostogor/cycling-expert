import json
import os
import mlflow
from dotenv import load_dotenv

load_dotenv()

eval_version = os.getenv("EVAL_VERSION", "v2")

mlflow.set_tracking_uri("http://127.0.0.1:5001")
mlflow.set_experiment("Cycling Expert")

path = f"artifacts/evaluation_scored_{eval_version}.json"

with open(path, encoding="utf-8") as file:
    results = json.load(file)

for version in ["baseline", "rag"]:

    run_name = version

    if version == "rag" and eval_version == "v2":
        run_name = "rag_v2"

    with mlflow.start_run(run_name=run_name):

        accuracy = sum(
            item[version + "_score"] for item in results
        ) / len(results)

        avg_time = sum(
            item[version + "_time"] for item in results
        ) / len(results)

        mlflow.log_param("model", "qwen3:1.7b")
        mlflow.log_param("temperature", 0.0)
        mlflow.log_param("version", run_name)
        mlflow.log_param("eval_version", eval_version)
        mlflow.log_param("rubric_version", "v1")

        mlflow.log_metric("accuracy", accuracy)
        mlflow.log_metric("avg_response_time", avg_time)

        mlflow.log_artifact(path)

        print(f"{run_name}: результаты сохранены")