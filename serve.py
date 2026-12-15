"""Lokaler Webserver für die Übersicht des ARC-Labors (von start.bat / start.command aufgerufen).

Wurzel ist der Ordner WebApps (eine Ebene über diesem Ordner), damit die Übersicht die Simulatoren
BraccioRobotSim, MobileRobotSim und MobileFR3DuoSim über relative Links (../<Ordner>/index.html) erreicht.
Wie `python -m http.server`, sendet aber `Cache-Control: no-store` (nach Updates keine alten Dateien aus dem
Browser-Cache) und die richtigen Typen für .js und .glb. Der Server ist nur auf diesem Rechner erreichbar.
Aufruf: python serve.py [Port]   (Standard 8090)
"""
import functools
import http.server
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8090


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    extensions_map = dict(http.server.SimpleHTTPRequestHandler.extensions_map,
                          **{'.js': 'text/javascript', '.mjs': 'text/javascript', '.glb': 'model/gltf-binary', '.wasm': 'application/wasm', '.webp': 'image/webp'})

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

    def log_message(self, fmt, *args):
        pass  # ruhige Konsole


if __name__ == '__main__':
    handler = functools.partial(NoCacheHandler, directory=ROOT)
    with http.server.ThreadingHTTPServer(('127.0.0.1', PORT), handler) as srv:
        print(f'ARC-Labor: http://localhost:{PORT}/RobotikLabor/  (Beenden mit Strg+C)')
        srv.serve_forever()
