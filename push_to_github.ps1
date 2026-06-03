$ErrorActionPreference = "Stop"

Write-Host "Repository: anhaisheng0524-cell/Learn-and-accumulate-via-AI"
Write-Host "Pushing local main branch to GitHub..."

$env:GIT_TERMINAL_PROMPT = "0"
git -c http.proxy= -c https.proxy= push origin main

Write-Host "Done."
