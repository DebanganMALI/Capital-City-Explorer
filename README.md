# Capital City Explorer

A small Streamlit app that looks up a country's capital, flag, population, continent and a short fun fact/description using DBpedia.

Features
- Type any country name (common English name) and get a quick summary.
- Backed by the DBpedia SPARQL endpoint.
- Local JSON caching to reduce repeated queries.

Requirements
- Python 3.8+
- See `requirements.txt` for exact packages.

Quick start (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run src/app.py
```

Notes
- DBpedia is a public knowledge graph. Heavy automated usage may be rate-limited — the app uses a simple local cache to avoid repeat queries.
- If a country isn't found, try alternate English names (e.g. "United States" vs "United States of America").

Troubleshooting
- If you see import errors, ensure the virtual environment is activated and `pip install -r requirements.txt` completed successfully.
- If images do not load, DBpedia may not have a thumbnail for that country.

## Deployment

### Docker
Build and run with Docker:
```bash
docker build -t capital-city-explorer .
docker run -p 8501:8501 capital-city-explorer
```
Then open http://localhost:8501

### Streamlit Cloud
1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repo and select `app.py` as the main file
4. Click "Deploy"

The app will be live at your custom Streamlit Cloud URL.

### Other Platforms (Heroku, Azure, GCP)
- Use the provided `Dockerfile` for containerized deployments
- Ensure port 8501 is exposed and environment variables are set if needed
- For Heroku: add a `Procfile` with `web: streamlit run src/app.py --server.port=$PORT`
