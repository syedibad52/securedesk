"""Dependency-free localhost adapter for testing the same application core."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
from security import account_check

ROOT = Path(__file__).resolve().parent / 'static'
ASSETS = {
    '/': ('index.html', 'text/html'),
    '/static/style.css': ('style.css', 'text/css'),
    '/static/tokens.css': ('tokens.css', 'text/css'),
    '/static/base.css': ('base.css', 'text/css'),
    '/static/app.js': ('app.js', 'application/javascript'),
}

class Handler(BaseHTTPRequestHandler):
    def reply(self, status, body, mime):
        self.send_response(status)
        self.send_header('Content-Type', mime + '; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.send_header('Content-Security-Policy', "default-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        asset = ASSETS.get(self.path)
        if asset:
            self.reply(200, (ROOT / asset[0]).read_bytes(), asset[1])
        else:
            self.reply(404, b'Not found', 'text/plain')

    def do_POST(self):
        if self.path != '/api/check':
            return self.reply(404, b'Not found', 'text/plain')
        try:
            size = int(self.headers.get('Content-Length', '0'))
            if not 0 < size <= 8192:
                raise ValueError('Invalid request size.')
            if self.headers.get_content_type() != 'application/json':
                raise ValueError('Expected JSON.')
            result = account_check(json.loads(self.rfile.read(size)))
            status = 200
        except (ValueError, UnicodeError) as exc:
            result, status = {'error': str(exc) if type(exc) is ValueError else 'Invalid JSON.'}, 400
        except Exception:
            result, status = {'error': 'Unable to complete the demo.'}, 500
        self.reply(status, json.dumps(result).encode(), 'application/json')

if __name__ == '__main__':
    print('SecureDesk: http://127.0.0.1:8000', flush=True)
    ThreadingHTTPServer(('127.0.0.1', 8000), Handler).serve_forever()
