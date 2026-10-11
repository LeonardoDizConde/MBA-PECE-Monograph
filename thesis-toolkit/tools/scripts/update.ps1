<#
.SYNOPSIS
Atualiza o thesis-toolkit\ a partir do repositório oficial do toolkit.

.DESCRIPTION
Equivalente do update.sh para Windows sem Git Bash:
  1. descobre a versão: a ÚLTIMA RELEASE (tag) do repositório, ou o Reference informado (branch,
     tag ou commit; sem release publicada, usa TOOLKIT_DEFAULT_REF de tools.env, "main");
  2. baixa essa versão do GitHub (.zip) e mostra o que mudaria;
  3. PEDE CONFIRMAÇÃO (-Yes dispensa) antes de copiar e de executar qualquer coisa baixada;
  4. guarda uma cópia dos arquivos que vai substituir em
     thesis\.local\backup\toolkit-<AAAAMMDDHHMM>\ (nada que você editou se perde);
  5. copia o thesis-toolkit\ novo por cima do seu (arquivos que só existem no seu, como templates
     que você criou, são mantidos);
  6. roda o setup-root.ps1 -Skip, que mescla .vscode\*.json, acrescenta o -include ao Makefile e
     cria o que faltar em thesis\.
A pasta thesis\ (o seu trabalho) nunca é alterada, a não ser para criar o backup e os arquivos
que faltam. O repositório vem de TOOLKIT_REPOSITORY em tools.env
(formato DONO/REPO; vale para qualquer fork ou nome de repositório).

Segurança: o conteúdo baixado não é verificado por assinatura e o setup-root baixado é executado.
Atualize só de repositórios em que você confia (-Repository aceita qualquer fork).

.PARAMETER Reference
Release (tag), branch ou commit. Padrão: a última release.

.PARAMETER Repository
Outro repositório (um fork), no formato DONO/REPO.

.PARAMETER Yes
Não pergunta antes de aplicar (necessário sem terminal, como no CI).

.PARAMETER DryRun
Só mostra o que mudaria.

.PARAMETER Force
Atualiza mesmo com alterações não commitadas em thesis-toolkit\ ou já na versão mais recente.

.EXAMPLE
powershell -ExecutionPolicy Bypass -File thesis-toolkit\tools\scripts\update.ps1 -DryRun
#>
[CmdletBinding()]
param(
    [Parameter(Position = 0)][string]$Reference,
    [string]$Repository,
    [switch]$Yes,
    [switch]$DryRun,
    [switch]$Force
)

$ErrorActionPreference = 'Stop'

$repositoryRoot = (Resolve-Path (Join-Path $PSScriptRoot '..\..\..')).Path
$toolkitDirectory = Join-Path $repositoryRoot 'thesis-toolkit'
$toolsEnvironment = Join-Path $toolkitDirectory 'tools\scripts\tools.env'

function Read-Tool([string]$Key) {
    if (-not (Test-Path -LiteralPath $toolsEnvironment)) { return $null }
    $line = Select-String -LiteralPath $toolsEnvironment -Pattern ("^{0}=(.+)$" -f $Key) | Select-Object -First 1
    if ($line) { return $line.Matches[0].Groups[1].Value.Trim() }
    return $null
}

function Test-InteractiveConsole {
    try { return [Environment]::UserInteractive -and -not [Console]::IsInputRedirected }
    catch { return $false }
}

# Repositório de origem: -Repository, depois THESIS_TOOLKIT_REPOSITORY, depois tools.env. Nada fixo no código.
if (-not $Repository) { $Repository = $env:THESIS_TOOLKIT_REPOSITORY }
if (-not $Repository) { $Repository = Read-Tool 'TOOLKIT_REPOSITORY' }
if (-not $Repository) { throw 'do not know where to download the toolkit from: use -Repository OWNER/REPO or set TOOLKIT_REPOSITORY in tools.env.' }
if ($Repository -notmatch '^[A-Za-z0-9._-]+/[A-Za-z0-9._-]+$') { throw "invalid repository: $Repository" }
if ($Reference -and $Reference -notmatch '^[A-Za-z0-9._/-]+$') { throw "invalid ref: $Reference" }
if ($Reference -and $Reference.StartsWith('-')) { throw "invalid ref: $Reference" }
if ($env:DEV_DRY_RUN) { $DryRun = $true }

