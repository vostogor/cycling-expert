import mlflow
import mlflow.pyfunc


class CyclingExpert(mlflow.pyfunc.PythonModel):

    def __init__(self, version):
        self.version = version

    def predict(self, context, model_input: list[str]) -> list[str]:
        from app.baseline import ask_model
        from app.rag import ask_rag

        answers = []

        for question in model_input:
            if self.version == "baseline":
                answers.append(ask_model(question))
            else:
                answers.append(ask_rag(question))

        return answers


mlflow.set_tracking_uri("http://127.0.0.1:5001")

runs = {
    "baseline": "c0a8a40f44b043998543331f86a09746",
    "rag": "ad812958cc184525bccef4bb507305fd"
}

for version, run_id in runs.items():

    with mlflow.start_run(run_id=run_id):

        mlflow.pyfunc.log_model(
            name=version,
            python_model=CyclingExpert(version),
            registered_model_name="CyclingExpert",
            code_paths=["app", "data"],
            pip_requirements="requirements.txt"
        )

        print(f"Версия {version} зарегистрирована!")