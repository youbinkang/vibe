#!/usr/bin/env python3
"""
비트코인 가격 API 프록시 서버
CoinMarketCap API를 호출하고 CORS 문제를 해결합니다.
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.request
import json

API_KEY = '7d76bb23-d7ad-4e5f-9c1b-668c12c5c2b1'
CMC_API_URL = 'https://pro-api.coinmarketcap.com/v1/cryptocurrency/quotes/latest?symbol=BTC&convert=USD'

class ProxyHandler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        """Handle preflight CORS requests"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_GET(self):
        """Handle GET requests"""
        if self.path == '/api/bitcoin':
            try:
                # CoinMarketCap API 요청
                req = urllib.request.Request(CMC_API_URL)
                req.add_header('X-CMC_PRO_API_KEY', API_KEY)
                req.add_header('Accept', 'application/json')
                
                with urllib.request.urlopen(req) as response:
                    data = response.read().decode('utf-8')
                    
                    # 성공 응답
                    self.send_response(200)
                    self.send_header('Content-Type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    self.wfile.write(data.encode('utf-8'))
                    
            except Exception as e:
                # 에러 응답
                self.send_response(500)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                error_data = json.dumps({'error': str(e)})
                self.wfile.write(error_data.encode('utf-8'))
                print(f"Error: {e}")
        else:
            self.send_response(404)
            self.send_header('Content-Type', 'text/plain')
            self.end_headers()
            self.wfile.write(b'Not Found')

    def log_message(self, format, *args):
        """Custom log message"""
        print(f"[{self.log_date_time_string()}] {format % args}")

def run_server(port=3000):
    """서버 실행"""
    server_address = ('', port)
    httpd = HTTPServer(server_address, ProxyHandler)
    print(f'Server running at http://localhost:{port}/')
    print(f'Bitcoin API endpoint: http://localhost:{port}/api/bitcoin')
    print('Press Ctrl+C to stop the server')
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print('\nServer stopped')

if __name__ == '__main__':
    run_server()
