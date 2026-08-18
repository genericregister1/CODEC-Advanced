#!/usr/bin/env python3
"""Tiny threaded static HTTP server for the CODEC Advanced M11 pivot target.

This server intentionally uses only the Python standard library and binds to the
configured LAB-03 internal-only interface address.

The threaded server and HTTP/1.0/Connection: close behavior are intentional for
Ligolo-ng classroom validation. They prevent a browser or half-open pivoted
connection from blocking later health checks on this single-purpose lab target.
"""

from __future__ import annotations

import http.server
import os
import socketserver
import sys
from pathlib import Path

BIND_IP = os.environ.get("CODEC_M11_BIND_IP", "172.16.0.1")
PORT = int(os.environ.get("CODEC_M11_PORT", "80"))
APP_ROOT = Path(os.environ.get("CODEC_M11_APP_ROOT", "/opt/codec-m11-pivot-web/app")).resolve()


class PivotTargetHandler(http.server.SimpleHTTPRequestHandler):
    server_version = "CODEC-M11-PivotTarget/1.1"
    protocol_version = "HTTP/1.0"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(APP_ROOT), **kwargs)

    def end_headers(self) -> None:
        self.send_header("X-CODEC-Lab", "LAB-03-M11")
        self.send_header("X-CODEC-Boundary", "authorized-isolated-lab-only")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Connection", "close")
        super().end_headers()

    def log_message(self, fmt: str, *args) -> None:
        sys.stdout.write(
            "%s - - [%s] %s\n"
            % (self.client_address[0], self.log_date_time_string(), fmt % args)
        )
        sys.stdout.flush()


class ThreadedTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True


def main() -> int:
    if not APP_ROOT.is_dir():
        print(f"Application root does not exist: {APP_ROOT}", file=sys.stderr)
        return 2

    with ThreadedTCPServer((BIND_IP, PORT), PivotTargetHandler) as httpd:
        print(f"CODEC M11 pivot target listening on http://{BIND_IP}:{PORT}/")
        httpd.serve_forever()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
