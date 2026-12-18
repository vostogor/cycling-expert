import subprocess
import sys

print("Этап 1. Проверка данных", flush=True)
subprocess.run(
    [sys.executable, "pipeline/validate_data.py"],
    check=True
)

print("Этап 2. Сохранение метрик в MLflow", flush=True)
subprocess.run(
    [sys.executable, "eval/log_experiment.py"],
    check=True
)

print("Этап 3. Проверка качества модели", flush=True)
result = subprocess.run(
    [sys.executable, "eval/calculate_metrics.py"]
)

if result.returncode == 0:
    print("Пайплайн: PASS")
else:
    print("Пайплайн: FAIL. Релиз заблокирован")

sys.exit(result.returncode)
