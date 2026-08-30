# AI Resume Analyzer

An end-to-end AI-powered resume screening and skill gap analysis tool.

```
ai-resume-analyzer/
│
├── frontend/                      ← Vite + React 18 app
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   │   ├── ATSScore.jsx       ← Animated circular score ring
│   │   │   ├── Loader.jsx         ← Full-overlay spinner
│   │   │   ├── PixelSnow.jsx      ← Three.js WebGL snow effect
│   │   │   ├── ResumeCard.jsx     ← Full / compact result card
│   │   │   ├── Skills.jsx         ← Matched / missing skill pills
│   │   │   ├── Suggestions.jsx    ← "Close the gap" recommendations
│   │   │   └── Upload.jsx         ← Drag-and-drop file zone
│   │   │
│   │   ├── pages/
│   │   │   ├── Home.jsx           ← Landing hero page
│   │   │   └── Dashboard.jsx      ← Candidate + Recruiter tabbed dashboard
│   │   │
│   │   ├── services/
│   │   │   └── api.js             ← All fetch calls to the backend
│   │   │
│   │   └── App.jsx                ← Root shell (nav + view routing)
│   │
│   └── package.json
│
├── backend/                       ← FastAPI app
│   ├── app.py                     ← Entry-point, router registration, CORS
│   │
│   ├── routes/
│   │   ├── upload.py              ← POST /api/upload
│   │   └── analyze.py             ← POST /api/recruiter/analyze & /api/candidate/analyze
│   │
│   ├── parser/
│   │   ├── pdf_parser.py          ← pdfplumber text extraction
│   │   └── docx_parser.py         ← docx2txt extraction + name heuristic
│   │
│   ├── ai/
│   │   ├── skills_data.py         ← Curated skill taxonomy & aliases
│   │   ├── skill_match.py         ← Skill extraction & gap analysis
│   │   ├── ats_score.py           ← TF-IDF similarity + blended score
│   │   └── llm_analysis.py        ← LLM enrichment stub (OpenAI/Gemini ready)
│   │
│   ├── database/
│   │   └── mongodb.py             ← Motor async client stub
│   │
│   ├── models/
│   │   └── resume.py              ← Pydantic response models
│   │
│   └── requirements.txt
│
├── uploads/                       ← Runtime upload storage
├── reports/                       ← Runtime report storage
└── README.md
```

## Quick Start

### Backend

```bash
cd backend
# Activate your existing virtual env
..\venv\Scripts\activate          # Windows
# or
source ../.venv/bin/activate      # macOS/Linux

python app.py
# Server runs at http://localhost:8000
# API docs at   http://localhost:8000/docs
```

### Frontend

```bash
cd frontend
npm install
npm run dev
# App runs at http://localhost:5173
```

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET`  | `/api/health` | Liveness check |
| `POST` | `/api/upload` | Upload a resume file to `uploads/` |
| `POST` | `/api/candidate/analyze` | Single resume × single JD → fit report |
| `POST` | `/api/recruiter/analyze` | Many resumes × single JD → ranked list |

## Adding LLM Support

Edit `backend/ai/llm_analysis.py` — the `llm_enrich()` stub is pre-wired and
documented. Install your SDK and uncomment the sample code.

## Enabling MongoDB

Edit `backend/database/mongodb.py` — uncomment the Motor client code and set
`MONGODB_URL` + `DB_NAME` environment variables (or add them to a `.env` file).
