@echo off
rem The new client (benilla-bg3) on THIS PC's servers, whoever holds the baton - for trying a build on the test realm
rem (scripts\start-test.ps1). Pick "BG3-WoW Test" in the realm list.
cd /d "%~dp0"
robocopy addon\DnD client\Interface\AddOns\DnD /MIR /NJH /NJS /NFL /NDL >nul
robocopy addon\BG3Glue client\Interface\BG3Glue /E /NJH /NJS /NFL /NDL >nul
set WOW_HOST=127.0.0.1:3725
start "" /D "%~dp0client" "%~dp0client\benilla.exe"
