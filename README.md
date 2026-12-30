# Reddit Analytics Pipeline

A local data pipeline that extracts posts from the `dataengineering` subreddit with PRAW, writes dated CSV files, loads them into PostgreSQL, and uses Apache Airflow to orchestrate the workflow.

## Pipeline overview

```text
Reddit API (PRAW)
       |
       v
Extraction and basic transformation
       |
       v
CSV files
       |
       v
PostgreSQL
       |
       v
Airflow orchestration -> Plotly visualizations
```

## Main components

- `airflow/extraction/extract_reddit_etl.py`: fetches subreddit posts and writes a dated CSV file.
- `airflow/extraction/load_postgres_etl.py`: creates the destination table and loads a dated CSV into PostgreSQL.
- `airflow/dags/reddit_local_dag.py`: orchestrates the local extraction and loading flow.
- `airflow/visualization/visualize_data.py`: generates interactive Plotly visualizations.
- `docker-compose.yaml`: root local stack with PostgreSQL, Airflow webserver, and scheduler.
- `airflow/docker-compose.yaml`: alternate Airflow example stack.

## Prerequisites

- Docker Engine and Docker Compose
- Git
- Reddit API application credentials (client ID and client secret)
- Optional: Python and Jupyter for running analysis and visualization scripts outside Docker

## Configure the root local environment

From the repository root, create a local `.env` file:

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Set `REDDIT_CLIENT_ID`, `REDDIT_CLIENT_SECRET`, a unique `POSTGRES_PASSWORD`, a unique `AIRFLOW_ADMIN_PASSWORD`, and a generated Fernet key. Generate a Fernet key with:

```bash
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

The `.env` file is ignored by Git. Do not put credentials in `configuration.conf` or commit local environment files.

## Start the root Compose stack

Run from the repository root:

```bash
docker compose up -d
docker compose ps
docker compose logs -f airflow-webserver
```

Open Airflow at [http://localhost:8080](http://localhost:8080), sign in with the admin credentials from `.env`, then enable and trigger the `reddit_analytics_pipeline` DAG.

Stop the stack with:

```bash
docker compose down
```

The root Compose stack uses one PostgreSQL service. The database settings are passed to Airflow and read by the ETL loader from environment variables.

## Alternate Airflow Compose example

The additional `airflow/docker-compose.yaml` is a separate example stack. Create `airflow/.env` from `airflow/.env.example`, set its database password, admin password, and Fernet key, then run from the repository root:

```bash
docker compose --project-directory airflow -f airflow/docker-compose.yaml up -d
```

This alternate stack has its own PostgreSQL, Redis, and Airflow configuration. Do not mix its `AIRFLOW_DB_*` values with the root stack's `POSTGRES_*` values.

## Visualizations

After extraction, run the visualization module in an environment with the Python dependencies installed:

```bash
python airflow/visualization/visualize_data.py
```

Review generated output before sharing it, particularly if you later add private or sensitive data.

## Scope and limitations

- The documented local path extracts subreddit posts to CSV and loads them into PostgreSQL.
- The repository also contains `airflow/dags/elt_reddit_pipeline.py`, which references AWS S3 and Redshift ETL scripts that are not present in the current repository tree. That DAG requires those scripts and AWS configuration before it can run.
- The Compose stacks are local development examples, not production deployment configurations.

## Security

- Reddit API and database credentials are injected through environment variables.
- Keep both `.env` and `airflow/.env` out of version control.
- Use unique credentials and do not expose the Airflow or PostgreSQL ports to the public internet.
- The default/local credentials that were present in Compose have been replaced with required environment variables.

## License

No license file is currently present in the repository. Add an explicit license before inviting reuse or redistribution.


## Optional AWS Terraform deployment

The Terraform Redshift configuration requires a master password supplied at runtime. Do not put it in tracked `.tfvars` files. Set the sensitive input through your shell, for example:

```bash
export TF_VAR_db_password='a-new-unique-password'
terraform -chdir=terraform init
terraform -chdir=terraform plan
```

PowerShell:

```powershell
$env:TF_VAR_db_password = "a-new-unique-password"
terraform -chdir=terraform init
terraform -chdir=terraform plan
```

Redshift is private by default and has no inbound CIDR rules by default. Only add a trusted, narrow client range when access is required, using `TF_VAR_redshift_ingress_cidr_blocks` (for example, a single administrator IP with a `/32` mask). Do not use `0.0.0.0/0`. Terraform state can contain sensitive values; store it in a protected backend and restrict access.
