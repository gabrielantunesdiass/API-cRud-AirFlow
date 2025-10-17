from __future__ import annotations
from datetime import datetime

# Implementando as novas bibliotecas DAG, para o AirFlow mais recente.
from airflow.models.dag import DAG
from airflow.operators.empty import EmptyOperator
from airflow.operators.python import PythonOperator

# Buscando a rotina de coleta:
from pokemon import extract_pokemon 


# Argumentos padrão:
default_args = {
    "owner": "seu_nome",
}

with DAG(
    dag_id = "pokemon_extraction",
    default_args = default_args,
    start_date = datetime(2023, 3, 11),
    schedule = "0 10 * * *",  # Rodar todos os dias depois de 10 da manhã.
    max_active_runs = 1, # Controle de gasto de memória.
    catchup = False, 
    tags = ["pokemon", "api", "etl"],
) as dag:
    
    start_pipeline = EmptyOperator(
        task_id="start_pipeline",
    )

    extract_pokemons = PythonOperator(
        task_id='extract_pokemons',
        python_callable=extract_pokemon,
    )

    done_pipeline = EmptyOperator(
        task_id="done_pipeline",
    )

    # Ordem de orquestração:
    start_pipeline >> extract_pokemons >> done_pipeline
