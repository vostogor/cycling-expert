import json
import mlflow

mlflow.set_tracking_uri("http://127.0.0.1:5001")
mlflow.set_experiment("Cycling Expert")

with open("artifacts/evaluation_scored_v1.json", encoding="utf-8") as file:
    results = json.load(file)

for version in ["baseline", "rag"]:

    with mlflow.start_run(run_name=version):

        accuracy = sum(
            item[version + "_score"] for item in results
        ) / len(results)

        avg_time = sum(
            item[version + "_time"] for item in results
        ) / len(results)

        mlflow.log_param("model", "qwen3:1.7b")
        mlflow.log_param("temperature", 0.0)
        mlflow.log_param("version", version)
        mlflow.log_param("eval_version", "v1")
        mlflow.log_param("rubric_version", "v1")

        mlflow.log_metric("accuracy", accuracy)
        mlflow.log_metric("avg_response_time", avg_time)

        mlflow.log_artifact("artifacts/evaluation_scored_v1.json")

        print(f"{version}: результаты сохранены")
        print("Run ID:", mlflow.active_run().info.run_id)