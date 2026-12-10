"""Serve the fixed web bundle on loopback behind an owner-checked Tailscale Serve proxy."""
import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

FILES = {'/': ('index.html','text/html; charset=utf-8'), '/index.html': ('index.html','text/html; charset=utf-8'),
         '/views.js': ('views.js','text/javascript; charset=utf-8'), '/app.js': ('app.js','text/javascript; charset=utf-8'), '/style.css': ('style.css','text/css; charset=utf-8'),
         '/fonts/PretendardVariable.woff2': ('fonts/PretendardVariable.woff2','font/woff2'),
         '/fonts/OFL.txt': ('fonts/OFL.txt','text/plain; charset=utf-8'),
         '/graph.json': ('graph.json','application/json; charset=utf-8')}


class Reader(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_HEAD(self):
        self.respond(False)

    def do_GET(self):
        self.respond(True)

    def respond(self, send_body):
        item = FILES.get(urlsplit(self.path).path)
        code, mime, body = 403, 'text/plain; charset=utf-8', b'Access denied.'
        if self.headers.get_all('Tailscale-User-Login') == [self.server.owner]:
            if item:
                name, mime = item
                body = (self.server.bundle / name).read_bytes()
                code = 200
            else:
                code, body = 404, b'Not found.'
        self.send_response(code)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'private, no-store')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Content-Security-Policy', "default-src 'none'; script-src 'self'; font-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'")
        self.end_headers()
        if send_body:
            self.wfile.write(body)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('bundle', type=Path)
    parser.add_argument('owner_file', type=Path)
    args = parser.parse_args()
    owner = args.owner_file.read_text().strip()
    if not owner or not owner.isascii() or '\n' in owner or '\r' in owner:
        raise SystemExit('A single local owner identity is required.')
    with ThreadingHTTPServer(('127.0.0.1', 19247), Reader) as server:
        server.bundle = args.bundle
        server.owner = owner
        server.serve_forever()
