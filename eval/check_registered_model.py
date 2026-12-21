import mlflow
import mlflow.pyfunc

mlflow.set_tracking_uri("http://127.0.0.1:5001")

model = mlflow.pyfunc.load_model("models:/CyclingExpert/3")

question = "Кто такой грегари?"

answer = model.predict([question])

print(answer[0])