@echo off
rem Pass the host from the desktop (user, 2026-12-01: "an icon on my desktop for the baton actions").
rem A menu over tools\baton.py. take --force stays off the menu on purpose: it throws away the holder's unsaved play.
title BG3-WoW baton
cd /d "%~dp0"
:menu
cls
echo  ================  BG3-WoW : who hosts the world  ================
echo.
python tools\baton.py
echo.
echo   [R] Refresh
echo   [G] Give it up   - release: save the world, stop my servers
echo   [T] Take it      - take: load the newest save, host here
echo   [Q] Quit
echo.
choice /c RGTQ /n /m "  > "
if errorlevel 4 exit /b
if errorlevel 3 goto take
if errorlevel 2 goto release
goto menu

:release
echo.
choice /c YN /n /m "  Stop hosting and save the world for the next host? [Y/N] "
if errorlevel 2 goto menu
python tools\baton.py release
goto done

:take
echo.
choice /c YN /n /m "  Host the world on THIS PC? [Y/N] "
if errorlevel 2 goto menu
python tools\baton.py take
goto done

:done
echo.
pause
goto menu
