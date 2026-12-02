import http.server
import socketserver


PORT = 8080


def main():
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", PORT), handler) as server:
        print(f"Сервер запущен на порту {PORT}", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()
