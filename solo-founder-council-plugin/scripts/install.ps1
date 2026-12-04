<#
.SYNOPSIS
  Install solo-founder-council skill for Claude Code, Google Antigravity, OpenAI Codex, and/or Cursor on Windows.
.EXAMPLE
  .\scripts\install.ps1 -Target all -Scope global
  .\scripts\install.ps1 -Target antigravity -Scope project
#>
param(
    [ValidateSet("all", "antigravity", "claude", "codex", "cursor")]
    [string]$Target = "all",

    [ValidateSet("global", "project")]
    [string]$Scope = "global",

    [string]$ProjectDir = (Get-Location).Path
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$SkillName = "solo-founder-council"
$SkillSrc = Join-Path $RepoRoot "skills\$SkillName"

if (-not (Test-Path $SkillSrc)) {
    Write-Error "Skill source not found at $SkillSrc"
    exit 1
}

function Copy-Skill($DestParent, $Label) {
    $Dest = Join-Path $DestParent $SkillName
    New-Item -ItemType Directory -Force -Path $DestParent | Out-Null
    if (Test-Path $Dest) {
        Remove-Item -Recurse -Force $Dest
    }
    Copy-Item -Recurse -Force $SkillSrc $Dest
    Write-Host "[OK] Installed ($Label) -> $Dest" -ForegroundColor Green
}

$Targets = if ($Target -eq "all") { @("antigravity", "claude", "codex", "cursor") } else { @($Target) }

foreach ($t in $Targets) {
    if ($Scope -eq "global") {
        switch ($t) {
            "antigravity" { Copy-Skill (Join-Path $env:USERPROFILE ".gemini\antigravity\skills") "Antigravity Global" }
            "claude"      { Copy-Skill (Join-Path $env:USERPROFILE ".claude\skills") "Claude Code Global" }
            "codex"       { Copy-Skill (Join-Path $env:USERPROFILE ".codex\skills") "Codex Global" }
            "cursor"      { Copy-Skill (Join-Path $env:USERPROFILE ".cursor\skills") "Cursor Global" }
        }
    } else {
        switch ($t) {
            "antigravity" { Copy-Skill (Join-Path $ProjectDir ".agent\skills") "Antigravity Project" }
            "claude"      { Copy-Skill (Join-Path $ProjectDir ".claude\skills") "Claude Code Project" }
            "codex"       { Copy-Skill (Join-Path $ProjectDir ".agents\skills") "Codex Project" }
            "cursor"      { Copy-Skill (Join-Path $ProjectDir ".cursor\skills") "Cursor Project" }
        }
    }
}

Write-Host "`nDone! For Claude Code plugin mode, you can also run: claude --plugin-dir `"$RepoRoot`"" -ForegroundColor Cyan
