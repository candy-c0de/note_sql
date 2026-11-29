## notes_api
This project is very similar to my `notiz.api` repo, but includes additional features, SQL integration, and uses English throughout.

# Installation

Note: All commands are intended for Linux.

Python 3 must be installed:
```bash
sudo apt update && sudo apt install python3
```

Create and activate a virtual environment:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

The following libraries must be installed:
```bash
pip install fastapi pydantic uvicorn
```

Start Uvicorn (in the same directory where `main.py` is located):
```bash
uvicorn main:app --reload
```

# Usage

Base URL: `http://127.0.0.1:8000`

`POST /create` (Create a new note; JSON body: `id`, `title`, and `note`)

`GET /read` (Retrieve all stored notes)

`POST /update/{id_url}` (Update an existing note by ID; JSON body: `id`, `title`, and `note`)

`DELETE /delete/{id_del}` (Delete a note by ID)

*(The endpoints can be tested under `/docs`)*
