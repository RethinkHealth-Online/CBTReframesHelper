# CBT Reframes — Project Plan

Goal
- Build a local-first web app that identifies unhelpful thinking styles and suggests short reframes.

Scope (MVP)
- Single-page frontend (`frontend/index.html`) with a text box and results area.
- Flask backend (`backend/app.py`) exposing `POST /analyze`.
- Rule-based heuristics in `backend/cbt/heuristics.py` driven by `data/thinking_styles.json`.
- Unit tests in `tests/` and README with run instructions.

Files added
- `backend/requirements.txt`, `backend/app.py`
- `backend/cbt/heuristics.py`, `data/thinking_styles.json`
- `frontend/index.html`, `frontend/app.js`, `frontend/styles.css`
- `tests/test_heuristics.py`, `README.md`

Run & verify (local)
```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r backend/requirements.txt
FLASK_APP=backend/app.py flask run
# open http://127.0.0.1:5000/
```

Next steps (after MVP)
- Expand heuristics (synonyms, negation detection, weighting).
- Add optional semantic matching or LLM integration (opt-in; external API keys).
- Add session save/export and privacy notice; consider local-only storage.
- Improve UX: guided worksheet mode and configurable reframe templates.

Notes
- This MVP is local-first and offline-capable (no external calls by default).
