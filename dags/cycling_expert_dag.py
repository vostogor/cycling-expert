import os

from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator

project_dir = os.environ["CYCLING_PROJECT_DIR"]
python = f"{project_dir}/.venv/bin/python"

with DAG(
    dag_id="cycling_expert_pipeline",
    description="Пайплайн проекта Cycling Expert",
    schedule=None,
    catchup=False
) as dag:

    validate_data = BashOperator(
        task_id="validate_data",
        bash_command=f'EVAL_VERSION=v2 "{python}" pipeline/validate_data.py',
        cwd=project_dir
    )

    log_experiment = BashOperator(
        task_id="log_experiment",
        bash_command=f'EVAL_VERSION=v2 "{python}" eval/log_experiment.py',
        cwd=project_dir
    )

    quality_gate = BashOperator(
        task_id="quality_gate",
        bash_command=f'EVAL_VERSION=v2 QUALITY_THRESHOLD=0.8 "{python}" eval/calculate_metrics.py',
        cwd=project_dir
    )

    release_allowed = BashOperator(
        task_id="release_allowed",
        bash_command='echo "Release allowed"'
    )

    validate_data >> log_experiment >> quality_gate >> release_allowed