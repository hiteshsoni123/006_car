#!/usr/bin/env python3
"""Static server with no-cache headers (always serves the latest page)."""
import http.server, functools

class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate, max-age=0')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

if __name__ == '__main__':
    handler = functools.partial(NoCacheHandler, directory='.')
    with http.server.ThreadingHTTPServer(('0.0.0.0', 8000), handler) as httpd:
        print('Serving on 0.0.0.0:8000 (no-cache)', flush=True)
        httpd.serve_forever()
