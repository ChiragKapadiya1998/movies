# Creates movie-graph-api on Render using API key from ~/.render/cli.yaml
$ErrorActionPreference = "Stop"

$yaml = Get-Content "$env:USERPROFILE\.render\cli.yaml" -Raw
if ($yaml -notmatch 'key:\s+(\S+)') { throw "Render API key not found" }
$apiKey = $Matches[1]

$envFile = Join-Path $PSScriptRoot "..\backend\.env"
$envMap = @{}
Get-Content $envFile | ForEach-Object {
    if ($_ -match '^\s*([^#=]+)=(.*)$') { $envMap[$Matches[1].Trim()] = $Matches[2].Trim() }
}

$vercelUrl = "https://frontend-fawn-rho-u5z0h80elz.vercel.app"

$body = @{
    type    = "web_service"
    name    = "movie-graph-api"
    ownerId = "tea-d96g8l7avr4c739e8tjg"
    repo    = "https://github.com/ChiragKapadiya1998/movies"
    branch  = "main"
    rootDir = "backend"
    envVars = @(
        @{ key = "NEO4J_URI"; value = $envMap.NEO4J_URI }
        @{ key = "NEO4J_USER"; value = $envMap.NEO4J_USER }
        @{ key = "NEO4J_PASSWORD"; value = $envMap.NEO4J_PASSWORD }
        @{ key = "CORS_ORIGINS"; value = "$vercelUrl,http://localhost:5173" }
    )
    serviceDetails = @{
        runtime            = "python"
        env                = "python"
        plan               = "free"
        region             = "oregon"
        envSpecificDetails = @{
            buildCommand = "pip install -r requirements.txt"
            startCommand = "uvicorn app.main:app --host 0.0.0.0 --port `$PORT"
        }
    }
} | ConvertTo-Json -Depth 8

$headers = @{
    Authorization  = "Bearer $apiKey"
    "Content-Type" = "application/json"
}

try {
    $response = Invoke-RestMethod -Method Post -Uri "https://api.render.com/v1/services" -Headers $headers -Body $body
    $response | ConvertTo-Json -Depth 8
} catch {
    if ($_.Exception.Response) {
        $reader = [System.IO.StreamReader]::new($_.Exception.Response.GetResponseStream())
        Write-Error $reader.ReadToEnd()
    }
    throw
}
