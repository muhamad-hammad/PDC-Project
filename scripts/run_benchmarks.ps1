param(
    [string]$BuildDir = "build",
    [string]$OutputDir = "results",
    [int[]]$JobCounts = @(10000, 50000, 100000, 250000),
    [int]$MaxOperand = 30,
    [int]$Repeats = 10,
    [int]$Seed = 12345
)

$ErrorActionPreference = "Stop"
$binary = Join-Path $BuildDir "unary.exe"
if (-not (Test-Path $binary)) { $binary = Join-Path $BuildDir "unary" }
if (-not (Test-Path $binary)) { throw "Could not find the built unary executable in $BuildDir" }
New-Item -ItemType Directory -Force -Path $OutputDir | Out-Null
$repoRoot = Split-Path -Parent $PSScriptRoot

foreach ($jobs in $JobCounts) {
    $raw = Join-Path $OutputDir "raw-$jobs.csv"
    Write-Host "Benchmarking $jobs jobs -> $raw"
    & $binary bench $jobs $MaxOperand $Repeats $Seed | Set-Content -Encoding utf8 $raw
    if ($LASTEXITCODE -ne 0) { throw "Benchmark failed for $jobs jobs" }
}

$combined = Join-Path $OutputDir "raw-all.csv"
$first = $true
foreach ($jobs in $JobCounts) {
    $raw = Join-Path $OutputDir "raw-$jobs.csv"
    if ($first) {
        Get-Content $raw | Set-Content -Encoding utf8 $combined
        $first = $false
    } else {
        Get-Content $raw | Select-Object -Skip 1 | Add-Content -Encoding utf8 $combined
    }
}

& py -3 (Join-Path $repoRoot "analysis\plot.py") $combined
if ($LASTEXITCODE -ne 0) { throw "Could not generate benchmark summaries and graphs" }
Write-Host "Benchmark collection and graph generation complete in $OutputDir"
