# Complete remaining assignment submission steps
# Run from repo root: .\scripts\complete-submission.ps1

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

Write-Host "`n=== Movie Graph Explorer — Submission Helper ===`n" -ForegroundColor Cyan

# 1. GitHub
Write-Host "[1/4] GitHub push" -ForegroundColor Yellow
if (-not (git remote get-url origin 2>$null)) {
    $username = Read-Host "Enter your GitHub username"
    git remote add origin "https://github.com/$username/movie-graph-explorer.git"
}
git branch -M main
Write-Host "Create an empty repo 'movie-graph-explorer' on GitHub if needed, then pushing..."
git push -u origin main

# 2. Render backend
Write-Host "`n[2/4] Render backend deploy" -ForegroundColor Yellow
Write-Host @"
1. Open https://render.com → New Web Service → connect this repo
2. Root Directory: backend
3. Build: pip install -r requirements.txt
4. Start: uvicorn app.main:app --host 0.0.0.0 --port `$PORT
5. Env vars: NEO4J_URI, NEO4J_USER=cognodb, NEO4J_PASSWORD, CORS_ORIGINS
6. Or use render.yaml Blueprint
"@

# 3. Vercel frontend
Write-Host "`n[3/4] Vercel frontend deploy" -ForegroundColor Yellow
Write-Host "Running: npx vercel deploy --prod (login if prompted)"
Set-Location "$Root\frontend"
$apiUrl = Read-Host "Enter Render backend URL (e.g. https://movie-graph-api.onrender.com)"
$env:VITE_API_URL = $apiUrl
npx vercel deploy --prod --yes
Set-Location $Root

# 4. Email
Write-Host "`n[4/4] Email submission" -ForegroundColor Yellow
$repoUrl = Read-Host "GitHub repo URL"
$demoUrl = Read-Host "Vercel demo URL"
$recordingUrl = Read-Host "Screen recording URL (or press Enter to use repo file)"
if (-not $recordingUrl) { $recordingUrl = "$repoUrl/blob/main/docs/demo/walkthrough.webm" }

$subject = "CognoDB Assignment 2 – Chirag Kapadiya"
$body = @"
Hello,

Please find my CognoDB Assignment 2 submission below.

GitHub repository: $repoUrl
Live demo: $demoUrl
Screen recording: $recordingUrl

Project: Movie Graph Explorer — graph-powered movie/actor exploration with co-star networks, shortest paths, and recommendations.

Stack: CognoDB Cloud, FastAPI, React + TypeScript.

The CognoDB instance remains running for your review.

Thank you,
Chirag Kapadiya
chiragkapadiya1998@gmail.com
"@

$body | Set-Content -Path "$Root\SUBMISSION_EMAIL.txt" -Encoding UTF8
Write-Host "Email draft saved to SUBMISSION_EMAIL.txt" -ForegroundColor Green
Write-Host "Send to: hr@wexa.ai" -ForegroundColor Green
Write-Host "Subject: $subject" -ForegroundColor Green

Start-Process "mailto:hr@wexa.ai?subject=$([uri]::EscapeDataString($subject))"

Write-Host "`nDone! Update README Demo section with your live URLs.`n" -ForegroundColor Cyan
