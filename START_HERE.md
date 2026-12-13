# OpenShorts Studio — start here

This ZIP contains the OpenShorts backend, React dashboard, Docker configuration, render service, and documentation, with a refreshed clip-generator workspace.

## Fastest setup (Windows, macOS, Linux)

1. Install Docker Desktop (Windows/macOS) or Docker Engine + the Compose plugin (Linux).
2. Extract this ZIP and open a terminal in the `openshorts-redesigned` folder.
3. Start the services with `START_WINDOWS.bat` on Windows, `./start.sh` on macOS/Linux, or run:

   ```bash
   docker compose up --build
   ```

4. Open the dashboard at **http://localhost:5175**. The API is exposed at **http://localhost:8000** and the Remotion renderer at **http://localhost:3100**.
5. Open **Settings** in the dashboard and add the API keys for the features you plan to use. The clip generator needs a Gemini key unless you configure an OpenAI-compatible local model using `LLM_BASE_URL` and `LLM_MODEL`. AI Shorts, voiceover/dubbing, and social publishing each have their own optional provider keys.

The first Docker build is large: it installs the video/AI dependencies and downloads the transcription/detection models. Keep Docker running while the first build completes. CPU mode is the default; GPU acceleration is optional and documented in `README.md`.

## Local dashboard development (without Docker)

Requires Node.js 18 or newer.

```bash
cd dashboard
npm install
VITE_PROXY_TARGET=http://localhost:8000 npm run dev -- --host 0.0.0.0
```

The backend still needs to be running on port 8000. For a local backend, follow the Python and FFmpeg setup in `README.md`; Docker Compose is the simpler route.

## Before first use

- Review `.env.example` before exposing the service outside your own computer.
- Keep the dashboard and API behind a trusted network/reverse proxy; do not publish port 8000 openly without access controls.
- Only process videos you own or have permission to use.
- Add provider API keys only in the dashboard settings or server environment as documented; never commit secrets into the ZIP or source repository.

## About the supplied asset export

The source export supplied with this task contained source text for the application but represented original binary fonts and screenshots as `[Binary file]`. This package replaces those missing UI assets with generated local preview graphics and system-font fallbacks. Real demo MP4s were not in the export, so the landing and pricing pages use the generated screenshots as their local previews. The actual video-processing pipeline is preserved.
