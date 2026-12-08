# Local preview of the site at http://localhost:8765 that never lets the browser keep old copies,
# so a normal refresh always shows the latest edit. Run from the repository folder: python3 .claude/serve.py
import http.server, socketserver, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()
socketserver.ThreadingTCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(('', 8765), H) as s:
    print('Serving http://localhost:8765', flush=True)
    s.serve_forever()
