# ProjetoBMSL-EngDados-Pipeline_Animes

## Fluxo
```markdown
API → Bronze (JSON) → Transformação → Prata (Parquet) → PostgreSQL
```
## Tecnologias
Python, uv, requests, pandas, PyArrow, SQLAlchemy, PostgreSQL

## Pré-requisitos
- Git, uv e PostgreSQL

## Instalação e configuração
1. Clone o repositorio
    ```bash
    git clone https://github.com/BrunoMatheus96/ProjetoBMSL-EngDados-Pipeline_Animes.git
    ```
2. Instale as dependências:
   ```bash
   uv sync
   ```
3. Obtenha a API e adicione no .env:<br>
    - Acesse [API do Naruto](https://api-dattebayo.vercel.app/docs)
    > 🔎A API que estou utilizando é a Get All characters: GET /characters

4. Crie o usuário e o banco no PostgreSQL:
   ```sql
   CREATE USER seu_usuario WITH PASSWORD 'sua_senha';
   CREATE DATABASE anime_naruto_data OWNER seu_usuario;
   ALTER USER seu_usuario WITH SUPERUSER;
   CREATE DATABASE nome_do_banco OWNER seu_usuario;
   ```
5. Copie o `.env.example` para `.env` e preencha.
6. Rode o pipeline:
   ```bash
   uv run main.py
   ```
## Resultado
Tabela `personagens`, com 1431 registros na última execução.