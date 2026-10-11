<#
.SYNOPSIS
Instala na raiz do repositório os arquivos que o thesis-toolkit guarda em thesis-toolkit\repo-files\
e cria a pasta do trabalho, thesis\.

.DESCRIPTION
Copia .github\workflows, .vscode, .idea\runConfigurations, .tool-versions, .vfox.toml e Makefile
de thesis-toolkit\repo-files\ para a raiz e cria thesis\ a partir de thesis-toolkit\starter\
(content, assets, .env.example, .gitignore) e, se faltar, o thesis\main.tex do template abnt.
O equivalente em Linux e macOS é setup-root.sh.

O que já existe na sua raiz é preservado, nunca sobrescrito:
  .vscode\*.json  recebe só as chaves, configurações e extensões que faltam (os seus valores
                  vencem). A mesclagem usa o Python 3.8+ do computador; sem ele, roda dentro do
                  Docker (imagem PYTHON_IMAGE de tools.env, raiz montada somente leitura); sem
                  os dois, o arquivo é mantido.
  .idea\          recebe só os runConfigurations novos; nenhum outro arquivo é tocado.
  Makefile        se já existe, só ganha a linha "-include thesis-toolkit/tools/make/thesis.mk"
                  (comandos com o prefixo thesis:, sem colidir com os seus). Se não existe, é
                  criado um só com essa linha. Nenhum comando existe sem o prefixo.
  .tool-versions, .vfox.toml, .github\workflows: difere? pergunta (sem terminal, mantém o seu).
O .gitignore e o .gitattributes do toolkit não vêm para a raiz: ficam em thesis-toolkit\ e em
thesis\, para não se misturar com os seus. O CONTRIBUTING, o CODE_OF_CONDUCT e o modelo de pull
request são só do repositório do toolkit.

.PARAMETER Force
Sobrescreve os arquivos da raiz que diferem (inclusive os que seriam mesclados). O Makefile
próprio nunca é sobrescrito.

.PARAMETER Skip
Mantém os arquivos da raiz que diferem, sem perguntar (a mesclagem continua valendo).

.PARAMETER DryRun
Só mostra o que faria.

.PARAMETER NoThesis
Só instala os arquivos da raiz (não cria a pasta thesis\).

.EXAMPLE
powershell -ExecutionPolicy Bypass -File thesis-toolkit\tools\scripts\setup-root.ps1 -DryRun
#>
[CmdletBinding()]
param(
    [switch]$Force,
    [switch]$Skip,
    [switch]$DryRun,
    [switch]$NoThesis
)

$ErrorActionPreference = 'Stop'

$repositoryRoot = (Resolve-Path (Join-Path $PSScriptRoot '..\..\..')).Path
$sourceDirectory = Join-Path $repositoryRoot 'thesis-toolkit\repo-files'
if (-not (Test-Path -LiteralPath $sourceDirectory -PathType Container)) {
    Write-Error "folder not found: $sourceDirectory"
    exit 1
}

function Test-InteractiveConsole {
    try { return [Environment]::UserInteractive -and -not [Console]::IsInputRedirected }
    catch { return $false }
}

# Arquivos que o setup mescla em vez de sobrescrever.
function Test-Mergeable([string]$RelativePath) {
    $normalized = $RelativePath -replace '\\', '/'
    return $normalized -like '.vscode/*.json'
}

$pythonCommand = $null
foreach ($candidate in @('python3', 'python')) {
    $found = Get-Command $candidate -ErrorAction SilentlyContinue
    if ($found) {
        & $found.Source -c 'import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)' 2>$null
        if ($LASTEXITCODE -eq 0) { $pythonCommand = $found.Source; break }
    }
}

$pythonImage = 'python:3.13-alpine'
$toolsEnvironment = Join-Path $PSScriptRoot 'tools.env'
if (Test-Path -LiteralPath $toolsEnvironment) {
    $imageLine = Select-String -LiteralPath $toolsEnvironment -Pattern '^PYTHON_IMAGE=(.+)$' | Select-Object -First 1
    if ($imageLine) { $pythonImage = $imageLine.Matches[0].Groups[1].Value.Trim() }
}

$dockerReady = $false
if (-not $pythonCommand -and (Get-Command docker -ErrorAction SilentlyContinue)) {
    & docker info *> $null
    $dockerReady = ($LASTEXITCODE -eq 0)
}

