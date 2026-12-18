import mlflow
import mlflow.pyfunc

mlflow.set_tracking_uri("http://127.0.0.1:5001")
mlflow.set_experiment("Cycling Expert")


@mlflow.trace
def answer_question(question, version):
    model = mlflow.pyfunc.load_model(
        f"models:/CyclingExpert/{version}"
    )
    return model.predict([question])[0]


question = "Что означает жёлтая майка на Тур де Франс?"
answer = answer_question(question, version=2)

print(answer)