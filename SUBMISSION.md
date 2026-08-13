# Assignment Submission

Use this checklist and email draft when submitting to Wexa AI.

## Pre-submit checklist

- [x] CognoDB instance seeded (`python scripts/seed.py --clear`)
- [x] Local app verified (backend `/health`, frontend pages)
- [x] README updated with screenshots and query documentation
- [x] Screen recording captured (`docs/demo/walkthrough.webm`)
- [ ] GitHub repository pushed (see commands below)
- [ ] Backend deployed on Render
- [ ] Frontend deployed on Vercel
- [ ] Live demo URL added to README **Demo** section
- [ ] Screen recording uploaded to Loom/YouTube/Drive (optional but recommended for reviewers)
- [ ] Email sent to hr@wexa.ai

## GitHub push (first time)

```powershell
cd c:\Users\chiku\Documents\movie-graph-explorer

# Create an empty repo on GitHub named "movie-graph-explorer", then:
git remote add origin https://github.com/YOUR_USERNAME/movie-graph-explorer.git
git branch -M main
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

GitHub repository: https://github.com/YOUR_USERNAME/movie-graph-explorer
Live demo: https://YOUR_APP.vercel.app
Screen recording: https://YOUR_RECORDING_LINK (or see docs/demo/walkthrough.webm in the repo)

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
