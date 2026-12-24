<#
.SYNOPSIS
  Display a hypothetical migration plan from fictional fixture data.
.DESCRIPTION
  Offline only; invokes the Python planner and formats its results.
  No sign-in, API request, account change or cloud migration.
#>
[CmdletBinding()]
param(
    [string]$InputPath = (Join-Path $PSScriptRoot '../sample-data/ready.json'),
    [string]$PythonCommand = 'python3'
)
$ErrorActionPreference = 'Stop'
if (-not (Get-Command $PythonCommand -ErrorAction SilentlyContinue)) {
    throw "Python command unavailable: $PythonCommand"
}
$file = (Resolve-Path -LiteralPath $InputPath).Path
$json = & $PythonCommand (Join-Path $PSScriptRoot 'plan_migration.py') $file
$code = $LASTEXITCODE
if ($code -notin @(0, 2)) {
    Write-Error "Plan evaluation failed (exit $code)." -ErrorAction Continue
    exit 3
}
$result = ($json -join [Environment]::NewLine) | ConvertFrom-Json
Write-Host ("Scenario: {0}" -f $result.scenario_id)
if ($result.waves.Count -gt 0) {
    $result.waves | Format-Table wave, phase, account_count, @{Label='groups';Expression={$_.groups -join ', '}} -AutoSize
}
$result.groups | Format-Table group_id, account_count, decision, wave, @{Label='reasons';Expression={$_.reasons -join '; '}} -Wrap
Write-Host ("Decision: {0} | Proposed groups={1} Held groups={2} Proposed accounts={3} Held accounts={4} Waves={5}" -f $result.decision, $result.summary.groups_proposed, $result.summary.groups_held, $result.summary.accounts_proposed, $result.summary.accounts_held, $result.summary.waves)
Write-Host $result.scope
exit $code
