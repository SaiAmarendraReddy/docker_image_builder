# Build docker image 

## How to use
1. <b>Clone this code.</b>
2. <b>create virtual env</b>
- Eg: `uv venv`
3. <strong>if linux </strong>`source .venv/bin/activate`, if windows follow the suggestion showed in the terminal
4. <strong>sync the packages </strong> `uv sync`

## If we have docker-compose.yml file in your repository
- **CMD:** `uv run --env-file .env main.py` **--repo-name** `username/repo` **--branch** `main | <your respective branch>` **--docker-compose-env** `<path of you compose env file>` </br>
Eg: `uv run --env-file .env main.py --repo kumar/testing --branch testing --docker-compose-env repo/testing/.compose.version `
* **Note:** make sure if version file is exist in the repo folder, need to prefix with </br> `--docker-compose-env repo/repository_folder_name(i.e.,testing)/.compose.version`
* **Note:** if we have multiple env files for docker compose you can mentioned like </br>`--docker-compose-env /home/user/compose.env`

