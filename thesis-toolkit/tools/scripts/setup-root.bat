@echo off
rem Atalho para o setup-root.ps1 sem mexer na política de execução do PowerShell.
rem Repassa as opções: setup-root.bat -Force | -Skip | -DryRun
chcp 65001 >nul
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0setup-root.ps1" %*
