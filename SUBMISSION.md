# Assignment Submission

Use this checklist and email draft when submitting to Wexa AI.

## Pre-submit checklist

- [x] CognoDB instance seeded (`python scripts/seed.py --clear`)
- [x] Local app verified (backend `/health`, frontend pages)
- [x] README updated with screenshots and query documentation
- [x] Screen recording captured (`docs/demo/walkthrough.webm`)
- [x] GitHub repository pushed
- [x] Backend deployed on Render — https://movie-graph-api.onrender.com
- [x] Frontend deployed on Vercel — https://frontend-fawn-rho-u5z0h80elz.vercel.app
- [x] Live demo URL added to README **Demo** section
- [x] Screen recording in repo (`docs/demo/walkthrough.webm`)
- [x] Email draft prepared — see [SUBMISSION_EMAIL.txt](SUBMISSION_EMAIL.txt) (mailto opened; click Send in your mail app)

## GitHub push (first time)

```powershell
cd c:\Users\chiku\Documents\movie-graph-explorer

# Repository (already pushed):
# https://github.com/ChiragKapadiya1998/movies

git remote set-url origin https://github.com/ChiragKapadiya1998/movies.git
git push -u origin main
```

If the repo is **private**, grant access to Wexa reviewers when you email.

## Deploy (Render + Vercel)

Follow [DEPLOY.md](DEPLOY.md). Summary:

1. **Render** — Web Service, root `backend/`, env: `NEO4J_URI`, `NEO4J_USER`, `NEO4J_PASSWORD`, `CORS_ORIGINS`
2. **Vercel** — root `frontend/`, env: `VITE_API_URL=https://your-api.onrender.com`
3. Update Render `CORS_ORIGINS` with your Vercel URL
4. Verify: `GET https://your-api.onrender.com/health`

## Email draft

**To:** hr@wexa.ai  
**Subject:** CognoDB Assignment 2 – Chirag Kapadiya

```
Hello,

Please find my CognoDB Assignment 2 submission below.

GitHub repository: https://github.com/ChiragKapadiya1998/movies
Live demo: https://frontend-fawn-rho-u5z0h80elz.vercel.app
Screen recording: https://github.com/ChiragKapadiya1998/movies/blob/main/docs/demo/walkthrough.webm

Project: Movie Graph Explorer — a graph-powered web app for exploring movies, actors, co-star networks, shortest paths between actors, and graph-based recommendations.

Stack: CognoDB Cloud (openCypher/Bolt), FastAPI + Neo4j Python driver, React + TypeScript.

The CognoDB instance remains running for your review.

Thank you,
Chirag Kapadiya
chiragkapadiya1998@gmail.com
```

Replace `YOUR_USERNAME`, `YOUR_APP`, and `YOUR_RECORDING_LINK` before sending.

## Upload screen recording (recommended)

The repo includes `docs/demo/walkthrough.webm`. For easier review, also upload it to:

- [Loom](https://www.loom.com/) (free)
- YouTube (unlisted)
- Google Drive (anyone with link)

Then paste that URL in the email and README **Demo** section.
