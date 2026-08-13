# Deployment Guide

Follow these steps to deploy Movie Graph Explorer for the assignment submission.

## Prerequisites

- GitHub repository pushed with all code
- CognoDB Cloud instance running with seed data loaded
- Render account (free tier)
- Vercel account (free tier)

## Step 1: Seed CognoDB

```bash
cd backend
cp .env.example .env
# Add your CognoDB URI and password

python scripts/seed.py --clear
```

Verify data in the CognoDB console or via:

```bash
curl http://localhost:8000/health
```

## Step 2: Deploy Backend (Render)

1. Go to [render.com](https://render.com) → **New Web Service**
2. Connect your GitHub repo
3. Settings:
   - **Root Directory:** `backend`
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
4. Environment variables:
   ```
   NEO4J_URI=bolt+s://<your-instance>.databases.cognodb.cloud
   NEO4J_USER=cognodb
   NEO4J_PASSWORD=<your-password>
   CORS_ORIGINS=https://your-app.vercel.app
   ```
5. Deploy and note the URL (e.g. `https://movie-graph-api.onrender.com`)

Or use the Blueprint: **New → Blueprint** and point to `render.yaml`.

## Step 3: Deploy Frontend (Vercel)

1. Go to [vercel.com](https://vercel.com) → **Add New Project**
2. Import your GitHub repo
3. Settings:
   - **Root Directory:** `frontend`
   - **Framework Preset:** Vite
4. Environment variable:
   ```
   VITE_API_URL=https://movie-graph-api.onrender.com
   ```
5. Deploy and note the URL

## Step 4: Update CORS

Go back to Render and set `CORS_ORIGINS` to your Vercel URL. Redeploy if needed.

## Step 5: Verify

- [ ] `GET https://your-api.onrender.com/health` → `{"status":"ok","database":"connected"}`
- [ ] Frontend loads and shows movies
- [ ] Search works
- [ ] Explore page finds paths between actors
- [ ] Recommendations page returns results

## Step 6: Screen Recording (~2 min)

Record a walkthrough showing:

1. Home page with search
2. Movie detail with cast
3. Person detail with co-star network
4. Explore: shortest path between two actors
5. Recommendations from selected movies

Upload to Loom, YouTube (unlisted), or Google Drive.

## Step 7: Update README

Add your demo URL and recording link to the README **Demo** section.

## Step 8: Submit

Email **hr@wexa.ai** with subject:

```
CognoDB Assignment 2 – <Your Name>
```

Include:
- GitHub repository URL
- Live demo URL
- Screen recording link
- Note if repo is private (grant access to reviewers)

Keep your CognoDB instance running until you hear back.
