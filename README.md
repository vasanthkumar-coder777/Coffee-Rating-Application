# The Great Coffee — Rating Application

A simple coffee voting application built with **Python Flask**, **SQLite**, HTML, CSS and JavaScript.

## Features
- Lists six coffee choices with their current vote counts.
- Every Vote (+) click adds one vote in the SQLite database.
- Votes remain saved after the Flask server is restarted.
- The list is sorted by vote count, highest first.
- The current leader is highlighted.
- An unknown coffee ID returns HTTP 404.

## Requirements
- Python 3.10 or newer
- pip

## Run on Windows (PowerShell)

1. Open this project folder in VS Code.
2. Open Terminal → New Terminal.
3. Create a virtual environment:

   ```powershell
   py -m venv .venv
   ```

4. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run this once in the current terminal and activate again:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\.venv\Scripts\Activate.ps1
   ```

5. Install Flask:

   ```powershell
   pip install -r requirements.txt
   ```

6. Start the app:

   ```powershell
   python app.py
   ```

7. Open **http://127.0.0.1:5000** in your browser.

The `coffee.db` SQLite database is created automatically the first time the app runs. Do not delete it if you want to keep your votes.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/items` | Get all coffees sorted by votes |
| POST | `/api/items/<id>/vote` | Add one vote to a coffee |

Example: `POST /api/items/1/vote`

An unknown ID returns `404 Not Found`.

## Project structure

```text
coffee-rating-app/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── app.js
```

## GitHub submission checklist
- Upload the source files and folders.
- Do not upload `.venv/`, `__pycache__/` or `coffee.db`.
- Add a screenshot of the running application to your repository if your internship submission requires one.
