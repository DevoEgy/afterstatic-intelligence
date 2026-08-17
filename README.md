# AFTERSTATIC Live Backend V1

This is a real server-side Agent backend plus a mobile web UI.

## Required secret
Set `OPENAI_API_KEY` on the server. Never put it in `web/index.html`.

## Local
Python 3.12 recommended:
pip install -r requirements.txt
set OPENAI_API_KEY=YOUR_KEY   (Windows)
export OPENAI_API_KEY=YOUR_KEY (macOS/Linux)
python backend.py

Open http://localhost:8000

## Deploy on Render
1. Create a GitHub repository and upload this folder.
2. In Render, create a new Web Service from that repo.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn --bind 0.0.0.0:$PORT backend:app`
5. Add environment variable:
   OPENAI_API_KEY = your key
6. Deploy.
7. Open the Render URL on Android Chrome.
8. Chrome menu -> Add to Home screen.

## Important
Do not commit a real API key. Rotate/revoke a key immediately if it is ever exposed publicly.

## Production V1 limitations
- No persistent database yet.
- No login/authentication yet.
- The AFTERSTATIC Brand Blueprint is not automatically uploaded into a vector store in this package.
- Add auth/rate limiting before sharing the public URL widely.
