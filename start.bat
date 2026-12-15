@echo off
rem Startet die Uebersicht des ARC-Labors ueber einen lokalen Webserver (Wurzel = Ordner WebApps) und oeffnet sie im Browser.
cd /d "%~dp0"
set PORT=8090
set PY=python
where python >nul 2>nul || set PY=py
start "" cmd /c "timeout /t 1 /nobreak >nul & start http://localhost:%PORT%/RobotikLabor/index.html"
echo ARC-Labor laeuft auf http://localhost:%PORT%/RobotikLabor/  -  Beenden mit Strg+C oder Fenster schliessen
%PY% "%~dp0serve.py" %PORT%
pause
