# Local AI-Powered CRUD API

**Name:** Ritu Patel

A FastAPI backend that stores notes in SQLite, answers questions with a local
Llama model through Ollama, and runs as a systemd service on Linux (WSL).

## Install and run

    sudo apt install -y python3-venv python3-pip git curl zstd
    curl -fsSL https://ollama.com/install.sh | sh
    ollama pull llama3.2
    git clone https://github.com/ritupatel114/local-ai-api.git
    cd local-ai-api
    python3 -m venv venv
    venv/bin/pip install -r requirements.txt
    venv/bin/uvicorn app.main:app --port 8000

Open http://localhost:8000/docs

## Run as a service

Put your own username and path in `local-ai-api.service`, then:

    sudo cp local-ai-api.service /etc/systemd/system/
    sudo systemctl daemon-reload
    sudo systemctl enable --now local-ai-api
    journalctl -u local-ai-api -n 30 --no-pager

## Endpoints

| Method | Address | What it does |
|---|---|---|
| GET | /health | Check the app is running |
| POST | /notes | Create a note |
| GET | /notes | List all notes |
| GET | /notes/{note_id} | Get one note |
| PUT | /notes/{note_id} | Update a note |
| DELETE | /notes/{note_id} | Delete a note |
| POST | /ai/ask | Ask the AI and save the answer |
| GET | /ai/history | Show saved questions and answers |

## Model used

`llama3.2` (2 GB). My laptop has 7.5 GB RAM available to WSL, so it can run this
model, which gives better answers than the 1b version.

## One problem I faced

`unzip` showed "cannot find or open" because the zip file was not yet in the
Windows Downloads folder. I downloaded it there and ran the command again.

## Screenshots

![Ollama](screenshots/1.png)
![API docs](screenshots/2.png)
![AI and history](screenshots/3.png)
![Service after restart](screenshots/4.png)
![Logs](screenshots/5.png)