$workDirectory = Join-Path ([IO.Path]::GetTempPath()) ('setup-root-' + [Guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Force -Path $workDirectory | Out-Null

# Devolve "merged N kept M", "unchanged kept M" ou "error ...".
function Invoke-JsonMerge([string]$SourceFile, [string]$TargetFile, [string]$RelativePath) {
    $mergeScript = Join-Path $PSScriptRoot 'python\merge_settings.py'
    if ($pythonCommand) {
        $mergeArguments = @($mergeScript)
        if ($DryRun) { $mergeArguments += '--dry-run' }
        $mergeArguments += @($SourceFile, $TargetFile)
        return (& $pythonCommand @mergeArguments 2>&1 | Out-String).Trim()
    }
    if ($dockerReady) {
        # Raiz montada somente leitura: o contêiner só escreve em /out; depois copiamos o
        # resultado para o arquivo de destino (e só para ele).
        $relativeUnix = $RelativePath -replace '\\', '/'
        $resultFile = Join-Path $workDirectory 'result'
        Remove-Item -LiteralPath $resultFile -ErrorAction SilentlyContinue
        $dockerArguments = @('run', '--rm', '--network', 'none', '--cap-drop', 'ALL', '--security-opt', 'no-new-privileges', '--read-only', '--tmpfs', '/tmp', '-v', "${repositoryRoot}:/work:ro", '-v', "${workDirectory}:/out",
            '-w', '/work', $pythonImage, 'python3', 'thesis-toolkit/tools/scripts/python/merge_settings.py',
            '--output', '/out/result')
        if ($DryRun) { $dockerArguments += '--dry-run' }
        $dockerArguments += @("thesis-toolkit/repo-files/$relativeUnix", $relativeUnix)
        $output = (& docker @dockerArguments 2>&1 | Out-String).Trim().Split("`n")[-1].Trim()
        if ($output -match '^merged' -and -not $DryRun) {
            Copy-Item -LiteralPath $resultFile -Destination $TargetFile -Force
        }
        return $output
    }
    return 'error sem Python 3.8+ nem Docker para mesclar; mescle à mão ou use -Force'
}

# --- Makefile: acrescenta só um "-include"; nunca sobrescreve o do usuário ---------------------
$makefileIncludeMarker = 'thesis-toolkit/tools/make/thesis.mk'

function Find-UserMakefile {
    foreach ($name in @('GNUmakefile', 'Makefile', 'makefile')) {
        if (Test-Path -LiteralPath (Join-Path $repositoryRoot $name) -PathType Leaf) { return $name }
    }
    return $null
}

$copied = 0
$kept = 0
$unchanged = 0
$overwriteAll = $false

$sourceFiles = Get-ChildItem -LiteralPath $sourceDirectory -Recurse -File -Force | Sort-Object FullName
foreach ($sourceFile in $sourceFiles) {
    $relativePath = $sourceFile.FullName.Substring($sourceDirectory.Length).TrimStart('\', '/')
    $targetFile = Join-Path $repositoryRoot $relativePath
    $action = $null

    if ($relativePath -eq 'Makefile') {
        $userMakefile = Find-UserMakefile
        if ($userMakefile) {
            $userMakefilePath = Join-Path $repositoryRoot $userMakefile
            $content = Get-Content -LiteralPath $userMakefilePath -Raw
            if ((Get-FileHash -LiteralPath $sourceFile.FullName).Hash -eq (Get-FileHash -LiteralPath $userMakefilePath).Hash `
                    -or $content -match [regex]::Escape($makefileIncludeMarker)) {
                $unchanged++
            }
            else {
                if ($content -match '(?m)^thesis(:|\\:)') {
                    Write-Host "  [warning]    $userMakefile already defines 'thesis:...' targets; the toolkit's may collide"
                }
                Write-Host "  [merged]     $userMakefile (+1 line: -include $makefileIncludeMarker; thesis:* commands)"
                if (-not $DryRun) {
                    $addition = "`n# thesis-toolkit (setup-root): comandos thesis:* (make thesis:help)`n-include $makefileIncludeMarker`n"
                    [IO.File]::AppendAllText($userMakefilePath, $addition, (New-Object System.Text.UTF8Encoding($false)))
                }
                $copied++
            }
            continue
        }
    }

    if (-not (Test-Path -LiteralPath $targetFile)) {
        $action = 'novo'
    }
    elseif ((Get-FileHash -LiteralPath $sourceFile.FullName).Hash -eq (Get-FileHash -LiteralPath $targetFile).Hash) {
        $unchanged++
        continue
    }
    elseif (-not $Force -and (($relativePath -replace '\\', '/') -like '.idea/*')) {
        # .idea\: um arquivo com o mesmo nome e conteúdo diferente é do usuário; nunca pergunta.
        Write-Host "  [kept]       $relativePath (already exists and differs; yours was kept)"
        $kept++
        continue
    }
    elseif (-not $Force -and (Test-Mergeable $relativePath)) {
        $mergeOutput = Invoke-JsonMerge $sourceFile.FullName $targetFile $relativePath
        if ($mergeOutput -match '^merged (\d+)') {
            Write-Host "  [merged]     $relativePath (+$($Matches[1]) item(s); what already existed was kept)"
            $copied++
        }
        elseif ($mergeOutput -match '^unchanged') {
            $unchanged++
        }
        else {
            Write-Host "  [kept]       $relativePath (could not merge: $($mergeOutput -replace '^error ', ''))"
            $kept++
        }
        continue
    }
    elseif ($Force -or $overwriteAll) {
        $action = 'updated'
    }
    elseif (-not $Skip -and (Test-InteractiveConsole)) {
        $answer = Read-Host "  $relativePath already exists and differs. Overwrite? [y]es / [n]o / [a]ll"
        if ($answer -match '^(a|all|t|todos)$') { $overwriteAll = $true; $action = 'updated' }
        elseif ($answer -match '^(y|yes|s|sim)$') { $action = 'updated' }
    }

    if ($null -eq $action) {
        Write-Host "  [kept]       $relativePath (differs from thesis-toolkit\repo-files\; use -Force to overwrite)"
        $kept++
        continue
    }

    Write-Host ("  [{0}] {1}" -f $action.PadRight(10), $relativePath)
    if (-not $DryRun) {
        New-Item -ItemType Directory -Force -Path (Split-Path -Parent $targetFile) | Out-Null
        Copy-Item -LiteralPath $sourceFile.FullName -Destination $targetFile -Force
    }
    $copied++
}

# Se já existe uma pasta thesis\ que não parece ser de uma tese deste toolkit (tem arquivos, mas
# nem main.tex nem .env.example), pergunta antes de colocar arquivos nela.
$existingThesis = Join-Path $repositoryRoot 'thesis'
if (-not $NoThesis -and -not $Force -and (Test-Path -LiteralPath $existingThesis -PathType Container) -and
    -not (Test-Path -LiteralPath (Join-Path $existingThesis 'main.tex')) -and
    -not (Test-Path -LiteralPath (Join-Path $existingThesis '.env.example'))) {
    $foreignEntry = Get-ChildItem -LiteralPath $existingThesis -Force |
        Where-Object { $_.Name -notin @('.local', '.cache', 'output', '.gitignore') } | Select-Object -First 1
    if ($foreignEntry) {
        Write-Host "  [warning]    thesis\ already exists and does not look like a thesis folder of this toolkit (e.g. $($foreignEntry.Name))"
        $proceed = $false
        if (-not $Skip -and (Test-InteractiveConsole)) {
            $thesisAnswer = Read-Host '  Create the toolkit files inside thesis\? [y/N]'
            $proceed = $thesisAnswer -match '^(y|yes|s|sim)$'
        }
        if (-not $proceed) {
            Write-Host '  [kept]       thesis\ (nothing was created in it; use -Force to create the toolkit files there)'
            $NoThesis = [switch]$true
        }
    }
}

if (-not $NoThesis) {
    $skeletonDirectory = Join-Path $repositoryRoot 'thesis-toolkit\starter'
    $thesisDirectory = Join-Path $repositoryRoot 'thesis'
    $copyIfMissing = {
        param($from, $to, $label)
        if (-not (Test-Path -LiteralPath $to)) {
            Write-Host "  [new        ] $label"
            if (-not $DryRun) {
                New-Item -ItemType Directory -Force -Path (Split-Path -Parent $to) | Out-Null
                Copy-Item -LiteralPath $from -Destination $to
            }
            $script:copied++
        }
    }
    if (Test-Path -LiteralPath $skeletonDirectory -PathType Container) {
        $skeletonFiles = Get-ChildItem -LiteralPath $skeletonDirectory -Recurse -File -Force | Sort-Object FullName
        foreach ($skeletonFile in $skeletonFiles) {
            $relativePath = $skeletonFile.FullName.Substring($skeletonDirectory.Length).TrimStart('\', '/')
            & $copyIfMissing $skeletonFile.FullName (Join-Path $thesisDirectory $relativePath) "thesis\$relativePath"
        }
    }
    $defaultMain = Join-Path $repositoryRoot 'thesis-toolkit\templates\abnt\generic\tex\main.tex'
    if (Test-Path -LiteralPath $defaultMain) {
        & $copyIfMissing $defaultMain (Join-Path $thesisDirectory 'main.tex') 'thesis\main.tex (template abnt; troque com: make thesis:setup T=<template>)'
    }
}

Remove-Item -LiteralPath $workDirectory -Recurse -Force -ErrorAction SilentlyContinue

$suffix = if ($DryRun) { ' (simulação: nada foi gravado)' } else { '' }
Write-Host "done: $copied copied, $unchanged already identical, $kept kept$suffix."
