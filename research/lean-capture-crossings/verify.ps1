param([string]$SharedLean = (Join-Path (Split-Path (Split-Path $PSScriptRoot -Parent) -Parent) '..\Lean_Research'))
$ErrorActionPreference='Stop'
$SharedLean=(Resolve-Path -LiteralPath $SharedLean).Path
$sources=$PSScriptRoot
$modules=@('OneCrossing','TwoZeroBound','EndpointCertificate','FinalExact','CaptureManuscript20261208','SpectralKernel')
$build=Join-Path $env:TEMP ("fick-robin-audit-"+[guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $build | Out-Null
$previous=$env:LEAN_PATH
$env:LEAN_PATH=$build
Push-Location -LiteralPath $SharedLean
try {
  & lake env lean --version
  if($LASTEXITCODE){throw 'Unable to start Lean'}
  Write-Output "Mathlib: $(git -C .lake/packages/mathlib rev-parse HEAD)"
  foreach($m in $modules){
    $p=Join-Path $sources "$m.lean"
    Write-Output "CHECK $m | $((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash)"
    & lake env lean -R $sources -o (Join-Path $build "$m.olean") $p
    if($LASTEXITCODE){throw "Lean check failed: $m"}
  }
  Write-Output 'PASS: all modules rebuilt'
}
finally {
  Pop-Location
  $env:LEAN_PATH=$previous
  $target=(Resolve-Path -LiteralPath $build).Path
  $temp=(Resolve-Path -LiteralPath $env:TEMP).Path
  if ((Split-Path -Parent $target) -eq $temp -and
      (Split-Path -Leaf $target) -match '^fick-robin-audit-[0-9a-f]{32}$') {
    Remove-Item -LiteralPath $target -Recurse -Force
  }
}
