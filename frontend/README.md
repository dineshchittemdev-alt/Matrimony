# TeluguMatrimony Frontend

This is a minimal static frontend for development.

Run the backend (from `TeluguMatrimony/backend`):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Serve the frontend (from `TeluguMatrimony/frontend`):

```powershell
# simple Python static server
python -m http.server 3000
# then open http://localhost:3000
```

The backend allows CORS for development so the frontend can call `http://localhost:8000`.

Extend `index.html` and `app.js` to add login/profile flows that call your API endpoints.
