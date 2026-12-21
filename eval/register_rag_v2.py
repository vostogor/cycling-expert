import json
import mlflow
import mlflow.pyfunc


class CyclingExpertV2(mlflow.pyfunc.PythonModel):

    def predict(self, context, model_input: list[str]) -> list[str]:
        from app.rag_v2 import ask_rag_v2

        return [ask_rag_v2(question) for question in model_input]


mlflow.set_tracking_uri("http://127.0.0.1:5001")
mlflow.set_experiment("Cycling Expert")

with open("artifacts/evaluation_scored_v2.json", encoding="utf-8") as file:
    results = json.load(file)

with open("artifacts/holdout_scored.json", encoding="utf-8") as file:
    holdout = json.load(file)

accuracy = sum(item["rag_score"] for item in results) / len(results)

avg_time = sum(item["rag_time"] for item in results) / len(results)

holdout_accuracy = sum(
    item["rag_v2_score"] for item in holdout
) / len(holdout)

with mlflow.start_run(run_name="rag_v2"):

    mlflow.log_param("model", "qwen3:1.7b")
    mlflow.log_param("temperature", 0.0)
    mlflow.log_param("version", "rag_v2")
    mlflow.log_param("eval_version", "v2")
    mlflow.log_param("rubric_version", "v1")

    mlflow.log_metric("accuracy", accuracy)
    mlflow.log_metric("avg_response_time", avg_time)
    mlflow.log_metric("holdout_accuracy", holdout_accuracy)

    mlflow.log_artifact("artifacts/evaluation_scored_v2.json")
    mlflow.log_artifact("artifacts/holdout_scored.json")

    mlflow.pyfunc.log_model(
        name="rag_v2",
        python_model=CyclingExpertV2(),
        registered_model_name="CyclingExpert",
        code_paths=["app", "data"],
        pip_requirements="requirements.txt"
    )

    print(f"Accuracy: {accuracy:.2%}")
    print(f"Holdout Accuracy: {holdout_accuracy:.2%}")
    print("RAG v2 зарегистрирована!")
    print("Run ID:", mlflow.active_run().info.run_id)