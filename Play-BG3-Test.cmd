@echo off
rem The current build on THIS PC's test realm, in the new client: scripts\play-test.ps1. Pick "BG3-WoW Test".
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\play-test.ps1" %*
