import http.server
import json


class JSONHandler(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        content_len = int(self.headers.get('Content-Length', 0))
        if not content_len:
            return
        try:
            raw = self.rfile.read(content_len)
            json_result = json.loads(raw.decode('utf-8'))
            response = {'status': 'ok'}
            self.send_response(200)

        except json.JSONDecodeError:
            self.send_response(400)
            response = {'error': 'Invalid JSON'}

        except Exception as e:
            self.send_response(500)
            response = {'error': f'Server error {e}'}

        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(response).encode('utf-8'))


def main():
    httpd = http.server.HTTPServer(('', 5000), JSONHandler)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    httpd.server_close()


if __name__ == '__main__':
    main()
