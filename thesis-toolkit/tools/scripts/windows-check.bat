@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul
echo Checking the project requirements (Windows)...
echo.

set MISSING=0

set HAS_TOOLS=0
where python >nul 2>nul
if not errorlevel 1 (
    echo [OK] Python found
    set HAS_TOOLS=1
)
where sh >nul 2>nul
if not errorlevel 1 (
    echo [OK] sh found ^(Git Bash or WSL^)
    set HAS_TOOLS=1
)
if "!HAS_TOOLS!"=="0" (
    echo [MISSING] No scripting language for the tools in scripts\ was found in PATH.
    echo   Install ONE: Python 3.9+ ^(https://www.python.org/downloads/, check "Add python.exe to PATH"^),
    echo   or Git for Windows ^(ships sh^): https://git-scm.com/download/win
    echo.
    set MISSING=1
)

where docker >nul 2>nul
if errorlevel 1 (
    echo [MISSING] Docker not found in PATH.
    echo   Install Docker Desktop: https://docs.docker.com/desktop/
    echo.
    set MISSING=1
) else (
    echo [OK] Docker found
    docker info >nul 2>nul
    if errorlevel 1 (
        echo [WARNING] Docker is installed but not running.
        echo   Open Docker Desktop and wait for it to start.
        echo.
        set MISSING=1
    ) else (
        echo [OK] Docker running
    )
)

where make >nul 2>nul
if errorlevel 1 (
    echo [OPTIONAL] Make not found. Without it, use "python thesis-toolkit\tools\scripts\python\dev.py ^<command^>".
    echo   To install: choco install make ^| scoop install make ^| winget install ezwinports.make
    echo.
) else (
    echo [OK] Make found
)

echo.
if "%MISSING%"=="1" (
    echo At least one required tool is missing: see above what to install.
    exit /b 1
) else (
    echo All good. Next step: make thesis:env
)
