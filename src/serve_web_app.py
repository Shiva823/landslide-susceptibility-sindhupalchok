"""
Serve the landslide warning dashboard with a live refresh endpoint.

Run:
    python -m src.serve_web_app
"""

import matplotlib
matplotlib.use('Agg')
import json
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import sys
import traceback
from urllib.parse import parse_qs, urlparse

import requests

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover - optional dependency fallback
    def load_dotenv():
        return False

load_dotenv()  # load variables from .env

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.config import ROOT_DIR


HOST = "0.0.0.0"
PORT = int(os.getenv("PORT", 8000))
WEB_DIR = os.path.join(ROOT_DIR, "web_app")
NOMINATIM_URL = os.getenv("NOMINATIM_URL", "https://nominatim.openstreetmap.org/reverse")
NOMINATIM_USER_AGENT = os.getenv("NOMINATIM_USER_AGENT", "sindhupalchok-landslide-dashboard/1.0")
REVERSE_GEOCODE_CACHE = {}


def _first_present(mapping, keys):
    for key in keys:
        value = mapping.get(key)
        if value:
            return value
    return None


def _place_from_nominatim(payload):
    address = payload.get("address", {})
    local_name = _first_present(
        address,
        [
            "hamlet",
            "locality",
            "neighbourhood",
            "suburb",
            "quarter",
            "village",
            "settlement",
            "road",
            "residential",
        ],
    )
    municipality = _first_present(
        address,
        ["municipality", "city", "town", "county", "state_district"],
    )
    district = _first_present(address, ["district", "county", "state_district"])
    province = _first_present(address, ["state", "province"])
    fallback_name = payload.get("name") or payload.get("display_name")
    place_name = local_name or fallback_name or municipality or "Sindhupalchok District"

    return {
        "place": place_name,
        "localName": local_name,
        "municipality": municipality,
        "district": district,
        "province": province,
        "displayName": payload.get("display_name", place_name),
    }


class DashboardHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=WEB_DIR, **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()


    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/reverse-geocode":
            self._handle_reverse_geocode(parsed.query)
            return
        if parsed.path == "/api/refresh/stream":
            self._handle_refresh_stream()
            return

        super().do_GET()


    def do_POST(self):
        if self.path != "/api/refresh":
            self.send_error(404, "Unknown endpoint")
            return

        try:
            from src.dynamic_risk import generate_dynamic_landslide_risk_map
            from src.export_web_app import export_web_app_assets

            generate_dynamic_landslide_risk_map()
            export_web_app_assets()
            self._send_json({"ok": True})
        except Exception as exc:
            traceback.print_exc()
            self._send_json(
                {
                    "ok": False,
                    "error": str(exc),
                    "python": sys.executable,
                    "hint": (
                        "Start the dashboard with the project environment: "
                        "D:\\sindupalchok_landslide\\venv\\Scripts\\python.exe "
                        "-m src.serve_web_app"
                    ),
                },
                status=500,
            )

    def _handle_refresh_stream(self):
        """Stream SSE progress events for the refresh pipeline."""
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-cache")
        self.send_header("X-Accel-Buffering", "no")
        self.end_headers()

        def emit(pct, msg):
            payload = json.dumps({"pct": pct, "msg": msg})
            try:
                self.wfile.write(f"data: {payload}\n\n".encode("utf-8"))
                self.wfile.flush()
            except Exception:
                pass

        try:
            emit(5, "Initialising pipeline…")
            from src.dynamic_risk import generate_dynamic_landslide_risk_map
            from src.export_web_app import export_web_app_assets

            generate_dynamic_landslide_risk_map(progress_callback=emit)
            export_web_app_assets(progress_callback=emit)

        except Exception as exc:
            traceback.print_exc()
            error_payload = json.dumps({"pct": -1, "error": str(exc)})
            try:
                self.wfile.write(f"data: {error_payload}\n\n".encode("utf-8"))
                self.wfile.flush()
            except Exception:
                pass

    def _handle_reverse_geocode(self, query):
        params = parse_qs(query)
        try:
            lat = float(params.get("lat", [None])[0])
            lon = float(params.get("lon", [None])[0])
        except (TypeError, ValueError):
            self._send_json({"ok": False, "error": "Invalid coordinate"}, status=400)
            return

        cache_key = (round(lat, 4), round(lon, 4))
        if cache_key in REVERSE_GEOCODE_CACHE:
            self._send_json(REVERSE_GEOCODE_CACHE[cache_key])
            return

        try:
            response = requests.get(
                NOMINATIM_URL,
                params={
                    "lat": lat,
                    "lon": lon,
                    "format": "jsonv2",
                    "zoom": 17,
                    "addressdetails": 1,
                    "accept-language": "en",
                },
                headers={
                    "User-Agent": NOMINATIM_USER_AGENT,
                },
                timeout=10,
            )
            response.raise_for_status()
            payload = response.json()
            place = _place_from_nominatim(payload)
            result = {
                "ok": True,
                **place,
            }
            REVERSE_GEOCODE_CACHE[cache_key] = result
            self._send_json(result)
        except Exception as exc:
            self._send_json(
                {
                    "ok": False,
                    "error": str(exc),
                    "place": "Sindhupalchok District",
                },
                status=502,
            )

    def _send_json(self, payload, status=200):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def serve_web_app(host=HOST, port=PORT):
    server = ThreadingHTTPServer((host, port), DashboardHandler)
    display_host = "localhost" if host == "0.0.0.0" else host
    print(f"Serving dashboard at http://{display_host}:{port}/")
    print("Use Ctrl+C to stop.")
    server.serve_forever()


if __name__ == "__main__":
    serve_web_app()
