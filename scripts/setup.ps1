# Creates .venv, installs pinned packages, runs the health check and tests.
Set-Location (Split-Path $PSScriptRoot -Parent)

function Step([string]$exe, [string[]]$arguments) {
    Write-Host "> $exe $($arguments -join ' ')" -ForegroundColor Cyan
    & $exe @arguments
    if ($LASTEXITCODE -ne 0) { Write-Host "Step failed. Copy the output above." -ForegroundColor Red; exit 1 }
}

Step 'py' @('-3.14', '--version')
if (-not (Test-Path '.venv')) { Step 'py' @('-3.14', '-m', 'venv', '.venv') }
$python = '.\.venv\Scripts\python.exe'
Step $python @('-m', 'pip', 'install', '--upgrade', 'pip')
foreach ($group in 'core', 'ml', 'dashboard', 'dev', 'deep') {
    Step $python @('-m', 'pip', 'install', '-r', "requirements\$group.txt")
}
Step $python @('-m', 'pip', 'install', '--no-deps', '-e', '.')
Step $python @('-m', 'pip', 'check')
& $python -m pip freeze --exclude-editable | Out-File requirements.lock.txt -Encoding ascii
Step $python @('scripts\healthcheck.py')
Step $python @('-m', 'pytest', '-v')
Write-Host 'Phase 1 setup complete.' -ForegroundColor Green
