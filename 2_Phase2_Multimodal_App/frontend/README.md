# Frontend (React + Vite + Tailwind)

The Phase 2 web app provides scan upload, modality selection, optional clinical-context input, results, Grad-CAM visualisations and a structured PDF report. It is a local research interface, not a clinical product.

## Run the production app

From the repository root, double-click `START_Phase2_Multimodal_App.bat`.

Alternatively, from `2_Phase2_Multimodal_App/`, run:

```bat
run.bat
```

The Phase 2 launcher installs Python dependencies, downloads available model checkpoints, builds this frontend when `dist/index.html` is absent, and starts the API and UI at [http://127.0.0.1:8000](http://127.0.0.1:8000). After changing frontend source, rebuild with:

```bat
run.bat rebuild
```

Node.js is required for the frontend build. The generated `dist/` and `node_modules/` folders are not committed.

## Development with hot reload

Use two terminals. Run these commands from `2_Phase2_Multimodal_App/`.

Terminal 1 — backend:

```powershell
.venv\Scripts\python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

Terminal 2 — frontend:

```powershell
cd frontend
npm ci
npm run dev
```

Vite serves the development UI at [http://localhost:5173](http://localhost:5173) and proxies `/api` to the backend. Set `VITE_API_URL` only if the backend runs elsewhere.

## Main files

| File | Purpose |
|---|---|
| `src/lib/api.js` | Backend calls: `POST /studies`, `POST /patients/{id}/analyze`, report retrieval and heatmaps |
| `src/pages/Dashboard.jsx` | Upload cards, optional clinical-context input, NLP/Grad-CAM results and patient report |
| `src/components/Ultrasound.jsx` | Ultrasound clip checks; analysis remains in development |
| `src/lib/report.js` | PDF report layout |
| `src/components/Progress.jsx` | Analysis progress display |
| `src/components/Viewer.jsx` | Image, DICOM and NIfTI viewer components |

Patient references must be pseudonyms matching `^[A-Za-z0-9._-]{1,64}$`. If left empty, the app generates a random reference. Never enter real patient identifiers or records.
