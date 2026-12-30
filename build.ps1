$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$Csc = "C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe"

if (-not (Test-Path $Csc)) {
    throw "csc.exe not found at $Csc"
}

Write-Host "[1/4] Generating icons..."
python (Join-Path $Root "scripts\build_plugin_icons.py")
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "[2/4] Building universal bundled profile..."
python (Join-Path $Root "scripts\build_bundled_profile.py")
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "[3/4] Compiling GalleonNumBlock.exe..."
$BinDir = Join-Path $Root "de.galleon.numblock.sdPlugin\bin"
New-Item -ItemType Directory -Force -Path $BinDir | Out-Null
$OutExe = Join-Path $BinDir "GalleonNumBlock.exe"
$SrcFile = Join-Path $Root "src\GalleonNumBlock.cs"
& $Csc /nologo /target:winexe /platform:x64 /optimize+ `
    /r:System.Web.Extensions.dll /r:System.Drawing.dll `
    "/out:$OutExe" $SrcFile
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "[4/4] Running WebSocket test & packaging .streamDeckPlugin..."
python (Join-Path $Root "scripts\package_and_test.py")
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Build completed successfully!"
