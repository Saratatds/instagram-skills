# Copies the skills to ~/.claude/skills. Skills you already have are kept. Add -Update to replace them with this repo's version.
param([switch]$Update, [string]$Target = (Join-Path $HOME '.claude\skills'))
New-Item -ItemType Directory -Force $Target | Out-Null
foreach ($s in Get-ChildItem (Join-Path $PSScriptRoot 'skills') -Directory) {
    $to = Join-Path $Target $s.Name
    if ((Test-Path $to) -and -not $Update) { "kept     $($s.Name)"; continue }
    New-Item -ItemType Directory -Force $to | Out-Null
    Copy-Item (Join-Path $s.FullName '*') $to -Recurse -Force
    "installed $($s.Name)"
}
