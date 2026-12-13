<#
.SYNOPSIS
    Post-cutover health validation for Azure Front Door and Regional Application Gateways.
#>
param(
    [Parameter(Mandatory = $false)]
    [string[]]$Endpoints = @("https://example-frontdoor.azurefd.net/health"),

    [Parameter(Mandatory = $false)]
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"

foreach ($url in $Endpoints) {
    if ($DryRun) {
        Write-Output "[DRY-RUN] Would probe endpoint: $url"
        continue
    }
    $response = Invoke-WebRequest -Uri $url -Method Get -TimeoutSec 15 -UseBasicParsing
    if ($response.StatusCode -ne 200) {
        throw "Health probe failed for $url with status $($response.StatusCode)"
    }
    Write-Output "[OK] $url returned HTTP $($response.StatusCode)"
}
