@echo off
rem Two BG3 clients side by side (log in with a different account in each)
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\start.ps1" -Two %*
