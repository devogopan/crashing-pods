import os
import signal
import logging
from http.server import BaseHTTPRequestHandler, HTTPServer

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
logger = logging.getLogger(__name__)

PORT = int(os.environ.get("PORT", "8080"))

ready = False
_server = None


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/healthz":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"ok")
        elif self.path == "/readyz":
            if ready:
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b"ok")
            else:
                self.send_response(503)
                self.end_headers()
                self.wfile.write(b"not ready")
        else:
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Hello from crashing-pods!\n")

    def log_message(self, format, *args):
        logger.info("%s - %s", self.address_string(), format % args)


def shutdown(signum, frame):
    logger.info("Received signal %s, shutting down gracefully...", signum)
    if _server is not None:
        _server.shutdown()


def main():
    global ready, _server

    server = HTTPServer(("", PORT), Handler)
    _server = server

    signal.signal(signal.SIGTERM, shutdown)
    signal.signal(signal.SIGINT, shutdown)

    logger.info("Server starting on port %d", PORT)

    ready = True
    logger.info("Server is ready")

    server.serve_forever()
    logger.info("Server stopped")
    server.server_close()


if __name__ == "__main__":
    main()
