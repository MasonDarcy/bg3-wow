@echo off
rem BG3-WoW on the new client (benilla-bg3): joins whoever holds the baton, or hosts here if you do
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\start.ps1" -Benilla %*
