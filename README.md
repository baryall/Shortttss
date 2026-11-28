# CLIPFORGE AI

Turn long-form videos into vertical 9:16 Shorts with AI clip selection, animated subtitles and smart framing.
Built with Python, Streamlit, FFmpeg, Whisper and Google Gemini.

> **Status: Phase 1 of 6 complete.** Upload, authorized URL import, metadata, project storage and the full UI shell work.
> Later pages (analysis, clips, editor, export) show what's coming in each phase.

## Run locally
```bash
git clone <your-repo-url> && cd clipforge-ai
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
# Install FFmpeg: macOS `brew install ffmpeg` · Ubuntu `sudo apt install ffmpeg` · Windows `winget install ffmpeg`
cp .env.example .env            # optional until Phase 2; then add your Gemini key
streamlit run app.py
```
Run the tests: `pip install pytest && pytest -q tests`

## Gemini API key (needed from Phase 2)
1. Open [Google AI Studio](https://aistudio.google.com/apikey) and create an API key.
2. Locally: put it in `.env` as `GEMINI_API_KEY=...` or in `.streamlit/secrets.toml` (copy `secrets.toml.example`).
3. Never commit keys. `.env` and `secrets.toml` are git-ignored.

## Deploy on Streamlit Community Cloud
1. Push the repo to GitHub.
2. On [share.streamlit.io](https://share.streamlit.io) create a new app pointing at `app.py`.
3. In **Advanced settings → Secrets** add:
```toml
[gemini]
api_key = "YOUR_GOOGLE_AI_STUDIO_API_KEY"
```
`packages.txt` installs FFmpeg automatically.

## Local vs. cloud
| Component | Notes |
|---|---|
| Upload, metadata, project history | Runs anywhere. Cloud storage is **ephemeral**: files vanish when the app restarts. |
| Gemini analysis (Phase 2) | Cloud API, needs your key. |
| Whisper transcription (Phase 2) | Cloud's ~1 GB RAM fits only small models; local runs can use larger ones. |
| FFmpeg rendering, face tracking (Phases 3–4) | CPU-heavy: fine locally, slower on Community Cloud. |
| URL import | Many platforms block cloud-server IPs. If it fails, upload the file instead. |

## Responsible use
Only process videos you own or have permission to use. CLIPFORGE AI doesn't bypass DRM, logins or platform protections.

## Layout
`app.py` (navigation) · `config/` (settings) · `modules/` (video, AI logic) · `ui/` (pages) · `utils/` (validation, files) · `tests/`
