from http.server import HTTPServer, BaseHTTPRequestHandler
import json
from datetime import datetime

class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):

    def log_request(self, code='-', size='-'):
        # Выводим информацию о запросе в консоль
        print(f"\n{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Method: {self.command}")
        print(f"Path: {self.path}")
        print(f"Client: {self.client_address}")
        
        # Выводим заголовки
        print("Headers:")
        for key, value in self.headers.items():
            print(f"  {key}: {value}")

        # Обрабатываем тело POST-запросов
        if self.command == 'POST':
            content_length = int(self.headers.get('Content-Length', 0))
            if content_length > 0:
                post_data = self.rfile.read(content_length)
                print("Body:")
                try:
                    # Пробуем декодировать JSON
                    parsed = json.loads(post_data.decode())
                    print(json.dumps(parsed, indent=2))
                except:
                    # Выводим как текст
                    print(post_data.decode())

    def do_OPTIONS(self):
        # Обрабатываем CORS preflight запрос
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(self.generate_response().encode())

    def do_POST(self):
        # Читаем тело запроса (для логгирования в log_request)
        content_length = int(self.headers.get('Content-Length', 0))
        if content_length > 0:
            self.rfile.read(content_length)
        
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(self.generate_response().encode())

    def т(self):
        response = {
            "equity_curve": [
                {
                    "timestamp": "2024-01-01T00:00:00Z",
                    "equity": 10000.0,
                    "drawdown": 0.0
                },
                {
                    "timestamp": "2024-01-02T00:00:00Z",
                    "equity": 10034.5,
                    "drawdown": 0.0
                },
                {
                    "timestamp": "2024-01-15T00:00:00Z",
                    "equity": 9876.3,
                    "drawdown": -0.0124
                }
            ],
            "benchmark": [
                {
                    "timestamp": "2024-01-01T00:00:00Z",
                    "value": 100.0
                },
                {
                    "timestamp": "2024-01-02T00:00:00Z",
                    "value": 100.5
                }
            ]
        }
        return json.dumps(response, indent=2)

if __name__ == '__main__':
    server_address = ('', 8000)
    httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)
    print("Server running on port 8000...")
    httpd.serve_forever()