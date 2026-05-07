#!/usr/bin/env python3
"""Local static server for the Bio-Inspired AI Audit dashboard.

Run with:
    python3 serve.py [PORT]

Default port is 8181. Bound to 127.0.0.1 only.
"""
import http.server
import os
import socketserver
import sys
import webbrowser
from pathlib import Path

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8181
ROOT = Path(__file__).resolve().parent


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        super().end_headers()

    def log_message(self, fmt, *args):
        sys.stdout.write(f"  {self.log_date_time_string()}  {fmt % args}\n")
        sys.stdout.flush()


def main():
    os.chdir(ROOT)
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
        url = f"http://127.0.0.1:{PORT}/"
        print()
        print("  Bio-Inspired AI Audit · Dashboard")
        print(f"  serving {ROOT}")
        print(f"  open {url}")
        print(f"  press Ctrl+C to stop")
        print()
        try:
            webbrowser.open(url)
        except Exception:
            pass
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n  shutting down")


if __name__ == "__main__":
    main()