$customArchive = $env:THESIS_TOOLKIT_ARCHIVE_URL
$headers = @{ 'User-Agent' = 'thesis-toolkit-update' }

# Sem Reference: a última release; se o repositório não tem release, o branch padrão.
if (-not $Reference) {
    $Reference = Read-Tool 'TOOLKIT_DEFAULT_REF'
    if (-not $Reference) { $Reference = 'main' }
    if (-not $customArchive) {
        try {
            $release = Invoke-RestMethod -Uri "https://api.github.com/repos/$Repository/releases/latest" -Headers $headers
            if ($release.tag_name -match '^[A-Za-z0-9._/-]+$') { $Reference = $release.tag_name }
        }
        catch { }
    }
}

$archiveUrl = $customArchive
if (-not $archiveUrl) { $archiveUrl = "https://codeload.github.com/$Repository/zip/$Reference" }
Write-Host "==> official toolkit: $Repository ($Reference)"

# Commit da versão remota, para informar e evitar atualizar à toa.
$remoteVersion = $null
if (-not $customArchive) {
    try {
        $shaHeaders = @{ 'User-Agent' = 'thesis-toolkit-update'; 'Accept' = 'application/vnd.github.sha' }
        $remoteVersion = ([string](Invoke-RestMethod -Uri "https://api.github.com/repos/$Repository/commits/$Reference" -Headers $shaHeaders)).Trim()
    }
    catch { $remoteVersion = $null }
}
$installedFile = Join-Path $toolkitDirectory '.toolkit-version'
$installedVersion = $null
if (Test-Path -LiteralPath $installedFile) {
    $parts = (Get-Content -LiteralPath $installedFile -TotalCount 1) -split '\s+'
    if ($parts.Count -ge 3) { $installedVersion = $parts[2] }
}
if ($remoteVersion -and $remoteVersion -eq $installedVersion -and -not $Force) {
    Write-Host "already on the latest version ($($remoteVersion.Substring(0, [Math]::Min(12, $remoteVersion.Length)))). Use -Force to reapply."
    return
}

# Alterações locais não commitadas em thesis-toolkit\ (o .toolkit-version fica de fora).
if (-not $Force -and (Get-Command git -ErrorAction SilentlyContinue)) {
    & git -C $repositoryRoot rev-parse --is-inside-work-tree *> $null
    if ($LASTEXITCODE -eq 0) {
        $localChanges = & git -C $repositoryRoot status --porcelain -- thesis-toolkit ':!thesis-toolkit/.toolkit-version'
        if ($localChanges) {
            throw "there are uncommitted changes in thesis-toolkit\: commit (or stash) before updating, or use -Force.`n$($localChanges | Select-Object -First 10 | Out-String)"
        }
    }
}

