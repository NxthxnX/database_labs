import os
from wsgiref.simple_server import make_server
from pyramid.config import Configurator


def main():
    config = Configurator()
    config.include('pyramid_chameleon')
    config.scan("views")
    app = config.make_wsgi_app()
    return app


if __name__ == '__main__':
    app = main()

    host = os.getenv('IP', '0.0.0.0')
    port = int(os.getenv('PORT', 5000))

    server = make_server(host, port, app)

    print(f"Server started on http://{host}:{port}", flush=True)

    server.serve_forever()
