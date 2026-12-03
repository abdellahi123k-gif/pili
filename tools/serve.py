"""Petit serveur local pour le musée (comme `python -m http.server`, avec une file d'attente plus longue :
la page demande une trentaine de fichiers d'un coup, et le serveur standard en refuse parfois sous Windows).
Usage : python tools/serve.py [port]   (8765 par défaut)"""
import functools, http.server, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


class Server(http.server.ThreadingHTTPServer):
    request_queue_size = 128
    daemon_threads = True


port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
with Server(('127.0.0.1', port), handler) as s:
    print(f'http://127.0.0.1:{port}/', flush=True)
    s.serve_forever()
