#!/bin/bash
# Startet die Übersicht des ARC-Labors über einen lokalen Webserver (Wurzel = Ordner WebApps) und öffnet sie im Browser.
cd "$(dirname "$0")"
PORT=8090
( sleep 1; open "http://localhost:$PORT/RobotikLabor/index.html" ) &
echo "ARC-Labor läuft auf http://localhost:$PORT/RobotikLabor/  –  Beenden mit Ctrl+C"
python3 serve.py $PORT
