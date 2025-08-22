# From Google AI Studio to "production" with Streamlit

You need a Gemini API key and store it to `.env` (see `.env-example`) and `.streamlit/secrets.toml` (see `.streamlit/secrets.toml`). If you just play a bit with this usecase... cost with Gemini Flash model should be a few cents.

Check `*_fallback` notebook and script for completed solution. The others are from where we started in the presentation in case you want to try yourself.

## Python setup

Setup venv: 
- `python -m venv .venv`
- `source .venv/bin/activate`

Install requirements:
- `pip install -r requirements.txt`


## Run streamlit
`python -m streamlit run streamlit_app_fallback.py`