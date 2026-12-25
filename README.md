# ProjetoBMSL-EngDados-Pipeline_Animes

## Docker
- Criar o docker-compose.yaml
    ```bash
    curl --retry 5 --retry-all-errors -LfO 'https://airflow.apache.org/docs/apache-airflow/3.1.7/docker-compose.yaml'
    ```
- Criar containers para usar o Airflow
    ```bash
    docker compose up -d
    ```