$workDirectory = Join-Path ([IO.Path]::GetTempPath()) ('thesis-update-' + [Guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Force -Path $workDirectory | Out-Null
try {
    $archiveFile = Join-Path $workDirectory 'toolkit.zip'
    Write-Host "==> downloading $archiveUrl"
    if ($archiveUrl -like 'file:*') {
        Copy-Item -LiteralPath ([Uri]$archiveUrl).LocalPath -Destination $archiveFile
    }
    else {
        Invoke-WebRequest -Uri $archiveUrl -OutFile $archiveFile -UseBasicParsing -Headers $headers
    }
    $extractDirectory = Join-Path $workDirectory 'extracted'
    Expand-Archive -LiteralPath $archiveFile -DestinationPath $extractDirectory -Force
    $newToolkit = Get-ChildItem -LiteralPath $extractDirectory -Directory |
        ForEach-Object { Join-Path $_.FullName 'thesis-toolkit' } |
        Where-Object { Test-Path -LiteralPath $_ -PathType Container } | Select-Object -First 1
    if (-not $newToolkit) { throw 'the downloaded repository has no thesis-toolkit\ folder.' }

    # Versão do toolkit (um arquivo só: .thesis-toolkit.version, que viaja com o thesis-toolkit\).
    function Get-ToolkitVersion([string]$Directory) {
        $file = Join-Path $Directory '.thesis-toolkit.version'
        if (Test-Path -LiteralPath $file) { return (Get-Content -LiteralPath $file -TotalCount 1).Trim() }
        return 'desconhecida'
    }
    # O workflow de release grava o arquivo na main DEPOIS da tag: ao baixar uma tag vX.Y.Z, a versão
    # vem do nome da tag e o arquivo baixado é acertado antes de comparar.
    if ($Reference -match '^v(\d+\.\d+\.\d+.*)$') {
        Set-Content -LiteralPath (Join-Path $newToolkit '.thesis-toolkit.version') -Value $Matches[1]
    }
    Write-Host "==> toolkit version: $(Get-ToolkitVersion $toolkitDirectory) -> $(Get-ToolkitVersion $newToolkit)"

    $newCount = 0
    $changedCount = 0
    $report = New-Object System.Collections.Generic.List[string]
    $replaced = New-Object System.Collections.Generic.List[string]
    foreach ($file in Get-ChildItem -LiteralPath $newToolkit -Recurse -File -Force) {
        $relative = $file.FullName.Substring($newToolkit.Length).TrimStart('\', '/')
        $local = Join-Path $toolkitDirectory $relative
        if (-not (Test-Path -LiteralPath $local)) {
            $report.Add("  [new]        $relative"); $newCount++
        }
        elseif ((Get-FileHash -LiteralPath $file.FullName).Hash -ne (Get-FileHash -LiteralPath $local).Hash) {
            $report.Add("  [updated]    $relative"); $replaced.Add($relative); $changedCount++
        }
    }
    $total = $newCount + $changedCount
    if ($total -eq 0) {
        Write-Host "nothing to update: thesis-toolkit\ is already identical to $Reference."
        return
    }
    $report | Select-Object -First 60 | ForEach-Object { Write-Host $_ }
    if ($total -gt 60) { Write-Host "  ... and $($total - 60) more file(s)" }
    Write-Host "$newCount new, $changedCount updated."
    if ($DryRun) { Write-Host '(dry run: nothing was written)'; return }

    if (-not $Yes) {
        if (Test-InteractiveConsole) {
            $answer = Read-Host "Apply the update? The $changedCount replaced file(s) go to a backup. [y/N]"
            if ($answer -notmatch '^(y|yes|s|sim)$') { Write-Host 'cancelled.'; exit 1 }
        }
        else {
            throw 'no terminal to confirm; use -Yes to apply without asking.'
        }
    }

    if ($changedCount -gt 0) {
        $backupDirectory = Join-Path $repositoryRoot ('thesis\.local\backup\toolkit-' + (Get-Date -Format 'yyyyMMddHHmm'))
        foreach ($relative in $replaced) {
            $target = Join-Path $backupDirectory $relative
            New-Item -ItemType Directory -Force -Path (Split-Path -Parent $target) | Out-Null
            Copy-Item -LiteralPath (Join-Path $toolkitDirectory $relative) -Destination $target
        }
        Write-Host "==> backup of the replaced files in $backupDirectory"
    }

    Copy-Item -Path (Join-Path $newToolkit '*') -Destination $toolkitDirectory -Recurse -Force
    $versionText = $remoteVersion
    if (-not $versionText) { $versionText = 'desconhecida' }
    Set-Content -LiteralPath $installedFile -Value "$Repository $Reference $versionText"
    Write-Host "==> thesis-toolkit\ updated to $Reference."

    $setupRoot = Join-Path $toolkitDirectory 'tools\scripts\setup-root.ps1'
    if (Test-Path -LiteralPath $setupRoot) {
        Write-Host '==> setup-root -Skip (merges the root; thesis\ only gains what is missing)'
        & $setupRoot -Skip
    }
    Write-Host 'done. Review the changes with: git status'
}
finally {
    Remove-Item -LiteralPath $workDirectory -Recurse -Force -ErrorAction SilentlyContinue
}
