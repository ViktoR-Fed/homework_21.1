
from http.server import HTTPServer, BaseHTTPRequestHandler
import os


class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Маршрутизация страниц
        if self.path == '/':
            self.serve_html('templates/index.html')
        elif self.path == '/catalog':
            self.serve_html('templates/catalog.html')
        elif self.path == '/category':
            self.serve_html('templates/category.html')
        elif self.path == '/contacts':
            self.serve_html('templates/contacts.html')
        # Обслуживание статических файлов (CSS, JS)
        elif self.path.startswith('/assets/'):
            self.serve_static()
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(b'<h1>404 - Page not found</h1>')

    def serve_html(self, filepath):
        """Вспомогательный метод для отдачи HTML-файлов"""
        try:
            with open(filepath, 'r', encoding='utf-8') as file:
                html_content = file.read()
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(html_content.encode('utf-8'))
        except FileNotFoundError:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(f'<h1>404 - File {filepath} not found</h1>'.encode('utf-8'))

    def serve_static(self):
        """Метод для отдачи статических файлов (CSS, JS)"""
        # Получаем путь к файлу (убираем первый /)
        filepath = self.path[1:]  # убираем первый слеш

        # Определяем MIME-тип
        if filepath.endswith('.css'):
            content_type = 'text/css'
        elif filepath.endswith('.js'):
            content_type = 'application/javascript'
        else:
            content_type = 'application/octet-stream'

        try:
            with open(filepath, 'rb') as file:
                content = file.read()

            self.send_response(200)
            self.send_header('Content-type', content_type)
            self.end_headers()
            self.wfile.write(content)
        except FileNotFoundError:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b'File not found')


def run_server(port=8000):
    server_address = ('', port)
    httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)
    print(f'Сервер запущен на http://localhost:{port}')
    print('Нажмите Ctrl+C для остановки сервера')

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print('\nСервер остановлен')
        httpd.server_close()


if __name__ == '__main__':
    run_server()