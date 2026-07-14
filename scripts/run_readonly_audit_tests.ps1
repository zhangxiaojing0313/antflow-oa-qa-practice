param()

$ErrorActionPreference = 'Stop'
$project = Split-Path -Parent $PSScriptRoot
$resultDir = Join-Path $project 'reports\current'
$evidenceDir = Join-Path $resultDir 'evidence'
New-Item -ItemType Directory -Force -Path $evidenceDir | Out-Null

$required = @(
    'ANTFLOW_SOURCE_ROOT',
    'ANTFLOW_HISTORICAL_LOG',
    'ANTFLOW_DB_URL',
    'ANTFLOW_DB_USER',
    'ANTFLOW_DB_PASSWORD',
    'ANTFLOW_MYSQL_CONNECTOR_JAR'
)
$missing = @($required | Where-Object { -not [Environment]::GetEnvironmentVariable($_) })
if ($missing.Count -gt 0) {
    throw "Missing required environment variable names: $($missing -join ', ')"
}

$env:ANTFLOW_EVIDENCE_DIR = $evidenceDir
[ordered]@{
    capturedAt = (Get-Date).ToString('o')
    baseUrlConfigured = [bool]$env:ANTFLOW_BASE_URL
    sourceRootConfigured = [bool]$env:ANTFLOW_SOURCE_ROOT
    historicalLogConfigured = [bool]$env:ANTFLOW_HISTORICAL_LOG
    databaseUrlConfigured = [bool]$env:ANTFLOW_DB_URL
    databaseUserConfigured = [bool]$env:ANTFLOW_DB_USER
    databasePasswordConfigured = [bool]$env:ANTFLOW_DB_PASSWORD
    connectorJarPresent = [bool](Test-Path -LiteralPath $env:ANTFLOW_MYSQL_CONNECTOR_JAR)
    databaseMode = 'READ_ONLY_TRANSACTION_WITH_ROLLBACK'
    mutationEndpointsCalled = $false
} | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath (Join-Path $resultDir 'environment.json') -Encoding UTF8

$html = Join-Path $resultDir 'pytest-report.html'
$junit = Join-Path $resultDir 'junit.xml'
$console = Join-Path $resultDir 'console.log'

Push-Location $project
try {
    & python -m pytest tests -v --html=$html --self-contained-html --junitxml=$junit 2>&1 | Tee-Object -FilePath $console
    $code = $LASTEXITCODE
}
finally {
    Pop-Location
}

[ordered]@{
    exitCode = $code
    completedAt = (Get-Date).ToString('o')
    knownConsistencyFailureMustRemainVisible = $true
} | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $resultDir 'run-result.json') -Encoding UTF8

exit $code

