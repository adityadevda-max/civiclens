# CivicLens (hackathon MVP)
Informational guide to Indian welfare schemes. Not production-ready.

## Run
    python -m venv .venv
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    python app.py                  # open http://127.0.0.1:5000

## How it works
`static/index.html` -> `POST /api/match` -> `app.py` -> `schemes.json`.
No API keys, database or external AI. Searches are not saved.

## Data rules
- `checked_on`: date key facts were matched to official-source search excerpts (not a full page review).
- `checked_on: null`: needs verification.
- `unconfirmed`: fields to verify against the official page.
- Before changing either, open the official source and read it.

## Next
Verify all records, add 7-17 more schemes, add Hindi.
