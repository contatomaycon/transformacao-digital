from datetime import datetime

import requests
from airflow.sdk import dag, task
from google.cloud import bigquery


TABELA_DESTINO = "exercicio-7.3-MAYCON-DOUGLAS"


@dag(dag_id="exercicio-7.3-MAYCON-DOUGLAS", schedule=None, catchup=False)
def pipeline():
    @task
    def extrair():
        resposta = requests.get(
            "https://api.fda.gov/drug/event.json",
            params={
                "search": "receivedate:[20250106 TO 20250112]",
                "count": "receivedate",
            },
            timeout=5,
        )
        resposta.raise_for_status()
        return resposta.json()

    @task
    def transformar(dados):
        linhas = []
        for registro in dados["results"]:
            dia = datetime.strptime(registro["time"], "%Y%m%d").date().isoformat()
            linhas.append({"dia": dia, "quantidade": registro["count"]})
        return linhas

    @task
    def publicar(linhas):
        client = bigquery.Client(project="idp-airflow-lab-2026", location="us-central1")
        config = bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")
        job = client.load_table_from_json(linhas, TABELA_DESTINO, job_config=config)
        job.result()

    dados = extrair()
    linhas = transformar(dados)
    publicar(linhas)


pipeline()
