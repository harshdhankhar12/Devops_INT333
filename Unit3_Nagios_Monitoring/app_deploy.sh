#!/bin/bash
set -e

apt-get update -y
apt-get install -y python3

mkdir -p /opt/webapp
cat <<'EOF' > /opt/webapp/server.py
from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        if self.path == "/health":
            self.wfile.write(b"OK")
        else:
            self.wfile.write(b"Web App Running")

HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
EOF

nohup python3 /opt/webapp/server.py > /var/log/webapp.log 2>&1 &
