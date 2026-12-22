@echo off
REM Baut den Starter (build\NORDLANDTRILOGIE.EXE) direkt aus dem C/C++-Quelltext - komplett OHNE Python!
REM Benoetigt einen MinGW-Compiler. Fehlt er, sagt das Skript, woher man ihn bekommt.
cd /d "%~dp0"
if exist "selber_bauen.ps1" (
    powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0selber_bauen.ps1" %*
) else if exist "Nativ\selber_bauen.ps1" (
    powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0Nativ\selber_bauen.ps1" %*
) else (
    echo FEHLER: selber_bauen.ps1 nicht gefunden.
    pause
)
