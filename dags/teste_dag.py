from __future__ import annotations

from datetime import datetime

from airflow.models.dag import DAG
from airflow.operators.empty import EmptyOperator  # 👈 REPLACED DummyOperator
from airflow.operators.python import PythonOperator

# Função mínima de teste
def test_task():
    """Imprime uma mensagem simples para verificar o funcionamento do DAG."""
    print("DAG mínima funcionando!")

# Argumentos padrão
# É boa prática passar 'owner' e 'start_date' dentro da definição do DAG ou dos argumentos
default_args = {
    "owner": "admin",
}

# Criação do DAG
with DAG(
    dag_id="test_dag_min",
    start_date=datetime(2025, 10, 8),
    schedule=None,  # Use 'schedule' ou 'schedule_interval' (deprecado)
    catchup=False,  # Boa prática para evitar execuções retroativas
    tags=["teste", "minimo"],
) as dag:
    # Tasks
    start = EmptyOperator(task_id="start")
    
    run_test = PythonOperator(
        task_id="run_test", 
        python_callable=test_task
    )
    
    end = EmptyOperator(task_id="end")

    # Ordem de execução (usando bit-shift operators fora da instância)
    start >> run_test >> end
